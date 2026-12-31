# Weekly guide: "Things to do in Vancouver this weekend" for Fri Jan 1 (New Year's Day) to Sun Jan 3, 2027.
# Drafted by the Content Bot 2026-12-31 from guide_template.py. Rechecked item by item on Dec 31, 2026.
# Glow Langley has no card: its site showed our browser a robot check on Dec 31.
C = 'https://commons.wikimedia.org/wiki/Special:FilePath/'
def src(url, who, page):  # organizer's / venue's own photo, hotlinked
    return (url, f'Photo: <a href="{page}" rel="noopener">{who}</a>')
def cm(file, author, lic, licurl, w=900):  # Wikimedia Commons
    f = file.replace(' ', '_')
    return (C + f + f'?width={w}',
            f'Photo: <a href="https://commons.wikimedia.org/wiki/File:{f}" rel="noopener">{author}</a>, <a href="{licurl}" rel="noopener license">{lic}</a>, via Wikimedia Commons')
BY2, BYSA2, BYSA4, CC0 = ('https://creativecommons.org/licenses/by/2.0', 'https://creativecommons.org/licenses/by-sa/2.0',
                          'https://creativecommons.org/licenses/by-sa/4.0', 'https://creativecommons.org/publicdomain/zero/1.0/')

SCHEMA = 'Event'

LABELS = {
    'kicker': 'This weekend &middot; Jan 1 to 3 &middot; Metro Vancouver',
    'picks_h': 'My top 5 for families',
    'more': 'Hours, details and toddler tips',
    'kids': 'With little ones:',
    'note_h': 'Ending this weekend:',
    'tips_h': 'Tips for New Year\'s weekend with toddlers',
    'faq_h': 'Questions parents ask',
    'ask_h': 'What are you doing this weekend?',
    'ask_p': "Tell me the spot I missed and I'll add the best ones next week.",
    'fine': "Prices are before tax and fees unless noted, checked on organizers' sites on December 31, 2026. Holiday hours change, so check the page before you go.",
}

P_VDF = cm('Festival of Lights (16076424882).jpg', 'Mike from Vancouver', 'CC BY-SA 2.0', BYSA2)
HERO = P_VDF

INTRO = ("Looking for things to do in Vancouver this weekend with kids? Here are 10 family-friendly picks for New Year's Day, Friday, January 1, "
         "to Sunday, January 3, 2027: Polar Bear Swims on Friday, the last nights of VanDusen and Burnaby Village Museum's Festive Village, "
         "free skating, a robot animal exhibit at Science World and a by-donation art day for kids, with hours, prices and the official link for each. "
         "Some holiday light shows end this weekend, so we say which day is the last. Everything was checked on December 31, almost all of it on the organizers' and cities' own pages.")

PICKS = [
    ('polar', 'Free to swim or watch, with a family area on the beach at English Bay.'),
    ('vdf', 'The last three nights: it closes for the season on Sunday, January 3.'),
    ('bvm', 'Free entry to a lit-up heritage village, open on New Year\'s Day too.'),
    ('surrey', 'Free skating under a tent, noon to 9 p.m. on Saturday and Sunday.'),
    ('sw', 'Indoors and warm, with eight giant robot animals to explore.'),
]

SECTIONS = [('nyd', 'New Year\'s Day, Friday, January 1'), ('lights', 'Last chance for holiday lights'), ('day', 'Daytime outings')]

EVENTS = [
    dict(id='polar', sec='nyd', name='Polar Bear Swim at English Bay, or the Deep Cove Penguin Plunge', city='Vancouver and North Vancouver', dates='Fri Jan 1: English Bay 11:30 a.m. to 4 p.m., swim at 2:30 p.m.; Deep Cove plunge at 2 p.m.',
         badge='Free', price='Free to swim and to watch; Deep Cove takes donations for Royal Canadian Marine Search and Rescue Station 2',
         why="Vancouver's 107th Polar Bear Swim, with music, a costume contest at 1:20 p.m. and warming tents, or the Penguin Plunge with bonfires in Deep Cove.",
         kids='The City says children must swim with an adult and stay in the water less than 15 minutes. There is a family area on the beach, and Deep Cove\'s 2 p.m. plunge can suit an earlier nap.',
         url='/news/polar-bear-swim-2027-vancouver-english-bay-deep-cove-delta-kids/', cta='See the swim details',
         photo=cm('Polar Bear Swim 2023 (52600980956).jpg', 'GoToVan', 'CC BY 2.0', BY2),
         more='English Bay Beach, Vancouver. Roads around the beach close 11 a.m. to 5 p.m., and the City suggests parking in Stanley Park; the 23 bus stops by the beach. '
              'Free New Year\'s transit ends at 5 a.m. on January 1, so bring a fare. Deep Cove\'s Penguin Plunge is at Panorama Park, 12:30 to 3 p.m., with costume judging at 1:30 p.m. '
              'Our <a href="/news/polar-bear-swim-2027-vancouver-english-bay-deep-cove-delta-kids/">Polar Bear Swim story</a> has the safety rules and the Delta swim. The photo shows the main stage at the 2023 swim.'),
    dict(id='surrey', sec='nyd', name='Skating at Surrey Civic Plaza', city='Surrey', dates='Fri Jan 1, 1 to 4 p.m.; Sat Jan 2 and Sun Jan 3, noon to 9 p.m.',
         badge='Free', price='Free public skating; skate rental $5 a pair, helmets free',
         why='Free outdoor skating under a lit tent beside Surrey City Hall, open for a few hours on New Year\'s Day and all afternoon and evening on the weekend.',
         kids='Helmets are required for kids 12 and under, and they are free to borrow. Rentals are paid by debit or credit card only.',
         url='https://www.surrey.ca/plazaskating', cta='Event info',
         photo=src('https://www.surrey.ca/sites/default/files/styles/16x9_1920w/public/2025-12/chill-on-the-ice-skating-civic-plaza.jpg?h=fcffdde7&itok=QhDDui_x',
                   'City of Surrey', 'https://www.surrey.ca/plazaskating'),
         more='Surrey Civic Plaza, 13450 104 Ave. On New Year\'s Day the tent opens at noon; on January 2 and 3 it opens at 11 a.m. '
              'Rentals are $5 a pair for each time slot. The season runs until February 15. More in our <a href="/news/surrey-civic-plaza-free-outdoor-skating-2026/">Civic Plaza skating guide</a>.'),
    dict(id='robson', sec='nyd', name='Robson Square ice rink', city='Vancouver', dates='Daily, 9 a.m. to 9 p.m., weather permitting',
         badge='Free', price='Free with your own skates; rentals $5 with a helmet',
         why="Vancouver's covered outdoor rink downtown, beside the Art Gallery, open every day until the end of February.",
         kids='Helmets are mandatory for kids 12 and under, and free with a rental. The rink is covered, so a drizzly day still works.',
         url='https://www.robsonsquare.com/', cta='Event info',
         photo=cm('Robson Square Ice Rink (15899473047).jpg', 'Mike from Vancouver', 'CC BY-SA 2.0', BYSA2),
         more='800 Robson St, Vancouver. The rink\'s page lists 9 a.m. to 9 p.m. on New Year\'s Day and every other day this weekend. Skate rental ends 30 minutes before closing. The season runs until February 28, 2027, and warm weather can close the ice without notice. '
              'Our <a href="/news/robson-square-ice-rink-free-skating-2026/">Robson Square rink guide</a> has rental and helmet details.'),

    dict(id='vdf', sec='lights', name='VanDusen Festival of Lights', city='Vancouver', dates='Fri Jan 1 to Sun Jan 3, 4 to 10 p.m. (last weekend)',
         badge='$$', price='Adult $29, youth (13 to 18) $19, child (5 to 12) $12, 4 and under free',
         why='Over a million lights across VanDusen Botanical Garden. Sunday, January 3, is the last night of the season.',
         kids='Kids 4 and under are free but still need a reserved ticket. Strollers and wagons are welcome.',
         url='https://vancouver.ca/parks-recreation-culture/festival-of-lights.aspx', cta='Get tickets',
         photo=P_VDF,
         more='VanDusen Botanical Garden, 5251 Oak St. Timed entry, booked online in advance; last entry 9 p.m. GST and fees extra. '
              'The City says sunset comes about an hour later than in past years, because B.C. now stays on Pacific Time all year, so an early entry may start in daylight. '
              'Parking in the garden lot off West 37th Avenue is free but limited. The 17 Oak bus stops nearby, or it is about a 15-minute walk from Oakridge Canada Line station.'),
    dict(id='bvm', sec='lights', name='Festive Village, Burnaby Village Museum', city='Burnaby', dates='Fri Jan 1 to Sun Jan 3, 2 to 9 p.m. (last weekend)',
         badge='Free', price='Free entry; carousel $2.86 plus tax a ride',
         why='A 1920s heritage village lit up for the holidays, with its vintage carousel running, open on New Year\'s Day.',
         kids='Go at 2 p.m. to ride the carousel in daylight and stay for the lights after dark. Paths between the buildings are paved. Strollers are allowed, and the City asks you to park them outside the exhibits.',
         url='https://www.burnabyvillagemuseum.ca/EN/main/what-s-on/festive-village.html', cta='Plan your visit',
         photo=cm('And theyre off! (7492800662).jpg', 'Kenny Louie', 'CC BY 2.0', BY2),
         more='6501 Deer Lake Ave, Burnaby. Open daily 2 to 9 p.m. until Sunday, January 3, the last day. Last admission 30 minutes before closing. '
              'The museum says entry may be limited when it is very busy.'),
    dict(id='cap', sec='lights', name='Canyon Lights, Capilano Suspension Bridge', city='North Vancouver', dates='Daily, 11 a.m. to 10 p.m., until Jan 10',
         badge='$$$', price='Included with park admission, 5 and under free; see the tickets page for the day\'s price',
         why='The suspension bridge, Treetops Adventure and the canyon rainforest lit up, running one more week after this weekend.',
         kids='Arrive an hour or so before dark to see the park in daylight and then lit. Strollers are not allowed on the bridge, Treetops Adventure or Cliffwalk, so bring a carrier; there is a stroller parking area. None of the three is wheelchair accessible.',
         url='https://www.capbridge.com/explore/canyon-lights/', cta='Get tickets',
         photo=cm('Canyon Lights 2012 @ Capilano Suspension Bridge (8256200861).jpg', 'GoToVan', 'CC BY 2.0', BY2),
         more='3735 Capilano Rd, North Vancouver. Last entry 9 p.m. B.C. Annual Passholders need to reserve a timed entry online, and spots are limited at peak times. '
              'The park runs a free shuttle from downtown on peak nights; check its shuttle schedule. Canyon Lights runs until January 10, 2027.'),
    dict(id='laf', sec='lights', name='Lights at Lafarge', city='Coquitlam', dates='Nightly, 4 to 11 p.m., until Feb 16',
         badge='Free', price='Free, no tickets',
         why='A lit loop around Lafarge Lake in Town Centre Park, free every night, and still on after the big light shows close.',
         kids='The path is flat and mostly paved, so bring the stroller.',
         url='https://www.coquitlam.ca/lights', cta='Plan your visit',
         photo=cm('Lights at Lafarge in Coquitlam, Canada.jpg', 'GoToVan', 'CC BY 2.0', BY2),
         more='Town Centre Park, Coquitlam. Parking is limited, so the City suggests the Lafarge Lake-Douglas SkyTrain station or the lots near City Hall.'),

    dict(id='sw', sec='day', name='The Robot Zoo at Science World', city='Vancouver', dates='Fri Jan 1, noon to 5 p.m.; Sat Jan 2 and Sun Jan 3, 10 a.m. to 5 p.m.',
         badge='$$', price='Science World admission: adult $39.45, youth (13 to 18) $31.95, child (3 to 12) $26.75, 2 and under free',
         why='Eight giant robot animals, from a swimming platypus to a jumping grasshopper, plus more than a dozen hands-on exhibits.',
         kids='Under-3s are free. Science World says the exhibit is designed for all ages, with quick hands-on games like Swat the Fly and a chameleon Tongue Gun.',
         url='https://www.scienceworld.ca/exhibition/robot-zoo/', cta='Get tickets',
         photo=src('https://www.scienceworld.ca/wp-content/uploads/2026/08/Robot-Zoo-platypus.png', 'Science World', 'https://www.scienceworld.ca/exhibition/robot-zoo/'),
         more='1455 Quebec St, Vancouver. The Robot Zoo runs until April 4, 2027. Science World <a href="https://www.scienceworld.ca/visit-us/hours/" rel="noopener">lists shorter hours</a> on New Year\'s Day, noon to 5 p.m. '
              'Doors close 15 minutes before closing time. The Dome Theatre is closed for now, and the outdoor science park is shut until spring.'),
    dict(id='poly', sec='day', name='Kids First at The Polygon Gallery', city='North Vancouver', dates='Sat Jan 2 and Sun Jan 3, from 10 a.m.',
         badge='$', price='By donation: suggested $10 a child or $20 a family; free for members',
         why='A drop-in art-making day for families, held on the first Saturday and Sunday of each month at the waterfront gallery.',
         kids='Projects are aimed at ages 5 to 12, and every child needs an adult with them. Walk-ins are welcome all day, but the gallery asks you to RSVP.',
         url='https://thepolygon.ca/event/kids-first/', cta='RSVP',
         photo=cm('The Polygon Gallery.jpg', 'The Polygon Gallery, uploaded by Chellspecker', 'CC BY-SA 4.0', BYSA4),
         more='101 Carrie Cates Court, North Vancouver, at the foot of Lonsdale by the SeaBus. The gallery\'s page lists the event from 10 a.m. on January 2 to 3 p.m. on January 3. The photo is from 2016.'),
    dict(id='chip', sec='day', name='Christmas tree chipping events', city='Port Coquitlam, Port Moody, Richmond, New Westminster, North Shore', dates='Sat Jan 2 and Sun Jan 3, times vary',
         badge='Free', price='By donation; Port Coquitlam asks for at least $10, Port Moody at least $5',
         why='Local firefighters, Scouts and service clubs chip real trees for charity, so the tree goes before school starts.',
         kids='Bring cash for the donation, and take the lights, tinsel and stand off the tree first.',
         url='/news/christmas-tree-recycling-2027-metro-vancouver-chipping-pickup-dates/', cta='See every site',
         photo=cm('Christmas tree recycling.jpg', 'Ruff tuff cream puff', 'CC0', CC0),
         more='Port Coquitlam: Fire Hall No. 1, 1725 Broadway St., 9 a.m. to 4 p.m. Port Moody: Inlet Centre Fire Hall, 150 Newport Dr., 10 a.m. to 4 p.m. '
              'Richmond: Garry Point Park parking lot, 9 a.m. to 4 p.m. New Westminster: outside City Hall, 511 Royal Ave., 10 a.m. to 2 p.m. Coquitlam has one on Saturday only, at the Canadian Tire lot, 1200 Seguin Dr., 9 a.m. to 3 p.m. '
              'Vancouver\'s chipping is the next weekend, January 9 and 10. Dates from our <a href="/news/christmas-tree-recycling-2027-metro-vancouver-chipping-pickup-dates/">tree recycling guide</a>, rechecked December 31 on city pages and the Recycling Council of B.C.\'s list. '
              'The photo shows a drop-off pile in San Diego, not a local event.'),
]

# id -> (ISO start, ISO end, venue name)
EVENT_LD = {
    'polar': ('2027-01-01T11:30:00-07:00', '2027-01-01T16:00:00-07:00', 'English Bay Beach, Vancouver'),
    'surrey': ('2026-11-26', '2027-02-15', 'Surrey Civic Plaza, Surrey'),
    'robson': ('2026-11-30', '2027-02-28', 'Robson Square, Vancouver'),
    'vdf': ('2026-11-27', '2027-01-03', 'VanDusen Botanical Garden, Vancouver'),
    'bvm': ('2026-11-25', '2027-01-03', 'Burnaby Village Museum, Burnaby'),
    'cap': ('2026-11-20', '2027-01-10', 'Capilano Suspension Bridge Park, North Vancouver'),
    'laf': ('2026-11-27', '2027-02-16', 'Town Centre Park, Coquitlam'),
    'sw': ('2026-10-09', '2027-04-04', 'Science World, Vancouver'),
    'poly': ('2027-01-02T10:00:00-07:00', '2027-01-03T15:00:00-07:00', 'The Polygon Gallery, North Vancouver'),
    'chip': ('2027-01-02T09:00:00-07:00', '2027-01-03T16:00:00-07:00', 'Sites across Metro Vancouver'),
}

NOT_THIS_YEAR = ("VanDusen Festival of Lights and Burnaby Village Museum's Festive Village close after Sunday, January 3. "
                 "Noel Surrey ended on December 29. Glow Langley is also in its last days, but its site stopped us with a robot check on December 31, so look up its hours and prices at langley.glowgardens.com before you go.")
TIPS = [
    'On New Year\'s Day, buses, SkyTrain and SeaBus run a Sunday and holiday schedule, and the West Coast Express does not run, according to TransLink.',
    'Free New Year\'s transit ends at 5 a.m. on January 1, so bring a fare to the Polar Bear Swim.',
    'Book timed tickets for VanDusen before you go. Under-5s are free but still need a ticket.',
    'Most libraries are closed on New Year\'s Day. The first question below links to our full list of what is open.',
]
FAQ = [
    ('What is open on New Year\'s Day in Vancouver for families?',
     'The Polar Bear Swim at English Bay (11:30 a.m. to 4 p.m.), Burnaby Village Museum\'s Festive Village (2 to 9 p.m.), VanDusen Festival of Lights (4 to 10 p.m.), Science World (noon to 5 p.m.) and the skating rinks at Robson Square (9 a.m. to 9 p.m.) and Surrey Civic Plaza (1 to 4 p.m.) are all open on January 1. '
     'Our <a href="/news/whats-open-new-years-day-2027-metro-vancouver-malls-pools/">New Year\'s Day hours list</a> has pools, malls and what is closed.'),
    ('When does VanDusen Festival of Lights end?',
     'Sunday, January 3, 2027, according to the <a href="https://vancouver.ca/parks-recreation-culture/festival-of-lights.aspx" rel="noopener">City of Vancouver</a>. It is open 4 to 10 p.m., with last entry at 9 p.m.'),
    ('What free things can I do in Vancouver this weekend with kids?',
     'Watching or joining the Polar Bear Swim, Festive Village at Burnaby Village Museum, Lights at Lafarge, and skating at Robson Square (with your own skates) and Surrey Civic Plaza are all free. Kids First at The Polygon Gallery is by donation.'),
    ('Can kids do the Polar Bear Swim in Vancouver?',
     'Yes. The City of Vancouver says children must be with an adult, and it gives no minimum age. Our <a href="/news/polar-bear-swim-2027-vancouver-english-bay-deep-cove-delta-kids/">Polar Bear Swim story</a> has the safety rules.'),
    ('Where can I take a toddler if it rains this weekend?',
     'Science World is indoors, and under-3s are free. For running-around time, <a href="/news/obounce-indoor-playground-park-royal-west-vancouver/">O\'Bounce at Park Royal</a> and '
     '<a href="/blog/hana-baby-adventure-world-new-westminster-screen-free-play/">Hana Baby Adventure World</a> in New Westminster are indoor play spaces; check their holiday hours first.'),
]
