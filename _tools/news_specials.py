"""Special data articles, Dec 19, 2026 (Search Console driven). Tables come from our own FSA data and the
kindergarten dates in schools_page.REG, so they refresh when the data does."""
import html
import school_stats as ST
import school_areas as AR

WOLFE = ('https://commons.wikimedia.org/wiki/Special:FilePath/General_Wolfe_Elementary_School_Vancouver_1.jpg?width=1600',
         'General Wolfe Elementary School, a red-brick 1910 school building in Vancouver',
         'Photo: <a href="https://commons.wikimedia.org/wiki/File:General_Wolfe_Elementary_School_Vancouver_1.jpg" rel="noopener">kennethaw88</a>, '
         '<a href="https://creativecommons.org/licenses/by/4.0/" rel="noopener">CC BY 4.0</a>, via Wikimedia Commons')
PLAY = ('https://commons.wikimedia.org/wiki/Special:FilePath/Calgary_Science_School_playground_1.jpg?width=1200',
        'An empty wooden school playground in a snowy field, with evergreen trees behind it',
        'Photo: <a href="https://commons.wikimedia.org/wiki/File:Calgary_Science_School_playground_1.jpg" rel="noopener">Thivierr</a>, '
        '<a href="https://creativecommons.org/licenses/by-sa/3.0/" rel="noopener license">CC BY-SA 3.0</a>, via Wikimedia Commons (a school playground, for illustration)')
FSA_SRC = ('B.C. Ministry of Education and Child Care: Foundation Skills Assessment (FSA) open data', 'https://catalogue.data.gov.bc.ca/dataset/bc-schools-foundation-skills-assessment-fsa-')
ITEMS = []

# ---------- 1. Best school districts in B.C. ----------
_dh, _db = ST.district_table()
_dr = ST.districts()
_top = _dr[:5]
_n = len(_dr)
_metro = [r for r in _dr if f'{r["dn"]:03d}' in AR.GRAD]
_g = lambda r: AR.GRAD[f'{r["dn"]:03d}']
_metro_rows = [[html.escape(r["name"]), f'{r["avg"]:+.0f}'.replace('-', '\u2212'), f'{r["hi"] * 100:.0f}%', f'{_g(r)}%'] for r in _metro]
ITEMS.append({
 'slug': 'best-school-districts-bc-2026-ranked-fsa',
 'topic': 'Schools and child care',
 'title': 'Best school districts in B.C. for 2026-27, ranked',
 'summary': f'Which B.C. school districts score highest on the Grade 4 and 7 reading and math tests? {_n} districts ranked from three years of FSA results, with the top public school in each.',
 'date': '2026-12-19', 'date_label': 'December 19, 2026', 'read': '5 min read', 'published': '2026-12-19T14:30:00-07:00',
 'updated': '2026-12-24T18:10:00-07:00', 'updated_label': 'December 24, 2026',
 'image': WOLFE[0], 'image_alt': WOLFE[1], 'credit': WOLFE[2],
 'blocks': [
  ('p', 'If you are choosing where to live with young kids, the school district matters as much as the school. We took the provincial reading and math test results (the FSA, written by '
        'every Grade 4 and 7 student in B.C. in the fall) for every public elementary school, averaged them by district over the last three years, and ranked '
        f'{_n} districts. The top five are {", ".join(html.escape(r["name"]) for r in _top[:4])} and {html.escape(_top[4]["name"])}.'),
  ('h', 'The ranking'),
  ('p', '<strong>Points vs B.C. average</strong> is how far the district\'s public schools score above or below the provincial average across the four tests (Grade 4 and 7 reading and '
        'math), weighted by how many students wrote them. <strong>Schools rated 7+</strong> is the share of the district\'s ranked public schools with a rating of 7 or more out of 10 on our '
        '<a href="/schools/">school rankings</a>. Click any school to see its full page.'),
  ('table', _dh, _db, f'B.C. school districts ranked by FSA results, {ST.META["rankyears"][0]} to {ST.META["rankyears"][-1]} (public schools only; districts with at least 8 ranked public elementary schools)'),
  ('h', 'What stands out'),
  ('p', f'• <strong>{html.escape(_top[0]["name"])} is far ahead.</strong> Every one of its ranked public elementary schools is rated 7 or more, and the district averages {_top[0]["avg"]:+.0f} points against B.C.<br>'
        '• <strong>Metro Vancouver dominates the top.</strong> Five of the top six districts are in Metro Vancouver, which also has the most schools on the list.<br>'
        '• <strong>A district average hides big gaps.</strong> Even districts in the bottom half have strong schools: the "Top public school" column shows the best one in each.'),
  ('h', 'Metro Vancouver: test scores and graduation tell different stories'),
  ('p', 'Elementary test scores are one way to judge a district. Another is how many students finish high school. The province tracks the share who graduate within six years of starting Grade 8. '
        'Side by side, the order changes.'),
  ('img', '/images/schools/metro-vancouver-school-districts-tests-and-graduation.jpg', 'Chart of 11 Metro Vancouver school districts comparing elementary test scores with the share of students who graduate within six years', (1200, 1240)),
  ('table', ['School district', 'Points vs B.C. average', 'Schools rated 7+', 'Graduate within 6 years'], _metro_rows, 'Metro Vancouver school districts: elementary test scores, 2023-24 to 2025-26, and six-year completion rates, 2024/25'),
  ('p', 'West Vancouver, Richmond and North Vancouver are strong on both. The surprise is further down the list. Delta graduates 98% of its students, and Coquitlam, Langley and Maple Ridge-Pitt Meadows 97%, '
        'all ahead of Burnaby (95%) and Vancouver (93%), which score higher in elementary school. Across B.C., the middle half of districts falls between 82% and 95%. If your kids will be in one district from kindergarten to '
        'Grade 12, look at both numbers.'),
  ('h', 'From a district to an address'),
  ('p', 'A district is a big place, so the next step is an area and then a school. We compared <a href="/blog/best-areas-to-live-metro-vancouver-elementary-schools/">20 areas of Metro Vancouver by school scores and home prices</a>, and '
        '<a href="/blog/best-vancouver-neighbourhoods-elementary-schools/">all 22 Vancouver neighbourhoods</a>, including where kindergarten fills up. If you already have an address in mind, '
        '<a href="/schools/#tool">type it into our school search</a>.'),
  ('h', 'How we worked it out'),
  ('p', 'We used the Ministry of Education and Child Care\'s open FSA data for the last three school years, public elementary schools only. Schools with very few students tested are '
        'left out, as are online schools, and districts need at least 8 ranked public elementary schools to be listed. Independent schools are on each city page instead. '
        'Test scores reflect many things beyond teaching, including family income and how many students are learning English, so treat this as one input, not a verdict on a district. '
        'Graduation figures are the six-year completion rate for B.C. residents in 2024/25, from each district\'s page on the province\'s Student Success site, checked December 24, 2026.'),
  ('think', 'If you are deciding where to live, look at the district first and the school second. A strong district gives you more good options if catchments change. '
            'Then look up your own catchment school, because that is where your child will most likely go.'),
  ('faq', [
    ('What is the best school district in B.C.?', f'By three years of FSA results for public elementary schools, {_top[0]["name"]} (SD{_top[0]["dn"]}) ranks first, followed by {_top[1]["name"]} and {_top[2]["name"]}.'),
    ('What is the best school district in Metro Vancouver?', f'{_top[0]["name"]}, then {_top[1]["name"]}, {_top[2]["name"]} and {_top[3]["name"]} on our ranking.'),
    ('Which Metro Vancouver school district has the highest graduation rate?', 'West Vancouver, at 100% within six years in 2024/25, then Richmond at 99%, and North Vancouver and Delta at 98%.'),
    ('How do you rank school districts?', 'We average every public elementary school\'s Grade 4 and 7 FSA reading and math results over the last three years, weighted by students tested, and compare that with the B.C. average.'),
    ('Does this include private schools?', 'No. Districts run public schools, so this ranking uses public schools only. Private (independent) schools are ranked on each city page.'),
    ('Where can I find my catchment school?', 'Search your address on our school rankings page. In Surrey and Vancouver it shows your catchment school on a map; elsewhere it links to the district\'s own lookup.')]),
  ('ask', 'Moving districts?', 'Tell me which areas you are weighing and I will look at the schools there for you.')],
 'sources': [FSA_SRC, ('B.C. Ministry of Education and Child Care: completion rates by district (Student Success)', 'https://studentsuccess.gov.bc.ca/school-district/045/report/completion-rates'),
             ('Nurtured by Aanchal: B.C. elementary school rankings', 'https://nurturedbyaanchal.com/schools/')]})

# ---------- 2. Most improved schools ----------
_ih, _ib, _f, _l, _tot = ST.improved_table(20)
_imp, _, _, _ = ST.improved(20)
_cities = {}
for r in _imp:
    _cities[r["s"]["c"]] = _cities.get(r["s"]["c"], 0) + 1
_tc = max(_cities.items(), key=lambda x: x[1])
ITEMS.append({
 'slug': 'most-improved-elementary-schools-bc-fsa',
 'topic': 'Schools and child care',
 'title': 'Most improved elementary schools in B.C.: biggest FSA gains since 2021',
 'summary': f'The 20 B.C. elementary schools that climbed the most on the Grade 4 and 7 FSA reading and math tests, from 2021-22 to 2025-26. {_tc[0]} has {_tc[1]} of them.',
 'date': '2026-12-19', 'date_label': 'December 19, 2026', 'read': '4 min read', 'published': '2026-12-19T14:20:00-07:00',
 'image': PLAY[0], 'image_alt': PLAY[1], 'credit': PLAY[2],
 'blocks': [
  ('p', 'Rankings usually celebrate the schools that are already on top. This list is about the ones that are climbing. We compared every B.C. elementary school\'s rating on the '
        f'provincial reading and math tests (FSA) in {ST.yl(_f)} and {ST.yl(ST.META["years"][1])} with its rating in {ST.yl(ST.META["years"][-2])} and {ST.yl(_l)}, across {_tot:,} schools with results in all five years.'),
  ('p', f'The biggest climber is {ST.link(_imp[0]["s"])} in {html.escape(_imp[0]["s"]["c"])}, up from {_imp[0]["a"]:.1f} to {_imp[0]["b"]:.1f} out of 10. '
        f'{html.escape(_tc[0])} stands out: {_tc[1]} of the 20 most improved schools are there.'),
  ('h', 'The 20 most improved schools'),
  ('table', _ih, _ib, 'Change in rating out of 10, average of the first two years vs the last two years (source: B.C. FSA open data; our ratings compare each school with every B.C. school that year)'),
  ('h', 'How to read this'),
  ('p', 'We average two years at each end so one unusual class doesn\'t make a school look like it jumped. Schools with very few students tested are left out. A rating of 5 is the '
        'middle of B.C.; a school going from 2 to 6 has moved from the bottom fifth to above the middle. FSA results are one snapshot of reading and math, so visit, ask about programs and talk to parents too.'),
  ('think', 'A school that is climbing is often a school with a principal and staff who are trying new things. If one of these is your catchment school, that is good news, and worth asking them about.'),
  ('faq', [
    ('Which B.C. elementary school improved the most?', f'{_imp[0]["s"]["n"]} in {_imp[0]["s"]["c"]}, up {_imp[0]["d"]:.1f} points on our 10-point rating between {ST.yl(_f)} to {ST.yl(ST.META["years"][1])} and {ST.yl(ST.META["years"][-2])} to {ST.yl(_l)}.'),
    ('Which B.C. city has the most improved schools?', f'{_tc[0]}, with {_tc[1]} of the 20 most improved elementary schools.'),
    ('How is improvement measured?', 'We compare each school\'s average rating in the first two years with its average in the last two, using provincial Grade 4 and 7 FSA reading and math results.'),
    ('Where can I see a school\'s full results?', 'Every school links to its own page with its yearly chart, test scores and nearby schools.')]),
  ('ask', 'Is your school on the list?', 'Tell me what changed there, and I may share it with other parents.')],
 'sources': [FSA_SRC, ('Nurtured by Aanchal: B.C. elementary school rankings', 'https://nurturedbyaanchal.com/schools/')]})

# ---------- 3. Kindergarten registration 2027, all of B.C. ----------
try:
    import schools_page as _SP
    _reg = sorted(_SP.REG.items(), key=lambda kv: kv[1][0])
except Exception:
    _reg = []
_rows = [[f'{html.escape(name)} (SD{dn})', "<br>".join(lines)] for dn, (name, lines) in _reg]
ITEMS.append({
 'slug': 'kindergarten-registration-2027-bc-dates-by-school-district',
 'title': f'Kindergarten registration 2027 in B.C.: dates for {len(_rows)} school districts',
 'summary': f'Kindergarten registration dates for September 2027 in {len(_rows)} B.C. school districts, from Vancouver and Surrey to Kamloops, Kelowna, Victoria and Prince George.',
 'date': '2026-12-19', 'date_label': 'December 19, 2026', 'read': '6 min read', 'published': '2026-12-19T14:10:00-07:00',
 'image': PLAY[0], 'image_alt': PLAY[1], 'credit': PLAY[2],
 'blocks': [
  ('p', 'If your child was born in 2022, they can start kindergarten in September 2027. Every B.C. school district sets its own registration dates, and several open in January, '
        'so now is the time to check yours. Here are the dates for ' + str(len(_rows)) + ' districts, each straight from the district\'s own website (checked December 12 to 17, 2026).'),
  ('p', 'Update, December 22, 2026: every B.C. school district now has its own page in our <a href="/schools/kindergarten-registration/">kindergarten registration hub</a>, with dates, documents, catchment rules and French immersion lotteries, kept up to date as districts post new dates. This story is the December 19 snapshot.'),
  ('h', 'Registration dates by district'),
  ('table', ['District', 'Key dates for 2027-28'], _rows, 'Kindergarten 2027-28 registration dates by B.C. school district (sources: each district\'s website, linked in the table)'),
  ('h', 'Before you register'),
  ('p', '• <strong>Find your catchment school first.</strong> Most districts give priority to children who live in the catchment. Search your address on our '
        '<a href="/schools/#tool">school rankings page</a>.<br>'
        '• <strong>Choice programs often open earlier.</strong> French immersion and other choice programs frequently have their own, earlier window, and some use a lottery.<br>'
        '• <strong>Have your documents ready.</strong> Districts ask for proof of your child\'s age and your address, among others. Check your district\'s list before your appointment.<br>'
        '• <strong>Metro Vancouver?</strong> Our <a href="/news/kindergarten-registration-2027-metro-vancouver-dates-by-district/">Metro Vancouver kindergarten guide</a> has more detail on each district.'),
  ('think', 'Put your district\'s opening date in your calendar today, especially if you want French immersion or another choice program, since those windows can be short. If your district is not listed here yet, '
            'tell me and I will add it.'),
  ('faq', [
    ('When is kindergarten registration for 2027 in B.C.?', 'It depends on the district. Several districts open in early January 2027, others in late January or February. See the table for your district.'),
    ('What age does my child need to be for kindergarten in September 2027?', 'Children born in 2022 can start kindergarten in September 2027 in B.C.'),
    ('Is French immersion registration earlier?', 'Often, yes. Many districts run French immersion and other choice program registration before regular kindergarten registration, and some use a random draw.'),
    ('Do I register at my catchment school?', 'In most districts, yes, or online through the district. Check your district\'s page in the table.')]),
  ('ask', 'Is your district missing?', 'Tell me where you live and I will look up the dates.')],
 'sources': [('Each school district\'s kindergarten registration page (linked in the table)', 'https://nurturedbyaanchal.com/schools/')]})

# ---------- 4. CCB payment dates 2027 ----------
_ccb = ['January 20', 'February 19', 'March 19', 'April 20', 'May 20', 'June 18', 'July 20', 'August 20', 'September 20', 'October 20', 'November 19', 'December 13']
_dow = __import__('datetime')
_months = {m: i for i, m in enumerate(['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'], 1)}
_ccb_rows = [[d + ', 2027', _dow.date(2027, _months[d.split()[0]], int(d.split()[1])).strftime('%A')] for d in _ccb]
ITEMS.append({
 'slug': 'canada-child-benefit-payment-dates-2027-bc',
 'title': 'Canada Child Benefit payment dates 2027 (and the B.C. Family Benefit)',
 'summary': 'All 12 Canada Child Benefit payment dates for 2027, from January 20 to December 13. B.C. families get the B.C. Family Benefit in the same payment. Plus 2027 grocery benefit dates.',
 'date': '2026-12-19', 'date_label': 'December 19, 2026', 'read': '3 min read', 'published': '2026-12-19T14:00:00-07:00',
 'image': PLAY[0], 'image_alt': PLAY[1], 'credit': PLAY[2],
 'blocks': [
  ('p', 'The first Canada Child Benefit (CCB) payment of 2027 lands on Wednesday, January 20. Here is every CCB date for the year, from the Government of Canada\'s '
        '<a href="https://www.canada.ca/en/services/benefits/calendar.html" rel="noopener">benefits payment calendar</a>, so you can plan your family budget.'),
  ('h', 'CCB payment dates 2027'),
  ('table', ['Payment date', 'Day'], _ccb_rows, 'Canada Child Benefit payment dates 2027 (source: Government of Canada benefits payment calendar, checked December 19, 2026)'),
  ('p', 'The December payment comes early in the month, on December 13, ahead of the holidays.'),
  ('h', 'The B.C. Family Benefit comes in the same deposit'),
  ('p', 'B.C. families don\'t get a separate payment for the <a href="https://www2.gov.bc.ca/gov/content/family-social-supports/affordability/family-benefit" rel="noopener">B.C. Family Benefit</a>. '
        'The province says it is paid as a combined payment with the CCB, so it arrives on the dates above. From July 2026 to June 2027, the maximum is $1,750 a year for the first child, '
        '$1,100 for the second and $900 for each additional child, for families with an adjusted net income under $30,176, with smaller amounts at higher incomes.'),
  ('h', 'Canada Groceries and Essentials Benefit dates 2027'),
  ('p', 'The quarterly benefit that replaced the GST/HST credit pays on January 5, April 5, July 5 and October 5, 2027, according to the same federal calendar.'),
  ('h', 'Amounts change in July'),
  ('p', 'CCB amounts are recalculated every July. Payments from January to June 2027 are based on your 2025 tax return, and from July 2027 on your 2026 return, so file your 2026 taxes on time '
        'to avoid a gap. Earlier this month we covered the <a href="/news/canada-child-benefit-december-11-2026-payment-early/">December 2026 CCB payment</a>.'),
  ('think', 'Save these dates in your family calendar now. It makes it easier to plan daycare payments and the bigger kid expenses around the month.'),
  ('faq', [
    ('When is the first CCB payment in 2027?', 'Wednesday, January 20, 2027.'),
    ('What are the CCB payment dates for 2027?', ', '.join(_ccb) + ', 2027.'),
    ('When is the December 2027 CCB payment?', 'Monday, December 13, 2027.'),
    ('Is the B.C. Family Benefit paid separately?', 'No. The Province of B.C. says it is paid together with the Canada Child Benefit, in the same monthly payment.'),
    ('When is the Canada Groceries and Essentials Benefit paid in 2027?', 'January 5, April 5, July 5 and October 5, 2027.')]),
  ('ask', 'Questions about benefits?', 'Tell me what you want to understand and I will look it up for a future post.')],
 'sources': [('Government of Canada: Benefits payment dates calendar', 'https://www.canada.ca/en/services/benefits/calendar.html'),
             ('Province of B.C.: B.C. Family Benefit', 'https://www2.gov.bc.ca/gov/content/family-social-supports/affordability/family-benefit'),
             ('CRA: Canada child benefit payment dates', 'https://www.canada.ca/en/revenue-agency/services/child-family-benefits/canada-child-benefit-overview/canada-child-benefit-payment-dates.html')]})
