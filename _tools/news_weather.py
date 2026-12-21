"""Weather strip for the top of /news/ (Claude, Dec 21, 2026, at Anuj's request: "Just weather").

The page only carries an empty, hidden box. assets/weather.js fills it in the reader's browser with live data from
Environment and Climate Change Canada's free City Page Weather service (api.weather.gc.ca, no key, no account).
If the data can't load, the box shows a link to weather.gc.ca instead. See CLAUDE-CHANGES.md.
"""
import hashlib
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def _v():
    with open(os.path.join(ROOT, "assets", "weather.js"), "rb") as f:
        return hashlib.sha1(f.read()).hexdigest()[:8]


def strip():
    return (f'<section class="wx" id="wx" aria-label="Weather" aria-live="polite" hidden></section>'
            f'<script src="/assets/weather.js?v={_v()}" defer></script>')
