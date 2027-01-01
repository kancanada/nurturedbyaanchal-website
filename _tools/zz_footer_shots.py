import json
from playwright.sync_api import sync_playwright
M = open('_tools/zz_m.js').read()
out = {}
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome')
    for w, h in ((360, 740), (390, 844), (768, 1000), (1024, 800), (1280, 800), (1440, 900)):
        pg = b.new_page(viewport={'width': w, 'height': h})
        for path in ('/', '/schools/', '/doctors/surrey/', '/contact/'):
            pg.goto('http://localhost:8801' + path, wait_until='load'); pg.evaluate("localStorage.removeItem('nba-cookies')"); pg.reload(wait_until='load'); pg.wait_for_timeout(200)
            pg.evaluate("document.documentElement.style.scrollBehavior='auto';scrollTo(0,document.documentElement.scrollHeight)"); pg.wait_for_timeout(150)
            o = pg.evaluate("()=>{const a=document.querySelector('.foot-legal').getBoundingClientRect(),c=document.querySelector('.ckbar');return {bar:!!c,legalBottom:Math.round(a.bottom),barTop:c?Math.round(c.getBoundingClientRect().top):null}}")
            if path == '/' and w in (390, 1280): pg.screenshot(path=f'shots/bar-{w}.png')
            pg.click('.ck-btn:first-child'); o['closed'] = pg.evaluate("!document.querySelector('.ckbar')")
            pg.click('.foot-cookies'); o['reopens'] = pg.evaluate("!!document.querySelector('.ckbar')"); pg.click('.ck-btn:first-child')
            o.update(pg.evaluate(M)); out[f'{path} {w}'] = o
        pg.close()
    b.close()
json.dump(out, open('shots/live-check.json', 'w'), indent=0)
