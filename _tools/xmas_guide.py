# Christmas guide 2026: card layout data (rebuilt 2026-11-30 with the frontend-design skill).
# Photos: Wikimedia Commons (licensed, credited) where a real photo of the venue exists; otherwise the event organizer's own photo or Instagram post, credited.
C = 'https://commons.wikimedia.org/wiki/Special:FilePath/'
def cm(file, author, lic, licurl):
    return (C + file.replace(' ', '_') + '?width=900',
            f'Photo: <a href="https://commons.wikimedia.org/wiki/File:{file.replace(" ", "_")}" rel="noopener">{author}</a>, <a href="{licurl}" rel="noopener license">{lic}</a>, via Wikimedia Commons')
def us(pid, what='mood photo, not this event'):
    return (f'https://images.unsplash.com/{pid}?w=900&h=600&fit=crop&q=75&auto=format', f'Photo via Unsplash ({what})')
def src(url, who, page):
    return (url, f'Photo: <a href="{page}" rel="noopener">{who}</a>')
def ig(post, handle):
    return ('ig:' + post, f'Photo: <a href="{post}" rel="noopener">@{handle} on Instagram</a>')
BY2, BYSA2, BYSA4, BY3 = 'https://creativecommons.org/licenses/by/2.0', 'https://creativecommons.org/licenses/by-sa/2.0', 'https://creativecommons.org/licenses/by-sa/4.0', 'https://creativecommons.org/licenses/by/3.0'

P_LAF = cm('Lights at Lafarge in Coquitlam, Canada.jpg', 'GoToVan', 'CC BY 2.0', BY2)
P_VDF = cm('Festival of Lights (16076424882).jpg', 'Mike from Vancouver', 'CC BY-SA 2.0', BYSA2)
P_CAP = cm('Canyon Lights 2012 @ Capilano Suspension Bridge (8256200861).jpg', 'GoToVan', 'CC BY 2.0', BY2)
P_BVM = cm('And theyre off! (7492800662).jpg', 'Kenny Louie', 'CC BY 2.0', BY2)
P_CPKC = cm('CP Holiday Train.jpg', 'Canadian Pacific', 'CC BY 3.0', BY3)
P_BN = cm('Bright Nights at Stanley Park (6566085841).jpg', 'Ruth Hartnup', 'CC BY 2.0', BY2)
P_CAROUSEL = us('photo-1544212415-b269f18bf7ed')
P_STRINGS = us('photo-1512413698600-dc71c70457cc')
P_TREE = us('photo-1577188947090-95007502b22f')
P_STALL = us('photo-1544176617-98a2c9f5ba9e')
P_MARKET = us('photo-1544212415-85fec3f52087')

HERO = P_LAF

INTRO = ("The lights are up and the cocoa's on. Here are the best Christmas markets, light shows, Santa visits and parades across "
         "Metro Vancouver and the Lower Mainland for December 2026, with prices, dates and the official ticket link for each. "
         "Everything was checked on the organizers' own sites on November 30.")

# Top picks: (event id, one-line reason)
PICKS = [
    ('laf', "Free, stroller-friendly, open every night. Our easy Tri-Cities favourite."),
    ('ship', 'Free market, free skating and free Santa photos, and the SeaBus ride there is half the fun.'),
    ('vdf', 'The splurge. Book the sensory-friendly night on Dec 1 if you have a little one.'),
    ('bvm', 'Free heritage village with a carousel. Gentle and toddler-sized.'),
    ('poco', 'Free parade with a sensory-friendly zone and hot cocoa. Saturday, Dec 5.'),
]

SECTIONS = [('markets', 'Christmas markets'), ('lights', 'Christmas lights'), ('santa', 'Santa, parades and trains')]

# badge: Free, $, $$, $$$
EVENTS = [
 dict(id='vcm', sec='markets', name='Vancouver Christmas Market', city='Downtown Vancouver', dates='Nov 16 to Dec 24', badge='$',
      price='From $7.99, kids 6 and under free', why='The big German-style market at Jack Poole Plaza, with a carousel and a snow shower every 30 minutes.',
      kids="Outdoors on the waterfront. Weekend daytime slots work best for toddler bedtimes.",
      url='https://tickets.vancouverchristmasmarket.com/', cta='Get tickets', photo=src('https://www.vancouverchristmasmarket.com/wp-content/uploads/2026/09/Christmas-Market-2025-706-web.jpg','Vancouver Christmas Market','https://www.vancouverchristmasmarket.com/'),
      more='Timed 30-minute arrival windows; prices go up on the day. Until Dec 4: weekdays 4 to 9:30 p.m., weekends 11:30 a.m. to 9:30 p.m. Dec 5 to 18: to 9:30 p.m. (10 p.m. Fri and Sat). Dec 19 to 23: 10 a.m. to 10 p.m. Dec 24: 10 a.m. to 6 p.m. Season pass $35.99; family season pass $84.99.'),
 dict(id='ship', sec='markets', name='Shipyards Christmas Market', city='North Vancouver', dates='Nov 27 to Dec 24', badge='Free',
      price='Free entry, free skating, free Santa photos', why='120+ vendors two minutes from the SeaBus, with a free outdoor rink.',
      kids='Stroller parking at Santa and sensory-friendly kits on site.',
      url='https://shipyardschristmasmarket.com/', cta='Plan your visit', photo=src('https://shipyardschristmasmarket.com/wp-content/uploads/2026/10/Shipyards-Rainy-Christmas-Market-Lights.jpg','Shipyards Christmas Market','https://shipyardschristmasmarket.com/'),
      more='Until Dec 17: Sun to Thu 11 a.m. to 9 p.m., Fri and Sat to 10 p.m. Dec 18 to 23: to 10 p.m. Dec 24: to 8 p.m. Santa: weekdays 4:30 to 8 p.m., weekends 12 to 3 and 5 to 8 p.m. Skating 12 to 8 p.m.'),
 dict(id='lcv', sec='markets', name='Langley Christmas Village', city='Langley City', dates='Nov 26 to Dec 24', badge='Free',
      price='Free entry, free curling, free Santa photos', why="New this year, from the Shipyards team, in downtown Langley.",
      kids="Free parking after 5 p.m. on Douglas Crescent. Kids' colouring contest closes Dec 6.",
      url='https://langleychristmasvillage.com/', cta='Plan your visit', photo=src('https://langleychristmasvillage.com/wp-content/uploads/2026/09/photo-tree-lighting.webp','Langley Christmas Village','https://langleychristmasvillage.com/'),
      more='Sun to Thu 11 a.m. to 9 p.m., Fri and Sat to 10 p.m., Dec 24 to 8 p.m. <a href="/news/langley-christmas-village-free-family-market-2026/">Our full Langley story</a>.'),
 dict(id='bvm', sec='markets', name='Festive Village, Burnaby Village Museum', city='Burnaby', dates='Nov 25 to Jan 3', badge='Free',
      price='Free entry, carousel $2.86 + tax', why='A heritage village lit up for the season, with its vintage carousel running.',
      kids='Paved, stroller-friendly paths. Parking is limited, so transit helps.',
      url='https://burnaby.ca/recreation-and-arts/events/heritage-christmas', cta='Plan your visit', photo=P_BVM,
      more='2 to 9 p.m. Wed to Sun until Dec 13, then daily Dec 16 to Jan 3. Closed Dec 24 and 25. 13 carousel rides $34.32 + tax.'),
 dict(id='gi', sec='markets', name='Festiville on Granville Island', city='Vancouver', dates='Nov 12 to Jan 3', badge='Free',
      price='Free, including Santa visits', why='A Made in BC market, holiday lights and Santa at the Kids Market.',
      kids='Indoors at the Public Market and Kids Market, a lifesaver on a rainy day.',
      url='https://granvilleisland.com/festiville', cta='Plan your visit', photo=ig('https://www.instagram.com/p/DgYoh3Vj8fV/','granville_island'),
      more='Public Market 9 a.m. to 6 p.m. (closed Dec 25, 26, Jan 1). Lights 3 to 11 p.m. Santa: weekdays 11 a.m. to 3 p.m., weekends 11:30 a.m. to 4 p.m. Free Winter Solstice Lantern Festival Dec 21, 6 p.m.'),
 dict(id='make', sec='markets', name='Make It Vancouver', city='PNE Forum, Vancouver', dates='Dec 10 to 13', badge='$',
      price='$15 at the door, 12 and under free', why='A big indoor maker show for handmade gifts, with a kids zone and Santa photos.',
      kids='Indoors and warm.', url='https://makeitshow.ca/vancouver/', cta='Event info', photo=src('https://makeitshow.ca/wp-content/uploads/2020/09/MakeIt_Holiday19_WEB-117.jpg','Make It','https://makeitshow.ca/vancouver/'),
      more='Thu 5 to 9 p.m., Fri 11 a.m. to 9 p.m., Sat 10 a.m. to 6 p.m., Sun 11 a.m. to 5 p.m.'),
 dict(id='nw', sec='markets', name='New West Farmers Market holiday market', city='New Westminster', dates='Dec 12 and 13', badge='Free',
      price='By donation (suggested $5)', why='An outdoor holiday market in front of City Hall, rain or shine.',
      kids="Free kids' crafts at the Sprout Club tent.", url='https://newwestfarmers.ca/holiday-market2026/', cta='Event info', photo=ig('https://www.instagram.com/p/DgYVA1Hy6FN/','newwestfarmers'),
      more='10 a.m. to 4 p.m. both days.'),

 dict(id='laf', sec='lights', name='Lights at Lafarge', city='Coquitlam', dates='Nightly to Feb 16', badge='Free',
      price='Free, no tickets', why='A 1.6 km glowing loop around Lafarge Lake, in its 10th year.',
      kids='Stroller-accessible loop and accessible washrooms. Quietest on weeknights before 6.',
      url='https://www.coquitlam.ca/lights', cta='Plan your visit', photo=P_LAF,
      more='4 to 11 p.m. nightly. Parking is tight: take the SkyTrain to Lafarge Lake-Douglas or use the City Hall lots.'),
 dict(id='vdf', sec='lights', name='VanDusen Festival of Lights', city='Vancouver', dates='Nov 27 to Jan 3', badge='$$',
      price='Adult $29, child $12, 4 and under free', why='Over a million lights across 15 acres, with the Dancing Lights show on the lake.',
      kids='Sensory-friendly night Dec 1: half capacity, lower sound, no flashing lights. Under-5s still need a free ticket.',
      url='https://vancouver.ca/news-calendar/vandusen-festival-of-lights-returns-nov-2026.aspx', cta='Get tickets', photo=P_VDF,
      more='4 to 10 p.m. daily, closed Dec 25. Youth and senior $19. Fees and GST extra. Free parking this season, but spaces are limited.'),
 dict(id='noel', sec='lights', name='Noel Surrey with Bright Nights', city='Cloverdale, Surrey', dates='Nov 27 to Dec 29', badge='$$',
      price='Adult from $24, youth from $18, 6 and under free', why='Bright Nights has moved here from Stanley Park, with a heated indoor market barn.',
      kids='Free parking, a ride-on reindeer for ages 2 to 6. Santa photos and Ferris wheel included.',
      url='https://noelfestival.admitone.com/', cta='Get tickets', photo=(P_BN[0], P_BN[1] + ' (Bright Nights in Stanley Park, an earlier year)'),
      more='3 to 9:30 p.m. Closed Nov 30, Dec 7, 24 and 25. Prices vary by day; tax and fees extra.'),
 dict(id='cap', sec='lights', name='Canyon Lights, Capilano Suspension Bridge', city='North Vancouver', dates='Nov 20 to Jan 10', badge='$$$',
      price='Included with park admission; 0 to 5 free', why='The suspension bridge and rainforest lit up. B.C. residents get an annual pass with a day ticket.',
      kids='The bridge and Cliffwalk are not wheelchair accessible; check stroller guidance first.',
      url='https://www.capbridge.com/tickets-and-hours/', cta='Get tickets', photo=P_CAP,
      more='11 a.m. to 10 p.m., last entry 9 p.m. Closed Dec 25. Timed one-hour arrival windows. Free shuttle from downtown on peak nights.'),
 dict(id='grouse', sec='lights', name='Peak of Christmas, Grouse Mountain', city='North Vancouver', dates='Nov 20 to Dec 24', badge='$$$',
      price='Family day ticket $99 to $169 by date', why='Christmas on the mountain: a light walk, skating and Santa\'s Workshop.',
      kids='Santa needs a separate booking; photos $5.', url='https://www.grousemountain.com/peak-of-christmas', cta='Get tickets', photo=src('https://www.grousemountain.com/media/W1siZiIsIjIwMjQvMTEvMDYvMTcvMDIvMTcvOGJiNWJiYWItZmM3Yi00NTk4LWFhOGEtM2UwZTVhMDA3ZDhhL1BPQzI0LUhlcm8uanBnIl0sWyJwIiwidGh1bWIiLCI5NjB4NDcwIyJdXQ?sha=2cbf03182430f8d1','Grouse Mountain','https://www.grousemountain.com/peak-of-christmas'),
      more='Family ticket (2 adults, 2 kids) $99 to Dec 4, $149 Dec 5 to 11, $169 Dec 12 to 25. Santa\'s Workshop Dec 12 to 24.'),
 dict(id='glow', sec='lights', name='Glow Langley', city='Langley', dates='Nov 19 to Jan 2', badge='$$',
      price='Adult $19.99, family $69.99, 3 and under free', why='A walk-through light show with heated, covered areas and indoor play zones.',
      kids='Flat paths and free parking; leave strollers at the Ice Palace ramp.', url='https://langley.glowgardens.com/', cta='Get tickets', photo=src('https://langley.glowgardens.com/wp-content/uploads/2026/11/DSC00520_websize.jpg','Glow Gardens Langley','https://langley.glowgardens.com/'),
      more='Closes 9 or 10 p.m. depending on the day. Closed Sundays. Youth $14.99. Fees and tax extra.'),

 dict(id='poco', sec='santa', name='Port Coquitlam Parade of Lights', city='Port Coquitlam', dates='Sat Dec 5, 5 p.m.', badge='Free',
      price='Free', why='A lit-up parade plus a Holiday Hub (1 to 5 p.m.) with Santa photos and free cocoa.',
      kids='Sensory-friendly zone on Wilson Ave and Mary Hill Rd, with free earplugs.', url='https://www.portcoquitlam.ca/paradeoflights', cta='Event info', photo=src('https://www.portcoquitlam.ca/sites/default/files/styles/large/public/2025-12/Parade%20of%20Lights_2025%20%2886%29.jpg?itok=HRTM-4rm','City of Port Coquitlam (2025 parade)','https://www.portcoquitlam.ca/paradeoflights'),
      more='Donations to SHARE Society welcome. Route: check the City page.'),
 dict(id='cpkc', sec='santa', name='CPKC Holiday Train', city='Maple Ridge, Pitt Meadows, Port Moody, PoCo', dates='Dec 19 and 20', badge='Free',
      price='Free (bring a food bank donation)', why='The lit-up holiday train with a free trackside concert.',
      kids='Short and sweet; go early for a spot near the front.', url='https://dailyhive.com/vancouver/cpkc-holiday-train-bc-headliner-2026', cta='Schedule', photo=P_CPKC,
      more='Dec 19: Maple Ridge 8 p.m., Pitt Meadows 9:05 p.m. Dec 20: Port Moody 5:15 p.m., Port Coquitlam 6:45 p.m. (schedule as reported by Daily Hive).'),
 dict(id='npe', sec='santa', name='North Pole Express', city='Squamish', dates='Weekends Dec 5 to 21', badge='$$',
      price='$48.76 to $75.26 per seat', why='A Santa train with cookies, hot chocolate and a family photo with Santa.',
      kids='A scenic drive out of town; some coaches already sold out.', url='https://www.wcra.org/north-pole-express/', cta='Get tickets', photo=src('https://www.wcra.org/wp-content/uploads/2024/11/2023-12-02-19.35.19-min-1024x768.jpg','Railway Museum of BC','https://www.wcra.org/north-pole-express/'),
      more='Dec 5, 6, 12, 13, 19, 20 and 21. The Cloverdale Electric Express is sold out for 2026.'),
 dict(id='stev', sec='santa', name='Winter in the Village, Steveston', city='Richmond', dates='To Dec 31', badge='Free',
      price='Free and low-cost', why='A heritage Winter Tram, crafts at Britannia Shipyards and letters to Santa.',
      kids='Letters to Santa until Dec 9.', url='https://www.visitrichmondbc.com/events/winter-in-the-village/ongoing-events/', cta='Event info', photo=src('https://www.visitrichmondbc.com/wp-content/uploads/2022/11/Steveston-Town-Square-Park-1024x683.jpg','Tourism Richmond','https://www.visitrichmondbc.com/events/winter-in-the-village/ongoing-events/'),
      more='Winter Tram Tue to Sun, Dec 1 to 31, 10 a.m. to 5 p.m.'),
]

NOT_THIS_YEAR = ("No downtown Vancouver Santa Claus Parade has been announced for 2026, Christmas at Canada Place is taking a year off, "
                 "and Bright Nights has moved to Surrey. We couldn't find an official 2026 Carol Ships schedule, so check before you go.")

TIPS = ["Go right at dusk, around 4 p.m. You see the lights and still make bedtime.",
        "Book weekend timed tickets now; they go first.",
        "Dress for B.C. rain, and bring a rain cover for the stroller.",
        "Take transit where you can: parking is tight at Lafarge, VanDusen and Capilano."]

FAQ = [
 ('What Christmas markets are in Vancouver in 2026?', 'The Vancouver Christmas Market (Nov 16 to Dec 24), the Shipyards Christmas Market in North Vancouver (Nov 27 to Dec 24), Langley Christmas Village (Nov 26 to Dec 24), Festive Village at Burnaby Village Museum and Granville Island\'s Made in BC market.'),
 ('Is there a free Christmas market in Vancouver?', 'Yes. Shipyards, Langley Christmas Village, Burnaby Village Museum and Granville Island are all free to enter.'),
 ('How much are Vancouver Christmas Market tickets?', 'Timed tickets start at $7.99 and go up on the day. Kids 6 and under are free.'),
 ('Where can I see free Christmas lights near Vancouver?', 'Lights at Lafarge in Coquitlam is free every night from 4 to 11 p.m., and Granville Island, Burnaby Village Museum and the Shipyards have free lights too.'),
 ('Is there a Santa Claus parade in Vancouver in 2026?', 'None has been announced downtown. The Port Coquitlam Parade of Lights is Dec 5 at 5 p.m., and the CPKC Holiday Train stops in Port Moody and Port Coquitlam on Dec 20.'),
 ('Is SkyTrain running over Christmas?', 'Yes, every day. See our <a href="/news/translink-holiday-service-christmas-new-years-eve-2026/">TransLink holiday schedule</a> for the last SkyTrain and SeaBus each day from Dec 24 to Jan 1.'),
]

# ISO dates and venue for Event schema (start, end, venue/address locality)
EVENT_LD = {
 'vcm': ('2026-11-16','2026-12-24','Jack Poole Plaza, Vancouver'), 'ship': ('2026-11-27','2026-12-24','The Shipyards, North Vancouver'),
 'lcv': ('2026-11-26','2026-12-24','20340 Fraser Highway, Langley City'), 'bvm': ('2026-11-25','2027-01-03','Burnaby Village Museum, Burnaby'),
 'gi': ('2026-11-12','2027-01-03','Granville Island, Vancouver'), 'make': ('2026-12-10','2026-12-13','PNE Forum, Vancouver'),
 'nw': ('2026-12-12','2026-12-13','New Westminster City Hall, New Westminster'), 'laf': ('2026-11-28','2027-02-16','Lafarge Lake, Coquitlam'),
 'vdf': ('2026-11-27','2027-01-03','VanDusen Botanical Garden, Vancouver'), 'noel': ('2026-11-27','2026-12-29','Cloverdale Fairgrounds, Surrey'),
 'cap': ('2026-11-20','2027-01-10','Capilano Suspension Bridge Park, North Vancouver'), 'grouse': ('2026-11-20','2026-12-24','Grouse Mountain, North Vancouver'),
 'glow': ('2026-11-19','2027-01-02','Milner Village Garden Centre, Langley'), 'poco': ('2026-12-05','2026-12-05','Downtown Port Coquitlam'),
 'cpkc': ('2026-12-19','2026-12-20','Port Moody and Port Coquitlam'), 'npe': ('2026-12-05','2026-12-21','West Coast Railway Heritage Park, Squamish'),
 'stev': ('2026-12-01','2026-12-31','Steveston Village, Richmond'),
}
