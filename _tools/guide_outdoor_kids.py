# Evergreen guide: "Where to take kids outdoors in Vancouver and the Lower Mainland" (slug outdoor-activities-for-kids-vancouver).
# Drafted by the Content Bot 2026-12-01; photos added and checked by Ray the same day. Refresh by season.
C = 'https://commons.wikimedia.org/wiki/Special:FilePath/'
def src(url, who, page):
    return (url, f'Photo: <a href="{page}" rel="noopener">{who}</a>')
def ig(post, handle):
    return ('ig:' + post, f'Photo: <a href="{post}" rel="noopener">@{handle} on Instagram</a>')
LIC = {'CC BY 2.0': 'https://creativecommons.org/licenses/by/2.0', 'CC BY 3.0': 'https://creativecommons.org/licenses/by/3.0',
       'CC BY 4.0': 'https://creativecommons.org/licenses/by/4.0', 'CC BY-SA 2.0': 'https://creativecommons.org/licenses/by-sa/2.0',
       'CC BY-SA 3.0': 'https://creativecommons.org/licenses/by-sa/3.0', 'CC BY-SA 4.0': 'https://creativecommons.org/licenses/by-sa/4.0',
       'CC0': 'https://creativecommons.org/publicdomain/zero/1.0'}
def cm(file, author, lic):
    f = file.replace(' ', '_')
    return (C + f + '?width=900',
            f'Photo: <a href="https://commons.wikimedia.org/wiki/File:{f}" rel="noopener">{author}</a>, <a href="{LIC[lic]}" rel="noopener license">{lic}</a>, via Wikimedia Commons')

SCHEMA = 'TouristAttraction'

LABELS = {
    'kicker': 'Year-round &middot; Metro Vancouver',
    'picks_h': 'My top 5 for families',
    'more': 'Hours, details and toddler tips',
    'kids': 'With little ones:',
    'note_h': 'Seasonal closures:',
    'tips_h': 'Tips for going outdoors with toddlers',
    'faq_h': 'Questions parents ask',
    'ask_h': 'Where does your family go?',
    'ask_p': "Tell me the park, beach or trail your kids ask for, and I'll add the best ones.",
    'fine': "Prices and hours were taken from each park's or attraction's official page and listed as of {date}. Seasonal hours, closures and repairs change, so check the official page before you go.",
}

HERO = (cm('Lynn Canyon Park Suspension Bridge 2016.jpg', 'kallerna', 'CC BY-SA 4.0')[0].replace('width=900','width=1600'), cm('Lynn Canyon Park Suspension Bridge 2016.jpg', 'kallerna', 'CC BY-SA 4.0')[1])
P_STANLEY = cm('Vancouver BC Stanley Park Sea Wall at Second Beach June 2015.jpg', 'Accuruss', 'CC BY-SA 4.0')

INTRO = ("Where do Vancouver moms take their kids outside? Here are 13 easy, toddler-friendly parks, nature walks, beaches and farms "
         "across Metro Vancouver and the Lower Mainland, with address, hours, price and a toddler tip for each. "
         "It's December, so it gets dark early and some washrooms close for the season; winter notes are included where the official page gives them.")

PICKS = [
    ('stanley', 'Flat seawall for the stroller, a playground with a vintage fire engine, and washrooms at Second Beach all year.'),
    ('terra', 'A 10 m tree house and a meadow maze, and it is free.'),
    ('lafarge', 'Free parking, a flat loop around the lake and a playground, right by the SkyTrain.'),
    ('maple', 'A small working farm for little ones, open Tuesday to Sunday in December.'),
    ('lynn', 'A free suspension bridge over a forested canyon.'),
]

SECTIONS = [('play', 'Parks and playgrounds'), ('walks', 'Easy nature walks'), ('water', 'Beaches and waterfront'), ('farms', 'Farms and animals')]

EVENTS = [
    dict(id='stanley', sec='play', name='Stanley Park: Second Beach and Ceperley playground', city='Vancouver',
         dates='Park open year-round', badge='Free', price='Free (pay parking in the park)',
         why='A playground with a vintage fire engine to climb, next to Second Beach and the flat, stroller-friendly seawall.',
         kids='In winter the Ceperley washrooms are closed; use the Second Beach washrooms, which stay open year-round.',
         url='https://vancouver.ca/parks-recreation-culture/stanley-park-playgrounds.aspx', cta='Plan your visit',
         photo=P_STANLEY,
         more='Second Beach area, Stanley Park, Vancouver. The seawall is flat and paved, so it works for strollers and balance bikes.'),
    dict(id='terra', sec='play', name='Terra Nova Adventure Play Environment', city='Richmond',
         dates='Open daylight hours', badge='Free', price='Free',
         why='A 10 m tree house, rope bridges and a meadow maze make this a full morning out for climbers.',
         kids='The ziplines are for ages 8 and up and are currently closed for repairs, so plan on the tree house and maze instead.',
         url='https://www.richmond.ca/parks-recreation/parks/parksearch/park.aspx?ID=116', cta='Plan your visit',
         photo=cm('Terra-Nova-log-pile.jpg', 'Lindsay Follet', 'CC BY 4.0'),
         more='2340 River Road, Richmond. No dogs in Terra Nova Rural Park.'),
    dict(id='lafarge', sec='play', name='Town Centre Park and Lafarge Lake', city='Coquitlam',
         dates='Park open year-round', badge='Free', price='Free, with free parking',
         why='A flat loop trail around the lake, a playground and free parking, a short walk from the SkyTrain.',
         kids='Take the Millennium Line to Lafarge Lake-Douglas station and skip parking altogether. In winter the Lights at Lafarge display runs around the lake.',
         url='https://www.coquitlam.ca/589/Town-Centre-Park', cta='Plan your visit',
         photo=cm('Lafarge Lake in the fall.jpg', 'Rajivkozhikode', 'CC BY-SA 4.0'),
         more='Town Centre Park, Coquitlam. Lafarge Lake-Douglas SkyTrain station serves the park.'),
    dict(id='bear', sec='play', name='Bear Creek Park', city='Surrey',
         dates='Dawn to dusk', badge='Free', price='Free entry (miniature train is a separate ticket)',
         why='A big playground, gardens and a miniature train in one park, with a spray park rebuilt in 2026 for summer.',
         kids='Check the miniature train schedule on the official page before promising a ride; seasonal runs vary.',
         url='https://www.surrey.ca/parks-recreation/parks/bear-creek-park', cta='Plan your visit',
         photo=src('https://www.surrey.ca/sites/default/files/styles/16x9_1920w/public/2026-07/bear-creek-spray-park-4.jpg', 'City of Surrey', 'https://www.surrey.ca/parks-recreation/parks/bear-creek-park'),
         more='13750 88 Avenue, Surrey. Open dawn to dusk.'),
    dict(id='qe', sec='play', name='Queen Elizabeth Park', city='Vancouver',
         dates='Park open year-round', badge='Free', price='Free to walk the park and gardens',
         why='A landscaped quarry garden to wander, with a wheelchair-accessible path through the gardens.',
         kids='The marked accessible path through the gardens is the easiest route with a stroller.',
         url='https://vancouver.ca/parks-recreation-culture/queen-elizabeth-park.aspx', cta='Plan your visit',
         photo=cm('Main Quarry Garden - Queen Elizabeth Park - Vancouver, Canada - DSC07630.JPG', 'Daderot', 'CC0'),
         more='Cambie Street, Vancouver. The Bloedel Conservatory in the park is a separate paid attraction.'),
    dict(id='lynn', sec='walks', name='Lynn Canyon Park', city='North Vancouver',
         dates='Dawn to dusk', badge='Free', price='Free; Ecology Centre by donation ($2 suggested, $5 family)',
         why='Cross a free suspension bridge over the canyon, then warm up in the Ecology Centre.',
         kids='Washrooms are by the cafe. Dusk comes early in winter, so start before lunch. Hold hands on the bridge; it sways.',
         url='https://ecologycentre.ca/plan-your-visit', cta='Plan your visit',
         photo=cm('Lynn Canyon Park Suspension Bridge 2016.jpg', 'kallerna', 'CC BY-SA 4.0'),
         more='Lynn Canyon Park, 3663 Park Road, North Vancouver. Ecology Centre open weekends 12 to 4 from October to mid-April.'),
    dict(id='rice', sec='walks', name='Rice Lake loop, Lower Seymour Conservation Reserve', city='North Vancouver',
         dates='Hours: see the reserve page', badge='Free', price='Free',
         why='An easy 3 km loop around a calm forest lake, a good first forest walk for little legs.',
         kids='No dogs on the loop, which makes it relaxed for little walkers.',
         url='https://metrovancouver.org/services/water/lower-seymour-conservation-reserve', cta='Plan your visit',
         photo=cm('Rice Lake - panoramio (1).jpg', 'Jeff Hitchcock', 'CC BY 3.0'),
         more='Lower Seymour Conservation Reserve, North Vancouver. Loop is about 3 km.'),
    dict(id='burnaby', sec='walks', name='Burnaby Lake Regional Park and Piper Spit', city='Burnaby',
         dates='Park open year-round; Nature House closed for the season', badge='Free', price='Free',
         why='Level walking trails and the Piper Spit boardwalk, with a viewing tower and lots of ducks.',
         kids='The Nature House is closed for the season, so treat winter visits as a walk-and-look trip.',
         url='https://metrovancouver.org/services/regional-parks/park/burnaby-lake-regional-park', cta='Plan your visit',
         photo=cm('Burnaby Lake.JPG', 'Flying Penguin', 'CC BY-SA 3.0'),
         more='Nature House and Piper Spit: 4519 Piper Avenue, Burnaby (via Piper Ave off Winston Street).'),
    dict(id='spanish', sec='water', name='Spanish Banks', city='Vancouver',
         dates='Beach open year-round', badge='Free', price='Free',
         why='At low tide the sand flats stretch far out, perfect for puddles, shells and little explorers.',
         kids='Check the tide table and go near low tide; pack boots and a change of clothes.',
         url='https://vancouver.ca/parks-recreation-culture/spanish-bank-beach.aspx', cta='Plan your visit',
         photo=cm('Downtown Vancouver from Spanish Bank Beach October 2011.jpg', 'Steve from Austin, TX, USA', 'CC BY-SA 2.0'),
         more='NW Marine Drive, Vancouver.'),
    dict(id='whiterock', sec='water', name='White Rock Pier and Promenade', city='White Rock',
         dates='Open year-round', badge='Free', price='Free (pay parking)',
         why='A 470 m pier and 2.2 km flat promenade along the beach, easy with a stroller.',
         kids='No bikes or dogs on the pier, so toddlers can walk it freely.',
         url='https://whiterockcity.ca/401/Pier-Promenade', cta='Plan your visit',
         photo=cm('White Rock Pier, near Vancouver.jpg', 'Ken Eckert', 'CC BY-SA 4.0'),
         more='Marine Drive, White Rock. Pier 470 m; promenade 2.2 km. Pay parking along Marine Drive.'),
    dict(id='garry', sec='water', name='Garry Point Park', city='Richmond',
         dates='Park open year-round', badge='Free', price='Free',
         why='Wide open grass for kite flying, a beach and a playground, at the edge of Steveston village.',
         kids='Washrooms on site; bring a kite on a breezy day.',
         url='https://richmond.ca/parks-recreation/parks/parksearch/park.aspx?ID=17', cta='Plan your visit',
         photo=cm('Beach at Garry Point Park - panoramio.jpg', 'SpiderRider3', 'CC BY-SA 3.0'),
         more='12011 7th Avenue, Richmond (Steveston).'),
    dict(id='maple', sec='farms', name='Maplewood Farm', city='North Vancouver',
         dates='Nov 16 to Dec: Tue to Sun, 10 to 4 (closed Dec 25 and 26)', badge='$',
         price='Adult $10.95; child (19 months to 16) $6.50; 18 months and under free',
         why='A small farm in North Vancouver where toddlers can see farm animals up close.',
         kids='Outside bird seed is not allowed right now (avian flu precautions).',
         url='https://maplewoodfarm.bc.ca/hours-prices/', cta='Plan your visit',
         photo=src('https://maplewoodfarm.bc.ca/wp-content/uploads/Home-1-scaled.jpg', 'Maplewood Farm', 'https://maplewoodfarm.bc.ca/'),
         more='405 Seymour River Place, North Vancouver. Winter prices shown, tax included. Walk-ins welcome.'),
    dict(id='reifel', sec='farms', name='Reifel Bird Sanctuary', city='Delta',
         dates='9 to 4 (last entry 3); closed Mondays', badge='$',
         price='Adults $8; children 2 to 14 $6; seniors $6',
         why='A wetland sanctuary with easy trails and a viewing tower, a calm outing for bird-loving kids.',
         kids='Reservations are required for everyone, kids included. Outside bird seed is not allowed.',
         url='https://reifelbirdsanctuary.com/planning.html', cta='Book a visit',
         photo=cm('George C. Reifel Migratory Bird Sanctuary (4552677019).jpg', 'GoToVan', 'CC BY 2.0'),
         more='5191 Robertson Road, Delta (Westham Island).'),
]

EVENT_LD = {
    'stanley': (None, None, 'Second Beach, Stanley Park, Vancouver'), 'terra': (None, None, '2340 River Road, Richmond'),
    'lafarge': (None, None, 'Town Centre Park, Coquitlam'), 'bear': (None, None, '13750 88 Ave, Surrey'),
    'qe': (None, None, 'Cambie St, Vancouver'), 'lynn': (None, None, '3663 Park Rd, North Vancouver'),
    'rice': (None, None, 'Lower Seymour Conservation Reserve, North Vancouver'), 'burnaby': (None, None, '4519 Piper Ave, Burnaby'),
    'spanish': (None, None, 'NW Marine Dr, Vancouver'), 'whiterock': (None, None, 'Marine Dr, White Rock'),
    'garry': (None, None, '12011 7th Ave, Richmond'), 'maple': (None, None, '405 Seymour River Place, North Vancouver'),
    'reifel': (None, None, '5191 Robertson Rd, Delta'),
}

NOT_THIS_YEAR = ("Terra Nova's ziplines are closed for repairs; Stanley Park's Ceperley washrooms close in winter; "
                 "Burnaby Lake Nature House is closed for the season; Maplewood Farm is closed Dec 25 and 26.")

TIPS = [
    "It's dark by about 4:30 in December, so plan outdoor time for the morning or early afternoon.",
    'Some park washrooms close for the season; check the park page and know where the year-round ones are.',
    'Rain gear and a spare set of clothes in the car make a wet day still a good day.',
    'Flat loops (the seawall, Lafarge Lake, White Rock promenade) are the easiest with a stroller or balance bike.',
    'Book ahead where required: Reifel Bird Sanctuary needs a reservation for everyone.',
]

FAQ = [
    ('Where can I take my toddler outside in Vancouver in winter?',
     'Flat, paved spots work best when it is wet: the Stanley Park seawall near Second Beach (washrooms open year-round), Town Centre Park in Coquitlam and the White Rock promenade. Go before mid-afternoon, since it gets dark early.'),
    ('What is the best playground in Metro Vancouver?',
     'Terra Nova Adventure Play Environment in Richmond is one of the biggest, with a 10 m tree house and a meadow maze. Its ziplines (ages 8 and up) are currently closed for repairs, per the <a href="https://www.richmond.ca/parks-recreation/parks/parksearch/park.aspx?ID=116">City of Richmond</a>.'),
    ('Is Lynn Canyon suspension bridge free?',
     'Yes. The Lynn Canyon suspension bridge is free. The Ecology Centre asks for a donation ($2 suggested, $5 per family), per the <a href="https://ecologycentre.ca/plan-your-visit">Lynn Canyon Ecology Centre</a>.'),
    ('Do you need a reservation for Reifel Bird Sanctuary?',
     'Yes, reservations are required for everyone. It is open 9 to 4 (last entry 3) and closed Mondays, per the <a href="https://reifelbirdsanctuary.com/planning.html">sanctuary\'s planning page</a>.'),
]
