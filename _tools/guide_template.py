# TEMPLATE for "guide" pages (card layout), modelled on the Christmas guide (xmas_guide.py), approved by Anuj 2026-11-30.
# How to make a new guide:
#   1. Copy this file to _tools/guide_<topic>_<yyyymmdd>.py (e.g. guide_weekend_20261203.py) and fill it in.
#   2. Add a story to NEWS in _tools/news.py with:  'layout': 'guide', 'guide': 'guide_weekend_20261203',
#      plus the normal fields (slug, title, summary, date, date_label, published, read, image, image_alt, credit, sources,
#      'blocks': [('faq', <module>.FAQ)]). image/credit = the module's HERO.
#   3. Build, run qa.py, check live on desktop and phone (see the rulebook section "Weekly guides").
# Nothing here is rendered; it is only the pattern to copy.

# ---- Photo helpers (real photos only, always credited) ----
C = 'https://commons.wikimedia.org/wiki/Special:FilePath/'
def src(url, who, page):  # organizer's / venue's own photo, hotlinked
    return (url, f'Photo: <a href="{page}" rel="noopener">{who}</a>')
def ig(post, handle):     # organizer's / venue's own Instagram post, embedded
    return ('ig:' + post, f'Photo: <a href="{post}" rel="noopener">@{handle} on Instagram</a>')
def cm(file, author, lic, licurl):  # Wikimedia Commons
    return (C + file.replace(' ', '_') + '?width=900',
            f'Photo: <a href="https://commons.wikimedia.org/wiki/File:{file.replace(" ", "_")}" rel="noopener">{author}</a>, <a href="{licurl}" rel="noopener license">{lic}</a>, via Wikimedia Commons')

# Schema type for each item: "Event" (needs EVENT_LD), "Restaurant", "TouristAttraction", "Movie", "LocalBusiness"
SCHEMA = 'Event'

# Wording that differs from the Christmas guide (any key left out keeps the Christmas wording; see GUIDE_LABELS in build.py)
LABELS = {
    'kicker': 'This weekend &middot; Metro Vancouver',
    'picks_h': 'My top 5 for families',
    'more': 'Hours, details and toddler tips',
    'kids': 'With little ones:',
    'note_h': 'Cancelled or changed:',
    'tips_h': 'Tips for going with toddlers',
    'faq_h': 'Questions parents ask',
    'ask_h': 'What are you doing this weekend?',
    'ask_p': "Tell me the event or spot I missed and I'll add the best ones.",
    'fine': "Prices are before tax and fees unless noted, checked on organizers' sites on {date}. Plans change, so check the event's page before you go.",
}

HERO = src('https://example.org/real-photo.jpg', 'Organizer', 'https://example.org/')  # real photo of the top item
INTRO = "One or two plain sentences: what this guide covers, for when, and that everything was checked on the official sites on <date>."

# (item id, one-line reason it made the top 5)
PICKS = [('a1', 'Why this is a top pick for families.')]

# (section id, section heading). 2-4 sections.
SECTIONS = [('sec1', 'Section heading')]

# One dict per item. 10-20 items. Every field is checked on the official site that day.
EVENTS = [
    dict(id='a1', sec='sec1', name='Name', city='City', dates='Dec 5 and 6',  # for places: 'Open daily' or hours summary
         badge='Free',            # 'Free', '$', '$$', '$$$'
         price='Free entry',      # real prices from the official page
         why='One sentence: what it is and why go.',
         kids='One practical tip for going with a toddler (optional; leave empty to hide).',
         url='https://official-site/tickets', cta='Get tickets',  # 'Get tickets', 'Book a table', 'Event info', 'Plan your visit'
         photo=src('https://official-site/photo.jpg', 'Organizer', 'https://official-site/'),
         more='Hours, address, parking/transit, booking notes. Plain HTML allowed.'),
]

# For SCHEMA = 'Event' only: id -> (ISO start, ISO end, venue name). The venue also shows on the card.
EVENT_LD = {'a1': ('2026-12-05', '2026-12-06', 'Venue name, City')}

NOT_THIS_YEAR = ''   # optional: cancelled/moved items; empty hides the box
TIPS = ['Short practical tip.']
FAQ = [('Real question people search?', 'Two or three sentence answer with a link to the source.')]
