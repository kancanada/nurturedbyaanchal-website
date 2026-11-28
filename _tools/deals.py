"""Brands I love page (/brands/). Rebuilt 2026-11-28 at Anuj's request (was the Deals page).

Only brands Aanchal has a real relationship with: brands she has been paid by, brands she
personally uses (confirmed in the Creator Profile), and brands where she has a live affiliate
code or link (from the Deals feed in "claude/Website Deals Page - Handoff.md").
Never list a brand she has only applied to. Never write a "why I love it" line that isn't true:
use only what she said in her own content or what Anuj/Aanchal confirmed. If there is no
confirmed reason yet, leave `why` empty and the card shows what the brand makes instead.

Fields: name, what they sell, why (her words, or ""), link, button label, tag, code (or "")
tag is one of: "I use it", "Paid partnership", "Affiliate"
"""
BRANDS = [
    {"name": "UPPAbaby", "what": "Strollers and car seats.",
     "why": "We used the Cruz V2 stroller and the Mesa infant car seat from the day our son was born, and we loved both.",
     "link": "https://uppababy.com/", "button": "Visit UPPAbaby", "tag": "I use it", "code": ""},
    {"name": "Avee Health", "what": "Same-day online doctor visits for people in B.C.",
     "why": "When my son and husband were sick, Avee got them seen by a doctor within hours, from home.",
     "link": "https://www.avee.health/", "button": "Visit Avee Health", "tag": "Paid partnership", "code": ""},
    {"name": "Sprout Moms", "what": "Sprouted ragi and date snacks for little kids.",
     "why": "I swapped packaged biscuits for their sprouted ragi bites, and my two-year-old actually eats them.",
     "link": "https://youtube.com/shorts/eVKeSiIo-pg", "button": "Watch my video", "tag": "Paid partnership", "code": ""},
    {"name": "Upyogaa", "what": "Magnesium supplements.",
     "why": "I picked their magnesium as a gift for my mom.",
     "link": "https://www.instagram.com/upyogaa_official/", "button": "Visit Upyogaa", "tag": "Paid partnership", "code": ""},
    {"name": "Epicure", "what": "Spice blends and seasonings for quick weeknight meals. Made in Victoria, B.C.",
     "why": "",
     "link": "https://epicure.com", "button": "Shop Epicure", "tag": "Affiliate", "code": "AANCHALBATHIJA"},
    {"name": "Loulou Lollipop", "what": "Muslin swaddles, bibs and toddler essentials. Made in Richmond, B.C.",
     "why": "",
     "link": "https://lcshop.co/D6Ik6F", "button": "Shop my picks", "tag": "Affiliate", "code": ""},
]
