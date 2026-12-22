"""Find help: babysitters, nannies and house cleaners list themselves; parents find and message them.
Added by Claude on Dec 22, 2026 at Anuj's request (plan: "Nanny, sitter and cleaner finder: plan", task in the
website-designer channel). See CLAUDE-CHANGES.md.

How it works
- The pages here are static. assets/find-help.js talks to a free Supabase project (database, sign-in, chat, photos).
- assets/find-help-config.js holds the project address and its public (publishable) key. Anuj fills it in himself.
  While it is empty every page says "Opening soon" and nothing can be saved.
- The database, privacy rules and search are in _supabase/schema.sql; setup steps in _supabase/SETUP.md.

LIVE = False keeps the pages out of the menu, the sitemap and Google (noindex). Turn it on only when:
the Supabase project works, PRIVACY_OFFICER is filled, Aanchal has agreed to her name on it, and Anuj says go.
"""
import html, os

LIVE = False
PRIVACY_OFFICER = ""          # the person named as privacy officer (Anuj or Aanchal), required before LIVE
CONTACT = "aanchal@nurturedbyaanchal.com"
AREA = "Metro Vancouver"
PATHS, MOD = [], {}
UPDATED = "2026-12-22"
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
esc = html.escape

KINDS = [("babysitter", "Babysitter", "Evenings, weekends and after school"),
         ("nanny", "Nanny", "Regular care, part time or full time"),
         ("cleaner", "House cleaner", "Weekly, every two weeks or one-off")]
AGES = [("infant", "Babies (under 1)"), ("toddler", "Toddlers (1 to 2)"), ("preschool", "Preschool (3 to 5)"), ("school", "School age (6+)")]
EXTRAS = [("drives", "Drives"), ("pickup", "School pickup"), ("cooking", "Cooks meals"), ("pets", "OK with pets"),
          ("special_needs", "Special needs experience"), ("overnight", "Overnights"), ("tutoring", "Homework help"),
          ("deep_clean", "Deep cleans"), ("laundry", "Laundry"), ("eco_products", "Eco cleaning products")]

ICONS = {
    "babysitter": '<circle cx="17" cy="16" r="5" fill="#666640"/><circle cx="28" cy="21" r="3.5" fill="#4C6474"/><path d="M8 36c1-7 5-11 9-11s8 4 9 11z" fill="#666640"/><path d="M22 36c1-5 3-8 6-8s5 3 6 8z" fill="#4C6474"/>',
    "nanny": '<circle cx="22" cy="15" r="5.5" fill="#4C6474"/><path d="M11 37c1-8 6-12 11-12s10 4 11 12z" fill="#4C6474"/><circle cx="30" cy="27" r="4" fill="#E8B44A"/>',
    "cleaner": '<path d="M14 30h16l-2 8H16z" fill="#666640"/><path d="M22 30V10" stroke="#8A3B2E" stroke-width="2.5" stroke-linecap="round"/><path d="M30 14l2-3M33 18l3-1M31 9l1-3" stroke="#E8B44A" stroke-width="2" stroke-linecap="round"/>',
}
ICON_BG = {"babysitter": "#EEF5C2", "nanny": "#E3EAF0", "cleaner": "#F3E7D3"}


def _v(*p):
    import hashlib
    try:
        return hashlib.md5(open(os.path.join(ROOT, *p), "rb").read()).hexdigest()[:8]
    except OSError:
        return "0"


def extra_head():
    robots = "" if LIVE else '<meta name="robots" content="noindex, nofollow">\n'
    return (robots + f'<link rel="stylesheet" href="/assets/find-help.css?v={_v("assets", "find-help.css")}">\n')


def scripts(page):
    return (f'<script src="/assets/find-help-config.js?v={_v("assets", "find-help-config.js")}"></script>\n'
            '<script src="https://cdn.jsdelivr.net/npm/@supabase/supabase-js@2/dist/umd/supabase.js"></script>\n'
            f'<script src="/assets/find-help.js?v={_v("assets", "find-help.js")}" data-page="{page}"></script>\n')


def kind_icon(k, size=44):
    return (f'<svg width="{size}" height="{size}" viewBox="0 0 44 44" aria-hidden="true"><circle cx="22" cy="22" r="22" fill="{ICON_BG[k]}"/>'
            f'{ICONS[k]}</svg>')


SOON = f"""<div class="fh-soon" id="fhSoon" hidden><strong>Opening soon.</strong> Find help isn't open yet. Sitters, nannies and
cleaners in {AREA} will be able to make a free profile here shortly.</div>"""

SIGNIN = """<div class="fh-signin" id="fhSignin" hidden>
  <form id="fhEmailForm" class="fh-form">
    <label for="fhEmail">Your email</label>
    <input id="fhEmail" type="email" autocomplete="email" required>
    <p class="fh-small">We'll email you a 6-digit code. No password to remember.</p>
    <div id="fhCaptcha"></div>
    <label class="fh-check"><input type="checkbox" id="fhAgree" required> I agree to the <a href="/find-help/terms/">terms</a> and <a href="/find-help/privacy/">privacy notice</a>.</label>
    <button class="btn" type="submit">Email me a code</button>
  </form>
  <form id="fhCodeForm" class="fh-form" hidden>
    <label for="fhCode">The 6-digit code we emailed you</label>
    <input id="fhCode" inputmode="numeric" autocomplete="one-time-code" pattern="[0-9]{6}" maxlength="6" required>
    <button class="btn" type="submit">Sign in</button>
    <button class="fh-link" type="button" id="fhRestart">Use a different email</button>
  </form>
  <p class="fh-msg" id="fhSigninMsg" aria-live="polite"></p>
</div>"""


def hub():
    kinds = "".join(
        f'<label class="fh-kind"><input type="radio" name="kind" value="{k}"{" checked" if k == "babysitter" else ""}>'
        f'<span>{kind_icon(k)}<strong>{t}</strong><small>{d}</small></span></label>' for k, t, d in KINDS)
    ages = "".join(f'<label class="fh-check"><input type="checkbox" name="age" value="{k}"> {t}</label>' for k, t in AGES)
    extras = "".join(f'<label class="fh-check"><input type="checkbox" name="extra" value="{k}"> {t}</label>' for k, t in EXTRAS)
    body = f"""<section class="fh-hero"><div class="wrap fh-narrow">
  <p class="fh-eyebrow">Find help · {AREA}</p>
  <h1>Find a babysitter, nanny or cleaner near you</h1>
  {SOON}
  <form id="fhSearch" class="fh-search" role="search">
    <fieldset class="fh-kinds"><legend class="fh-sr">What do you need?</legend>{kinds}</fieldset>
    <label for="fhWhere" class="fh-lab">Your address or a nearby corner</label>
    <div class="fh-row"><input id="fhWhere" type="search" placeholder="e.g. 2550 W 10th Ave, Vancouver" autocomplete="street-address" enterkeyhint="search">
      <button class="btn" type="submit">Find help</button></div>
    <button type="button" class="fh-link" id="fhNear">Use my location</button>
    <details class="fh-more" id="fhMore"><summary>More filters</summary>
      <div class="fh-filters">
        <label for="fhRate">Up to <output id="fhRateOut">any rate</output></label>
        <input id="fhRate" type="range" min="15" max="60" step="1" value="60">
        <label for="fhKm">Within</label>
        <select id="fhKm"><option value="5">5 km</option><option value="10">10 km</option><option value="15" selected>15 km</option><option value="30">30 km</option></select>
        <label class="fh-check"><input type="checkbox" id="fhPolice"> Police check seen</label>
        <label class="fh-check"><input type="checkbox" id="fhFirstAid"> First aid certificate seen</label>
        <fieldset><legend>Ages</legend>{ages}</fieldset>
        <fieldset><legend>Also does</legend>{extras}</fieldset>
      </div>
    </details>
  </form>
  <p class="fh-note">Free to search, free to message. Every profile is checked by a person before it shows.</p>
  <p class="fh-msg" id="fhMsg" aria-live="polite"></p>
</div></section>
<section class="fh-results-wrap"><div class="wrap fh-narrow">
  <div id="fhResults" aria-live="polite"></div>
  <button type="button" class="btn btn-ghost-dark fh-moreres" id="fhNext" hidden>Show more</button>
</div></section>
<section class="fh-after"><div class="wrap fh-narrow">
  <h2>Before you hire</h2>
  <a class="fh-tile" href="/find-help/hiring-a-nanny-in-bc/"><strong>Hiring a nanny in B.C.</strong><span>A regular nanny is usually your employee: minimum wage, CPP, EI and a written contract.</span></a>
  <a class="fh-tile" href="/find-help/safety/"><strong>Questions to ask and safety tips</strong><span>Meet first, call two references, and look at the police check yourself.</span></a>
  <a class="fh-tile" href="/childcare/"><strong>Looking for a daycare instead?</strong><span>Licensed daycares and $10 a Day centres on a map.</span></a>
  <div class="fh-join"><h2>Are you a sitter, nanny or cleaner?</h2>
    <p>Make a free profile. Parents message you for free, and you keep 100% of your pay. No fees, no subscriptions.</p>
    <a class="btn" href="/find-help/join/">Make my free profile</a></div>
</div></section>"""
    return ("Find a babysitter, nanny or house cleaner near you",
            f"Free to search, free to message: babysitters, nannies and house cleaners in {AREA}, each profile checked by a person.",
            body)


def profile():
    body = f"""<section class="fh-profile-wrap"><div class="wrap fh-narrow">
  <p><a class="fh-back" href="/find-help/" id="fhBack">Back to results</a></p>
  {SOON}
  <div id="fhProfile" aria-live="polite"><p class="fh-msg">Loading…</p></div>
  <div class="fh-contact" id="fhContact" hidden>
    <h2 id="fhContactH">Send a message</h2>
    {SIGNIN}
    <form id="fhSendForm" class="fh-form" hidden>
      <div id="fhNameRow" hidden><label for="fhMyName">Your first name (shown to them)</label><input id="fhMyName" maxlength="40" autocomplete="given-name"></div>
      <label for="fhBody">Your message</label>
      <textarea id="fhBody" rows="5" maxlength="2000" required placeholder="Hi! We're looking for help on Friday evenings with our 3-year-old in Kitsilano. Are you free for a short call?"></textarea>
      <p class="fh-small">Free. Your email stays hidden. Share a phone number only when you're ready.</p>
      <button class="btn" type="submit">Send message</button>
    </form>
    <p class="fh-msg" id="fhSendMsg" aria-live="polite"></p>
  </div>
  <details class="fh-report" id="fhReport" hidden><summary>Report this profile</summary>
    <form id="fhReportForm" class="fh-form">
      <label for="fhReason">What's wrong?</label>
      <select id="fhReason"><option value="fake">Looks fake</option><option value="scam">Scam or asks for money</option><option value="unsafe">Safety worry</option><option value="rude">Rude or inappropriate</option><option value="other">Something else</option></select>
      <label for="fhDetails">Details (optional)</label><textarea id="fhDetails" rows="3" maxlength="1000"></textarea>
      <button class="btn btn-ghost-dark" type="submit">Send report</button>
      <p class="fh-small">Reports go to a person, not to the caregiver. You need to be signed in.</p>
    </form>
    <p class="fh-msg" id="fhReportMsg" aria-live="polite"></p>
  </details>
</div></section>"""
    return ("Caregiver profile", "A babysitter, nanny or house cleaner's profile on Find help.", body)


def join():
    kinds = "".join(f'<label class="fh-check"><input type="checkbox" name="kinds" value="{k}"> {t}</label>' for k, t, _ in KINDS)
    ages = "".join(f'<label class="fh-check"><input type="checkbox" name="ages" value="{k}"> {t}</label>' for k, t in AGES)
    extras = "".join(f'<label class="fh-check"><input type="checkbox" name="extras" value="{k}"> {t}</label>' for k, t in EXTRAS)
    days = [("mon", "Mon"), ("tue", "Tue"), ("wed", "Wed"), ("thu", "Thu"), ("fri", "Fri"), ("sat", "Sat"), ("sun", "Sun")]
    slots = [("am", "Mornings"), ("pm", "Afternoons"), ("eve", "Evenings")]
    grid = '<div class="fh-grid" role="group" aria-label="When you are usually free"><span></span>' + "".join(f"<span>{d}</span>" for _, d in days)
    for s, sl in slots:
        grid += f"<span>{sl}</span>" + "".join(
            f'<label><input type="checkbox" name="av" value="{d}:{s}"><span class="fh-sr">{dl} {sl.lower()}</span></label>' for d, dl in days)
    grid += "</div>"
    body = f"""<section class="fh-hero"><div class="wrap fh-narrow">
  <p class="fh-eyebrow">Find help · for sitters, nannies and cleaners</p>
  <h1 id="fhJoinH">Make your free profile</h1>
  {SOON}
  <p>Parents in {AREA} search by where they live. Messages are free for both of you, and we never take a cut of your pay.</p>
  {SIGNIN}
  <div id="fhStatus" class="fh-status" hidden></div>
  <form id="fhJoinForm" class="fh-form fh-join-form" hidden>
    <fieldset><legend>I offer</legend>{kinds}</fieldset>
    <div class="fh-two"><div><label for="jFirst">First name</label><input id="jFirst" maxlength="30" required autocomplete="given-name"></div>
      <div><label for="jInitial">Last initial</label><input id="jInitial" maxlength="1" autocomplete="off"></div></div>
    <label for="jPhoto">Photo of you (face clearly visible, no children in it)</label>
    <div class="fh-photo"><img id="jPhotoImg" alt="" hidden><input id="jPhoto" type="file" accept="image/*"></div>
    <label for="jWhere">Your street address or a nearby corner</label>
    <input id="jWhere" maxlength="120" required autocomplete="street-address" placeholder="W 4th Ave and Yew St, Vancouver">
    <p class="fh-small">We use it once to place you on the map, rounded to about 1 km, and don't save it. Parents see your neighbourhood and a rough distance, never your address.</p>
    <label for="jArea">Neighbourhood and city (shown on your profile)</label>
    <input id="jArea" maxlength="60" required placeholder="Kitsilano, Vancouver">
    <div class="fh-two"><div><label for="jRate">Your rate ($ an hour)</label><input id="jRate" type="number" min="15" max="150" required></div>
      <div><label for="jYears">Years of experience</label><input id="jYears" type="number" min="0" max="60" value="0"></div></div>
    <p class="fh-small" id="jRateNote">B.C. minimum wage is $18.25 an hour (June 2026).</p>
    <label for="jAbout">About you</label>
    <textarea id="jAbout" rows="6" maxlength="1200" placeholder="Your experience, what families like about you, and what you enjoy doing with kids or in a home."></textarea>
    <p class="fh-small">Please don't include your phone number, email, address or any child's name.</p>
    <fieldset><legend>Ages you care for</legend>{ages}</fieldset>
    <label for="jLangs">Languages (separate with commas)</label><input id="jLangs" maxlength="120" placeholder="English, Hindi, Punjabi">
    <fieldset><legend>Also</legend>{extras}</fieldset>
    <fieldset><legend>When you're usually free</legend>{grid}</fieldset>
    <label for="jNote">Anything we should know when we review your profile? (not shown publicly)</label>
    <textarea id="jNote" rows="2" maxlength="500"></textarea>
    <label class="fh-check"><input type="checkbox" id="jAdult" required> I am 18 or older and allowed to work in Canada.</label>
    <label class="fh-check"><input type="checkbox" id="jOwn" required> I offer care in families' homes only, or for no more than 2 children from other families in my own home (B.C. licensing rules).</label>
    <button class="btn" type="submit" id="jSave">Send my profile for review</button>
    <p class="fh-msg" id="fhJoinMsg" aria-live="polite"></p>
  </form>
  <div id="fhChecks" class="fh-checks" hidden>
    <h2>Add a badge (optional)</h2>
    <p>Upload a photo or PDF of your police information check or first aid certificate. A person looks at it, adds a badge with the month,
      and then <strong>deletes the file</strong>. Get a police check from your local police or RCMP office.</p>
    <div class="fh-two"><div><label for="cPolice">Police check</label><input id="cPolice" type="file" accept="image/*,application/pdf"></div>
      <div><label for="cAid">First aid certificate</label><input id="cAid" type="file" accept="image/*,application/pdf"></div></div>
    <p class="fh-msg" id="fhCheckMsg" aria-live="polite"></p>
  </div>
  <div id="fhManage" class="fh-manage" hidden>
    <h2>Your profile</h2>
    <p><a id="fhViewMine" href="#">See my profile as parents see it</a> · <a href="/find-help/inbox/">My messages</a></p>
    <p><button class="btn btn-ghost-dark" type="button" id="fhPause">Pause my profile</button></p>
    <p><button class="fh-link fh-danger" type="button" id="fhDelete">Delete my profile and account</button></p>
  </div>
</div></section>"""
    return ("Make your free sitter, nanny or cleaner profile",
            f"Babysitters, nannies and house cleaners in {AREA}: make a free profile. Free messaging, no fees, no subscriptions.", body)


def inbox():
    body = f"""<section class="fh-hero"><div class="wrap fh-narrow">
  <h1>Messages</h1>
  {SOON}
  {SIGNIN}
  <div id="fhInbox" aria-live="polite"></div>
  <div id="fhThread" class="fh-thread" hidden>
    <p><button class="fh-link" type="button" id="fhThreadBack">All messages</button></p>
    <h2 id="fhThreadH"></h2>
    <div id="fhMsgs" class="fh-msgs" aria-live="polite"></div>
    <form id="fhReplyForm" class="fh-form fh-reply"><label for="fhReply" class="fh-sr">Your reply</label>
      <textarea id="fhReply" rows="3" maxlength="2000" required></textarea><button class="btn" type="submit">Send</button></form>
    <p class="fh-small">Never send money or ID numbers through messages. <a href="/find-help/safety/">Safety tips</a></p>
    <p class="fh-thread-tools"><button class="fh-link" type="button" id="fhBlock">Block this person</button> · <button class="fh-link" type="button" id="fhReportMsgBtn">Report this conversation</button></p>
    <p class="fh-msg" id="fhThreadMsg" aria-live="polite"></p>
  </div>
</div></section>"""
    return ("Messages", "Your Find help messages.", body)


def admin():
    body = f"""<section class="fh-hero"><div class="wrap">
  <h1>Find help admin</h1>
  {SOON}
  {SIGNIN}
  <div id="fhAdmin" aria-live="polite"></div>
</div></section>"""
    return ("Find help admin", "Admin.", body)


def article(h1, lede, inner):
    return f"""<section class="fh-hero"><div class="wrap fh-narrow prose fh-prose">
  <p class="fh-eyebrow"><a href="/find-help/">Find help</a></p>
  <h1>{h1}</h1>
  <p class="fh-lede">{lede}</p>
  {inner}
  <p class="fh-small">Last updated December 22, 2026. General information, not legal or tax advice.</p>
</div></section>"""


def hiring():
    inner = """
<h2>Babysitter or employee?</h2>
<p>If you hire someone now and then for a few hours, they're usually a casual sitter. If a nanny works for you regularly,
set hours each week, in your home, they're usually <strong>your employee</strong>, and you have an employer's duties.</p>
<h2>What an employer does in B.C.</h2>
<ul>
<li><strong>Pay at least minimum wage.</strong> B.C.'s minimum wage is $18.25 an hour from June 1, 2026 (<a href="https://news.gov.bc.ca/releases/2026LBR0021-000581" rel="noopener">B.C. government</a>).</li>
<li><strong>Payroll with the CRA:</strong> open a payroll account, deduct and send CPP, EI and income tax, and give a T4 each year (<a href="https://www.canada.ca/en/revenue-agency/services/forms-publications/publications/t4001/employers-guide-payroll-deductions-remittances.html" rel="noopener">CRA employer's guide</a>).</li>
<li><strong>WorkSafeBC:</strong> check whether you need to register for coverage.</li>
<li><strong>A written agreement:</strong> duties, hours, pay, overtime, vacation and how either of you can end it.</li>
<li><strong>Live-in nannies:</strong> B.C. asks employers of domestic workers to register them with the Employment Standards Branch within 30 days and have a written contract. Check whether this applies to you (<a href="https://www2.gov.bc.ca/gov/content/employment-business/employment-standards-advice/employment-standards/hiring/domestic-workers" rel="noopener">B.C. domestic workers</a>).</li>
</ul>
<h2>Licensing</h2>
<p>A nanny looking after one family's children in that family's home doesn't need a licence. Someone caring for children in their
own home may look after no more than 2 children from other families without a licence (<a href="https://www2.gov.bc.ca/gov/content/family-social-supports/caring-for-young-children/family-information/licensed-unlicensed-child-care" rel="noopener">B.C. child care types</a>).
For more children than that, look at <a href="/childcare/">licensed daycares</a>.</p>
<h2>Ask for these yourself</h2>
<ul><li>Two references you call, not just read.</li><li>A recent police information check, which you look at in person.</li>
<li>A first aid and CPR certificate.</li><li>Proof they're allowed to work in Canada, for a regular job.</li></ul>
"""
    return ("Hiring a nanny in B.C.: what parents need to know",
            "Minimum wage, CPP, EI, contracts and licensing when you hire a nanny or babysitter in B.C., in plain words.",
            article("Hiring a nanny in B.C.", "What changes when a sitter becomes your regular nanny.", inner))


def safety():
    inner = """
<h2>Before you meet</h2>
<ul><li>Keep chatting on Find help until you're comfortable. Your email stays hidden.</li>
<li>Have a short video or phone call first.</li><li>Meet the first time in a public place, like a café or a park.</li></ul>
<h2>Checks to do yourself</h2>
<ul><li><strong>Call two references.</strong> Ask how long they worked together and why it ended.</li>
<li><strong>See the police check in person.</strong> Our badge means a person saw a check on that date, not that we vouch for someone.</li>
<li><strong>Ask about first aid and CPR</strong>, especially for babies.</li><li>Do a paid trial shift while you're home.</li></ul>
<h2>Warning signs</h2>
<ul><li>Anyone who asks for money up front, gift cards, crypto, or your bank details.</li>
<li>Anyone who wants to move to another app straight away, or won't do a call.</li>
<li>Stories that change, or pressure to decide fast.</li></ul>
<p>See something wrong? Use <strong>Report</strong> on the profile or the conversation. A person reads every report.
If someone is in danger, call 911.</p>
<h2>For caregivers</h2>
<ul><li>Never send ID numbers, your SIN or bank details through messages.</li><li>Tell a friend where you're going for a first meeting.</li>
<li>Agree on pay and hours in writing before you start.</li></ul>
"""
    return ("Safety tips for hiring a babysitter, nanny or cleaner",
            "How to meet safely, which checks to do yourself, and the warning signs of a scam on a babysitting or nanny site.",
            article("Safety tips", "For parents and for caregivers.", inner))


def terms():
    inner = f"""
<h2>What Find help is</h2>
<p>Find help is a free directory on nurturedbyaanchal.com, run by Nurtured by Aanchal in Vancouver, B.C. Babysitters,
nannies and house cleaners ("caregivers") make profiles, and parents and families search and message them.
<strong>We are not an employer, an agency or a party to any arrangement you make.</strong> Caregivers aren't our employees.</p>
<h2>Who can use it</h2>
<ul><li>You must be 18 or older.</li><li>Caregivers must be allowed to work in Canada and offer care in line with B.C. licensing rules:
no more than 2 children from other families in their own home without a licence.</li><li>One account and one profile per person.</li></ul>
<h2>What we check, and what we don't</h2>
<p>A person reviews every profile before it shows. A "police check seen" or "first aid seen" badge means a person looked at a
document the caregiver uploaded and noted the month. <strong>We don't verify identity, references, past work, the right to work,
or that a document is genuine</strong>, and a badge isn't a recommendation. You're responsible for your own checks and decisions.</p>
<h2>Your responsibilities</h2>
<ul><li>Tell the truth in your profile and messages.</li><li>No harassment, discrimination, spam, ads for other services, or requests for money.</li>
<li>Don't post anyone's address, phone number, or a child's name or photo.</li><li>Families who hire a regular nanny are usually employers under B.C. law (see <a href="/find-help/hiring-a-nanny-in-bc/">Hiring a nanny in B.C.</a>).</li></ul>
<h2>What we may do</h2>
<p>We may refuse, edit for safety, pause or remove any profile, message or account, and we may read messages that are reported to us.
Profiles of caregivers who haven't signed in for 30 days are hidden until they sign in again.</p>
<h2>Cost</h2>
<p>Find help is free for parents and caregivers. If we ever add a paid extra, it will be optional, shown with its price before you pay,
and it will never renew by itself.</p>
<h2>Limits</h2>
<p>Find help is offered as is. To the extent the law allows, Nurtured by Aanchal isn't responsible for what users say or do, or for
care, cleaning or payments arranged through the site.</p>
<h2>Changes and contact</h2>
<p>We'll post changes here with the date. Questions: <a href="mailto:{CONTACT}">{CONTACT}</a>.</p>
"""
    return ("Find help terms of use", "The rules for using Find help on Nurtured by Aanchal.",
            article("Terms of use", "The short version: free, honest, safe, and you make your own checks.", inner))


def privacy():
    officer = esc(PRIVACY_OFFICER) if PRIVACY_OFFICER else "[privacy officer to be named before launch]"
    inner = f"""
<h2>What we collect</h2>
<ul><li><strong>Everyone:</strong> your email (to sign you in and tell you about new messages), the first name you choose, your messages, and reports you send.</li>
<li><strong>Caregivers:</strong> your profile and photo; the address or corner you type only long enough to find a location rounded to about 1 km (we don't save the address); and police check or first aid files you upload, which a person looks at and then deletes, keeping only the type and month.</li></ul>
<p>We don't collect ID numbers, birth dates, SINs or bank details, and we never ask about children's names or health.</p>
<h2>What's public</h2>
<p>A caregiver's approved profile: first name and last initial, photo, neighbourhood, distance, rate, what they offer, availability,
badges with the month, and how recently they were active. Never your email, phone, address or exact location.
Parents' details are never public; caregivers see only the first name a parent chooses and their messages.</p>
<h2>Why, and who sees it</h2>
<p>We use your information only to run Find help: show profiles, deliver messages, keep people safe and handle reports.
We don't sell it or use it for ads. Our service providers store it for us: Supabase (database and files, stored in Canada where available)
and Resend (sign-in and notice emails). We may read messages that are reported, and we share information if the law requires it.</p>
<h2>How long we keep it</h2>
<p>Until you delete your account. Delete it any time from your profile page; your profile, photo and messages go with it.
We keep a record of a removed account for up to 1 year if it was removed for safety reasons.</p>
<h2>Your rights</h2>
<p>Under B.C.'s Personal Information Protection Act you can ask what we hold about you and ask us to correct it. We answer within 30 days.
Privacy officer: {officer}, <a href="mailto:{CONTACT}">{CONTACT}</a>. If you're not satisfied, you can contact the
<a href="https://www.oipc.bc.ca/" rel="noopener">Office of the Information and Privacy Commissioner for B.C.</a></p>
<h2>Emails</h2>
<p>We send only sign-in codes and "you have a new message" notices (at most one an hour, without the message text). No marketing.</p>
"""
    return ("Find help privacy notice", "What Find help collects, what's public, and how to delete your account.",
            article("Privacy notice", "Find help collects as little as it can, and never shows addresses.", inner))


def build_all(write, head, header, footer):
    if LIVE and not PRIVACY_OFFICER:
        raise SystemExit("find_help.py: fill PRIVACY_OFFICER before turning LIVE on")
    pages = [("/find-help/", hub(), "hub", True), ("/find-help/profile/", profile(), "profile", False),
             ("/find-help/join/", join(), "join", True), ("/find-help/inbox/", inbox(), "inbox", False),
             ("/find-help/admin/", admin(), "admin", False),
             ("/find-help/hiring-a-nanny-in-bc/", hiring(), "", True), ("/find-help/safety/", safety(), "", True),
             ("/find-help/terms/", terms(), "", True), ("/find-help/privacy/", privacy(), "", True)]
    for path, (t, d, b), page, indexed in pages:
        x = extra_head()
        if LIVE and not indexed:
            x = '<meta name="robots" content="noindex, nofollow">\n' + x
        write(path, head(t, d, path, x) + header("/find-help/") + b + footer(scripts(page) if page else ""))
        if LIVE and indexed:
            PATHS.append(path)
            MOD[path] = UPDATED
    return PATHS
