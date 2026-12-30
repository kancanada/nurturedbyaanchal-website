// Alerts for the installable app of nurturedbyaanchal.com (Claude, Dec 30, 2026). A Supabase Edge Function named "push".
//   GET  /key      the public key a phone needs to sign up
//   POST /save     {sub, topics, old}  sign up, or change topics
//   POST /forget   {endpoint}          take this phone off the list
//   POST /tick     every 5 minutes: read the site's list of alerts and send what is due
// It keeps no names, emails, IP addresses or locations, and logs no phone's address. Deploy with "verify JWT" off (see README.md).
import postgres from "npm:postgres@3.4.7";

const env = (k: string, d = "") => Deno.env.get(k) || d;
const SITE = env("NBA_SITE", "https://nurturedbyaanchal.com");
const TOPICS = ["recalls", "schools", "money", "outings", "health"];
const PUSH_HOSTS = /^(fcm\.googleapis\.com|updates\.push\.services\.mozilla\.com|web\.push\.apple\.com|[a-z0-9-]+\.push\.apple\.com|[a-z0-9.-]+\.notify\.windows\.com)$/;
const TEST_PUSH = env("NBA_TEST_PUSH");            // only set by the tests

// ---- The limits. One place, on the server, so no story can get round them. ----
const PER_DAY = 1, PER_WEEK = 4;                    // ordinary alerts per phone
const URGENT_PER_DAY = 2;                           // urgent ones, on top
const STORIES_PER_DAY = 4;                          // alerts accepted per day in all, in case something goes wrong upstream
const HOURS = { ordinary: [8, 20], urgent: [7, 21] };   // Vancouver time, from and until
const WAIT_MIN = 10, LATE_HOURS = 14;               // wait 10 minutes after publishing (time to fix a mistake); never send old news
const BATCH = 400, AT_ONCE = 25;
const MAX_PHONES = 50000, NEW_PER_DAY = 5000;

const sql = postgres(env("SUPABASE_DB_URL"), { max: 2, prepare: false, idle_timeout: 20, onnotice: () => {} });
const enc = new TextEncoder();
const b64 = (b: ArrayBuffer | Uint8Array) => btoa(String.fromCharCode(...new Uint8Array(b as ArrayBuffer))).replace(/\+/g, "-").replace(/\//g, "_").replace(/=+$/, "");
const unb64 = (s: string) => Uint8Array.from(atob(s.replace(/-/g, "+").replace(/_/g, "/") + "===".slice((s.length + 3) % 4)), (c) => c.charCodeAt(0));
const join = (...a: Uint8Array[]) => { const o = new Uint8Array(a.reduce((n, x) => n + x.length, 0)); let i = 0; for (const x of a) { o.set(x, i); i += x.length; } return o; };

// ---- keys ----
type Keys = { pub: string; priv: CryptoKey };
let kept: Keys | null = null;
async function keys(): Promise<Keys> {
  if (kept) return kept;
  let [row] = await sql`select public_key, private_jwk from push.keys`;
  if (!row) {
    const k = await crypto.subtle.generateKey({ name: "ECDSA", namedCurve: "P-256" }, true, ["sign", "verify"]) as CryptoKeyPair;
    const pub = b64(await crypto.subtle.exportKey("raw", k.publicKey)), jwk = await crypto.subtle.exportKey("jwk", k.privateKey);
    await sql`insert into push.keys (public_key, private_jwk) values (${pub}, ${sql.json(jwk as never)}) on conflict do nothing`;
    [row] = await sql`select public_key, private_jwk from push.keys`;
  }
  return kept = { pub: row.public_key, priv: await crypto.subtle.importKey("jwk", row.private_jwk, { name: "ECDSA", namedCurve: "P-256" }, false, ["sign"]) };
}
const tokens = new Map<string, { t: string; until: number }>();
async function vapid(origin: string, k: Keys) {     // RFC 8292: proves to Apple and Google that the alert is from us
  const now = Date.now() / 1000, had = tokens.get(origin);
  if (had && had.until > now + 600) return had.t;
  const part = (o: unknown) => b64(enc.encode(JSON.stringify(o)));
  const until = Math.floor(now) + 12 * 3600, text = part({ typ: "JWT", alg: "ES256" }) + "." + part({ aud: origin, exp: until, sub: SITE + "/contact/" });
  const t = text + "." + b64(await crypto.subtle.sign({ name: "ECDSA", hash: "SHA-256" }, k.priv, enc.encode(text)));
  tokens.set(origin, { t, until });
  return t;
}

// ---- lock one alert for one phone (RFC 8291, aes128gcm) ----
async function hkdf(salt: Uint8Array, ikm: Uint8Array, info: Uint8Array, len: number) {
  const k = await crypto.subtle.importKey("raw", ikm as BufferSource, "HKDF", false, ["deriveBits"]);
  return new Uint8Array(await crypto.subtle.deriveBits({ name: "HKDF", hash: "SHA-256", salt: salt as BufferSource, info: info as BufferSource }, k, len * 8));
}
async function lock(text: string, p256dh: string, auth: string) {
  const theirs = unb64(p256dh);
  const mine = await crypto.subtle.generateKey({ name: "ECDH", namedCurve: "P-256" }, true, ["deriveBits"]) as CryptoKeyPair;
  const minePub = new Uint8Array(await crypto.subtle.exportKey("raw", mine.publicKey));
  const their = await crypto.subtle.importKey("raw", theirs as BufferSource, { name: "ECDH", namedCurve: "P-256" }, false, []);
  const shared = new Uint8Array(await crypto.subtle.deriveBits({ name: "ECDH", public: their }, mine.privateKey, 256));
  const ikm = await hkdf(unb64(auth), shared, join(enc.encode("WebPush: info\0"), theirs, minePub), 32);
  const salt = crypto.getRandomValues(new Uint8Array(16));
  const key = await crypto.subtle.importKey("raw", await hkdf(salt, ikm, enc.encode("Content-Encoding: aes128gcm\0"), 16) as BufferSource, "AES-GCM", false, ["encrypt"]);
  const iv = await hkdf(salt, ikm, enc.encode("Content-Encoding: nonce\0"), 12);
  const body = new Uint8Array(await crypto.subtle.encrypt({ name: "AES-GCM", iv: iv as BufferSource }, key, join(enc.encode(text), new Uint8Array([2])) as BufferSource));
  return join(salt, new Uint8Array([0, 0, 16, 0, 65]), minePub, body);
}

type Phone = { id: string; endpoint: string; p256dh: string; auth: string };
type Alert = { title: string; body: string; url: string; tag: string; urgent: boolean; ttl: number };
async function send(p: Phone, a: Alert, k: Keys): Promise<"sent" | "gone" | "failed"> {
  try {
    // The standard "declarative web push" shape: iPhones on iOS 18.4 or later can show it by themselves; sw.js shows it everywhere else.
    const text = JSON.stringify({ web_push: 8030, notification: { title: a.title, body: a.body, navigate: SITE + a.url, lang: "en-CA", dir: "ltr", tag: a.tag, app_badge: "1" } });
    const body = await lock(text, p.p256dh, p.auth), u = new URL(p.endpoint);
    const r = await fetch(p.endpoint, { method: "POST", body: body as BodyInit, redirect: "manual", signal: AbortSignal.timeout(10000), headers: {
      "content-type": "application/octet-stream", "content-encoding": "aes128gcm", ttl: String(a.ttl), urgency: a.urgent ? "high" : "normal",
      topic: a.tag.replace(/[^A-Za-z0-9_-]/g, "").slice(0, 32), authorization: `vapid t=${await vapid(u.origin, k)}, k=${k.pub}` } });
    await r.body?.cancel();
    if (r.status >= 200 && r.status < 300) return "sent";
    if (r.status === 404 || r.status === 410) return "gone";      // the parent turned alerts off or removed the app
    console.error("push service answered", r.status, u.hostname);
    return "failed";
  } catch (e) { console.error("push failed", (e as Error).name); return "failed"; }
}

// ---- sign up, change, leave ----
function okEndpoint(e: unknown): e is string {
  if (typeof e !== "string" || e.length > 1024) return false;
  if (TEST_PUSH && e.startsWith(TEST_PUSH)) return true;
  try { const u = new URL(e); return u.protocol === "https:" && !u.port && !u.username && PUSH_HOSTS.test(u.hostname); } catch { return false; }
}
async function save(b: Record<string, unknown>) {
  const sub = b.sub as { endpoint?: unknown; keys?: { p256dh?: unknown; auth?: unknown } } | undefined;
  const e = sub?.endpoint, p = String(sub?.keys?.p256dh || "").replace(/=+$/, ""), au = String(sub?.keys?.auth || "").replace(/=+$/, "");
  const topics = Array.isArray(b.topics) ? [...new Set(b.topics)].filter((t) => TOPICS.includes(t as string)) as string[] : [];
  const chars = /^[A-Za-z0-9_-]+$/;
  if (!okEndpoint(e) || !topics.length || !chars.test(p) || !chars.test(au) || unb64(p).length !== 65 || unb64(au).length !== 16) return { status: 400, body: { error: "bad request" } };
  if (okEndpoint(b.old) && b.old !== e) {            // the phone's address changed: move the row, so the limits carry over
    await sql`delete from push.subscribers where endpoint = ${e}`;
    await sql`update push.subscribers set endpoint = ${e}, p256dh = ${p}, auth = ${au} where endpoint = ${b.old as string}`;
  }
  const upd = await sql`update push.subscribers set topics = ${topics}, p256dh = ${p}, auth = ${au}, last_seen = current_date where endpoint = ${e} returning id`;
  if (upd.length) return { status: 200, body: { ok: true } };
  const [n] = await sql`select count(*)::int as all, count(*) filter (where created_at = current_date)::int as today from push.subscribers`;
  if (n.all >= MAX_PHONES || n.today >= NEW_PER_DAY) return { status: 503, body: { error: "full" } };
  await sql`insert into push.subscribers (endpoint, p256dh, auth, topics) values (${e}, ${p}, ${au}, ${topics}) on conflict (endpoint) do update set topics = excluded.topics`;
  await send({ id: "0", endpoint: e, p256dh: p, auth: au }, { title: "You're set", body: "Alerts are on for this phone. Change or stop them any time under Alerts.", url: "/app/", tag: "welcome", urgent: false, ttl: 3600 }, await keys());
  return { status: 200, body: { ok: true } };
}

// ---- every five minutes ----
const vancouver = (d = new Date()) => new Date(d.getTime() - 7 * 36e5);   // B.C. is UTC-7 all year since Nov 1, 2026
type Item = { slug: string; topic: string; title: string; body: string; url: string; urgent: boolean; published: string };
function okItem(i: Item) {
  return i && /^[a-z0-9-]{3,140}$/.test(i.slug) && TOPICS.includes(i.topic) && i.url === `/news/${i.slug}/` && typeof i.title === "string" && i.title.length > 0 && i.title.length <= 60 &&
    typeof i.body === "string" && i.body.length > 0 && i.body.length <= 160 && !isNaN(Date.parse(i.published));
}
export async function tick(now = new Date()) {
  const day = vancouver(now).toISOString().slice(0, 10), hour = vancouver(now).getUTCHours();
  const open = (urgent: boolean) => { const [a, b] = urgent ? HOURS.urgent : HOURS.ordinary; return hour >= a && hour < b; };
  if (!open(true)) return { ok: true, quiet: true };

  // 1. take in new alerts from the site
  try {
    const r = await fetch(`${SITE}/data/notify.json?t=${now.getTime()}`, { signal: AbortSignal.timeout(10000) });
    const items = (r.ok ? (await r.json()).items : []) as Item[];
    for (const i of (Array.isArray(items) ? items : []).filter(okItem).sort((a, b) => Number(!!b.urgent) - Number(!!a.urgent))) {
      const age = (now.getTime() - Date.parse(i.published)) / 6e4;
      if (age < WAIT_MIN || age > LATE_HOURS * 60) continue;
      if ((await sql`select 1 from push.messages where slug = ${i.slug}`).length) continue;
      const [c] = await sql`select count(*)::int as n from push.messages where accepted_on = ${day}`;
      if (c.n >= STORIES_PER_DAY) break;
      const live = await fetch(SITE + i.url, { method: "HEAD", signal: AbortSignal.timeout(10000) });     // never send a link that doesn't open
      if (live.status !== 200) continue;
      await sql`insert into push.messages (slug, topic, title, body, url, urgent, published, accepted_on) values (${i.slug}, ${i.topic}, ${i.title}, ${i.body}, ${i.url}, ${!!i.urgent}, ${i.published}, ${day}) on conflict do nothing`;
    }
  } catch (e) { console.error("could not read the site's list", (e as Error).name); }

  // 2. pick the next phones. Written down before sending, so a crash can skip a phone but never alerts one twice.
  await sql`update push.messages set state = 'late' where state = 'sending' and published < ${new Date(now.getTime() - LATE_HOURS * 36e5)}`;
  const job = await sql.begin(async (tx) => {
    const [m] = await tx`select * from push.messages where state = 'sending' and (urgent or ${open(false)}) order by urgent desc, id limit 1 for update skip locked`;
    if (!m) return null;
    const phones = await tx`
      select id, endpoint, p256dh, auth from push.subscribers where id > ${m.last_id} and topics @> array[${m.topic}]::text[]
        and case when ${m.urgent}::boolean then (select count(*) from unnest(urgent_days) d where d = ${day}::date) < ${URGENT_PER_DAY}
            else (select count(*) from unnest(sent_days) d where d = ${day}::date) < ${PER_DAY}
             and (select count(*) from unnest(sent_days) d where d > ${day}::date - 7) < ${PER_WEEK} end
      order by id limit ${BATCH}` as unknown as Phone[];
    const ids = phones.map((p) => p.id);
    if (ids.length) {
      if (m.urgent) await tx`update push.subscribers set urgent_days = array(select d from unnest(urgent_days || ${day}::date) d where d > ${day}::date - 7) where id = any(${ids}::bigint[])`;
      else await tx`update push.subscribers set sent_days = array(select d from unnest(sent_days || ${day}::date) d where d > ${day}::date - 7) where id = any(${ids}::bigint[])`;
    }
    const last = ids.length ? ids[ids.length - 1] : m.last_id;
    await tx`update push.messages set last_id = ${last}, state = ${phones.length < BATCH ? "done" : "sending"} where id = ${m.id}`;
    return { m, phones };
  });

  // 3. send
  if (job && job.phones.length) {
    const { m, phones } = job, k = await keys(), n = { sent: 0, gone: 0, failed: 0 }, gone: string[] = [];
    const a: Alert = { title: m.title, body: m.body, url: m.url + "?from=alert", tag: "story-" + m.id, urgent: m.urgent, ttl: m.urgent ? 86400 : 21600 };
    let at = 0;
    await Promise.all(Array.from({ length: AT_ONCE }, async () => { while (at < phones.length) { const p = phones[at++], r = await send(p, a, k); n[r]++; if (r === "gone") gone.push(p.id); } }));
    if (gone.length) await sql`delete from push.subscribers where id = any(${gone}::bigint[])`;
    await sql`update push.messages set sent = sent + ${n.sent}, failed = failed + ${n.failed}, gone = gone + ${n.gone} where id = ${m.id}`;
  }
  // 4. forget phones not seen for a year, and old alerts
  if (hour === 7) { await sql`delete from push.subscribers where last_seen < current_date - 365`; await sql`delete from push.messages where accepted_on < ${day}::date - 90`; }
  return { ok: true };
}

// ---- the door ----
const cors = { "access-control-allow-origin": SITE, "access-control-allow-headers": "content-type", "access-control-allow-methods": "GET, POST, OPTIONS", "vary": "origin" };
const json = (body: unknown, status = 200, more = {}) => new Response(JSON.stringify(body), { status, headers: { "content-type": "application/json", ...cors, ...more } });
export async function handler(req: Request): Promise<Response> {
  const what = new URL(req.url).pathname.split("/").pop();
  if (req.method === "OPTIONS") return new Response(null, { status: 204, headers: cors });
  try {
    if (what === "key" && req.method === "GET") return json({ key: (await keys()).pub }, 200, { "cache-control": "public, max-age=3600" });
    if (req.method !== "POST") return json({ error: "not found" }, 404);
    if (what === "tick") {
      const work = tick(), rt = (globalThis as { EdgeRuntime?: { waitUntil(p: Promise<unknown>): void } }).EdgeRuntime;
      if (rt) rt.waitUntil(work.catch((e) => console.error("tick failed", (e as Error).message))); else await work;   // the timer doesn't wait for us
      return json({ ok: true });
    }
    const text = await req.text();
    if (text.length > 4000) return json({ error: "bad request" }, 400);
    let b: Record<string, unknown>; try { b = JSON.parse(text) || {}; } catch { return json({ error: "bad request" }, 400); }
    if (what === "save") { const r = await save(b); return json(r.body, r.status); }
    if (what === "forget") { if (okEndpoint(b.endpoint)) await sql`delete from push.subscribers where endpoint = ${b.endpoint}`; return json({ ok: true }); }
    return json({ error: "not found" }, 404);
  } catch (e) { console.error(what, "failed:", (e as Error).message); return json({ error: "server" }, 500); }
}
if (!env("NBA_NO_SERVE")) Deno.serve(handler);
