# Weekly guide: "Things to do in Vancouver this weekend" for Fri Dec 18 to Sun Dec 20, 2026.
# Drafted by the Content Bot 2026-12-17 from guide_template.py. Every item checked on its official page on Dec 16 or 17, 2026.
C = 'https://commons.wikimedia.org/wiki/Special:FilePath/'
def src(url, who, page):  # organizer's / venue's own photo, hotlinked
    return (url, f'Photo: <a href="{page}" rel="noopener">{who}</a>')
def ig(post, handle):     # organizer's / venue's own Instagram post, embedded
    return ('ig:' + post, f'Photo: <a href="{post}" rel="noopener">@{handle} on Instagram</a>')
def cm(file, author, lic, licurl, w=900):  # Wikimedia Commons
    f = file.replace(' ', '_')
    return (C + f + f'?width={w}',
            f'Photo: <a href="https://commons.wikimedia.org/wiki/File:{f}" rel="noopener">{author}</a>, <a href="{licurl}" rel="noopener license">{lic}</a>, via Wikimedia Commons')
BY2, BYSA2 = 'https://creativecommons.org/licenses/by/2.0', 'https://creativecommons.org/licenses/by-sa/2.0'

SCHEMA = 'Event'

LABELS = {
    'kicker': 'This weekend &middot; Dec 18 to 20 &middot; Metro Vancouver',
    'picks_h': 'My top 5 for families',
    'more': 'Hours, details and toddler tips',
    'kids': 'With little ones:',
    'note_h': 'Closed or not listed:',
    'tips_h': 'Tips for the last weekend before Christmas with toddlers',
    'faq_h': 'Questions parents ask',
    'ask_h': 'What are you doing this weekend?',
    'ask_p': "Tell me the event or spot I missed and I'll add the best ones next week.",
    'fine': "Prices are before tax and fees unless noted, checked on organizers' sites on December 16 and 17, 2026. Plans change, so check the event's page before you go.",
}

POCO = 'https://www.portcoquitlam.ca/explore-poco/events/winter-city/cpkc-holiday-train'
P_TRAIN_HERO = src('https://www.portcoquitlam.ca/sites/default/files/2025-10/EmmaK.Young_1218_195646_3967.jpg',
                   'City of Port Coquitlam (the 2025 Holiday Train stop)', POCO)
HERO = P_TRAIN_HERO

INTRO = ("Looking for things to do in Vancouver this weekend with kids? Here are 10 family-friendly picks for Friday, December 18 to "
         "Sunday, December 20, 2026, the last weekend before Christmas: the free CPKC Holiday Train in Maple Ridge and Port Coquitlam, a Muppet "
         "Christmas Carol with the VSO, a toddler storytime, a free Victorian Christmas at a Surrey farm, light shows and free skating, "
         "with dates, prices and the official link for each. Everything was checked on the organizers' own pages on December 16 and 17.")

PICKS = [
    ('train', 'Free, outdoors and loud in the best way: a lit-up train that turns into a stage.'),
    ('stew', 'Free, indoors and outdoors, with crafts and a scavenger hunt built for kids.'),
    ('camp', 'A 10:30 a.m. storytime made for 5 and under, and under-5s get in free.'),
    ('muppet', 'A film most kids already love, with a live orchestra and a Sunday matinee.'),
    ('ship', 'Free Santa photos, free skating and a free market, open until 10 p.m.'),
]

SECTIONS = [('train', 'Holiday Train and free family days'), ('shows', 'Shows and storytime'), ('markets', 'Markets and skating'), ('lights', 'Light shows after dark')]

EVENTS = [
    dict(id='train', sec='train', name='CPKC Holiday Train', city='Maple Ridge and Port Coquitlam', dates='Sat Dec 19 and Sun Dec 20',
         badge='Free', price='Free; bring a food bank donation',
         why='The lit-up Holiday Train stops for a free concert with Sam Roberts Band and Owen Riegling, collecting for local food banks.',
         kids='In Port Coquitlam there are no washrooms at the train itself. Use the community centre first: it has a universal washroom and a baby change station, and ear plugs at reception.',
         url=POCO, cta='Event info',
         photo=src('https://www.portcoquitlam.ca/sites/default/files/2025-10/EmmaK.Young_1218_194538_3791.jpg', 'City of Port Coquitlam', POCO),
         more='<strong>Maple Ridge:</strong> Sat Dec 19 at Port Haney Station; the event runs 7 to 8:30 p.m. and the train arrives at 8 p.m. Donations go to the Friends in Need Food Bank '
              '(<a href="https://discover.mapleridge.ca/allevents/260220254" rel="noopener">City of Maple Ridge listing</a>). '
              '<strong>Port Coquitlam:</strong> Sun Dec 20, train 6:45 to 7:15 p.m. on Kingsway Avenue between Mary Hill Road and Wilson Avenue (closed to cars 5:30 to 8 p.m.). '
              'Free warm-up 4 to 6:30 p.m. at the Port Coquitlam Community Centre: a <em>Home Alone</em> screening, a craft, and popcorn and hot chocolate by donation. '
              'Park at the community centre and walk over; transit stops right in front.'),
    dict(id='stew', sec='train', name="Let's Celebrate at Historic Stewart Farm", city='Surrey', dates='Sat Dec 19 and Sun Dec 20, 12 to 4:30 p.m.',
         badge='Free', price='Free',
         why='A Victorian Christmas at an 1890s farmhouse: house tours with a scavenger hunt and parlour games, a chestnut-roasting demo, crafts and a photo spot in the barn.',
         kids='The scavenger hunt gives little ones a job on the house tour. Holiday crafts are in Stewart Hall, so there is a warm, dry spot if it rains.',
         url='https://www.surrey.ca/news-events/events/lets-celebrate', cta='Event info',
         photo=src('https://www.surrey.ca/sites/default/files/styles/21x9_1920w/public/2026-10/jolly-jamboree-stewart-farm.jpg?h=5075ceee&itok=CNLWDPA2',
                   'City of Surrey', 'https://www.surrey.ca/news-events/events/lets-celebrate'),
         more='Historic Stewart Farm, 13723 Crescent Road, Surrey. Questions: 604-591-4627.'),

    dict(id='muppet', sec='shows', name='The Muppet Christmas Carol in Concert with the VSO', city='Vancouver', dates='Sat Dec 19, 7 p.m.; Sun Dec 20, 2 p.m.',
         badge='$$', price='Prices vary by seat',
         why='The Muppet Christmas Carol on the big screen at the Orpheum, with the Vancouver Symphony Orchestra playing the score live.',
         kids='It runs about 110 minutes with one intermission, so the Sunday 2 p.m. show is the easier one for younger kids.',
         url='https://www.vancouversymphony.ca/event/the-muppet-christmas-carol-in-concert-live-to-film/', cta='Get tickets',
         photo=src('https://www.vancouversymphony.ca/site-content/uploads/2026/03/Muppets-scaled-1.jpg', 'Vancouver Symphony Orchestra',
                   'https://www.vancouversymphony.ca/event/the-muppet-christmas-carol-in-concert-live-to-film/'),
         more='Orpheum, 601 Smithe St, Vancouver. The VSO page does not say whether babies need their own ticket, so ask when you book.'),
    dict(id='goh', sec='shows', name="Goh Ballet's The Nutcracker", city='Vancouver', dates='Fri Dec 18 to Sun Dec 20',
         badge='$$$', price='Prices vary by seat',
         why="Vancouver's own Nutcracker, back at the Queen Elizabeth Theatre for its final shows of the year.",
         kids='Goh Ballet recommends it for ages 3 and up. Babies in laps are not allowed: everyone needs a ticket.',
         url='https://www.gohnutcracker.com/', cta='Get tickets',
         photo=src('https://www.gohballet.com/content/wp-content/uploads/2020/12/Nut-Prince-floor-sign-VIP.jpg', 'Goh Ballet', 'https://www.gohnutcracker.com/'),
         more='Fri Dec 18 at 7 p.m.; Sat Dec 19 at 2 and 7 p.m.; Sun Dec 20 at 2 p.m. Queen Elizabeth Theatre, 630 Hamilton St. Groups of 20 or more can ask about discounts.'),
    dict(id='camp', sec='shows', name='Campfire Storytime at the Museum of North Vancouver', city='North Vancouver', dates='Fri Dec 18 to Sun Dec 20, 10:30 a.m.',
         badge='$', price='Included with admission: adults $15, kids 5 and under free',
         why='A short morning storytime for ages 5 and under, inside the museum at The Shipyards.',
         kids='Sunday is also Sensory Friendly Sunday (10 a.m. to 5 p.m.): lower lights, softer sound and a quiet room for breaks, with drop-ins welcome.',
         url='https://monova.ca/events/', cta='Event info',
         photo=src('https://monova.ca/wp-content/uploads/2022/02/museum-streetcar.jpg', 'Museum of North Vancouver', 'https://monova.ca/'),
         more='MONOVA, 115 West Esplanade, North Vancouver. Open 10 a.m. to 5 p.m. Fri to Sun. Youth (6 to 17) $10; family (2 adults and 3 youth) $38. '
              'Saturday 11 a.m. to 2 p.m. is Refresh &amp; Renew, an all-ages drop-in, pay what you can.'),

    dict(id='ship', sec='markets', name='Shipyards Christmas Market', city='North Vancouver', dates='Fri Dec 18 to Sun Dec 20, 11 a.m. to 10 p.m.',
         badge='Free', price='Free entry, free skating, free Santa photos',
         why='A free waterfront Christmas market two minutes from the SeaBus, with a free outdoor rink and live music.',
         kids='Weekend Santa photos are free with no booking, 12 to 3 p.m. and 5 to 8 p.m. The museum storytime above is a short walk away, so you can do both in one morning.',
         url='https://shipyardschristmasmarket.com/', cta='Plan your visit',
         photo=src('https://shipyardschristmasmarket.com/wp-content/uploads/2026/10/Shipyards-Rainy-Christmas-Market-Lights.jpg', 'Shipyards Christmas Market', 'https://shipyardschristmasmarket.com/'),
         more='The Shipyards, 125 Victory Ship Way, North Vancouver. Skating 12 to 8 p.m.; bring skates or rent them at the Supply Shop (youth size 4 and up). The market runs until Christmas Eve.'),
    dict(id='robson', sec='markets', name='Robson Square ice rink', city='Vancouver', dates='Daily, 9 a.m. to 9 p.m.',
         badge='Free', price='Free with your own skates; rentals $5 with a free helmet',
         why="Vancouver's covered outdoor rink beside the Art Gallery, free all season.",
         kids='Helmets are required for kids 12 and under and are free with rentals. Grown-ups who would rather walk can rent ice cleats for $3.',
         url='/news/robson-square-ice-rink-free-skating-2026/', cta='Plan your visit',
         photo=cm('Robson Square Ice Rink (15899473047).jpg', 'Mike from Vancouver', 'CC BY-SA 2.0', BYSA2),
         more='800 Robson St, Vancouver. Rentals stop 30 minutes before closing. The rink can close without notice in warm weather: closure hotline 604-646-3554. '
              '<a href="https://www.robsonsquare.com/" rel="noopener">Robson Square website</a>.'),

    dict(id='glow', sec='lights', name='Glow Christmas Treasures', city='Langley', dates='Fri Dec 18, 5 to 10 p.m.; Sat Dec 19, 4 to 10 p.m.',
         badge='$$', price='Adult $19.99, youth (4 to 15) $14.99, plus fees; 3 and under free',
         why='An underwater-themed light walk with a three-storey Crystal Palace, a Glow-comotive train ride, indoor play zones and food trucks.',
         kids='Kids 3 and under need no ticket. Santa visits are by donation. Glow is closed on Sunday, December 20, and Saturday shows as filling fast.',
         url='https://langley.glowgardens.com/', cta='Get tickets',
         photo=src('https://langley.glowgardens.com/wp-content/uploads/2026/11/DSC00520_websize.jpg', 'Glow Langley', 'https://langley.glowgardens.com/'),
         more='6690 216 St, Langley. Family ticket (2 adults and 3 youth) $69.99 plus fees. Parking is free on site.'),
    dict(id='laf', sec='lights', name='Lights at Lafarge', city='Coquitlam', dates='Nightly',
         badge='Free', price='Free, no tickets',
         why='A 1.6 km lit loop around Lafarge Lake in Town Centre Park.',
         kids='The trail is flat and mostly paved, so it works for strollers. The City suggests going before 6 p.m. or after 8 p.m. to dodge the crowds.',
         url='https://www.coquitlam.ca/lights', cta='Plan your visit',
         photo=cm('Lights at Lafarge in Coquitlam, Canada.jpg', 'GoToVan', 'CC BY 2.0', BY2),
         more='Town Centre Park, Coquitlam. Runs nightly until February 16, 2027. Food vendors 4 to 10 p.m. in Parking Lot D. Parking is limited and the gravel lot off Pipeline Road is closed: '
              'take the SkyTrain to Lafarge Lake-Douglas.'),
    dict(id='vdf', sec='lights', name='VanDusen Festival of Lights', city='Vancouver', dates='Nightly, 4 to 10 p.m.',
         badge='$$', price='Adult $29, youth $19, child (5 to 12) $12, 4 and under free',
         why='Over a million lights at VanDusen Botanical Garden.',
         kids='Under-5s are free but still need a timed ticket, so book one for them too. You must arrive within your half-hour window.',
         url='https://vancouver.ca/parks-recreation-culture/festival-of-lights.aspx', cta='Get tickets',
         photo=cm('Festival of Lights (16076424882).jpg', 'Mike from Vancouver', 'CC BY-SA 2.0', BYSA2),
         more='VanDusen Botanical Garden, 5251 Oak St. Last entry 9 p.m. GST and fees extra. The lot off West 37th Ave is free but small; the #17 Oak bus stops nearby. '
              'In heavy snow or wind it may close: call 604-257-8463 to check.'),
]

# id -> (ISO start, ISO end, venue name)
EVENT_LD = {
    'train': ('2026-12-19T19:00:00-08:00', '2026-12-20T19:15:00-08:00', 'Port Haney Station, Maple Ridge, and Kingsway Avenue, Port Coquitlam'),
    'stew': ('2026-12-19T12:00:00-08:00', '2026-12-20T16:30:00-08:00', 'Historic Stewart Farm, Surrey'),
    'muppet': ('2026-12-19T19:00:00-08:00', '2026-12-20T16:00:00-08:00', 'Orpheum, Vancouver'),
    'goh': ('2026-12-17', '2026-12-20', 'Queen Elizabeth Theatre, Vancouver'),
    'camp': ('2026-12-18T10:30:00-08:00', '2026-12-20T11:00:00-08:00', 'Museum of North Vancouver, North Vancouver'),
    'ship': ('2026-11-27', '2026-12-24', 'The Shipyards, North Vancouver'),
    'robson': ('2026-11-30', '2027-02-28', 'Robson Square, Vancouver'),
    'glow': ('2026-11-19', '2027-01-02', 'Glow Langley, Langley'),
    'laf': ('2026-11-27', '2027-02-16', 'Town Centre Park, Coquitlam'),
    'vdf': ('2026-11-27', '2027-01-03', 'VanDusen Botanical Garden, Vancouver'),
}

NOT_THIS_YEAR = ("Glow Christmas Treasures in Langley is closed on Sunday, December 20. "
                 "Ticket prices for the Goh Ballet Nutcracker and the VSO Muppet concert are only shown at checkout, so we list them as prices vary.")
TIPS = [
    'Do North Van in one morning: the 10:30 a.m. museum storytime, then free skating and Santa photos at the Shipyards next door.',
    'For the Holiday Train, eat and use the washroom before you head to the tracks, and dress for standing outside in the dark.',
    'It gets dark around 4:15 p.m. this week, so light shows can start before dinner and bedtime.',
    'For indoor shows, check the ticket rules first: Goh Ballet needs a ticket for every child, babies included.',
]
FAQ = [
    ('What free things can I do in Vancouver this weekend with kids?',
     'The CPKC Holiday Train (Maple Ridge on Saturday, Port Coquitlam on Sunday), Let\'s Celebrate at Historic Stewart Farm in Surrey, the Shipyards Christmas Market with free skating and Santa photos, '
     '<a href="/news/robson-square-ice-rink-free-skating-2026/">Robson Square ice rink</a> with your own skates and Lights at Lafarge are all free.'),
    ('When does the CPKC Holiday Train come to Metro Vancouver?',
     'Saturday, December 19 at Port Haney Station in Maple Ridge (train arrives at 8 p.m.), and Sunday, December 20 on Kingsway Avenue in Port Coquitlam (6:45 to 7:15 p.m.), per '
     '<a href="https://discover.mapleridge.ca/allevents/260220254" rel="noopener">Maple Ridge</a> and <a href="' + POCO + '" rel="noopener">Port Coquitlam</a>. Both are free; bring a food bank donation.'),
    ('Where can I take a toddler if it rains this weekend?',
     'The Museum of North Vancouver storytime and Stewart Hall crafts in Surrey are indoors. For pure running-around time, '
     '<a href="/news/obounce-indoor-playground-park-royal-west-vancouver/">O\'Bounce at Park Royal</a> says play is limited to 2 hours per visit from December 18, and '
     '<a href="/blog/hana-baby-adventure-world-new-westminster-screen-free-play/">Hana Baby Adventure World</a> in New Westminster is for kids 1 to 10.'),
    ('Where can kids see Santa for free this weekend?',
     'At the <a href="https://shipyardschristmasmarket.com/" rel="noopener">Shipyards Christmas Market</a> in North Vancouver: free photos with no booking on Saturday and Sunday, 12 to 3 p.m. and 5 to 8 p.m. '
     'At Glow in Langley, Santa visits are by donation with your ticket.'),
    ('What else is on for Christmas in Vancouver?',
     'Our <a href="/news/christmas-markets-vancouver-2026-lower-mainland-guide/">Christmas markets and lights guide</a> covers the whole season, and '
     '<a href="/news/outdoor-activities-for-kids-vancouver/">where to take kids outdoors</a> has parks and walks for any weekend.'),
]
