# Find help: setting up the free accounts

Written Dec 22, 2026. Everything here is on free plans. Each sign-up accepts that company's terms, so Anuj does the
sign-ups himself. Keys and passwords stay with Anuj: they go into the services' own settings pages, never into a chat.
The one exception is the Supabase **publishable** key, which is made to be public and goes into
`assets/find-help-config.js`, which Anuj edits on GitHub.

Until step 7 is done, every Find help page says "Opening soon" and nothing can be saved.

## 1. Supabase (database, sign-in, messages, photos)

1. Go to supabase.com and sign up (signing in with the same GitHub account as the site is easiest).
2. New project: name `nurturedbyaanchal`, **region: Canada (Central)**, plan: Free. Let Supabase make the database
   password and save it in your password manager.
3. Easiest from here: in Claude Duet, connect the **Supabase** connector, then tell Claude. Claude runs
   `_supabase/schema.sql`, deploys the email function and checks the setup. No keys pass through the chat.
   Without the connector: in Supabase open **SQL Editor**, paste all of `_supabase/schema.sql` and press Run.

Free plan limits: 500 MB database, 1 GB photos, 5 GB downloads a month, 50,000 users. A free project pauses after a
week with no visits; daily visitors keep it awake. Past those limits, Pro is US$25 a month.

## 2. Resend (sign-in codes and "you have a new message" emails)

1. Sign up at resend.com (free: 3,000 emails a month, 100 a day).
2. Domains > Add domain > `nurturedbyaanchal.com`. Add the DNS records it shows at your domain registrar, then press Verify.
3. API Keys > Create API key (sending access). Copy it for the next two steps only.
4. In Supabase: **Authentication > Emails > SMTP Settings** > enable custom SMTP:
   host `smtp.resend.com`, port `465`, username `resend`, password = the Resend API key,
   sender email `help@nurturedbyaanchal.com`, sender name `Nurtured by Aanchal`.

## 3. Sign-in emails send a 6-digit code

In Supabase, **Authentication > Emails > Templates**. In both **Confirm signup** and **Magic Link**, set:

- Subject: `Your Nurtured by Aanchal code: {{ .Token }}`
- Body:
  ```
  <p>Hi,</p>
  <p>Your code for Find help on Nurtured by Aanchal is <strong>{{ .Token }}</strong>.</p>
  <p>It works for one hour. If you didn't ask for it, you can ignore this email.</p>
  ```

Also **Authentication > URL Configuration** > Site URL: `https://nurturedbyaanchal.com`.

## 4. Cloudflare Turnstile (stops bots signing up; free)

1. Sign up at cloudflare.com (free plan; the domain doesn't need to move to Cloudflare).
2. Turnstile > Add widget: name `Find help`, hostname `nurturedbyaanchal.com`, mode Managed.
3. It gives a **site key** (public, goes in step 7) and a **secret key**.
4. In Supabase: **Authentication > Attack Protection** > enable CAPTCHA protection, provider Turnstile, paste the secret key.

## 5. "You have a new message" emails

(Claude does this with the Supabase connector. By hand:)

1. Supabase **Edge Functions** > Deploy a new function > Via editor. Name `notify`, paste
   `_supabase/functions/notify/index.ts`, turn **off** "Verify JWT", Deploy.
2. Edge Functions > Secrets: add `RESEND_API_KEY` (the Resend key) and `NOTIFY_SECRET` (any long random text).
3. **Database > Webhooks** > Create: table `messages`, event Insert, type Supabase Edge Functions, function `notify`,
   add header `x-notify-secret` with the same random text.

The email never contains the message, and goes at most once an hour to each person.

## 6. Make yourself an admin

1. Open `https://nurturedbyaanchal.com/find-help/join/` and sign in with your email once.
2. In Supabase SQL Editor run (with your email):
   `update public.people set is_admin = true where id = (select id from auth.users where email = 'YOUR EMAIL');`
3. The admin page is `https://nurturedbyaanchal.com/find-help/admin/`: approve profiles, look at uploaded checks
   (accepting one deletes the file), and handle reports.

## 7. Switch the site on

On GitHub, edit `assets/find-help-config.js` and fill in:

- `url`: Supabase **Project Settings > API > Project URL** (like `https://abcd1234.supabase.co`)
- `key`: the **publishable** key on that page (starts `sb_publishable_`, or the older "anon public" key).
  Never the secret or `service_role` key.
- `turnstile`: the Turnstile site key from step 4.

Commit. The pages now work, but stay out of Google and the menu.

## 8. Before Google sees it

1. Ask 10 to 20 sitters, nannies and cleaners you or Aanchal know to make profiles, and approve them, so parents
   never land on an empty list.
2. Pick the privacy officer (Anuj or Aanchal) and confirm Aanchal is happy with her brand on it.
3. Optional: a B.C. lawyer reads `/find-help/terms/` and `/find-help/privacy/`.
4. Tell Claude to go live: it sets `LIVE = True` and `PRIVACY_OFFICER` in `_tools/find_help.py`, which adds the menu
   entry and the sitemap. Profile, messages and admin pages stay out of Google always.
