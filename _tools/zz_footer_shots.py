import json
from playwright.sync_api import sync_playwright
M = """()=>{const f=document.querySelector('.site-footer');const r=f.getBoundingClientRect();const o={h:Math.round(r.height),sw:document.documentElement.scrollWidth,font:document.fonts.check('600 16px Poppins'),wraps:[],small:[]};
f.querySelectorAll('a,button,h2').forEach(e=>{const g=document.createRange();g.selectNodeContents(e);const t=new Set([...g.getClientRects()].filter(x=>x.width>2).map(x=>Math.round(x.top)));const b=e.getBoundingClientRect();
if(t.size>1&&!e.querySelector('svg'))o.wraps.push(e.textContent.trim());if(e.tagName!='H2'&&b.height<(innerWidth<641?39.5:24))o.small.push(e.textContent.trim()+' '+Math.round(b.width)+'x'+Math.round(b.height))});return o}"""
out = {}
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome')
    for name, port in (('before', 8802), ('after', 8801)):
        for w in (360, 390, 768, 1280, 1440):
            c = b.new_context(viewport={'width': w, 'height': 900}, device_scale_factor=2)
            pg = c.new_page()
            for path, tag in (('/', 'home'), ('/schools/', 'schools'), ('/childcare/', 'childcare'), ('/contact/', 'contact')):
                if name == 'before' and tag != 'home': continue
                pg.goto(f'http://localhost:{port}{path}', wait_until='load'); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(900)
                pg.reload(wait_until='load'); pg.wait_for_timeout(700)
                out[f'{name} {tag} {w}'] = pg.evaluate(M)
                if tag == 'home' or w in (390, 1280):
                    box = pg.evaluate("()=>{const r=document.querySelector('.site-footer').getBoundingClientRect();return {x:0,y:Math.max(0,r.top+scrollY-(innerWidth<700?40:70)),width:innerWidth,height:r.height+(innerWidth<700?40:70)}}")
                    pg.screenshot(path=f'shots/{name}-{tag}-{w}.png', clip=box, full_page=True)
                if name == 'after' and tag == 'home' and w in (390, 1280):
                    pg.focus('.foot-cols li:nth-child(2) a'); pg.keyboard.press('Tab'); pg.locator('.site-footer').screenshot(path=f'shots/focus-{w}.png')
            c.close()
    b.close()
json.dump(out, open('shots/measure.json', 'w'), indent=1)
