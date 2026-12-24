"""School posts for the blog, from the searches parents use to find us (Claude, Dec 24, 2026, at Anuj's request).
Tables and most figures come from school_areas.py, so they refresh with the yearly FSA data. After a refresh, also run
school_post_images.py and read the sentences again. No first-person experience here: these are data posts, not Aanchal's stories."""
import html
import school_areas as A
import school_stats as ST

DATE, LABEL, TIME = "2026-12-24", "December 24, 2026", "2026-12-24T18:00:00-07:00"     # set to the real publish time
YRS = "2023-24 to 2025-26"
M = A.metro(); MD = dict(M); H = A.hoods(); HD = dict(H); NE = A.surrey_northeast()
NM = sum(r["n"] for _, r in M); NH = sum(r["n"] for _, r in H)
pts = lambda v: "about 0" if abs(v) < 0.5 else f"{v:+.0f}".replace("-", "\u2212")
usd = lambda v: f"${v:,.0f}" if v else "Not published"
L = ST.link
def sch(name, city=None):
    s = next(x for x in ST.D["schools"] if x["n"] == name and (not city or x["c"] == city)); return f'{L(s)} ({s["rt"]})'
def alink(k):
    return f'<a href="/schools/{A.CITY_PAGE.get(k, k.lower().replace(" ", "-"))}/">{html.escape(k)}</a>'
def cell(x, w):
    """Table cell that keeps whole words on a phone."""
    return f'<span style="display:inline-block;min-width:{w}px;overflow-wrap:normal">{x}</span>'
def hlink(k):
    return f'<a href="/schools/vancouver/{A.NB.slug(k)}/">{html.escape(k)}</a>'
tp = lambda k: usd(A.PRICES[k][0]); hp = lambda k: usd(A.PRICES[k][1])
GVR = '<a href="https://members.gvrealtors.ca/news/GVR-Stats-Package-November-2026.pdf" rel="noopener">Greater Vancouver REALTORS</a>'
FV = '<a href="https://www.fvreb.bc.ca/statistics/Package202611.pdf" rel="noopener">Fraser Valley Real Estate Board</a>'
VSBK = '<a href="https://media.vsb.bc.ca/media/Default/medialib/k-catchment-open-data-enrolment-march-16-2026.a0d28888236.pdf" rel="noopener">Vancouver School Board count</a>'
VSBR = '<a href="https://www.vsb.bc.ca/priority-kindergarten-registration" rel="noopener">Vancouver School Board</a>'
FSA = '<a href="https://catalogue.data.gov.bc.ca/dataset/bc-schools-foundation-skills-assessment-fsa-" rel="noopener">B.C. Ministry of Education and Child Care: Foundation Skills Assessment data</a>'
HP = '<a href="https://sciencedaily.com/releases/2010/01/100114143330.htm" rel="noopener">UBC study of 2,648 B.C. children</a>'
ITEMS = []

# ---------- 1. Best areas to live in Metro Vancouver ----------
ITEMS.append({
 "slug": "best-areas-to-live-metro-vancouver-elementary-schools", "topic": "vancouver-family-life",
 "title": "Best areas to live in Metro Vancouver for elementary schools",
 "summary": "Which Metro Vancouver areas have the strongest public elementary schools, what a typical home costs in each, and three areas where good scores cost less.",
 "short_answer": f'On public elementary test scores, West Vancouver comes first, then Vancouver\'s west side, Richmond and Burnaby North. If price matters, start with Burnaby North, Burnaby South and South Surrey. Scores there are above the B.C. average, and a typical townhouse was under $900,000 in {A.PRICE_MONTH}.',
 "date": DATE, "date_label": LABEL, "published": TIME, "read": "7 min read",
 "image": "/images/schools/metro-vancouver-elementary-schools-map.jpg", "site_link": ("Type your address and see your school", "/schools/"),
 "blocks": [
  ("p", f'In most of B.C., your home address decides which public school has to consider your child first. So choosing an area also means choosing a short list of schools. We took the provincial reading and math results for {NM} public elementary and middle schools in Metro Vancouver, grouped them by area, and put the price of a typical home beside each one.'),
  ("img", "/images/schools/metro-vancouver-elementary-schools-map.jpg", "Map of Metro Vancouver with one dot for each public elementary school. Dots for schools well above the B.C. average cluster in West Vancouver, Vancouver's west side and Richmond.", (1200, 1215)),
  ("h", "Every area, ranked by school scores"),
  ("p", f'The first number is how far the area\'s public schools score above or below the B.C. average on the Grade 4 and 7 tests, over three school years ({YRS}). A typical B.C. student scores around 470, so 40 points is a big gap. Next to it is what a typical home costs, then how many schools score at or above the average. On a phone, swipe the table sideways to see it all. Tap an area for all its schools, or a school for its own page.'),
  ("table", ["Area", "Points vs B.C.", "Typical townhouse", "Typical house", "Schools at or above average", "Highest rated (out of 10)"],
   [[cell(alink(k), 104), pts(r["avg"]), tp(k), hp(k), f'{r["ok"]} of {r["n"]}', cell(f'{L(r["best"])} ({r["best"]["rt"]})', 210)] for k, r in M],
   "Metro Vancouver areas ranked by public elementary school test scores, with benchmark home prices"),
  ("p", f'<small>Prices are benchmark prices for {A.PRICE_MONTH}, the estimated price of a typical home in that area, from {GVR} and the {FV}. The row for Surrey north of South Surrey uses the board\'s "Surrey" area; its "North Surrey" area was lower, at $677,500 for a townhouse. "At or above average" includes schools within 15 points of the B.C. average.</small>'),
  ("h", "Where good scores cost less"),
  ("img", "/images/schools/metro-vancouver-school-scores-vs-townhouse-price.jpg", "Chart of school scores against townhouse price by area. Burnaby North, Burnaby South and South Surrey sit above the B.C. average for scores with townhouses under $900,000.", (1200, 1130)),
  ("p", f'<strong>Burnaby North</strong> stands out. All {MD["Burnaby North"]["n"]} public schools we could rate score at or above the B.C. average, and a typical townhouse is {tp("Burnaby North")}. In Richmond, with somewhat higher scores, it is {tp("Richmond")}. On Vancouver\'s west side it is {tp("Vancouver, west side")}. Look at {sch("Ecole Seaforth Elementary")}, {sch("Aubrey Elementary")} and {sch("Brentwood Park Elementary")}.'),
  ("p", f'<strong>Burnaby South</strong> is close behind: {MD["Burnaby South"]["ok"]} of {MD["Burnaby South"]["n"]} schools at or above average, with a typical townhouse at {tp("Burnaby South")}. {sch("Suncrest Elementary")} and {sch("Clinton Elementary")} rate well, along with {sch("Brantford Elementary")}, which has French immersion.'),
  ("p", f'<strong>South Surrey and White Rock</strong> has the lowest townhouse price of the three, {tp("South Surrey and White Rock")}, and {MD["South Surrey and White Rock"]["ok"]} of {MD["South Surrey and White Rock"]["n"]} schools at or above average. The top names are {sch("Bayridge Elementary")}, {sch("Laronde Elementary")} and {sch("Chantrell Creek Elementary")}. Read the part about full schools below before you fall for a listing here.'),
  ("h", "What to know about each area"),
  ("p", f'<strong>West Vancouver.</strong> All {MD["West Vancouver"]["n"]} schools are above average, and it isn\'t close. Neither is the price: a typical house is {hp("West Vancouver")} and a typical apartment $1,191,100. The real estate board published no townhouse benchmark there.'),
  ("p", f'<strong>Vancouver.</strong> The city average hides two different pictures. All {MD["Vancouver, west side"]["n"]} west side schools are at or above the B.C. average, against {MD["Vancouver, east side"]["ok"]} of {MD["Vancouver, east side"]["n"]} on the east side, where scores change a lot from one school to the next. We broke it down in <a href="/blog/best-vancouver-neighbourhoods-elementary-schools/">Vancouver neighbourhoods for elementary schools</a>.'),
  ("p", f'<strong>Richmond.</strong> The most even of the large cities. All {MD["Richmond"]["n"]} schools are at or above average, so an address a few streets over is less of a gamble. {sch("Jessie Wowk Elementary")} is the highest rated.'),
  ("p", f'<strong>North Vancouver.</strong> {MD["North Vancouver"]["ok"]} of {MD["North Vancouver"]["n"]} schools are at or above average, led by {sch("Highlands Elementary")} and {sch("Upper Lynn Elementary")}. Of the areas with a published townhouse price, only Vancouver\'s west side costs more.'),
  ("p", f'<strong>New Westminster and the Tri-Cities.</strong> Scores sit around the B.C. average, with some strong schools among them: {sch("Aspenwood Elementary")} and {sch("Heritage Mountain Elementary")} in Port Moody, {sch("Riverview Park Elementary")} in Coquitlam, {sch("F W Howay Elementary")} in New Westminster.'),
  ("p", f'<strong>Surrey, beyond South Surrey.</strong> Most schools here are below the provincial average, with one clear exception. In postal codes that start with V4N (Fleetwood, Fraser Heights and nearby), {NE["ok"]} of {NE["n"]} schools are at or above it, including {sch("Fraser Wood Elementary")} and {sch("Walnut Road Elementary")}.'),
  ("p", f'<strong>Langley, Delta, Maple Ridge and Pitt Meadows.</strong> You get more home for the money, and average test scores are lower. The averages leave out some good options: Langley has {sch("Alex Hope Elementary")} and {sch("James Hill Elementary")}. These districts also do well later on. In Langley and Maple Ridge-Pitt Meadows 97% of students graduate within six years of starting Grade 8, and in Delta 98%, all ahead of Vancouver at 93%. The full comparison is in our <a href="/news/best-school-districts-bc-2026-ranked-fsa/">ranking of B.C. school districts</a>.'),
  ("h", "What these scores can't tell you"),
  ("p", f'A high score partly reflects how well off a neighbourhood is. A {HP} found that those who lived in poorer neighbourhoods in kindergarten had lower reading scores in Grade 7, even if they had moved by then. So a lower number doesn\'t mean weaker teaching, and a higher one doesn\'t promise your child will do better there.'),
  ("p", 'The tests also say nothing about class size, support for a child who needs extra help, or how a school feels at pickup. Our <a href="/schools/guides/how-to-tour-a-school/">school tour checklist</a> covers what to ask on a visit.'),
  ("p", 'Is it worth paying extra for a catchment? <a href="https://blogs.ubc.ca/johnries/files/2018/08/REST_a_00038.pdf" rel="noopener">Two UBC economists</a> studied what happened to home prices after Vancouver redrew its catchments in 2000-01. Once they accounted for how each neighbourhood was already moving, school quality made little difference to prices, except for the most expensive homes. The study is old and covers one city, but it is a reason not to stretch your budget for a line on a map.'),
  ("h", "Before you sign anything"),
  ("p", '• <strong>Check the exact address.</strong> Catchments cut through neighbourhoods, and two sides of a street can have different schools. In Vancouver and Surrey, <a href="/schools/#tool">type the address into our school search</a>. For other cities, our <a href="/schools/guides/catchment-and-cross-boundary/">catchment guide</a> links to each district\'s own lookup.<br>'
        '• <strong>Ask if the school is full.</strong> Living in the catchment gives you priority, not a guarantee. In March 2024, <a href="https://globalnews.ca/news/10370017/surrey-schools-close-in-catchment-students" rel="noopener">Global News reported</a> that Bayridge Elementary in South Surrey had closed to new students, even those in its catchment. Call the school and ask where things stand now.<br>'
        '• <strong>Look up the registration dates.</strong> For September 2027, Vancouver\'s priority window closes January 31, Surrey opens January 11, and Burnaby treats every February registration equally. Every district is in our <a href="/schools/kindergarten-registration/">kindergarten registration guide</a>.<br>'
        '• <strong>Check daycare too.</strong> Our <a href="/childcare/">daycare finder</a> shows licensed centres and $10 a day spots by city.'),
  ("faq", [
    ("Which area of Metro Vancouver has the best elementary schools?", f'On three years of provincial reading and math scores, West Vancouver, then Vancouver\'s west side, Richmond and Burnaby North.'),
    ("What is the most affordable area with good schools?", f'Of the areas scoring clearly above the B.C. average, South Surrey and White Rock had the lowest typical townhouse price in {A.PRICE_MONTH}, {tp("South Surrey and White Rock")}. Burnaby North, at {tp("Burnaby North")}, had higher scores.'),
    ("Does living in a catchment guarantee a spot?", "No. Children in the catchment get priority, but a school can be full. Some then place children at a nearby school."),
    ("Are private schools included?", "No. They don't use catchments, so your address doesn't decide who gets in. You can see how they compare on each city page."),
    ("Do these scores cover high schools?", "No. They are for elementary and middle schools that write the Grade 4 and Grade 7 tests.")]),
  ("h", "How we worked it out"),
  ("p", f'We used public schools where at least 20 students were expected to write the tests, and left out online and francophone schools. Each area\'s average is weighted by the number of students. West Vancouver doesn\'t include Bowen Island, which shares its school district. The ratings out of 10 compare each school with every school in B.C., and <a href="/schools/how-ratings-work/">this page shows the formula</a>. We split Burnaby, Surrey and Delta by postal code, and Vancouver by the city\'s neighbourhood boundaries. The real estate boards draw their own lines, so treat prices near an edge as a guide.'),
  ("p", f'Sources: {FSA}, {YRS} (Open Government Licence, B.C.); B.C. <a href="https://studentsuccess.gov.bc.ca/school-district/035/report/completion-rates" rel="noopener">six-year completion rates</a>, 2024/25; {GVR} and {FV}, {A.PRICE_MONTH}. Checked December 24, 2026. This is general information, not real estate or financial advice.'),
  ("ask", "Weighing two areas?", 'Put both addresses into the <a href="/schools/">school search</a> and compare what comes up. Then tell me which two you are stuck between.')]})

# ---------- 2. Vancouver neighbourhoods ----------
top7 = H[:7]; t7 = sum(n for _, r in top7 for _, n in r["placed"]); tot = sum(A.PLACED.values())
def pl(r):
    return "; ".join(f'{n} from {html.escape(s["n"].replace(" Community Elementary", "").replace(" Elementary", "").replace(" Community", ""))}' for s, n in sorted(r["placed"], key=lambda x: -x[1])) or "0"
ITEMS.append({
 "slug": "best-vancouver-neighbourhoods-elementary-schools", "topic": "vancouver-family-life",
 "title": "Best Vancouver neighbourhoods for elementary schools",
 "summary": "All 22 Vancouver neighbourhoods compared by public elementary school scores, and how many catchment children were sent to another school for kindergarten.",
 "short_answer": f'West Point Grey, Dunbar-Southlands, Oakridge, Shaughnessy and Kerrisdale have the highest public elementary scores in Vancouver. Further east, Riley Park and Mount Pleasant score above the B.C. average. For September 2026, {tot} children didn\'t get kindergarten at their catchment school, so check the school as well as the neighbourhood.',
 "date": DATE, "date_label": LABEL, "published": TIME.replace("18:00", "17:50"), "read": "6 min read",
 "image": "/images/schools/vancouver-neighbourhoods-elementary-scores-map.jpg", "site_link": ("Type your address and see your school", "/schools/"),
 "blocks": [
  ("p", f'Two things decide whether a Vancouver neighbourhood works for your child\'s school. One is how the schools do. The other is whether there is room when you register. We put both side by side for all 22 neighbourhoods, using provincial test results and the school board\'s own kindergarten count.'),
  ("img", "/images/schools/vancouver-neighbourhoods-elementary-scores-map.jpg", "Map of Vancouver's 22 neighbourhoods coloured by average public elementary school scores. West Point Grey, Dunbar-Southlands, Shaughnessy, Oakridge, Kerrisdale, Arbutus Ridge and South Cambie are well above the B.C. average.", (1200, 1250)),
  ("h", "All 22 neighbourhoods, side by side"),
  ("p", f'Points show how far the neighbourhood\'s public schools score above or below the B.C. average in Grade 4 and 7 reading and math ({YRS}). The next column is from a {VSBK}: children who applied for kindergarten at their catchment school and had been placed at another one, as of March 16, 2026. "6 from Lord Kitchener" means six children in that catchment didn\'t get in there.'),
  ("table", ["Neighbourhood", "Points vs B.C.", "Children placed at another school", "Schools at or above average", "Highest rated (out of 10)"],
   [[cell(hlink(k), 104), pts(r["avg"]), cell(pl(r), 130), f'{r["ok"]} of {r["n"]}', cell(f'{L(r["best"])} ({r["best"]["rt"]})', 210)] for k, r in H],
   "Vancouver neighbourhoods ranked by public elementary school test scores, with kindergarten placements"),
  ("p", '<small>Annexes are counted with their main school, as the board does. General Wolfe in Riley Park isn\'t on the board\'s list, so we can\'t say how its kindergarten filled. Seaside, in Coal Harbour, had 15 children placed elsewhere, the most of any school. It has no test results in our data yet, so it isn\'t in the table.</small>'),
  ("h", "The west side has the scores, and mostly had room"),
  ("p", f'The seven highest scoring neighbourhoods are {", ".join(k for k, _ in top7[:6])} and {top7[6][0]}. You might expect those to be the hardest to get into. In 2026 they weren\'t: only {t7} of the {tot} children placed elsewhere came from those seven.'),
  ("p", f'{sch("Queen Mary Elementary", "Vancouver")}, {sch("Shaughnessy Elementary")}, {sch("Sir William Osler Elementary")} and {sch("Carnarvon Community Elementary")} took every catchment child who applied. {sch("Lord Kitchener Elementary")} in Dunbar was the tightest. It had 20 spots, and 6 catchment children were placed elsewhere.'),
  ("p", f'The catch is the price. A typical west side townhouse was {tp("Vancouver, west side")} in {A.PRICE_MONTH}, against {tp("Vancouver, east side")} on the east side, according to {GVR}.'),
  ("h", "Strong schools further east"),
  ("p", f'<strong>Riley Park</strong> scores {pts(HD["Riley Park"]["avg"])}, with all three schools above average: {sch("David Livingstone Elementary")}, {sch("General Brock Elementary")} and {sch("General Wolfe Elementary")}. Brock has 20 catchment kindergarten spots, and 10 more children were placed elsewhere.'),
  ("p", f'<strong>Mount Pleasant</strong> has {sch("Simon Fraser Elementary")}, and it is hard to get into. The board lists it as full for 2026-27, and 12 catchment children were placed elsewhere.'),
  ("p", f'<strong>Renfrew-Collingwood</strong> is easy to overlook. All {HD["Renfrew-Collingwood"]["n"]} of its schools are at or above the B.C. average. {sch("Nootka Community Elementary")} and {sch("John Norquay Elementary")} lead, and both had room for every catchment child.'),
  ("p", f'<strong>Kensington-Cedar Cottage</strong> has {sch("Charles Dickens Elementary")} and {sch("Laura Secord Elementary")}. Dickens and its annex placed 13 children elsewhere. Secord placed none.'),
  ("p", f'<strong>Victoria-Fraserview</strong> is about average as a whole, but {sch("Waverley Elementary")} is well above that and took everyone who applied.'),
  ("h", "When you live in the catchment and still don't get in"),
  ("p", f'{len(A.PLACED)} of the {A.PLACED_ROWS} catchments on the board\'s list had more kindergarten applicants than spots for September 2026. The {VSBR} explains who goes first:'),
  ("p", '• Catchment children with a brother or sister already at the school are placed first.<br>• Everyone else in the catchment goes into a random draw for the spots left.<br>• Children who don\'t get one are waitlisted in draw order and placed at a nearby school with space.<br>• Register after January 31 and you go to the bottom of the waitlist.'),
  ("p", 'It doesn\'t matter whether you apply in November or on January 30, as long as the application is complete, with every document, by <strong>January 31, 2027</strong>. Our <a href="/schools/kindergarten-registration/vancouver-sd39/">Vancouver kindergarten page</a> lists what to bring.'),
  ("p", 'The board also names 14 elementary schools as full for 2026-27: Carr, Cavell, Crosstown, Elsie Roy, False Creek, Fraser, Jamieson, Maple Grove, Nelson, Norma Rose Point, Oppenheimer, Roberts, Seaside and Sexsmith. If you live outside one of those catchments, don\'t count on a transfer in. The list for September 2027 is set on January 31.'),
  ("h", "Read the scores with care"),
  ("p", f'Some neighbourhoods have only one or two public schools, so one strong or weak class moves the number. Test scores also reflect the lives families are living. A {HP} found that growing up in a poorer neighbourhood at kindergarten age was linked to lower reading scores in Grade 7. So a low number for Strathcona or Sunset isn\'t a verdict on the children or teachers there.'),
  ("p", 'Four schools aren\'t in the neighbourhood scores: L\'Ecole Bilingue, Jules Quesnel, Lord Tennyson and Tyee. They aren\'t on the board\'s list of catchment kindergarten spots, so moving nearby won\'t get you in. The first three teach French immersion, where <a href="/schools/guides/french-immersion-bc/">places go by draw</a>. Tyee is Montessori.'),
  ("h", "Find your own school"),
  ("p", 'Catchment lines don\'t follow neighbourhood lines, so a home near the edge of one neighbourhood can belong to a school in the next. <a href="/schools/#tool">Type your address into our school search</a> to see your catchment school and the ones around it, then confirm it with the <a href="https://www.vsb.bc.ca/your-school-catchment" rel="noopener">school board\'s lookup</a>. Looking beyond the city? See <a href="/blog/best-areas-to-live-metro-vancouver-elementary-schools/">the best areas in Metro Vancouver for elementary schools</a>.'),
  ("faq", [
    ("Which Vancouver neighbourhood has the best elementary schools?", f'On three years of provincial reading and math scores, West Point Grey has the highest average, followed by Dunbar-Southlands, Oakridge, Shaughnessy and Kerrisdale. West Point Grey\'s number rests on one catchment school, Queen Mary.'),
    ("Which east side neighbourhoods have good schools?", "Riley Park and Mount Pleasant score above the B.C. average. In Renfrew-Collingwood, all seven schools are at or above it."),
    ("Can my child be turned away from our catchment school in Vancouver?", f'Yes. For September 2026, {tot} children were placed at another school because their catchment school had more applicants than kindergarten spots.'),
    ("When is the kindergarten deadline in Vancouver for September 2027?", "January 31, 2027 for priority registration, with all documents in. Later applications go to the bottom of the waitlist."),
    ("Does applying early help?", "Not within the window. The board places siblings first, then draws at random among the other catchment children who applied by January 31.")]),
  ("h", "How we worked it out"),
  ("p", f'We used {NH} public schools where at least 20 students were expected to write the tests, placed each one in the City of Vancouver neighbourhood where it stands, and weighted the average by number of students. The two UBC schools are outside the city\'s neighbourhoods. "At or above average" includes schools within 15 points of the B.C. average. <a href="/schools/how-ratings-work/">How our ratings work</a> has the formula.'),
  ("p", f'Sources: {FSA}, {YRS} (Open Government Licence, B.C.); {VSBK}, March 16, 2026; {VSBR}, priority kindergarten registration; City of Vancouver local area boundaries (Open Government Licence, Vancouver). Checked December 24, 2026.'),
  ("ask", "Waiting on a kindergarten spot?", "Tell me which school you are hoping for, and what you asked them when you called.")]})
