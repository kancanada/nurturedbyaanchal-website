"""The small print: /terms/, /privacy/, /disclosure/ (added January 1, 2027, at Anuj's request).

Design file: nobody changes it without Anuj asking (see SITE-RULES.md). /news/how-we-report/ lives in news_extra.py.
Every line here has to stay TRUE. When the site starts or stops loading something (a tool, ads, a form, a sign-in, a new
outside service), change the matching line in privacy() and move PRIVACY_DATE on. The dates are typed by hand on purpose:
"Last updated" must be the day the words changed, not the day the site was built.
No lawyer has reviewed these pages. Never write that one has.
"""
TERMS_DATE = "January 1, 2027"
PRIVACY_DATE = "January 1, 2027"
DISCLOSURE_DATE = "January 1, 2027"

ALSO = {"/terms/": "Terms of use", "/privacy/": "Privacy policy", "/disclosure/": "Disclosure",
        "/news/how-we-report/": "How we report and correct mistakes"}


def also(here):
    """Links to the other small-print pages, for the end of each one."""
    return ('<p class="note">Also in the small print: '
            + " · ".join(f'<a href="{h}">{t}</a>' for h, t in ALSO.items() if h != here) + "</p>")


def _ul(*items):
    return '<ul class="bul">' + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


def _wrap(updated, body, here):
    return f'<style>.prose h2[id]{{scroll-margin-top:96px}}</style><section><div class="wrap prose">\n    <p>Last updated: {updated}</p>\n{body}\n    {also(here)}\n  </div></section>\n'


def terms(email):
    mail = f'<a href="mailto:{email}">{email}</a>'
    return _wrap(TERMS_DATE, f"""
    <p>These terms cover nurturedbyaanchal.com: the news, the school, kindergarten, daycare and clinic pages, the recipes, the blog, the guides and the downloads. By using the site, you agree to them. If you don't agree, please don't use the site.</p>

    <h2>The main points</h2>
    {_ul("The site gives general information. It isn't medical, legal, financial or safety advice.",
         "Listings, dates, hours, prices and ratings can be wrong or out of date. Check with the school, daycare, clinic, organizer or government office before you act on them.",
         'We limit what we can be held responsible for. Please read <a href="#liability">Limits on our responsibility</a>.',
         "You're welcome to link to us and quote a short part with credit. Please don't copy the site.")}

    <h2 id="who">Who runs this site</h2>
    <p>Nurtured by Aanchal is run by Aanchal Bathija in Vancouver, British Columbia, Canada. In these terms, "we", "us" and "our" mean Aanchal Bathija and anyone who helps her run the site. You can reach us at {mail}.</p>
    <p>We aren't part of any government, school district, health authority, school, daycare or clinic, and we don't speak for any of them.</p>

    <h2 id="advice">Information, not advice</h2>
    {_ul("<strong>Health:</strong> nothing here is medical, nutrition or fitness advice, and it can't replace your own doctor, nurse or pharmacist. Don't delay getting care because of something you read here. In an emergency, call 9-1-1. In B.C., you can call 8-1-1 to talk to a nurse at any hour.",
         "<strong>Money, benefits and law:</strong> nothing here is financial, tax, investment or legal advice. Rules and amounts change. Check with the government office in charge, or with a professional who knows your situation.",
         "<strong>Recalls and safety:</strong> we don't cover every recall or warning. Before you decide that a product is safe, read the official notice from Health Canada, Transport Canada or the Canadian Food Inspection Agency.",
         "<strong>Recipes and food for kids:</strong> check every ingredient and label for allergies. Cut, cook and serve food in a way that suits your child's age, and stay with them while they eat. Times and servings are estimates.")}
    <p>Using the site, or emailing us, doesn't make us your doctor, lawyer, adviser or caregiver.</p>

    <h2 id="listings">School, kindergarten, daycare and clinic pages</h2>
    <p>These pages are built mostly from public sources, such as open data from the Province of British Columbia and HealthLink BC, and school districts' own websites. Those sources can have mistakes, and things change after we copy them.</p>
    {_ul("<strong>Confirm before you rely on it.</strong> Ask the school or district about catchments, registration dates, programs and fees. Ask the daycare about spaces, ages, fees and its licence. Call the clinic about hours and who it can see.",
         '<strong>"Open now" is a guess.</strong> We work it out from a clinic\'s usual hours, so it can be wrong on a holiday or when hours change.',
         'Our <strong>school ratings</strong> are our own calculation from provincial test results. They measure one thing, not the whole school, and they aren\'t official. <a href="/schools/how-ratings-work/">How ratings work</a> shows the method.',
         "<strong>A listing isn't a recommendation.</strong> We don't inspect, license or vet any school, daycare or clinic, and a missing one isn't a warning. Visit, ask questions and decide for yourself.")}

    <h2 id="news">News, events and prices</h2>
    <p>Our news is right to the best of our knowledge when it's published, and it can go out of date. Events get cancelled and prices change, so check the organizer's page before you go. <a href="/news/how-we-report/">How we report</a> explains where our news comes from and how to ask for a <a href="/news/how-we-report/#corrections">correction</a>.</p>

    <h2 id="ours">What belongs to us</h2>
    <p>The words, our own photos, videos, charts and maps, the school ratings, the page design and the way we've chosen and arranged the information belong to Aanchal Bathija, or are used here with permission or under a licence. You may:</p>
    {_ul("read, save or print pages for yourself and your family",
         "share a link to any page",
         "quote a short part, with our name and a link to the page, and make any other use that Canadian copyright law allows, such as fair dealing")}
    <p>For anything more, please ask first. That includes republishing a story, recipe or guide, selling any of it, or using photos of Aanchal or her family.</p>

    <h2 id="others">What belongs to other people</h2>
    <p>Photos, videos, logos, names and data from other people stay theirs. The credit near a picture says where it came from, and its licence if it has one. These terms don't give you permission to reuse them, and they don't take away any right that a picture's own licence gives you.</p>
    <p>Open data from the Province of British Columbia is used under the <a href="https://www2.gov.bc.ca/gov/content/data/open-data/open-government-licence-bc" rel="noopener">Open Government Licence – British Columbia</a>, and your right to use the Province's data under that licence stays as it is.</p>

    <h2 id="use">Using the site fairly</h2>
    <p>Please don't:</p>
    {_ul("copy the site in bulk, or use bots or scrapers to collect our listings, ratings, stories or recipes, without our written permission. Search engines and AI assistants may read pages and show short parts with a link, as long as they follow our robots.txt file",
         "use what you collect here to build or sell a competing directory, or to send people unwanted messages",
         "try to break, overload or get around the security of the site",
         "use the site to harass anyone, or for anything against the law",
         "pretend to be us, or suggest that we back you, your product or your service when we haven't said so")}

    <h2 id="send">What you send us</h2>
    <p>If you send a tip, a story, a correction or a photo, send only what's yours to share, and leave out private details about other people. We may use tips and corrections to improve the site. We publish your own words, name or photos only with your permission.</p>

    <h2 id="links">Links, products and ads</h2>
    <p>We link to other sites and may show ads. We don't control those sites, products or services, and a link doesn't mean we vouch for them. If you buy something, your deal is with the seller. Some links earn us a commission, and our <a href="/disclosure/">disclosure</a> explains how we label them.</p>

    <h2 id="takedown">If your photo, words or private details are here</h2>
    <p>If you own a photo, a text or a video on this site and don't think we may use it, email {mail} with "Takedown" in the subject. Please tell us:</p>
    {_ul("your name and how to reach you",
         "what the work is, and whether you made it, own it or act for the owner",
         "the address of the page, and which item on it you mean",
         "what you'd like: taken down, or a credit added or fixed")}
    <p>We'll look into it as soon as we can, and take the item down or fix the credit if we shouldn't be using it that way. We may take it down while we check. A formal notice under Canada's Copyright Act can go to the same address.</p>
    <p>You can write to the same address, in the same way, if a page shows private details about you or your child.</p>

    <h2 id="as-is">No guarantees</h2>
    <p>We work to keep the site right and running, but we provide it "as is" and "as available". As far as the law allows, we make no promises, warranties or conditions of any kind about it, stated or implied. That includes any promise that the site is accurate, complete, up to date, free of errors, always available or right for your purpose.</p>

    <h2 id="liability">Limits on our responsibility</h2>
    <p><strong>As far as the law allows, we aren't responsible for any loss, injury or damage that comes from using the site, from relying on anything on it, or from not being able to use it.</strong> That includes a missed deadline, a lost school or daycare space, a wasted trip, a product or service you found through a link, lost money or data, and any indirect loss. It applies whatever the legal reason for the claim, including contract and our own negligence, and even if we were told that the loss could happen.</p>
    <p>If a court decides that we're responsible anyway, the most we would owe you in total is 100 Canadian dollars, as far as the law allows.</p>
    <p>Some rights can't be signed away, including some under consumer protection law. Nothing in these terms limits those rights, or limits responsibility that the law doesn't let us limit.</p>

    <h2 id="break">If you break these terms</h2>
    <p>We may block your access to the site. If someone makes a claim against us because you broke these terms or the law, you agree to cover our losses and reasonable legal costs, as far as the law allows.</p>

    <h2 id="law">Which law applies</h2>
    <p>These terms follow the laws of British Columbia and the laws of Canada that apply there. Any dispute goes to the courts of British Columbia, unless the law where you live gives you the right to go to court there. Please email us first, because most problems can be fixed that way.</p>

    <h2 id="changes">Changes to these terms</h2>
    <p>We may change these terms. The newest version is always on this page with its date at the top, and it applies from that date. If a court finds that one part can't be enforced, the rest still applies.</p>""", "/terms/")


def privacy(email):
    mail = f'<a href="mailto:{email}">{email}</a>'
    return _wrap(PRIVACY_DATE, f"""
    <h2>The main points</h2>
    {_ul("There are no accounts on this site, and no form here sends us anything by itself. We get your name or email address only if you email us.",
         "Google counts visits for us, and Google's ad code loads on some pages, only if you accept cookies.",
         "We don't sell or rent your personal information.",
         "You can ask us to show you, correct or delete what we have about you.")}

    <h2 id="who">Who is responsible</h2>
    <p>Aanchal Bathija runs this site from Vancouver, B.C., and is the person responsible for privacy here. Email {mail} with "Privacy" in the subject. British Columbia's Personal Information Protection Act covers how we handle personal information. In this policy, "we" means Aanchal and anyone who helps her run the site.</p>

    <h2 id="email">What you send us</h2>
    <p>The Subscribe, Reply, tip and reminder buttons open your own email app with a message started. Nothing reaches us until you press Send. Then we have your email address, your name if you give it, and whatever you wrote.</p>
    {_ul("<strong>Newsletter:</strong> to join, you email and ask. We use your address only to send you the newsletter, and we keep your request as a record that you asked. To stop, reply \"Unsubscribe\" to any issue. We'll take you off the list within 10 business days at most.",
         "<strong>Messages, tips and corrections:</strong> we use them to answer you and to improve or fix the site. We publish your words or your name only with your permission.",
         "<strong>How long we keep them:</strong> your newsletter address until you unsubscribe or ask us to delete it. Other messages for as long as we need them to deal with what you wrote about, run the site or meet a legal duty.")}
    <p>Please don't email us health details, ID numbers or other sensitive information. We don't need them.</p>

    <h2 id="cookies">Cookies: your choice</h2>
    <p>The first time you visit, a bar asks about cookies. Until you press Accept, this site doesn't load Google Tag Manager, Google Analytics, Google's ad code, Instagram posts or YouTube videos. If you press No thanks, or ignore the bar, they stay off and the rest of the site works the same. The one count that always runs uses no cookies, and comes from <a href="#others">Cloudflare</a>, which delivers our pages.</p>
    {_ul("<strong>If you accept:</strong> Google counts your visit and loads its ad code, and Instagram posts and YouTube videos load by themselves on the pages that have them.",
         "<strong>If you don't:</strong> you can still open a single post or video with its own button. That loads it from Instagram or YouTube, which can then set its own cookies.",
         "<strong>To change your mind:</strong> use Cookie choices at the bottom of any page, or the button below. If you switch to No thanks, the page reloads without Google, and we delete the cookies Google Analytics and the ad code set for this site. Cookies that Google, Instagram or YouTube set on their own sites stay until you clear them in your browser.",
         "<strong>How long we remember:</strong> your answer is kept in this browser for 12 months. Then we ask again.")}
    <p><button type="button" class="btn btn-ghost-dark" data-cookie-choices hidden>Change my cookie choice</button></p>

    <h2 id="analytics">Counting visits</h2>
    <p>If you accept cookies, our pages use Google Tag Manager and Google Analytics. They set cookies and tell Google which pages you open, how long you stay and how far you scroll, which links, buttons, videos and downloads you use, which site sent you, your type of device and browser, and roughly where you are. We see this as totals and trends. It doesn't show us your name.</p>
    <p>Our own click counting never sends what you type into a search box. Google does get the address of each page you open, and that can include a city or a search word. Google's tag also has a feature that can pick up an email address, a phone number or a street address typed into a page and send Google a scrambled copy. We don't use it to find out who you are.</p>
    <p>Google also has a <a href="https://tools.google.com/dlpage/gaoptout" rel="noopener">browser add-on</a> that turns Google Analytics off on every site you visit.</p>

    <h2 id="ads">Ads</h2>
    <p>If you accept cookies, Google's ad code (AdSense) loads on the home page, the news pages and the school pages, whether or not an ad shows. Other companies, including Google, use cookies to show ads based on your past visits to this site and other sites. You can turn off personalized ads in <a href="https://www.google.com/settings/ads" rel="noopener">Google's Ads Settings</a>, or for many ad companies at <a href="https://www.aboutads.info" rel="noopener">aboutads.info</a>. Google explains <a href="https://policies.google.com/technologies/ads" rel="noopener">how it uses data for ads</a>.</p>
    <p>If you follow a product link to a shop, the shop or its affiliate program may use a cookie to see that you came from here.</p>

    <h2 id="location">Address search, "near me" and maps</h2>
    {_ul("<strong>When you type an address</strong> in our school, daycare or doctor search, your browser sends it to the B.C. government's address lookup to find a match. It doesn't come to us, and we don't keep it.",
         "<strong>When you tap \"near me\" or \"use my location\"</strong>, your browser asks you first. Your location is used inside your browser to sort the list. It isn't sent to us.",
         "<strong>When a map opens</strong>, it loads the streets for the area you're looking at from OpenFreeMap, or OpenStreetMap as a backup. So they can tell which area is on your screen.",
         "<strong>A Directions link</strong> opens Google Maps, under Google's own privacy policy.")}

    <h2 id="browser">What stays in your browser</h2>
    <p>The site remembers a few choices in your own browser: your weather city, the last city you picked in the school search, the schools you're comparing and your cookie choice. Clearing this site's data in your browser removes them.</p>

    <h2 id="others">Other companies that pages load from</h2>
    <p>Like most websites, our pages load some parts from other companies. Each one sees your IP address and basic details about your browser when that happens, and has its own privacy policy.</p>
    {_ul("<strong>GitHub</strong> hosts the site, and logs visitors' IP addresses for security.",
         "<strong>Cloudflare</strong> delivers our pages to you, and counts page views and loading speed for us. This count uses no cookies and runs whatever you choose in the cookie bar.",
         "<strong>Google Fonts</strong> supplies the lettering, and <strong>Cloudflare</strong> and <strong>jsDelivr</strong> supply the map software.",
         "<strong>Photos</strong> can load from Wikimedia Commons, Unsplash, Health Canada, Amazon, or the website of the organizer or organization in the picture.",
         "<strong>YouTube and Instagram</strong> supply the posts and videos on some pages, and can set their own cookies. They load only if you accept cookies or open one yourself.",
         "<strong>Environment and Climate Change Canada</strong> supplies the weather on the home page for the city that's selected.")}

    <h2 id="share">Who else sees your information</h2>
    <p>We don't sell or rent it. The people who help run the site can see it, and so can the companies that provide our email and the services above, including Google, as part of providing them. We may also share it if the law requires it, or to protect someone's safety.</p>
    <p>Some of these companies, such as Google and GitHub, store information outside Canada, including in the United States. The laws and courts of those countries apply to it there.</p>

    <h2 id="safety">Keeping it safe</h2>
    <p>We ask for as little as we can, and the site's email is only for people who help run it. No website or email is perfectly secure, so please don't send anything you'd worry about.</p>

    <h2 id="children">Children</h2>
    <p>This site is for parents and other adults. We don't knowingly collect personal information from children. If you write to us about your child, please leave out their full name, school and health details. If you think a child has written to us, tell us and we'll delete the message.</p>

    <h2 id="stories">If you're in one of our stories</h2>
    <p>News follows different privacy rules from the rest of the site. If a story shows private details about you or your child, or gets something wrong, <a href="/news/how-we-report/#corrections">tell us</a> and we'll look at it.</p>

    <h2 id="rights">Your choices and rights</h2>
    <p>You can ask what personal information we have about you, how we've used it and who has seen it. You can ask us to correct or delete it, and you can take back your consent at any time. Email {mail}. We may need to check that it's really you, and we'll answer within 30 business days.</p>
    <p>If you're not happy with our answer, tell us and we'll look again. You can also complain to the <a href="https://www.oipc.bc.ca/" rel="noopener">Office of the Information and Privacy Commissioner for British Columbia</a>.</p>

    <h2 id="changes">Changes</h2>
    <p>When this policy changes, the new version goes on this page with a new date at the top.</p>""", "/privacy/")


def disclosure(email):
    return _wrap(DISCLOSURE_DATE, f"""
    <h2>Affiliate links and codes</h2>
    <p>Some links and discount codes on this site are affiliate ones. If you use one and buy something, I may earn a small commission. It doesn't change the price you pay. Pages with affiliate links say so on the page itself, near the links or at the top.</p>

    <h2>Product picks</h2>
    <p>My product picks pages are based on research, product listings and customer reviews. I haven't personally tested every product on them, and they say so at the top. Prices and stock change, so check the current details in the shop. Their links go to Amazon, and I don't earn a commission from them.</p>

    <h2>Paid partnerships, gifts and hosted visits</h2>
    <p>When a brand pays me, gives me a product or hosts my visit, my rule is to say so clearly in that post or video, where you'll see it. On <a href="/brands/">Brands I love</a>, each paid partnership and affiliate brand has its own label. My opinions are my own.</p>
    <p>Seen something that should have a label and doesn't? <a href="mailto:{email}?subject=Missing%20disclosure">Tell me</a> and I'll fix it.</p>

    <h2>What I've used and what I haven't</h2>
    <p>A product or place being on this site doesn't mean that I've tried it, unless the page says I have.</p>

    <h2>Listings</h2>
    <p>The school, daycare and clinic pages are made from public data. Nobody pays to be listed there or to get a better school rating.</p>

    <h2>Ads</h2>
    <p>If you accept cookies, the home page, news pages and school pages load Google's ad code. When ads show, Google chooses them, not me. An ad isn't a recommendation. The <a href="/privacy/#ads">privacy policy</a> explains the cookies and how to turn off personalized ads.</p>

    <h2>Not advice</h2>
    <p>I share what works for me and my family. Nothing on this site is medical, fitness or nutrition advice. Talk to your own doctor before changing your diet, exercise or treatment. The <a href="/terms/#advice">terms of use</a> say more.</p>""", "/disclosure/")
