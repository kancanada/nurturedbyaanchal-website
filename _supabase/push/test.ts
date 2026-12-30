// Tests for index.ts against a real local Postgres, a stand-in for the site and a stand-in for Apple's and Google's push services.
// The stand-in unlocks each alert with http_ece (a separate, well-known library), so a mistake in our own encryption can't hide.
//   SUPABASE_DB_URL=postgres://... deno run -A _supabase/push/test.ts      (run schema.sql on that empty database first)
import ece from "npm:http_ece@1.2.1";
import nodeCrypto from "node:crypto";
import { Buffer } from "node:buffer";
import postgres from "npm:postgres@3.4.7";
const SITE = "http://127.0.0.1:9101", PUSH = "http://127.0.0.1:9102";
Deno.env.set("NBA_SITE", SITE); Deno.env.set("NBA_TEST_PUSH", PUSH); Deno.env.set("NBA_NO_SERVE", "1");
const { handler, tick } = await import("./index.ts");
const db = postgres(Deno.env.get("SUPABASE_DB_URL")!, { max: 1, onnotice: () => {} });
let ok = 0, bad = 0;
const T = (n: string, c: unknown, x: unknown = "") => { c ? ok++ : bad++; console.log((c ? "PASS " : "FAIL ") + n, c ? "" : x); };

let feed: unknown[] = []; const live = new Set<string>();
const s1 = Deno.serve({ port: 9101, onListen() {} }, (r) => { const p = new URL(r.url).pathname; return p === "/data/notify.json" ? Response.json({ items: feed }) : new Response("", { status: live.has(p) ? 200 : 404 }); });
type Phone = { ecdh: nodeCrypto.ECDH; auth: Buffer; got: Record<string, unknown>[]; status: number };
const phones = new Map<string, Phone>(); let pub = "", busiest = 0, busy = 0;
const s2 = Deno.serve({ port: 9102, onListen() {} }, async (r) => {
  busy++; busiest = Math.max(busiest, busy);
  const p = phones.get(new URL(r.url).pathname)!, body = Buffer.from(await r.arrayBuffer()); await new Promise((z) => setTimeout(z, 3)); busy--;
  if (p.status !== 201) return new Response("", { status: p.status });
  const m = /^vapid t=([^,]+), k=(.+)$/.exec(r.headers.get("authorization") || "")!, [h, c, sig] = m[1].split("."), raw = Buffer.from(m[2], "base64url");
  const key = nodeCrypto.createPublicKey({ key: { kty: "EC", crv: "P-256", x: raw.subarray(1, 33).toString("base64url"), y: raw.subarray(33).toString("base64url") }, format: "jwk" });
  const good = nodeCrypto.verify("sha256", Buffer.from(h + "." + c), { key, dsaEncoding: "ieee-p1363" }, Buffer.from(sig, "base64url")), claim = JSON.parse(Buffer.from(c, "base64url").toString());
  const text = ece.decrypt(body, { version: "aes128gcm", privateKey: p.ecdh, authSecret: p.auth }).toString();
  p.got.push({ ...JSON.parse(text), good: good && claim.aud === PUSH && claim.exp > Date.now() / 1000 && claim.exp < Date.now() / 1000 + 86400 && m[2] === pub, ttl: r.headers.get("ttl"), urgency: r.headers.get("urgency"), size: body.length });
  return new Response("", { status: 201 });
});
const call = async (what: string, body?: unknown) => { const r = await handler(new Request("http://x/push/" + what, body === undefined ? {} : { method: "POST", body: typeof body === "string" ? body : JSON.stringify(body) })); return { s: r.status, b: await r.json(), h: r.headers }; };
function phone(name: string) { const ecdh = nodeCrypto.createECDH("prime256v1"); ecdh.generateKeys(); const p = { ecdh, auth: nodeCrypto.randomBytes(16), got: [], status: 201 }; phones.set("/" + name, p); return p as Phone; }
const sub = (name: string) => { const p = phones.get("/" + name)!; return { endpoint: PUSH + "/" + name, keys: { p256dh: p.ecdh.getPublicKey().toString("base64url"), auth: p.auth.toString("base64url") } }; };
const at = (d: string) => new Date(d + "-07:00"), titles = (n: string) => phones.get("/" + n)!.got.map((g) => (g.notification as { title: string }).title);
const story = (slug: string, topic: string, when: string, urgent = false) => { live.add(`/news/${slug}/`); return { slug, topic, title: "T " + slug, body: "B " + slug, url: `/news/${slug}/`, urgent, published: when + "-07:00" }; };

// keys and sign-up
pub = (await call("key")).b.key; T("makes its own key once", pub.length === 87 && (await call("key")).b.key === pub);
phone("ana"); phone("bo"); phone("cy");
T("sign-up works", (await call("save", { sub: sub("ana"), topics: ["recalls", "schools"] })).s === 200);
T("a welcome alert arrives, unlocked by an independent library", titles("ana")[0] === "You're set" && phones.get("/ana")!.got[0].good, phones.get("/ana")!.got);
await call("save", { sub: sub("bo"), topics: ["schools"] }); await call("save", { sub: sub("cy"), topics: ["outings"] });
T("changing topics doesn't sign up twice or send a second welcome", (await call("save", { sub: sub("bo"), topics: ["schools", "money", "nonsense"] })).s === 200 && titles("bo").length === 1 && (await db`select topics from push.subscribers where endpoint = ${PUSH + "/bo"}`)[0].topics.join() === "schools,money");
for (const [n, b] of Object.entries({ "no topic": { sub: sub("bo"), topics: [] }, "address of another server": { sub: { ...sub("bo"), endpoint: "https://evil.example/x" }, topics: ["money"] }, "inside address": { sub: { ...sub("bo"), endpoint: "https://127.0.0.1/x" }, topics: ["money"] }, "look-alike host": { sub: { ...sub("bo"), endpoint: "https://fcm.googleapis.com.evil.example/x" }, topics: ["money"] }, "bad keys": { sub: { endpoint: PUSH + "/z", keys: { p256dh: "a'; drop", auth: "x" } }, topics: ["money"] }, "not JSON": "{{{", "null": "null" })) T("refuses: " + n, (await call("save", b)).s === 400);
T("only the site may call it from a page", (await call("key")).h.get("access-control-allow-origin") === SITE);
for (const p of phones.values()) p.got = [];

// one story
feed = [story("k-dates", "schools", "2027-01-05T09:00:00")];
await tick(at("2027-01-05T09:05:00")); T("waits 10 minutes after publishing", titles("ana").length === 0);
await tick(at("2027-01-05T09:12:00")); await tick(at("2027-01-05T09:17:00"));
T("reaches the phones that chose the topic, once", titles("ana").join() === "T k-dates" && titles("bo").join() === "T k-dates" && titles("cy").length === 0, [titles("ana"), titles("bo"), titles("cy")]);
const g = phones.get("/ana")!.got[0] as { web_push: number; notification: { navigate: string }; ttl: string; urgency: string };
T("standard iPhone shape, link to the story", g.web_push === 8030 && g.notification.navigate === SITE + "/news/k-dates/?from=alert" && g.ttl === "21600" && g.urgency === "normal");
// limits
feed = [story("second", "schools", "2027-01-05T11:00:00")]; await tick(at("2027-01-05T11:15:00")); T("second ordinary alert the same day: not sent", titles("ana").length === 1);
feed = [story("recall-1", "recalls", "2027-01-05T12:00:00", true), story("recall-2", "recalls", "2027-01-05T12:00:00", true), story("recall-3", "recalls", "2027-01-05T12:00:00", true)];
for (const m of [15, 20, 25, 30]) await tick(at(`2027-01-05T12:${m}:00`)); T("urgent recalls go on top, two a day at most", titles("ana").slice(1).join() === "T recall-1,T recall-2", titles("ana"));
T("four stories a day in all", (await db`select count(*)::int n from push.messages`)[0].n === 4);
for (const d of ["06", "07", "08", "09"]) { feed = [story("day-" + d, "schools", `2027-01-${d}T10:00:00`)]; await tick(at(`2027-01-${d}T10:15:00`)); }
T("four ordinary alerts in seven days at most", titles("bo").length === 4, titles("bo"));
feed = [story("day-12", "schools", "2027-01-12T10:00:00")]; await tick(at("2027-01-12T10:15:00")); T("a week later they start again", titles("bo").length === 5, titles("bo"));
// hours
feed = [story("late-night", "outings", "2027-01-13T21:30:00")]; await tick(at("2027-01-13T21:45:00")); await tick(at("2027-01-14T03:00:00")); T("nothing at night", titles("cy").length === 0);
await tick(at("2027-01-14T07:05:00")); T("ordinary alerts wait until 8", titles("cy").length === 0); await tick(at("2027-01-14T08:00:00")); T("then goes out at 8", titles("cy").join() === "T late-night", titles("cy"));
feed = [story("old", "outings", "2027-01-15T01:00:00")]; await tick(at("2027-01-15T16:00:00")); T("old news is dropped, not sent late", titles("cy").length === 1);
const dead = story("dead-link", "outings", "2027-01-16T09:00:00"); live.delete("/news/dead-link/"); feed = [dead, { ...dead, url: "https://evil.example/" }, { slug: "x" }, null]; await tick(at("2027-01-16T09:30:00")); T("a page that doesn't open, or a link elsewhere: not sent", titles("cy").length === 1);
// leaving
phones.get("/ana")!.status = 410; feed = [story("gone", "recalls", "2027-01-18T09:00:00", true)]; await tick(at("2027-01-18T09:15:00")); T("a phone that turned alerts off is deleted", (await db`select 1 from push.subscribers where endpoint = ${PUSH + "/ana"}`).length === 0);
phone("bo2"); await call("save", { sub: sub("bo2"), topics: ["schools"], old: PUSH + "/bo" }); T("a phone whose address changed keeps one row", (await db`select endpoint from push.subscribers where endpoint like '%/bo%'`).map((r) => r.endpoint).join() === PUSH + "/bo2" && titles("bo2").length === 0);
await call("forget", { endpoint: PUSH + "/cy" }); T("turning off deletes the row", (await db`select 1 from push.subscribers where endpoint = ${PUSH + "/cy"}`).length === 0);
// a crowd, with two timers firing at once
const names = Array.from({ length: 1000 }, (_, i) => "p" + i); names.forEach(phone);
for (const n of names) { const s = sub(n); await db`insert into push.subscribers (endpoint, p256dh, auth, topics) values (${s.endpoint}, ${s.keys.p256dh}, ${s.keys.auth}, ${["health"]})`; }
feed = [story("storm", "health", "2027-01-20T10:00:00", true)]; const cpu0 = Deno.cpuUsage?.() ?? null, t0 = performance.now();
await tick(at("2027-01-20T10:15:00")); const one = performance.now() - t0, cpu1 = Deno.cpuUsage?.() ?? null;
await Promise.all([tick(at("2027-01-20T10:20:00")), tick(at("2027-01-20T10:20:01"))]); await tick(at("2027-01-20T10:25:00"));
T("1,000 phones, each exactly once, even when two runs overlap", names.every((n) => titles(n).length === 1), names.filter((n) => titles(n).length !== 1).length);
console.log(`     400 phones took ${Math.round(one)} ms; busiest moment ${busiest} at once`, cpu0 && cpu1 ? `cpu ${(cpu1.user - cpu0.user) / 1000} ms (includes the test's own unlocking)` : "");
T("the summary adds up", (await db`select value from push.summary where what like '%storm%'`)[0].value === "done, sent 1000, failed 0, phones gone 0");
console.log(ok, "passed", bad, "failed"); await db.end(); Deno.exit(bad ? 1 : 0);
