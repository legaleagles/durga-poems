"""Builds the Bleeding Ink site. Edit poems.py, then run: python3 build.py"""
import html, json, os, urllib.parse
from poems import POEMS

BASE = "https://durga.pedagopu.com"
NAME = "Durga Sankar Pedagopu"
SHORT = "Durga Pedagopu"
OUT = os.path.dirname(os.path.abspath(__file__))
TODAY = "2026-12-13"
SAMEAS = []  # add profile links here, e.g. "https://www.linkedin.com/in/..."
E = html.escape


def stanzas(text):
    out = []
    for block in text.strip().split("\n\n"):
        lines = [f"<em>{E(l[1:])}</em>" if l.startswith("_") else E(l) for l in block.split("\n")]
        out.append("<p>" + "<br>".join(lines) + "</p>")
    return "\n".join(out)


def plain(text):
    return "\n".join(l.lstrip("_") for l in text.strip().split("\n"))


def first_lines(p, n=2):
    ls = [l.lstrip("_") for l in p["text"].strip().split("\n") if l.strip()]
    return ls[:n]


PERSON = {"@type": "Person", "@id": BASE + "/#durga", "name": NAME,
          "alternateName": [SHORT, "Durga Sankar", "Pedagopu Durga Sankar"],
          "url": BASE + "/about.html", "description": "Poet writing in English and Telugu, from Hyderabad, India.",
          "knowsLanguage": ["English", "Telugu"], "homeLocation": {"@type": "Place", "name": "Hyderabad, India"},
          "image": BASE + "/images/share-card.jpg"}
if SAMEAS:
    PERSON["sameAs"] = SAMEAS


def head(title, desc, url, img, lang="en", ld=None, search="", depth=0, kind="article"):
    up = "../" * depth
    lds = "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in (ld or []))
    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)}</title>
<meta name="claude:search" content="{E(search)}">
<meta name="description" content="{E(desc)}">
<meta name="author" content="{NAME}">
<meta name="robots" content="index, follow, max-image-preview:large">
<link rel="canonical" href="{url}">
<link rel="icon" href="{up}favicon.svg" type="image/svg+xml">
<link rel="icon" href="{up}favicon-32.png" sizes="32x32" type="image/png">
<link rel="apple-touch-icon" href="{up}apple-touch-icon.png">
<meta name="theme-color" content="#f6f1e6">
<meta property="og:type" content="{kind}">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{img}">
<meta property="og:site_name" content="Bleeding Ink · {NAME}">
<meta property="og:locale" content="{'te_IN' if lang == 'te' else 'en_IN'}">
<meta name="twitter:card" content="summary_large_image">
<link rel="preload" href="{up}fonts/eb-garamond-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{up}style.css">
{lds}
<script>document.documentElement.classList.add('js')</script>
</head>
"""


def crumbs(items):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList",
            "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": u} for i, (n, u) in enumerate(items)]}


FOOT = f"""<footer><a class="fname" href="{{up}}about.html">{NAME}</a><br>© 2026 · All poems are his original work.<br>Share them freely — with his name.</footer>"""

NIB_SMALL = '<svg class="nib" viewBox="0 0 24 32" aria-hidden="true"><path d="M3 2h18v6l-4 12l-5 10l-5-10l-4-12z" fill="currentColor"/><path d="M12 29V15" stroke="var(--bg)" stroke-width="1.4"/><circle cx="12" cy="13" r="2.2" fill="var(--bg)"/></svg>'

# ---------------- poem pages ----------------
os.makedirs(f"{OUT}/poems", exist_ok=True)
for i, p in enumerate(POEMS):
    url = f"{BASE}/poems/{p['slug']}.html"
    img = f"{BASE}/images/{p['img'][0]}.jpg"
    te = p["lang"] == "te"
    lang_word = "Telugu" if te else "English"
    t_disp = p["title"] + (f" ({p['sub']})" if te and p.get("sub") else "")
    title = f"{t_disp} — a poem by {NAME}"
    desc = f"{lang_word} poem by {NAME} ({SHORT}): {' / '.join(first_lines(p))}…"
    work = {"@context": "https://schema.org", "@type": "CreativeWork", "genre": "Poetry", "name": p["title"],
            "inLanguage": p["lang"], "url": url, "image": img, "author": PERSON, "text": plain(p["text"]),
            "isPartOf": {"@type": "CreativeWorkSeries", "name": "Bleeding Ink", "url": BASE + "/"}}
    if p.get("sub"): work["alternateName"] = p["sub"]
    ld = [work, crumbs([("Bleeding Ink", BASE + "/"), (p["title"], url)])]
    search = f"A single poem page on a personal poetry website: the poem set as text on warm paper in deep blue fountain-pen ink, each stanza soaking in as you scroll, with an ink line filling down the margin. {lang_word} poetry."
    nxt = POEMS[(i + 1) % len(POEMS)]
    prev = POEMS[i - 1]
    share = f"“{p['title']}” — a poem by {NAME}\n{url}"
    wa = "https://wa.me/?text=" + urllib.parse.quote(share)
    imgs = "".join(f'<img src="../images/{k}.jpg" alt="{E(p["title"])} by {NAME}{" — handwritten original" if "handwritten" in k else ""}" loading="lazy" decoding="async">' for k in p["img"])
    tcls = lambda q: "te" if q["lang"] == "te" else ""
    page = head(title, desc, url, img, p["lang"], ld, search, 1) + f"""<body class="poempage">
<div class="inkline" aria-hidden="true"><i id="ink"></i><b id="drop"></b></div>
<header class="top"><a href="../index.html">{NIB_SMALL}Bleeding Ink</a><a class="muted" href="../about.html">{NAME}</a></header>
<style>
.poem{{padding:30px 22px 8px;max-width:680px;margin:0 auto;text-align:center}}
.ded{{color:var(--muted);font-style:italic;font-size:16px;margin:0 0 6px}}
.poem h1{{font-size:clamp(36px,9vw,54px)}}
.poem h1.te{{font-size:clamp(32px,8vw,46px);line-height:1.35}}
.sub{{color:var(--muted);font-style:italic;margin:8px 0 0}}
.orn{{width:130px;height:16px;margin:24px auto 30px;display:block;color:var(--pen)}}
.body{{font-size:clamp(19px,4.8vw,22px);line-height:1.62}}
.body[lang=te]{{font-size:clamp(18px,4.5vw,21px);line-height:2}}
.body p{{margin:0 0 1.2em}}
.body em{{color:var(--pen)}}
.js .body p{{opacity:0;filter:blur(7px);transform:translateY(10px);transition:opacity 1.1s ease,filter 1.3s ease,transform 1.1s ease}}
.js .body p.in{{opacity:1;filter:none;transform:none}}
.sign{{margin:30px 0 2px;font-style:italic;color:var(--pen);font-size:21px;display:inline-block;position:relative}}
.sign svg{{display:block;width:100%;height:10px;margin-top:2px}}
.sign path{{stroke-dasharray:300;stroke-dashoffset:300;transition:stroke-dashoffset 1.6s ease .3s}}
.sign.in path,html:not(.js) .sign path{{stroke-dashoffset:0}}
.date{{color:var(--muted);font-size:16px;margin:4px 0 0}}
.share{{display:flex;flex-wrap:wrap;gap:10px;justify-content:center;margin:30px 0 0}}
.orig{{max-width:680px;margin:54px auto 0;padding:0 22px}}
.orig h2{{font-size:19px;font-weight:400;font-style:italic;color:var(--muted);text-align:center;margin-bottom:16px}}
.orig img{{display:block;width:100%;height:auto;border-radius:4px;margin:0 auto 18px;box-shadow:0 3px 18px rgb(0 0 0/.14)}}
.follow{{display:block;max-width:680px;margin:44px auto 0;padding:26px 22px;text-align:center;text-decoration:none;color:var(--ink);border-top:1px solid var(--line)}}
.follow small{{display:block;color:var(--muted);font-size:15px;font-style:italic}}
.follow span{{display:block;font-size:clamp(26px,6.5vw,34px);font-weight:600;line-height:1.3;margin-top:4px}}
.follow:hover span,.follow:focus-visible span{{color:var(--pen)}}
.back{{text-align:center;margin:6px 0 0;font-size:16px}}
.back a{{color:var(--muted)}}
</style>
<main>
<article class="poem">
{f'<p class="ded">{E(p["ded"])}</p>' if p.get("ded") else ''}
<h1 class="{tcls(p)}">{E(p['title'])}</h1>
{f'<p class="sub te">{E(p["te_title"])}</p>' if p.get("te_title") else ''}{f'<p class="sub">{E(p["sub"])}</p>' if p.get("sub") else ''}
<svg class="orn" viewBox="0 0 130 16" aria-hidden="true"><path d="M2 8h48M80 8h48" stroke="currentColor" stroke-width="1"/><path d="M65 1c4 5 4 10 0 14c-4-4-4-9 0-14z" fill="currentColor"/></svg>
<div class="body" lang="{p['lang']}">
{stanzas(p['text'])}
</div>
<p class="sign" id="sign">— {NAME}<svg viewBox="0 0 240 10" preserveAspectRatio="none" aria-hidden="true"><path d="M2 6 C60 1 120 9 180 4 S230 5 238 3" stroke="currentColor" stroke-width="1.6" fill="none" stroke-linecap="round"/></svg></p>
{f'<p class="date">{E(p["date"])}</p>' if p.get("date") else ''}
<div class="share">
<a class="btn fill" href="{E(wa)}" target="_blank" rel="noopener">Share on WhatsApp</a>
<button class="btn" id="copy" type="button" data-url="{url}">Copy link</button>
</div>
</article>
<section class="orig">
<h2>As first shared</h2>
{imgs}
</section>
<a class="follow" href="{nxt['slug']}.html"><small>Follow the river to the next poem</small><span class="{tcls(nxt)}">{E(nxt['title'])} →</span></a>
<p class="back"><a href="{prev['slug']}.html">← {E(prev['title'])}</a> · <a href="../index.html">All poems</a></p>
</main>
{FOOT.replace('{up}', '../')}
<script>{{
const b=document.getElementById('copy');
b.addEventListener('click',async()=>{{try{{await navigator.clipboard.writeText(b.dataset.url);b.textContent='Link copied'}}catch(e){{b.textContent=b.dataset.url}}}});
const els=[...document.querySelectorAll('.body p'),document.getElementById('sign')];
if('IntersectionObserver' in window){{const io=new IntersectionObserver(es=>{{for(const e of es)if(e.isIntersecting){{e.target.classList.add('in');io.unobserve(e.target)}}}},{{rootMargin:'0px 0px -12% 0px'}});els.forEach(el=>io.observe(el))}}else els.forEach(el=>el.classList.add('in'));
const ink=document.getElementById('ink'),drop=document.getElementById('drop');
function prog(){{const h=document.documentElement.scrollHeight-innerHeight;const f=h>0?Math.min(1,scrollY/h):1;ink.style.transform='scaleY('+f+')';drop.style.top=(f*100)+'%'}}
addEventListener('scroll',prog,{{passive:true}});addEventListener('resize',prog);prog();
}}</script>
</body>
</html>
"""
    open(f"{OUT}/poems/{p['slug']}.html", "w").write(page)

# ---------------- home ----------------
cards = ""
for n, p in enumerate(POEMS):
    te = p["lang"] == "te"
    fl = "<br>".join(E(l) for l in first_lines(p))
    cards += f"""<li class="stop"><a class="card" href="poems/{p['slug']}.html">
<span class="lg">{'తెలుగు' if te else 'English'}</span>
<h3 class="{'te' if te else ''}">{E(p['title'])}</h3>
{f'<span class="s">{E(p["sub"])}</span>' if p.get('sub') else ''}
<span class="fl {'te' if te else ''}">{fl}…</span>
</a></li>
"""

ld_home = [{"@context": "https://schema.org", "@graph": [
    PERSON,
    {"@type": "WebSite", "name": "Bleeding Ink", "alternateName": f"Poems by {NAME}", "url": BASE + "/",
     "author": {"@id": BASE + "/#durga"}, "inLanguage": ["en", "te"]},
    {"@type": "ItemList", "name": f"Poems by {NAME}", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "url": f"{BASE}/poems/{p['slug']}.html", "name": p["title"]} for i, p in enumerate(POEMS)]}]}]

home = head(f"{NAME} ({SHORT}) — Poems in English & Telugu | Bleeding Ink",
            f"Bleeding Ink — poems in English and Telugu by {NAME} ({SHORT}), Hyderabad: on faith, power, the Constitution, conscience and the world we were given.",
            BASE + "/", BASE + "/images/share-card.jpg", "en", ld_home,
            "Bleeding Ink is a personal poetry website with poems in English and Telugu. A fountain-pen nib drips ink that becomes a river flowing down the page as you scroll, past a paper boat, a fisherman, a waterfall, jumping fish and birds, with each poem a paper note along the river. Warm paper and deep blue ink; a poetry collection or poet's homepage.",
            0, "website") + f"""<body class="home">
<svg id="river" aria-hidden="true"><defs><clipPath id="flow"><rect id="flowRect" x="0" y="0" width="0" height="0"/></clipPath></defs>
<g clip-path="url(#flow)"><path id="rv" fill="var(--pen)"/><path id="sh1" class="shine"/><path id="sh2" class="shine s2"/></g>
<g id="deco"></g></svg>
<style>
#river{{position:absolute;left:0;top:0;width:100%;pointer-events:none;z-index:0;overflow:visible}}
#rv{{opacity:.9}}
.shine{{fill:none;stroke:var(--bg);stroke-width:2;stroke-linecap:round;opacity:.4;stroke-dasharray:46 80;animation:flowing 4s linear infinite}}
.shine.s2{{stroke-width:1.4;stroke-dasharray:18 96;animation-duration:6.5s;opacity:.3}}
@keyframes flowing{{to{{stroke-dashoffset:-252}}}}
.d{{stroke:var(--pen);fill:none;stroke-width:1.7;stroke-linecap:round;stroke-linejoin:round}}
.dk{{opacity:0;transition:opacity 1.2s ease}}
.dk.on,html:not(.js) .dk{{opacity:1}}
.hero{{position:relative;z-index:1;text-align:center;padding:84px 20px 18px}}
.pen{{position:absolute;left:clamp(8px,6vw,60px);top:6px;width:clamp(74px,18vw,120px);color:var(--pen);overflow:visible}}
.drop{{animation:fall 3s ease-in infinite}}.drop.d2{{animation-delay:1s}}.drop.d3{{animation-delay:2s}}
@keyframes fall{{0%{{transform:translateY(0);opacity:0}}10%{{opacity:1}}80%{{opacity:1}}100%{{transform:translateY(34px);opacity:0}}}}
.halo{{text-shadow:0 0 14px var(--bg),0 0 8px var(--bg),0 0 3px var(--bg)}}
.hero h1{{font-size:clamp(52px,14vw,92px);letter-spacing:-.015em;line-height:1}}
.by{{font-size:clamp(19px,5vw,24px);margin:12px 0 0}}
.by b{{font-weight:600}}
.hero .te{{color:var(--muted);font-size:16px;margin:6px 0 0}}
</style>
<header class="hero">
<svg class="pen" viewBox="0 0 120 150" aria-hidden="true">
<g transform="translate(34 4) rotate(-28 30 60)">
<rect x="4" y="-40" width="52" height="40" rx="3" fill="currentColor" opacity=".45"/>
<path d="M4 0h52v30l-12 50l-14 44l-14-44l-12-50z" fill="currentColor"/>
<path d="M30 120V58" stroke="var(--bg)" stroke-width="2.4"/>
<circle cx="30" cy="54" r="6" fill="var(--bg)"/>
<circle id="tip" cx="30" cy="124" r="0.1"/>
</g>
</svg>
<div class="halo">
<h1>Bleeding Ink</h1>
<p class="by">Poems by <b>{NAME}</b></p>
<p class="te">ఇంగ్లీష్ మరియు తెలుగు కవితలు · Poems in English &amp; Telugu</p>
</div>
</header>

<style>
.feat{{position:relative;z-index:1;max-width:560px;margin:26px auto 0;padding:26px 22px;text-align:center;background:var(--card);border:1px solid var(--line);box-shadow:0 6px 28px rgb(0 0 0/.07)}}
.feat q{{display:block;font-style:italic;font-size:clamp(22px,5.8vw,29px);line-height:1.35;color:var(--pen);quotes:none}}
.feat a{{display:inline-block;margin-top:12px;font-size:16px}}
</style>
<section class="feat" aria-label="A line from Naivedyam">
<q>We could not offer You a single thing<br>You gave us<br>in its purest form.</q>
<a href="poems/naivedyam.html">Read “Naivedyam”</a>
</section>

<style>
.journey{{position:relative;z-index:1;list-style:none;margin:0 auto;padding:130px 18px 40px;max-width:760px}}
.stop{{margin:0 0 150px}}
.stop:last-child{{margin-bottom:0}}
.card{{display:block;max-width:520px;padding:20px 22px 22px;text-decoration:none;color:var(--ink);background:var(--card);border:1px solid var(--line);box-shadow:0 6px 26px rgb(0 0 0/.08);transform:rotate(-.7deg);transition:transform .3s ease,box-shadow .3s ease}}
.stop:nth-child(even) .card{{margin-left:auto;transform:rotate(.6deg)}}
.card:hover,.card:focus-visible{{transform:rotate(0) translateY(-3px);box-shadow:0 10px 34px rgb(0 0 0/.13)}}
.card:focus-visible{{outline:3px solid var(--pen);outline-offset:3px}}
.lg{{display:block;font-size:14px;color:var(--muted)}}
.card h3{{font-size:clamp(28px,7vw,36px);font-weight:600;line-height:1.1;margin:4px 0 0}}
.card h3.te{{font-size:clamp(24px,6vw,30px);line-height:1.45}}
.card .s{{display:block;font-style:italic;color:var(--muted);font-size:17px}}
.fl{{display:block;margin-top:10px;font-size:17.5px;line-height:1.5}}
.fl.te{{font-size:16px;line-height:1.8}}
.card:hover h3{{color:var(--pen)}}
.intro{{position:relative;z-index:1;text-align:center;color:var(--muted);font-style:italic;margin:130px 20px -70px;font-size:17px}}
</style>
<p class="intro halo">Follow the ink. Each poem waits along the river.</p>
<main>
<ol class="journey" id="journey">
{cards}</ol>

<style>
.about{{position:relative;z-index:1;max-width:560px;margin:150px auto 0;padding:24px 24px 10px;background:var(--card);border:1px solid var(--line)}}
.about h2{{font-size:30px}}
.about p{{margin:12px 0 14px}}
</style>
<section class="about" id="about">
<h2>About the poet</h2>
<p><b>{NAME}</b> writes poetry in English and Telugu from Hyderabad. His poems ask questions — of faith and of power, of the Constitution and of ourselves, and of what we have done with the world we were given.</p>
<p>An engineer by profession and a student of law, he writes the way he thinks: by questioning. <a href="about.html">More about Durga</a></p>
</section>
</main>
{FOOT.replace('{up}', '')}
<script>{{
const svg=document.getElementById('river'),rv=document.getElementById('rv'),s1=document.getElementById('sh1'),s2=document.getElementById('sh2'),deco=document.getElementById('deco'),fr=document.getElementById('flowRect');
const reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
let W,H,y0,x0,endY,maxW,amp,reveal=0,target=0,items=[];
const cl=(v,a,b)=>Math.max(a,Math.min(b,v));
function t(y){{return cl((y-y0)/(endY-y0),0,1)}}
function cx(y){{const k=t(y);const base=x0+(W*0.8-x0)*(k-Math.sin(2*Math.PI*k)/(2*Math.PI));return base+amp*Math.min(1,k*5)*Math.sin(k*Math.PI*7)}}
function wd(y){{const k=t(y);return 2.5+maxW*(1-Math.pow(1-k,2.3))}}
const D={{
boat:(x,y)=>`<g transform="translate(${{x}} ${{y}})"><g><animateTransform attributeName="transform" type="translate" values="0 0;0 -3;0 0" dur="3.4s" repeatCount="indefinite"/><path class="d" fill="var(--card)" d="M-28 -4 L-15 9 L15 9 L28 -4 L10 -4 L0 -24 L-10 -4 Z"/><path class="d" d="M-10 -4 L0 9 L10 -4"/></g><path class="d" d="M-40 14 q8 -4 16 0 M24 14 q8 -4 16 0" opacity=".7"/></g>`,
birds:(x,y)=>{{let s='';[[-30,-34,1],[0,-46,.8],[26,-30,.9]].forEach(([dx,dy,k],i)=>{{s+=`<g transform="translate(${{x+dx}} ${{y+dy}}) scale(${{k}})"><path class="d" d="M-10 0 Q-5 -7 0 0 Q5 -7 10 0"><animate attributeName="d" values="M-10 0 Q-5 -7 0 0 Q5 -7 10 0;M-10 -3 Q-5 2 0 0 Q5 2 10 -3;M-10 0 Q-5 -7 0 0 Q5 -7 10 0" dur="${{1.1+i*.2}}s" repeatCount="indefinite"/></path><animateTransform attributeName="transform" type="translate" additive="sum" values="0 0;10 -4;0 0" dur="${{5+i}}s" repeatCount="indefinite"/></g>`}});return s}},
fisher:(x,y,w)=>{{const side=x>W*0.5?-1:1;const bx=x+side*(w/2+24);return `<g transform="translate(${{bx}} ${{y}}) scale(${{side}} 1)"><path class="d" fill="var(--card)" d="M-20 16 Q-16 0 0 2 Q16 0 20 16 Z"/><circle class="d" cx="2" cy="-20" r="5"/><path class="d" d="M-6 -24 L2 -33 L10 -24 Z" fill="var(--card)"/><path class="d" d="M2 -15 L0 2 M0 2 L10 5 L11 13 M1 -9 L12 -13"/><path class="d" d="M12 -13 Q-14 -44 -${{w/2+34}} -30"/><path class="d" d="M-${{w/2+34}} -30 L-${{w/2+34}} 8"><animate attributeName="d" values="M-${{w/2+34}} -30 L-${{w/2+34}} 8;M-${{w/2+34}} -30 L-${{w/2+33}} 11;M-${{w/2+34}} -30 L-${{w/2+34}} 8" dur="2.6s" repeatCount="indefinite"/></path><circle cx="-${{w/2+34}}" cy="9" r="2.6" fill="var(--pen)"/></g>`}},
fish:(x,y)=>`<g transform="translate(${{x}} ${{y+10}})"><g><animateTransform attributeName="transform" type="rotate" values="-75 0 22;75 0 22;75 0 22" keyTimes="0;.45;1" dur="3.2s" repeatCount="indefinite"/><animate attributeName="opacity" values="0;1;1;0;0" keyTimes="0;.08;.38;.46;1" dur="3.2s" repeatCount="indefinite"/><path fill="var(--pen)" d="M-9 0 Q0 -7 9 0 Q0 7 -9 0 Z M8 0 L14 -5 L14 5 Z" transform="translate(0 -10)"/></g><ellipse class="d" cx="0" cy="14" rx="16" ry="3.5" opacity=".6"/></g>`,
falls:(x,y,w)=>{{let s=`<g transform="translate(${{x}} ${{y-26}})"><path class="d" fill="var(--card)" d="M-${{w/2+22}} 4 q8 -12 18 -4 q10 -12 20 -2 q8 -10 18 -2 q10 -10 18 0 q8 -10 18 -2 q8 -10 ${{Math.max(0,w-70)}} 0 q10 -10 ${{22}} 4 Z"/>`;for(let i=0;i<7;i++){{const fx=-w/2+6+i*(w-12)/6;s+=`<path class="d" stroke-dasharray="8 7" d="M${{fx}} 4 L${{fx+2}} 54" opacity=".85"><animate attributeName="stroke-dashoffset" values="0;-30" dur="${{.7+(i%3)*.15}}s" repeatCount="indefinite"/></path>`}}for(let i=0;i<5;i++){{const mx=-w/2+i*w/4;s+=`<circle class="d" cx="${{mx}}" cy="58" r="5" opacity=".6"><animate attributeName="r" values="3;8;3" dur="${{2+i*.3}}s" repeatCount="indefinite"/><animate attributeName="opacity" values=".7;.1;.7" dur="${{2+i*.3}}s" repeatCount="indefinite"/></circle>`}}return s+'</g>'}},
lotus:(x,y)=>`<g transform="translate(${{x-6}} ${{y}})"><ellipse class="d" fill="var(--card)" cx="-14" cy="6" rx="16" ry="5"/><path class="d" fill="var(--card)" d="M6 4 Q0 -10 6 -20 Q12 -10 6 4 Z M6 4 Q-8 -4 -6 -14 Q4 -8 6 4 Z M6 4 Q20 -4 18 -14 Q8 -8 6 4 Z"/><path class="d" d="M-6 8 q12 5 26 0" opacity=".6"/></g>`,
sail:(x,y)=>`<g transform="translate(${{x}} ${{y}})"><g><animateTransform attributeName="transform" type="rotate" values="-3;3;-3" dur="4s" repeatCount="indefinite"/><path class="d" fill="var(--card)" d="M-24 0 L24 0 L16 10 L-16 10 Z"/><path class="d" d="M0 0 V-40"/><path class="d" fill="var(--card)" d="M2 -38 Q18 -20 20 -4 L2 -4 Z"/><path class="d" fill="var(--card)" d="M-2 -32 Q-14 -18 -14 -4 L-2 -4 Z"/><path class="d" d="M0 -40 L8 -37 L0 -34"/></g><path class="d" d="M-34 16 q8 -4 16 0 M20 16 q8 -4 16 0" opacity=".7"/></g>`
}};
const order=['boat','birds','fisher','fish','falls','lotus','sail','birds','fish','boat'];
function build(){{
 W=document.documentElement.clientWidth;
 const foot=document.querySelector('footer');H=foot.offsetTop;
 const tip=document.getElementById('tip').getBoundingClientRect();
 x0=tip.left+scrollX;y0=tip.top+scrollY;endY=H;
 maxW=W<560?50:84;amp=Math.min(W*0.2,150);
 svg.setAttribute('width',W);svg.setAttribute('height',H+80);svg.style.height=(H+80)+'px';svg.setAttribute('viewBox',`0 0 ${{W}} ${{H+80}}`);
 const L=[],R=[],C1=[],C2=[];
 for(let y=y0;y<=endY;y+=6){{const c=cx(y),w=wd(y);L.push([c-w/2,y]);R.push([c+w/2,y]);C1.push([c+w*.16,y]);C2.push([c-w*.24,y])}}
 const last=L[L.length-1],lr=R[R.length-1];
 L.push([W+40,endY+70]);R.push([W+40,endY+10]);
 const f=a=>a.map((p,i)=>(i?'L':'M')+p[0].toFixed(1)+' '+p[1].toFixed(1)).join('');
 rv.setAttribute('d',f(L)+R.reverse().map(p=>'L'+p[0].toFixed(1)+' '+p[1].toFixed(1)).join('')+'Z');
 const sub=a=>a.filter((p,i)=>t(p[1])>.12);
 s1.setAttribute('d',f(sub(C1)));s2.setAttribute('d',f(sub(C2)));
 const st=[...document.querySelectorAll('.stop')];let html='';items=[];
 for(let i=0;i<st.length-1;i++){{const a=st[i].getBoundingClientRect(),b=st[i+1].getBoundingClientRect();const gy=(a.bottom+b.top)/2+scrollY;const k=order[i%order.length];const x=cx(gy),w=wd(gy);html+=`<g class="dk" data-y="${{gy}}">${{D[k](x,gy,w)}}</g>`}}
 const fl=document.querySelector('.feat').getBoundingClientRect(),j=document.querySelector('.stop').getBoundingClientRect();
 const gy=(fl.bottom+j.top)/2+scrollY;html=`<g class="dk" data-y="${{gy}}">${{D.birds(cx(gy),gy,wd(gy))}}</g>`+html;
 const ab=document.getElementById('about').getBoundingClientRect(),ls=st[st.length-1].getBoundingClientRect();
 const gy2=(ls.bottom+ab.top)/2+scrollY;html+=`<g class="dk" data-y="${{gy2}}">${{D.sail(cx(gy2),gy2,wd(gy2))}}</g>`;
 deco.innerHTML=html;items=[...deco.children];
 fr.setAttribute('width',W+60);
 if(reduce){{svg.pauseAnimations&&svg.pauseAnimations()}}
 target=reduce?H+80:scrollY+innerHeight*0.92;if(reduce||reveal===0)reveal=target;paint();
}}
function paint(){{fr.setAttribute('height',Math.max(0,reveal));for(const g of items)if(+g.dataset.y<reveal+30)g.classList.add('on')}}
function tick(){{target=reduce?H+80:Math.max(target,scrollY+innerHeight*0.92);const d=target-reveal;if(Math.abs(d)>.5){{reveal+=d*0.08;paint()}}requestAnimationFrame(tick)}}
let to;function rb(){{clearTimeout(to);to=setTimeout(build,120)}}
addEventListener('resize',rb);
build();(document.fonts&&document.fonts.ready||Promise.resolve()).then(build);addEventListener('load',build);
reveal=Math.min(reveal,innerHeight*0.92);requestAnimationFrame(tick);
}}</script>
</body>
</html>
"""
open(f"{OUT}/index.html", "w").write(home)

# ---------------- about ----------------
about_url = BASE + "/about.html"
plist = "".join(f'<li><a href="poems/{p["slug"]}.html" class="{"te" if p["lang"]=="te" else ""}">{E(p["title"])}</a>{f" <i>— {E(p['sub'])}</i>" if p.get("sub") else ""}</li>' for p in POEMS)
about = head(f"About {NAME} ({SHORT}) — poet, English & Telugu",
             f"{NAME} ({SHORT}) is a poet from Hyderabad writing in English and Telugu. Read his poems on Bleeding Ink.",
             about_url, BASE + "/images/share-card.jpg", "en",
             [{"@context": "https://schema.org", "@type": "ProfilePage", "url": about_url, "mainEntity": PERSON},
              crumbs([("Bleeding Ink", BASE + "/"), ("About", about_url)])],
             "An About page for a poet on a personal poetry website: his name, a short introduction and a list of all his poems in English and Telugu, on warm paper with deep blue ink.", 0, "profile") + f"""<body>
<header class="top"><a href="index.html">{NIB_SMALL}Bleeding Ink</a><a class="muted" href="index.html">All poems</a></header>
<style>
.ab{{max-width:640px;margin:0 auto;padding:34px 22px 0}}
.ab h1{{font-size:clamp(38px,10vw,58px)}}
.ab .aka{{color:var(--muted);font-style:italic;margin:10px 0 26px}}
.ab p{{font-size:19px}}
.ab h2{{font-size:26px;margin-top:38px}}
.ab ul{{padding-left:20px;font-size:19px}}
.ab li{{margin:6px 0}}
</style>
<main class="ab">
<h1>{NAME}</h1>
<p class="aka">Also written as {SHORT} · Poet · Hyderabad, India</p>
<p>{NAME} writes poetry in English and Telugu. His poems ask questions — of faith and of power, of the Constitution and of ourselves, and of what we have done with the world we were given.</p>
<p>An engineer by profession and a student of law, he writes the way he thinks: by questioning. His poems are collected here under the name <a href="index.html">Bleeding Ink</a>.</p>
<h2>Poems</h2>
<ul>{plist}</ul>
</main>
{FOOT.replace('{up}', '')}
</body>
</html>
"""
open(f"{OUT}/about.html", "w").write(about)

# ---------------- 404 ----------------
open(f"{OUT}/404.html", "w").write(head("Page not found · Bleeding Ink", "This page doesn't exist.", BASE + "/404.html", BASE + "/images/share-card.jpg", search="A not-found page for a poetry website, pointing back to the poems.").replace('<meta name="robots" content="index, follow, max-image-preview:large">', '<meta name="robots" content="noindex">').replace('href="style.css"', 'href="/style.css"').replace('href="favicon','href="/favicon').replace('href="apple','href="/apple').replace('href="fonts/','href="/fonts/') + f"""<body>
<main style="text-align:center;padding:90px 22px"><h1 style="font-size:44px">The ink ran dry here.</h1><p>This page doesn't exist. <a href="/">Go back to the poems</a>.</p></main>
</body></html>""")

# ---------------- sitemap / robots / CNAME ----------------
urls = [(BASE + "/", "1.0"), (about_url, "0.8")] + [(f"{BASE}/poems/{p['slug']}.html", "0.7") for p in POEMS]
sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">\n'
for u, pr in urls:
    imgs = ""
    for p in POEMS:
        if u.endswith(p["slug"] + ".html"):
            imgs = "".join(f"<image:image><image:loc>{BASE}/images/{k}.jpg</image:loc></image:image>" for k in p["img"])
    sm += f"<url><loc>{u}</loc><lastmod>{TODAY}</lastmod><priority>{pr}</priority>{imgs}</url>\n"
open(f"{OUT}/sitemap.xml", "w").write(sm + "</urlset>\n")
open(f"{OUT}/robots.txt", "w").write(f"User-agent: *\nAllow: /\n\nSitemap: {BASE}/sitemap.xml\n")
open(f"{OUT}/CNAME", "w").write("durga.pedagopu.com\n")
print("built", len(POEMS), "poems")
