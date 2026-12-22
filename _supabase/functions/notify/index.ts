// "You have a new message" email for Find help on nurturedbyaanchal.com.
// Runs when a message is saved (Supabase Database Webhook on public.messages, INSERT).
// Sends at most one email an hour to each person, and never includes the message text,
// so nothing private sits in anyone's inbox.
// Secrets to set in Supabase (Edge Functions > Secrets): RESEND_API_KEY, NOTIFY_SECRET (any long random text,
// also put in the webhook's "x-notify-secret" header). SUPABASE_URL and SUPABASE_SERVICE_ROLE_KEY are set by Supabase.
import { createClient } from "npm:@supabase/supabase-js@2";

const FROM = "Nurtured by Aanchal <help@nurturedbyaanchal.com>";
const INBOX = "https://nurturedbyaanchal.com/find-help/inbox/";

Deno.serve(async (req) => {
  if (req.headers.get("x-notify-secret") !== Deno.env.get("NOTIFY_SECRET")) return new Response("no", { status: 401 });
  const { record } = await req.json();
  if (!record?.conversation_id) return new Response("skip");
  const db = createClient(Deno.env.get("SUPABASE_URL")!, Deno.env.get("SUPABASE_SERVICE_ROLE_KEY")!);

  const { data: conv } = await db.from("conversations").select("parent_id, caregiver_id").eq("id", record.conversation_id).single();
  if (!conv) return new Response("skip");
  const to = record.sender_id === conv.parent_id ? conv.caregiver_id : conv.parent_id;

  const hourAgo = new Date(Date.now() - 3600_000).toISOString();
  const { data: seen } = await db.from("notices").select("last_sent").eq("person_id", to).maybeSingle();
  if (seen && seen.last_sent > hourAgo) return new Response("recent");

  const { data: user } = await db.auth.admin.getUserById(to);
  const email = user?.user?.email;
  if (!email) return new Response("no email");

  const r = await fetch("https://api.resend.com/emails", {
    method: "POST",
    headers: { "Authorization": `Bearer ${Deno.env.get("RESEND_API_KEY")}`, "Content-Type": "application/json" },
    body: JSON.stringify({
      from: FROM, to: [email], subject: "You have a new message on Nurtured by Aanchal",
      text: `Hi,\n\nSomeone sent you a message on Find help.\n\nRead and reply here: ${INBOX}\n\n` +
        `For your privacy we don't put messages in emails.\n\nNurtured by Aanchal, Vancouver, BC\n` +
        `You get this email because you have a Find help account. To stop these emails, delete your account from your profile page.`,
    }),
  });
  if (!r.ok) return new Response("send failed", { status: 502 });
  await db.from("notices").upsert({ person_id: to, last_sent: new Date().toISOString() });
  return new Response("sent");
});
