# Weekly guide: "Things to do in Vancouver this weekend" for Fri Dec 25 (Christmas Day) to Sun Dec 27, 2026.
# Drafted by the Content Bot 2026-12-24 from guide_template.py. Every item checked on its official page on Dec 23 or 24, 2026,
# except the Christmas Day pool hours, which come from our own pools story (checked on the city pages on Dec 21).
C = 'https://commons.wikimedia.org/wiki/Special:FilePath/'
def src(url, who, page):  # organizer's / venue's own photo, hotlinked
    return (url, f'Photo: <a href="{page}" rel="noopener">{who}</a>')
def cm(file, author, lic, licurl, w=900):  # Wikimedia Commons
    f = file.replace(' ', '_')
    return (C + f + f'?width={w}',
            f'Photo: <a href="https://commons.wikimedia.org/wiki/File:{f}" rel="noopener">{author}</a>, <a href="{licurl}" rel="noopener license">{lic}</a>, via Wikimedia Commons')
BY2, BYSA2, BYSA3 = 'https://creativecommons.org/licenses/by/2.0', 'https://creativecommons.org/licenses/by-sa/2.0', 'https://creativecommons.org/licenses/by-sa/3.0/'

SCHEMA = 'Event'

LABELS = {
    'kicker': 'This weekend &middot; Dec 25 to 27 &middot; Metro Vancouver',
    'picks_h': 'My top 5 for families',
    'more': 'Hours, details and toddler tips',
    'kids': 'With little ones:',
    'note_h': 'Closed on Christmas Day:',
    'tips_h': 'Tips for Christmas weekend with toddlers',
    'faq_h': 'Questions parents ask',
    'ask_h': 'What are you doing this weekend?',
    'ask_p': "Tell me the spot I missed that is open over the holidays and I'll add the best ones next week.",
    'fine': "Prices are before tax and fees unless noted, checked on organizers' sites on December 23 and 24, 2026. Holiday hours change, so check the page before you go.",
}

P_LAF = cm('Lights at Lafarge in Coquitlam, Canada.jpg', 'GoToVan', 'CC BY 2.0', BY2)
HERO = P_LAF

INTRO = ("Looking for things to do in Vancouver this weekend with kids, or something open on Christmas Day? Here are 10 family-friendly picks for "
         "Friday, December 25 to Sunday, December 27, 2026: free skating and free lights that are open on Christmas Day, pools with Christmas Day hours, "
         "then Boxing Day weekend light shows, a free heritage village and a magic show at Science World, with hours, prices and the official link for each. "
         "Most ticketed light shows are closed on December 25, so we say which day each one is open. Everything was checked on the organizers' own pages on December 23 and 24.")

PICKS = [
    ('laf', 'Free, open every night including Christmas, and flat enough for a stroller.'),
    ('robson', 'Free skating downtown on Christmas Day, noon to 5 p.m.'),
    ('noel', 'Kids 6 and under are free, and rides and Santa photos are included.'),
    ('bvm', 'Free entry to a lit-up heritage village, with a $2.86 carousel ride.'),
    ('sw', 'Indoors and warm on Sunday, with roaming magicians from noon.'),
]

SECTIONS = [('xmas', 'Open on Christmas Day'), ('lights', 'Light shows on Boxing Day weekend'), ('day', 'Daytime outings')]

EVENTS = [
    dict(id='robson', sec='xmas', name='Robson Square ice rink', city='Vancouver', dates='Fri Dec 25, noon to 5 p.m.; Sat and Sun, 9 a.m. to 9 p.m.',
         badge='Free', price='Free with your own skates; rentals $5 with a helmet',
         why="Vancouver's covered outdoor rink beside the Art Gallery, and one of the few things downtown that is open on Christmas Day.",
         kids='Rentals come with a helmet. Christmas Day hours are short, so go early in the afternoon if you want time to warm up with a hot chocolate from the concession.',
         url='https://news.gov.bc.ca/releases/2026CITZ0011-001154', cta='Event info',
         photo=cm('Robson Square Ice Rink (15899473047).jpg', 'Mike from Vancouver', 'CC BY-SA 2.0', BYSA2),
         more='800 Robson St, Vancouver. The Province says the rink is open 9 a.m. to 9 p.m. daily until February 28, 2027, weather permitting, with reduced hours of noon to 5 p.m. on Christmas Day. '
              'Our <a href="/news/robson-square-ice-rink-free-skating-2026/">Robson Square rink guide</a> has rental and helmet details.'),
    dict(id='surrey', sec='xmas', name='Skating at Surrey Civic Plaza', city='Surrey', dates='Fri Dec 25 and Sat Dec 26, 1 to 4 p.m.; Sun Dec 27, noon to 9 p.m.',
         badge='Free', price='Free public skating; skate rental $5 a pair, helmets free',
         why='Free outdoor skating under a lit tent beside Surrey City Hall, open for a few hours on Christmas Day and Boxing Day.',
         kids='Helmets are required for kids 12 and under, and they are free to borrow. Rentals take debit and credit only.',
         url='https://www.surrey.ca/plazaskating', cta='Event info',
         photo=src('https://www.surrey.ca/sites/default/files/styles/16x9_1920w/public/2025-12/chill-on-the-ice-skating-civic-plaza.jpg?h=fcffdde7&itok=QhDDui_x',
                   'City of Surrey', 'https://www.surrey.ca/plazaskating'),
         more='Surrey Civic Plaza, 13450 104 Ave. On the holiday days (Dec 24, 25, 26) the tent opens at noon and public skating runs 1 to 4 p.m. '
              'From December 19 to January 3 it is otherwise noon to 9 p.m. daily. More in our <a href="/news/surrey-civic-plaza-free-outdoor-skating-2026/">Civic Plaza skating guide</a>.'),
    dict(id='laf', sec='xmas', name='Lights at Lafarge', city='Coquitlam', dates='Nightly, until Feb 16',
         badge='Free', price='Free, no tickets',
         why='A lit loop around Lafarge Lake in Town Centre Park, free and open every night of the holidays.',
         kids='The path is flat and mostly paved, so bring the stroller. Rocky Point Ice Cream is parked by the lake every day if a treat helps the walk along.',
         url='https://www.coquitlam.ca/lights', cta='Plan your visit',
         photo=P_LAF,
         more='Town Centre Park, Coquitlam. Food vendors are in Parking Lot D, 4 to 10 p.m. Parking is limited and the gravel lot off Pipeline Road is closed for construction, '
              'so the City suggests the Lafarge Lake-Douglas SkyTrain station or the lots near City Hall.'),
    dict(id='swim', sec='xmas', name='Christmas Day swim or open gym', city='Vancouver and Richmond', dates='Fri Dec 25, late morning to 4 p.m.',
         badge='$', price='Regular drop-in rates; the Richmond open gym is free',
         why='Three Vancouver pools and Richmond\'s Minoru Centre open for a few hours on Christmas Day, and a Richmond community centre runs a free parent and tot gym.',
         kids='Pack the swim diaper and a snack: these are short holiday hours, so the change rooms fill up fast at opening.',
         url='/news/pools-rinks-open-christmas-new-years-metro-vancouver-2026/', cta='See all the hours',
         photo=cm('WCBlair-Pool.JPG', 'Themightyquill', 'CC BY-SA 3.0', BYSA3, 1200),
         more='<strong>Christmas Day hours:</strong> Hillcrest pool, Vancouver, 10 a.m. to 2 p.m.; Renfrew pool, 11 a.m. to 3 p.m.; Killarney pool, noon to 4 p.m.; Minoru Centre for Active Living, Richmond, noon to 4 p.m. '
              'Richmond\'s City Centre Community Centre is free from 10 a.m. to 3 p.m., with a Parent and Tot open gym 10:30 a.m. to 2:30 p.m. '
              'Hours from the city pages, checked December 21; our <a href="/news/pools-rinks-open-christmas-new-years-metro-vancouver-2026/">pools and rinks story</a> has Boxing Day and New Year\'s hours. '
              'The photo is W.C. Blair pool in Langley, not one of the pools listed.'),

    dict(id='vdf', sec='lights', name='VanDusen Festival of Lights', city='Vancouver', dates='Sat Dec 26 and Sun Dec 27, 4 to 10 p.m. (closed Dec 25)',
         badge='$$', price='Adult $29, youth (13 to 18) $19, child (5 to 12) $12, 4 and under free',
         why='Over a million lights across VanDusen Botanical Garden, back for its 42nd year.',
         kids='Kids 4 and under are free but still need a reserved ticket. Strollers and wagons are welcome, and one adult can supervise up to five children aged 0 to 4.',
         url='https://vancouver.ca/parks-recreation-culture/festival-of-lights.aspx', cta='Get tickets',
         photo=cm('Festival of Lights (16076424882).jpg', 'Mike from Vancouver', 'CC BY-SA 2.0', BYSA2),
         more='VanDusen Botanical Garden, 5251 Oak St; enter through the Visitor Centre. Timed half-hour entry, booked online in advance; last entry 9 p.m. GST and fees extra. '
              'Parking in the garden lot is free this season. Runs until January 3, 2027.'),
    dict(id='cap', sec='lights', name='Canyon Lights, Capilano Suspension Bridge', city='North Vancouver', dates='Sat Dec 26 and Sun Dec 27, 11 a.m. to 10 p.m. (closed Dec 25)',
         badge='$$$', price='Included with park admission; see the tickets page for the day\'s price',
         why='The suspension bridge, Treetops Adventure and the canyon rainforest lit up.',
         kids='Arrive an hour or so before dark to see the park in daylight and then lit. The bridge and Cliffwalk are not wheelchair accessible, so check stroller guidance before you go.',
         url='https://www.capbridge.com/explore/canyon-lights/', cta='Get tickets',
         photo=cm('Canyon Lights 2012 @ Capilano Suspension Bridge (8256200861).jpg', 'GoToVan', 'CC BY 2.0', BY2),
         more='3735 Capilano Rd, North Vancouver. Last entry 9 p.m. Visits are booked in one-hour arrival windows online, and B.C. Annual Passholders need to reserve too. '
              'The park runs a free shuttle from downtown on peak nights. Canyon Lights runs until January 10, 2027.'),
    dict(id='noel', sec='lights', name='Noel Surrey with Bright Nights', city='Cloverdale, Surrey', dates='Sat Dec 26 and Sun Dec 27, 3 to 9:30 p.m. (closed Dec 25)',
         badge='$$', price='Adult from $24, youth (7 to 18) from $18, 6 and under free',
         why='The Bright Nights light walk that used to be in Stanley Park, now with an indoor market, a Ferris wheel and rides at the Cloverdale Fairgrounds.',
         kids='Santa photos, face painting and unlimited Ferris wheel rides are included, and the ride-on reindeer is for ages 2 to 6. Parking is free.',
         url='https://noelfestival.admitone.com/', cta='Get tickets',
         photo=cm('Bright Nights at Stanley Park (6566085841).jpg', 'Ruth Hartnup', 'CC BY 2.0', BY2),
         more='Cloverdale Fairgrounds, 17905 62 Ave, Surrey. Prices vary by day; tax and service charges extra. The last night is Tuesday, December 29. '
              'The photo shows Bright Nights in Stanley Park in an earlier year. More on the <a href="http://www.noelfestival.com/" rel="noopener">Noel Surrey site</a>.'),
    dict(id='glow', sec='lights', name='Glow Christmas Treasures', city='Langley', dates='Sat Dec 26 only, 4 to 10 p.m. (closed Dec 25 and 27)',
         badge='$$', price='Adult $19.99, youth (4 to 15) $14.99, plus fees; 3 and under free',
         why='An underwater-themed light walk with a Crystal Palace, indoor play zones and food trucks.',
         kids='Kids 3 and under need no ticket. Glow is closed on both Christmas Day and Sunday, December 27, so Saturday is the only day this weekend.',
         url='https://langley.glowgardens.com/', cta='Get tickets',
         photo=src('https://langley.glowgardens.com/wp-content/uploads/2026/11/DSC00520_websize.jpg', 'Glow Langley', 'https://langley.glowgardens.com/'),
         more='6690 216 St, Langley. Fees: adult $4, youth $3.50. Family ticket (2 adults and 3 youth) $69.99 plus $9.50 fees. Glow\'s last day is January 2, 2027.'),

    dict(id='bvm', sec='day', name='Festive Village, Burnaby Village Museum', city='Burnaby', dates='Sat Dec 26 and Sun Dec 27, 2 to 9 p.m. (closed Dec 25)',
         badge='Free', price='Free entry; carousel $2.86 plus tax a ride',
         why='A 1920s heritage village lit up for the holidays, with its vintage carousel running.',
         kids='Go at 2 p.m. to ride the carousel in daylight and stay for the lights after about 4:30. Paths are paved and stroller-friendly.',
         url='https://www.burnabyvillagemuseum.ca/EN/main/what-s-on/heritage-christmas.html', cta='Plan your visit',
         photo=cm('And theyre off! (7492800662).jpg', 'Kenny Louie', 'CC BY 2.0', BY2),
         more='6501 Deer Lake Ave, Burnaby. Open daily 2 to 9 p.m. from December 16 to January 3, except December 24 and 25. Last admission 30 minutes before closing. '
              'The museum lists Father Christmas visits only until December 23.'),
    dict(id='sw', sec='day', name='Winter Magic at Science World', city='Vancouver', dates='Sun Dec 27, 10 a.m. to 5 p.m.; magic 12 to 3 p.m.',
         badge='$$', price='Adult $39.45, youth (13 to 18) $31.95, child (3 to 12) $26.75, under 3 free',
         why='Roaming magicians and stage shows from the Vancouver chapter of the Society of American Magicians, included with admission.',
         kids='Under-3s are free. The Science Theatre shows are at 12:20 and 2:20 p.m., so the earlier one fits before a nap.',
         url='https://www.scienceworld.ca/event/winter-magic/', cta='Get tickets',
         photo=src('https://www.scienceworld.ca/wp-content/uploads/2026/12/Magician-Chris-Yuill-performing-at-Science-World.jpg', 'Science World',
                   'https://www.scienceworld.ca/event/winter-magic/'),
         more='1455 Quebec St, Vancouver. Winter Magic runs December 27 to 30: Science Theatre at 12:20 and 2:20 p.m., Centre Stage at 3:20 p.m., and roaming magicians from noon to 3 p.m. '
              'Science World lists its hours as 10 a.m. to 5 p.m. daily; <a href="https://www.scienceworld.ca/your-visit/" rel="noopener">plan your visit</a>.'),
]

# id -> (ISO start, ISO end, venue name)
EVENT_LD = {
    'robson': ('2026-11-30', '2027-02-28', 'Robson Square, Vancouver'),
    'surrey': ('2026-11-26', '2027-02-15', 'Surrey Civic Plaza, Surrey'),
    'laf': ('2026-11-27', '2027-02-16', 'Town Centre Park, Coquitlam'),
    'swim': ('2026-12-25T10:00:00-07:00', '2026-12-25T16:00:00-07:00', 'Vancouver and Richmond pools'),
    'vdf': ('2026-11-27', '2027-01-03', 'VanDusen Botanical Garden, Vancouver'),
    'cap': ('2026-11-20', '2027-01-10', 'Capilano Suspension Bridge Park, North Vancouver'),
    'noel': ('2026-11-27', '2026-12-29', 'Cloverdale Fairgrounds, Surrey'),
    'glow': ('2026-11-19', '2027-01-02', 'Glow Langley, Langley'),
    'bvm': ('2026-11-25', '2027-01-03', 'Burnaby Village Museum, Burnaby'),
    'sw': ('2026-12-27T12:00:00-07:00', '2026-12-30T15:00:00-07:00', 'Science World, Vancouver'),
}

NOT_THIS_YEAR = ("VanDusen Festival of Lights, Canyon Lights, Noel Surrey, Glow Langley and Burnaby Village Museum are all closed on Friday, December 25. "
                 "Glow is also closed on Sunday, December 27. The Vancouver, Shipyards and Langley Christmas markets ended on Christmas Eve.")
TIPS = [
    'On Christmas Day, plan around short hours: Robson Square skates noon to 5 p.m., and Surrey Civic Plaza only 1 to 4 p.m.',
    'TransLink runs a Sunday and holiday schedule on Christmas Day, so check the trip planner before you leave.',
    'It gets dark around 4:20 p.m. this week, so a 4 p.m. light show can still be done before dinner and bedtime.',
    'Book timed tickets for VanDusen and Canyon Lights before you go. Under-5s at VanDusen are free but still need a ticket.',
]
FAQ = [
    ('What is open on Christmas Day in Vancouver for families?',
     'Robson Square ice rink (noon to 5 p.m.), Surrey Civic Plaza skating (1 to 4 p.m.) and Lights at Lafarge in Coquitlam are free and open on December 25. '
     'Hillcrest, Renfrew and Killarney pools in Vancouver and the Minoru Centre in Richmond have short Christmas Day hours; see our '
     '<a href="/news/pools-rinks-open-christmas-new-years-metro-vancouver-2026/">pools and rinks open on Christmas Day</a> list.'),
    ('Is VanDusen Festival of Lights open on Christmas Day?',
     'No. The <a href="https://vancouver.ca/parks-recreation-culture/festival-of-lights.aspx" rel="noopener">City of Vancouver</a> lists it as closed on December 25 and open 4 to 10 p.m. on December 26 and 27. '
     'Canyon Lights, Noel Surrey and Glow Langley are closed on Christmas Day too.'),
    ('What free things can I do in Vancouver this weekend with kids?',
     'Lights at Lafarge, skating at Robson Square with your own skates and at Surrey Civic Plaza, and Festive Village at Burnaby Village Museum (Saturday and Sunday, 2 to 9 p.m.) are all free.'),
    ('Where can I take a toddler if it rains this weekend?',
     'Science World is indoors and open Sunday with Winter Magic from noon. For running-around time, '
     '<a href="/news/obounce-indoor-playground-park-royal-west-vancouver/">O\'Bounce at Park Royal</a> and '
     '<a href="/blog/hana-baby-adventure-world-new-westminster-screen-free-play/">Hana Baby Adventure World</a> in New Westminster are indoor play spaces; check their holiday hours first.'),
    ('Are buses running on Christmas Day in Vancouver?',
     'Yes. Our <a href="/news/translink-holiday-service-christmas-new-years-eve-2026/">TransLink holiday schedule</a> story has the Christmas Eve, Christmas Day and New Year\'s Eve service and last trains.'),
]
