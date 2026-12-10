# Weekly guide: "Things to do in Vancouver this weekend" for Fri Dec 11 to Sun Dec 13, 2026.
# Drafted by the Content Bot 2026-12-10 from guide_template.py. Every item checked on its official page on Dec 10, 2026.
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
    'kicker': 'This weekend &middot; Dec 11 to 13 &middot; Metro Vancouver',
    'picks_h': 'My top 5 for families',
    'more': 'Hours, details and toddler tips',
    'kids': 'With little ones:',
    'note_h': 'Sold out or not listed:',
    'tips_h': 'Tips for a December weekend out with toddlers',
    'faq_h': 'Questions parents ask',
    'ask_h': 'What are you doing this weekend?',
    'ask_p': "Tell me the event or spot I missed and I'll add the best ones next week.",
    'fine': "Prices are before tax and fees unless noted, checked on organizers' sites on {date}. Plans change, so check the event's page before you go.",
}

P_RWB_HERO = src('https://balletbc.com/app/uploads/2026/05/2025-Nutcracker-Ottawa-RWB-Company-and-Anna-McCowan-Johnson-Aspirants-Photo-by-Jen-Derbach-98-scaled.jpg',
                 'Jen Derbach for Canada\'s Royal Winnipeg Ballet, via Ballet BC', 'https://balletbc.com/performance/nutcracker/')
HERO = P_RWB_HERO

INTRO = ("Looking for things to do in Vancouver this weekend with kids? Here are 10 family-friendly picks for Friday, December 11 to "
         "Sunday, December 13, 2026: a Nutcracker, a free toddler storytime, holiday markets, free outdoor fun and two light shows, "
         "with dates, prices and the official link for each. Everything was checked on the organizers' own pages on December 10.")

PICKS = [
    ('story', 'Free, one hour, made for little ones, and right by the SeaBus.'),
    ('dund', 'Free music and dancing by the water, and over 100 decorated trees to walk past.'),
    ('nwfm', 'Free kids crafts all weekend and 90+ local vendors, by donation.'),
    ('rwb', 'The last weekend of the only professional Nutcracker in Vancouver this year.'),
    ('laf', 'A free, flat, lit loop for strollers, right by the SkyTrain in Coquitlam.'),
]

SECTIONS = [('shows', 'Shows and storytime'), ('markets', 'Holiday markets'), ('free', 'Free outdoor fun'), ('lights', 'Light shows after dark')]

EVENTS = [
    dict(id='rwb', sec='shows', name="Nutcracker by Canada's Royal Winnipeg Ballet", city='Vancouver', dates='Fri Dec 11 to Sun Dec 13',
         badge='$$$', price='Prices vary by seat',
         why="Ballet BC brings the RWB's Nutcracker to the Queen Elizabeth Theatre, with Tchaikovsky's score and Clara's snowy adventure.",
         kids='Every audience member needs a ticket, babies included. The show runs 2 hours 4 minutes with one 20-minute intermission, so a matinee is the easier pick for little ones.',
         url='https://balletbc.com/performance/nutcracker/', cta='Get tickets',
         photo=src('https://balletbc.com/app/uploads/2026/05/2018-Nutcracker-RWB-Company-Photo-by-David-Cooper-0104-1-scaled.jpg',
                   "David Cooper for Canada's Royal Winnipeg Ballet, via Ballet BC", 'https://balletbc.com/performance/nutcracker/'),
         more='Fri Dec 11 at 6:30 p.m.; Sat Dec 12 at 1:30 and 6:30 p.m.; Sun Dec 13 at 1:30 and 6:30 p.m. Queen Elizabeth Theatre, 630 Hamilton St. '
              'Ballet BC says balletbc.com is the only authorized seller, so check the address bar before you pay.'),
    dict(id='story', sec='shows', name='Nutcracker Sweet Storytime at Lonsdale Quay', city='North Vancouver', dates='Sat Dec 12, 2 to 3 p.m.',
         badge='Free', price='Free',
         why='A free Sugarplum Fairy storytime for little ones in The Space Studios at The Quay, with the holiday artisan market downstairs.',
         kids='Lonsdale Quay is beside the SeaBus terminal, so you can skip parking and make the boat ride part of the outing.',
         url='https://lonsdalequay.com/events/', cta='Event info',
         photo=cm('Lonsdale Quay Market (22564162429).jpg', 'GoToVan', 'CC BY 2.0', BY2),
         more='Lonsdale Quay Market, 123 Carrie Cates Court, North Vancouver. The Made in the 604 Market artisan pop-up runs Fri to Sun, 11 a.m. to 7 p.m. '
              'Market level is open 9 a.m. to 7 p.m. daily.'),

    dict(id='make', sec='markets', name='Make It Vancouver', city='Vancouver', dates='Fri Dec 11 to Sun Dec 13',
         badge='$', price='$15 at the door, kids 12 and under free',
         why='250+ Canadian makers under one roof at the PNE Forum, with food trucks and festive entertainment.',
         kids='Indoors and warm. Online sales have ended, so pay at the door.',
         url='https://www.eventbrite.ca/e/make-it-show-tickets-2003467585480', cta='Event info',
         photo=src('https://makeitshow.ca/wp-content/uploads/2020/09/MakeIt_Holiday19_WEB-117.jpg', 'Make It', 'https://www.eventbrite.ca/e/make-it-show-tickets-2003467585480'),
         more='PNE Forum, 2901 E. Hastings St. Fri 11 a.m. to 9 p.m., Sat 10 a.m. to 6 p.m., Sun 11 a.m. to 5 p.m. This is the only Make It weekend this year.'),
    dict(id='nwfm', sec='markets', name='New West Farmers Market Holiday Market', city='New Westminster', dates='Sat Dec 12 and Sun Dec 13',
         badge='Free', price='By donation (suggested $5)',
         why='Over 90 local artisan and food vendors, food trucks and live music, outdoors in front of City Hall.',
         kids='Free kids crafts and activities at the Sprout Club tent all weekend. Rain or shine, so pack rain gear.',
         url='https://newwestfarmers.ca/holiday-market2026/', cta='Event info',
         photo=ig('https://www.instagram.com/p/DgYVA1Hy6FN/', 'newwestfarmers'),
         more='In front of New Westminster City Hall, 6th Street and Royal Avenue. 10 a.m. to 4 p.m. both days. Family-friendly, dog-friendly and accessible.'),
    dict(id='ship', sec='markets', name='Shipyards Christmas Market', city='North Vancouver', dates='Fri Dec 11 to Sun Dec 13',
         badge='Free', price='Free entry, free skating, free Santa photos',
         why='A free waterfront Christmas market two minutes from the SeaBus, with a free outdoor rink.',
         kids='Santa photos are free with no booking: Fri 4:30 to 8 p.m., Sat and Sun 12 to 3 p.m. and 5 to 8 p.m. Stroller parking at Santa.',
         url='https://shipyardschristmasmarket.com/', cta='Plan your visit',
         photo=src('https://shipyardschristmasmarket.com/wp-content/uploads/2026/10/Shipyards-Rainy-Christmas-Market-Lights.jpg', 'Shipyards Christmas Market', 'https://shipyardschristmasmarket.com/'),
         more='The Shipyards, North Vancouver. Fri and Sat 11 a.m. to 10 p.m., Sun 11 a.m. to 9 p.m. Skating 12 to 8 p.m.; bring skates or rent them at the Supply Shop (youth size 4 and up).'),
    dict(id='vcm', sec='markets', name='Vancouver Christmas Market', city='Vancouver', dates='Fri Dec 11 to Sun Dec 13',
         badge='$', price='Ticketed, kids 6 and under free',
         why='The big German-style market at Jack Poole Plaza on the downtown waterfront.',
         kids='Outdoors by the water. Daytime slots work best around toddler bedtimes.',
         url='https://tickets.vancouverchristmasmarket.com/', cta='Get tickets',
         photo=src('https://www.vancouverchristmasmarket.com/wp-content/uploads/2026/09/Christmas-Market-2025-706-web.jpg', 'Vancouver Christmas Market', 'https://www.vancouverchristmasmarket.com/'),
         more='Jack Poole Plaza, 1055 Canada Place. Fri and Sat 11:30 a.m. to 10 p.m., Sun 11:30 a.m. to 9:30 p.m. Prices depend on the day and time slot; see the ticket page.'),

    dict(id='dund', sec='free', name='Dundarave Festival: The World Christmas', city='West Vancouver', dates='Sat Dec 12, noon to dusk',
         badge='Free', price='Free',
         why="A free afternoon of music and dance at Dundarave Beach: pops band, Scottish country dancing, a Bollywood dance class, Afro reggae and mariachi.",
         kids='The 2 p.m. Bollywood dance class is an easy one to join with a toddler on your hip. Walk the decorated Forest of Miracles trees after.',
         url='https://www.dundaravefestival.ca/', cta='Event info',
         photo=src('https://static.wixstatic.com/media/6034b5_1bdb9d54647b44c58c22db3c7aaa8d98%7Emv2.webp/v1/fit/w_1200,h_800,al_c/6034b5_1bdb9d54647b44c58c22db3c7aaa8d98%7Emv2.webp',
                   'Dundarave Festival', 'https://www.dundaravefestival.ca/'),
         more='Dundarave Beach Park, 25th Street and Bellevue Avenue, West Vancouver. 12 p.m. West Van Adult Pops Band; 1 p.m. Scottish Country Dancing and Ceilidh; '
              '2 p.m. Bollywood Dance Class; 3 p.m. MIVULE Afro Reggae; 4 p.m. Mariachi Los Dorados.'),
    dict(id='robson', sec='free', name='Robson Square ice rink', city='Vancouver', dates='Daily, 9 a.m. to 9 p.m.',
         badge='Free', price='Free with your own skates; rentals $5 with a free helmet',
         why="Vancouver's covered outdoor rink beside the Art Gallery, free all season.",
         kids='Grown-ups who would rather walk than skate can rent ice cleats for $3. Rentals stop 30 minutes before closing.',
         url='/news/robson-square-ice-rink-free-skating-2026/', cta='Plan your visit',
         photo=cm('Robson Square Ice Rink (15899473047).jpg', 'Mike from Vancouver', 'CC BY-SA 2.0', BYSA2),
         more='800 Robson St, Vancouver. Open daily until February 28, 2027, weather permitting. Closure hotline 604-646-3554. '
              '<a href="https://www.robsonsquare.com/" rel="noopener">Robson Square website</a>.'),

    dict(id='laf', sec='lights', name='Lights at Lafarge', city='Coquitlam', dates='Nightly',
         badge='Free', price='Free, no tickets',
         why='A 1.6 km lit loop around Lafarge Lake in Town Centre Park.',
         kids='The trail is flat and mostly paved, so it works for strollers. The City suggests going outside 6 to 8 p.m. to avoid crowds.',
         url='https://www.coquitlam.ca/lights', cta='Plan your visit',
         photo=cm('Lights at Lafarge in Coquitlam, Canada.jpg', 'GoToVan', 'CC BY 2.0', BY2),
         more='Town Centre Park, Coquitlam. Runs nightly until February 16, 2027. Food vendors 4 to 10 p.m. Parking is limited: take the SkyTrain to '
              'Lafarge Lake-Douglas or use the City Hall lots off Burlington Drive.'),
    dict(id='vdf', sec='lights', name='VanDusen Festival of Lights', city='Vancouver', dates='Nightly, 4 to 10 p.m.',
         badge='$$', price='Adult $29, youth $19, child (5 to 12) $12, 4 and under free',
         why='Over a million lights at VanDusen Botanical Garden, with the Dancing Lights show on Livingstone Lake.',
         kids='Under-5s are free but still need a timed ticket, so book one for them too.',
         url='https://vancouver.ca/news-calendar/vandusen-festival-of-lights-returns-nov-2026.aspx', cta='Get tickets',
         photo=cm('Festival of Lights (16076424882).jpg', 'Mike from Vancouver', 'CC BY-SA 2.0', BYSA2),
         more='VanDusen Botanical Garden, 5251 Oak St. Final entry 8:30 to 9 p.m. GST and fees extra. Parking in the VanDusen lot is free this season, but spaces are limited.'),
]

# id -> (ISO start, ISO end, venue name)
EVENT_LD = {
    'rwb': ('2026-12-11', '2026-12-13', 'Queen Elizabeth Theatre, Vancouver'),
    'story': ('2026-12-12T14:00:00-08:00', '2026-12-12T15:00:00-08:00', 'Lonsdale Quay Market, North Vancouver'),
    'make': ('2026-12-10', '2026-12-13', 'PNE Forum, Vancouver'),
    'nwfm': ('2026-12-12', '2026-12-13', 'New Westminster City Hall, New Westminster'),
    'ship': ('2026-11-27', '2026-12-24', 'The Shipyards, North Vancouver'),
    'vcm': ('2026-11-16', '2026-12-24', 'Jack Poole Plaza, Vancouver'),
    'dund': ('2026-12-12T12:00:00-08:00', '2026-12-12T16:30:00-08:00', 'Dundarave Beach Park, West Vancouver'),
    'robson': ('2026-11-30', '2027-02-28', 'Robson Square, Vancouver'),
    'laf': ('2026-11-27', '2027-02-16', 'Town Centre Park, Coquitlam'),
    'vdf': ('2026-11-27', '2027-01-03', 'VanDusen Botanical Garden, Vancouver'),
}

NOT_THIS_YEAR = ("The Big Elf Run in Stanley Park (Sat Dec 12) is sold out and online registration has closed. "
                 "The Chinatown Holiday Market at the Dr. Sun Yat-Sen Classical Chinese Garden is also sold out.")
TIPS = [
    'Pair a SeaBus ride with Lonsdale Quay and the Shipyards on Saturday: the free storytime, Santa photos and skating are all a short walk apart.',
    'It gets dark around 4:15 p.m. this week, so light shows can start before dinner and bedtime.',
    'Pack rain gear for the outdoor markets: the New West market and the Dundarave Festival run rain or shine.',
    'For indoor shows, every child needs their own ticket, babies included, at the Queen Elizabeth Theatre.',
]
FAQ = [
    ('What free things can I do in Vancouver this weekend with kids?',
     'The Nutcracker Sweet Storytime at Lonsdale Quay (Sat 2 p.m.), the Dundarave Festival World Christmas (Sat noon to dusk), the Shipyards Christmas Market with free skating and Santa photos, '
     '<a href="/news/robson-square-ice-rink-free-skating-2026/">Robson Square ice rink</a> with your own skates and Lights at Lafarge are all free. The New West holiday market is by donation.'),
    ('Where can kids see Santa for free this weekend?',
     'At the <a href="https://shipyardschristmasmarket.com/" rel="noopener">Shipyards Christmas Market</a> in North Vancouver: free photos with no booking, Fri 4:30 to 8 p.m. and Sat and Sun 12 to 3 p.m. and 5 to 8 p.m.'),
    ('Is the Nutcracker OK for toddlers?',
     'It depends on your child. The Royal Winnipeg Ballet show runs 2 hours 4 minutes with one 20-minute intermission, and the Queen Elizabeth Theatre needs a ticket for every child, '
     'whatever their age (<a href="https://vancouvercivictheatres.com/events/royal-winnipeg-ballet-nutcracker-dec-9-13-2026/" rel="noopener">Vancouver Civic Theatres</a>). '
     'For a first taste, the free 1-hour Nutcracker storytime at Lonsdale Quay is easier.'),
    ('What else is on for Christmas in Vancouver this month?',
     'Our <a href="/news/christmas-markets-vancouver-2026-lower-mainland-guide/">Christmas markets and lights guide</a> covers the whole season, and '
     '<a href="/news/outdoor-activities-for-kids-vancouver/">where to take kids outdoors</a> has parks and walks for any weekend.'),
]
