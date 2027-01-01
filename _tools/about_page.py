"""Aanchal's own page, /about/ (Claude, Jan 1, 2027, at Anuj's request). Until then this was the home page; /about/ held a shorter story,
and the two are merged here: nothing is told twice and no new facts about her were added. The home page is now the news page (news_hub.py)."""
import html

REELS = [
    ("DYisdRJMqNF", "A postpartum woman needs her mother", "Step back, sasuma. Not out, just back."),
    ("DYa-MPeMxN0", "Everyone saw the baby. Nobody saw the mom.", "What new moms hear after “pehla pota hai”."),
    ("DV6TkXEDF7R", "That one good day a month", "When your hormones, your hair and your makeup all cooperate."),
    ("DS6UBrmCOUj", "How I see my husband", "A date night on the water with Anuj."),
    ("DM0tD93oZg2", "Welcome to Nurtured by Aanchal", "Where it all started: something soft, something nurturing."),
]


def reel_wall(IG):
    cards = "".join(
        f'''<a class="reel" href="https://www.instagram.com/reel/{rid}/" rel="noopener">
          <span class="reel-img"><img src="/images/reels/{rid}.jpg" alt="Aanchal in her Reel: {html.escape(t)}" loading="lazy"></span>
          <span class="reel-t">{html.escape(t)}</span>
          <span class="reel-c">{html.escape(c)}</span>
        </a>''' for rid, t, c in REELS)
    return cards


def about_html(IG, YT, THREADS, EMAIL, AVEE, RECIPES, POSTS):
    rec = "".join(
        f'<a class="r-card" href="/recipes/{r["slug"]}/"><img src="{r["image"]}" alt="{html.escape(r["title"])}" loading="lazy"><span class="r-meta">{r["prep"] + r["cook"]} min · {html.escape(r.get("cat",""))}</span><h3>{html.escape(r["title"])}</h3></a>'
        for r in RECIPES[:4])
    posts = "".join(
        f'<a class="b-card" href="/blog/{p["slug"]}/"><img src="{p.get("image","/images/aanchal-hero.jpg")}" alt="" loading="lazy"><h3>{html.escape(p["title"])}</h3><p>{html.escape(p["summary"])}</p></a>'
        for p in POSTS[:3])
    return f"""
<section class="s-hero">
  <div class="wrap s-hero-grid">
    <div class="s-hero-text">
      <h1>Strong mama.<br>Soft heart.<br><em>Loud opinions.</em></h1>
      <p class="s-lede">I'm Aanchal: a working mom in Vancouver, raising a toddler, lifting weights and saying the things South Asian women are told to keep quiet.</p>
      <div class="s-proof">
        <div><b>12M+</b><span>Reel views</span></div>
        <div><b>382</b><span>Reels posted</span></div>
        <div><b>23</b><span>Reels past 100K</span></div>
      </div>
      <p class="s-ctas"><a class="btn" href="{IG}" target="_blank" rel="noopener">Follow me on Instagram</a> <a class="btn btn-ghost-dark" href="#story">Read my story</a></p>
    </div>
    <div class="s-hero-photo"><div class="photo"><picture><source type="image/webp" srcset="/images/aanchal-hero-600.webp 600w, /images/aanchal-hero-1000.webp 1000w" sizes="(max-width: 760px) 100vw, 45vw"><img src="/images/aanchal-hero.jpg" width="1200" height="1600" fetchpriority="high" decoding="async" alt="Aanchal Bathija in a red jacket under winter lights"></picture></div></div>
  </div>
  <a class="scroll-cue" href="#story" aria-label="Scroll to my story">Scroll</a>
</section>

<nav class="ab-jump" aria-label="On this page"><div class="wrap">
  <a href="#story">My story</a><a href="#reels">Reels</a><a href="#blog">Blog</a><a href="#recipes">Recipes</a><a href="#brands">For brands</a><a href="#site">This site</a><a href="#contact">Contact</a>
</div></nav>

<section class="chapters" id="story">
  <div class="wrap">
    <article class="chapter reveal">
      <div class="ch-img"><img src="/images/album/maternity-white.jpg" alt="Aanchal in a white dress during her maternity shoot on a Mexican beach" loading="lazy"></div>
      <div class="ch-text"><span class="ch-no">01</span><h2>First, there was the bump.</h2><p>A full-time job, a growing belly, and a lot of advice from everyone who had an opinion. I didn't know yet how much my life, and I, were about to change.</p></div>
    </article>
    <article class="chapter flip reveal">
      <div class="ch-img"><img src="/images/album/newborn-forest.jpg" alt="Aanchal holding her newborn son in a forest" loading="lazy"></div>
      <div class="ch-text"><span class="ch-no">02</span><h2>Then he arrived, and everything changed.</h2><p>Including how much of me was left at the end of the day. Postpartum is an identity shift nobody prepares you for. I decided my health and my time mattered too.</p></div>
    </article>
    <article class="chapter reveal">
      <div class="ch-img"><img src="/images/aanchal-kitchen.jpg" alt="Aanchal holding her son under festive lights" loading="lazy"></div>
      <div class="ch-text"><span class="ch-no">03</span><h2>Now: the juggle.</h2><p>Home insurance by day. A two-year-old by evening. Workouts squeezed in somewhere. A husband, Anuj, who's in it with me. It isn't perfect, and I don't pretend it is.</p></div>
    </article>
    <article class="chapter flip reveal">
      <div class="ch-img"><img src="/images/album/lunch.jpg" alt="Aanchal smiling" loading="lazy"></div>
      <div class="ch-text"><span class="ch-no">04</span><h2>So I started talking.</h2><p>About mom guilt, marriage, money, <em>log kya kahenge</em>, and the feminism nobody explains properly. It turns out millions of women were thinking the same thing.</p></div>
    </article>
  </div>
</section>

<section class="ab-now">
  <div class="wrap ab-now-grid">
    <div>
      <p>After my son was born, I started training again around my workday, and I started sharing it on Instagram as Nurtured by Aanchal.</p>
      <p>Today I talk about postpartum and mom fitness, women's health, marriage and relationships, South Asian family life, travelling as a family and staying motivated when the to-do list never ends.</p>
      <p>I'm not an expert or a doctor. I share what works for me and my family, and I'm honest about what doesn't.</p>
    </div>
    <div class="ab-pics">
      <img src="/images/album/maternity-teal.jpg" alt="Aanchal in a flowing teal gown at her maternity shoot in Mexico" loading="lazy">
      <img src="/images/album/wedding-veil.jpg" alt="Aanchal and Anuj on their wedding day" loading="lazy">
      <img src="/images/album/cozy-sweater.jpg" alt="Aanchal in a cozy sweater" loading="lazy">
    </div>
  </div>
</section>

<section class="reels-sec" id="reels">
  <div class="wrap">
    <div class="reels-head reveal">
      <h2>The conversations women keep sharing</h2>
      <p>Over 12 million Reel views on Instagram, mostly from women who felt seen. Swipe through a few, then come say hi.</p>
    </div>
  </div>
  <div class="reel-track" tabindex="0" aria-label="Most-viewed Reels">{reel_wall(IG)}</div>
  <div class="wrap"><p class="reels-foot"><a class="btn btn-light" href="{IG}" rel="noopener">Watch on Instagram</a></p></div>
</section>

<section class="latest" id="blog">
  <div class="wrap">
    <div class="latest-head reveal"><h2>The longer version</h2><a href="/blog/">All posts</a></div>
    <p class="sec-lede">A Reel is 60 seconds. On the blog I say the rest, and I ask for your side of the story.</p>
    <div class="b-grid">{posts}</div>
  </div>
</section>

<section class="kitchen" id="recipes">
  <div class="wrap">
    <div class="kitchen-grid">
      <div class="reveal"><img class="k-photo" src="/images/album/eat-pizza.jpg" alt="Aanchal smiling over pizza night" loading="lazy"></div>
      <div class="reveal"><h2>And yes, we still have to eat.</h2><p>Quick South Asian weeknight dinners and toddler meals that survive real life.</p><a class="btn" href="/recipes/">See the recipes</a></div>
    </div>
    <div class="r-grid" style="margin-top:44px">{rec}</div>
  </div>
</section>

<section class="brands" id="brands">
  <div class="wrap brands-grid">
    <div class="reveal">
      <h2>For brands</h2>
      <p>A real working mom with a highly engaged audience of women who argue in the comments, save, and share. I make UGC that brands run as ads, plus Reels, recipe posts and newsletter features.</p>
      <p class="proof-line">Recent work: a paid UGC video for <a href="{AVEE}" rel="noopener">Avee Health</a>, which they ran as an ad, plus paid Reels for Upyogaa and Sprout Moms.</p>
      <a class="btn btn-light" href="/work-with-me/">Work with me</a>
    </div>
    <div class="brand-stats reveal">
      <div><b>3.6M</b><span>views on my top Reel</span></div>
      <div><b>12M+</b><span>total Reel views</span></div>
      <div><b>42</b><span>Reels past 10K views</span></div>
      <div><b>YVR</b><span>Vancouver-based, working across Canada &amp; the US</span></div>
    </div>
  </div>
  <div class="wrap partner-row reveal">
    <h3>Brands I've worked with</h3>
    <ul class="partner-logos">
      <li><a href="https://www.avee.health/" rel="noopener" target="_blank"><img src="/images/brands/avee-health.svg" alt="Avee Health" width="160" height="49" loading="lazy"></a></li>
      <li><a href="https://www.instagram.com/upyogaa_official/" rel="noopener" target="_blank"><img src="/images/brands/upyogaa.png" alt="Upyogaa" width="170" height="25" loading="lazy"></a></li>
      <li><a href="https://youtube.com/shorts/eVKeSiIo-pg" rel="noopener" target="_blank"><img src="/images/brands/sprout-moms.png" alt="Sprout Moms" width="78" height="69" loading="lazy"></a></li>
    </ul>
  </div>
</section>


<section class="ab-site" id="site">
  <div class="wrap ab-site-grid">
    <div>
      <h2>How this site is made</h2>
      <ul>
        <li><strong>News:</strong> each story sums up an official announcement or recall in plain words, with the original sources linked at the end.</li>
        <li><strong>School rankings:</strong> made from the B.C. Ministry of Education's public FSA test results. <a href="/schools/how-ratings-work/">How the ratings work</a>.</li>
        <li><strong>Product picks:</strong> based on research, product listings and reviews, not personal testing unless a page says so. <a href="/disclosure/">Disclosure</a>.</li>
        <li><strong>Mistakes:</strong> if you spot one, email <a href="mailto:{EMAIL}">{EMAIL}</a> and it gets fixed.</li>
      </ul>
    </div>
    <div id="contact">
      <h2>Contact me</h2>
      <p>Brands, fellow moms, or just saying hi. I read every message.</p>
      <p><a class="btn" href="/contact/">Get in touch</a></p>
      <p><a href="{IG}" rel="noopener">Instagram @nurturedbyaanchal</a><br><a href="{YT}" rel="noopener">YouTube @NurturedByAanchal</a><br><a href="{THREADS}" rel="noopener">Threads</a></p>
    </div>
  </div>
</section>
"""
