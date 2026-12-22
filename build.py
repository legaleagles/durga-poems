"""Builds the Bleeding Ink site. Edit poems.py, then run: python3 build.py"""
import html, json, os, urllib.parse
from poems import POEMS
from ratings import DIMS, R
from handwritten import HAND, DRAFTS

BASE = "https://durga.pedagopu.com"
NAME = "Durga Sankar Pedagopu"
SHORT = "Durga Pedagopu"
TE_NAME = "దుర్గ శంకర్ పెదగోపు"
OUT = os.path.dirname(os.path.abspath(__file__))
TODAY = "2026-12-13"
VOTES_API = "https://lawsticker-backend-494996217030.europe-west1.run.app/api/poem-votes"
THUMB = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 11v9H4v-9zM7 11l4-8c1.7 0 2.6 1.2 2.3 2.8L12.8 9H18a2 2 0 0 1 2 2.3l-1.2 6.8A2 2 0 0 1 16.8 20H7" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linejoin="round"/></svg>'
SAMEAS = ["https://www.linkedin.com/in/durgapedagopu-pmp", "https://www.instagram.com/durgapedagopu/", "https://www.threads.com/@durgapedagopu"]
E = html.escape


def stanzas(text):
    out = []
    for block in text.strip().split("\n\n"):
        lines = [f"<em>{E(l[1:])}</em>" if l.startswith("_") else E(l) for l in block.split("\n")]
        out.append("<p>" + "<br>".join(lines) + "</p>")
    return "\n".join(out)


def dots(n):
    return "".join(f'<i class="{"on" if k < n else ""}"></i>' for k in range(5))


def profile(slug):
    sc, note = R[slug]
    rows = "".join(f'<div class="row"><span class="k">{d}</span><span class="dots" role="img" aria-label="{n} of 5">{dots(n)}</span></div>' for (d, _), n in zip(DIMS, sc))
    return f'''<section class="prof"><h2>Poem profile</h2><div class="rows">{rows}</div><p class="pnote">{E(note)}</p>
<p class="byai">An honest reading by Claude (AI) — one critic’s view, not a final word. <a href="../about.html#profile">How it works</a></p></section>'''


def plain(text):
    return "\n".join(l.lstrip("_") for l in text.strip().split("\n"))


def first_lines(p, n=2):
    ls = [l.lstrip("_") for l in p["text"].strip().split("\n") if l.strip()]
    return ls[:n]


PERSON = {"@type": "Person", "@id": BASE + "/#durga", "name": NAME,
          "alternateName": [SHORT, "Durga Sankar", "Pedagopu Durga Sankar", TE_NAME],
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


FOOT = f"""<footer><a class="fname" href="{{up}}about.html">{NAME}</a><br><span class="soc"><a href="https://www.linkedin.com/in/durgapedagopu-pmp" rel="me noopener" target="_blank">LinkedIn</a> · <a href="https://www.instagram.com/durgapedagopu/" rel="me noopener" target="_blank">Instagram</a> · <a href="https://www.threads.com/@durgapedagopu" rel="me noopener" target="_blank">Threads</a></span><br>© 2026 · All poems are his original work.<br>Share them freely — with his name.</footer>"""

NIB_SMALL = '<svg class="nib" viewBox="0 0 24 32" aria-hidden="true"><path d="M3 2h18v6l-4 12l-5 10l-5-10l-4-12z" fill="currentColor"/><path d="M12 29V15" stroke="var(--bg)" stroke-width="1.4"/><circle cx="12" cy="13" r="2.2" fill="var(--bg)"/></svg>'

# ---------------- poem pages ----------------
os.makedirs(f"{OUT}/poems", exist_ok=True)
for i, p in enumerate(POEMS):
    url = f"{BASE}/poems/{p['slug']}.html"
    hand = HAND.get(p['slug'], []); drafts = DRAFTS.get(p['slug'], [])
    first = (p['img'] or [h[0] for h in hand] or ['share-card'])[0]
    img = f"{BASE}/images/{first}.jpg"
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
    fig = lambda k, cap: f'<figure><img src="../images/{k}.jpg" alt="{E(p["title"])} — handwritten by {NAME}" loading="lazy" decoding="async"><figcaption>{E(cap)}</figcaption></figure>'
    hand_html = (f'<section class="hand"><h2>✍ In Durga’s own handwriting</h2><p class="hnote">This poem was first written by hand in his notebook. The typed text above is copied from these pages.</p>{"".join(fig(k, c) for k, c in hand)}</section>') if hand else ''
    draft_html = (f'<section class="hand drafts"><h2>How this poem grew on paper</h2><p class="hnote">Earlier drafts — crossings-out and all — before the final version.</p>{"".join(fig(k, c) for k, c in drafts)}</section>') if drafts else ''
    imgs = "".join(f'<img src="../images/{k}.jpg" alt="{E(p["title"])} by {NAME}{" — handwritten original" if "handwritten" in k else ""}" loading="lazy" decoding="async">' for k in p["img"])
    tcls = lambda q: "te" if q["lang"] == "te" else ""
    page = head(title, desc, url, img, p["lang"], ld, search, 1) + f"""<body class="poempage">
<div class="inkline" aria-hidden="true"><i id="ink"></i><b id="drop"></b></div>
<header class="top"><a href="../index.html">{NIB_SMALL}Bleeding Ink</a><a class="muted" href="../about.html">{NAME}</a></header>
<style>
.poem{{padding:14px 22px 8px;max-width:680px;margin:0 auto;text-align:center}}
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
.hand{{max-width:680px;margin:50px auto 0;padding:0 22px}}
.hand h2{{font-size:24px;text-align:center;margin-bottom:6px}}
.hnote{{text-align:center;color:var(--muted);font-style:italic;font-size:16px;margin:0 0 18px}}
.hand figure,.orig figure{{margin:0 0 22px}}
.hand img{{display:block;width:100%;height:auto;border-radius:4px;box-shadow:0 3px 18px rgb(0 0 0/.16)}}
.hand figcaption{{text-align:center;font-size:15px;color:var(--muted);margin-top:8px}}
.drafts img{{opacity:.95}}
.votes{{margin:30px auto 0;text-align:center}}
.vq{{margin:0 0 10px;color:var(--muted);font-style:italic;font-size:17px}}
.vb{{display:inline-flex;align-items:center;gap:8px;min-height:44px;padding:0 18px;margin:0 5px;border-radius:999px;border:1.5px solid var(--line);background:var(--card);color:var(--ink);font:inherit;font-size:16px;cursor:pointer}}
.vb svg{{width:20px;height:20px;color:var(--pen)}}
.vb.dn svg{{transform:rotate(180deg)}}
.vb[aria-pressed=true]{{border-color:var(--pen);background:var(--pen);color:var(--bg)}}
.vb[aria-pressed=true] svg{{color:var(--bg)}}
.vb:focus-visible{{outline:3px solid var(--pen);outline-offset:3px}}
.vmsg{{min-height:1.2em;font-size:14px;color:var(--muted);margin:8px 0 0}}
.prof{{width:min(460px,calc(100% - 44px));margin:46px auto 0;padding:22px 24px;border:1px solid var(--line);background:var(--card)}}
.prof h2{{font-size:22px;text-align:center;margin-bottom:14px}}
.pnote{{font-style:italic;margin:16px 0 8px;font-size:17px;line-height:1.5}}
.byai{{color:var(--muted);font-size:14px;margin:0}}
.back a{{color:var(--muted)}}
</style>
<main>
<article class="poem">
<svg class="vig" id="vig" data-slug="{p['slug']}" viewBox="0 0 400 160" aria-hidden="true"></svg>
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
<div class="votes" id="votes" data-slug="{p['slug']}" hidden>
<p class="vq">Did this poem speak to you?</p>
<button type="button" class="vb" data-v="like" aria-pressed="false">{THUMB}<span class="vl">Like</span> <b>0</b></button>
<button type="button" class="vb dn" data-v="dislike" aria-pressed="false">{THUMB}<span class="vl">Dislike</span> <b>0</b></button>
<p class="vmsg" id="vmsg" aria-live="polite"></p>
</div>
</article>
{hand_html}{draft_html}{profile(p['slug'])}{f'<section class="orig"><h2>Designed image for sharing</h2><p class="hnote">Made later from the written poem, to share on WhatsApp and social media.</p>{imgs}</section>' if imgs else ''}
<a class="follow" href="{nxt['slug']}.html"><small>Follow the river to the next poem</small><span class="{tcls(nxt)}">{E(nxt['title'])} →</span></a>
<p class="back"><a href="{prev['slug']}.html">← {E(prev['title'])}</a> · <a href="../index.html">All poems</a></p>
</main>
{FOOT.replace('{up}', '../')}
<script src="../scenes.js"></script><script src="../vignette.js"></script>
<script>{{
const b=document.getElementById('copy');
b.addEventListener('click',async()=>{{try{{await navigator.clipboard.writeText(b.dataset.url);b.textContent='Link copied'}}catch(e){{b.textContent=b.dataset.url}}}});
const els=[...document.querySelectorAll('.body p'),document.getElementById('sign')];
if('IntersectionObserver' in window){{const io=new IntersectionObserver(es=>{{for(const e of es)if(e.isIntersecting){{e.target.classList.add('in');io.unobserve(e.target)}}}},{{rootMargin:'0px 0px -12% 0px'}});els.forEach(el=>io.observe(el))}}else els.forEach(el=>el.classList.add('in'));
const ink=document.getElementById('ink'),drop=document.getElementById('drop');
function prog(){{const h=document.documentElement.scrollHeight-innerHeight;const f=h>0?Math.min(1,scrollY/h):1;ink.style.transform='scaleY('+f+')';drop.style.top=(f*100)+'%'}}
addEventListener('scroll',prog,{{passive:true}});addEventListener('resize',prog);prog();
const box=document.getElementById('votes'),slug=box.dataset.slug,API='{VOTES_API}',K='pv:'+slug,msg=document.getElementById('vmsg');
const btn={{like:box.querySelector('[data-v=like]'),dislike:box.querySelector('[data-v=dislike]')}};
let mine=null,counts={{like:0,dislike:0}},busy=false;
try{{mine=localStorage.getItem(K)}}catch(e){{}}
if(mine!=='like'&&mine!=='dislike')mine=null;
function show(){{for(const k of ['like','dislike']){{btn[k].querySelector('b').textContent=String(counts[k]||0);btn[k].setAttribute('aria-pressed',String(mine===k))}}}}
fetch(API).then(r=>r.json()).then(d=>{{if(!d.ok)return;const c=(d.poems||{{}})[slug];if(c)counts={{like:+c.like||0,dislike:+c.dislike||0}};show();box.hidden=false}}).catch(()=>{{}});
for(const k of ['like','dislike'])btn[k].addEventListener('click',async()=>{{
 if(busy)return;busy=true;const prev=mine,next=mine===k?null:k,old={{...counts}};
 if(prev)counts[prev]=Math.max(0,counts[prev]-1);if(next)counts[next]=(counts[next]||0)+1;mine=next;show();msg.textContent='';
 try{{const r=await fetch(API,{{method:'POST',headers:{{'Content-Type':'application/json'}},body:JSON.stringify({{slug,vote:next,prev}})}});const d=await r.json();if(!d.ok)throw new Error(d.error||'x');counts={{like:+d.counts.like||0,dislike:+d.counts.dislike||0}};try{{next?localStorage.setItem(K,next):localStorage.removeItem(K)}}catch(e){{}};show();msg.textContent=next?'Thank you!':''}}
 catch(e){{counts=old;mine=prev;show();msg.textContent='Could not save your vote — please try again.'}}
 busy=false}});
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
    cards += f"""<li class="stop" data-slug="{p['slug']}"><a class="card" href="poems/{p['slug']}.html">
<span class="lg"><span class="vc" data-s="{p['slug']}"></span>{'తెలుగు' if te else 'English'}{' · ✍ handwritten original' if p['slug'] in HAND else ''}</span>
<h3 class="{'te' if te else ''}">{E(p['title'])}</h3>
{f'<span class="s">{E(p["sub"])}</span>' if p.get('sub') else ''}
<span class="fl {'te' if te else ''}">{fl}…</span>
<span class="go">Read the poem <b>→</b></span>
</a><span class="jumper" aria-hidden="true"><svg viewBox="-22 -12 44 24"><path fill="var(--pen)" d="M-16 0 Q-2 -11 12 0 Q-2 11 -16 0 Z M11 0 L20 -8 L20 8 Z"/><circle cx="-9" cy="-2" r="1.8" fill="var(--card)"/><path d="M-2 -5 Q2 0 -2 5" stroke="var(--card)" stroke-width="1.4" fill="none"/></svg></span><span class="splash" aria-hidden="true"></span></li>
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
<g clip-path="url(#flow)"><path id="rv" fill="var(--pen)"/><path id="bk1" class="bank"/><path id="bk2" class="bank"/><path id="sh1" class="shine"/><path id="sh2" class="shine s2"/><path id="sh3" class="shine s3"/></g>
<g id="deco"></g>
<g id="drip"></g>
<g id="boat">
<path class="d" d="M-7 -26 Q-15 -42 -24 -54 M7 -26 Q15 -42 24 -54" opacity=".5"><animate attributeName="opacity" values=".55;.15;.55" dur="2.4s" repeatCount="indefinite"/></path>
<g><animateTransform attributeName="transform" type="rotate" values="-4;4;-4" dur="3.2s" repeatCount="indefinite"/><animateTransform attributeName="transform" type="scale" additive="sum" values="1;1.05;1" dur="2.6s" repeatCount="indefinite"/>
<path class="d" fill="var(--card)" d="M0 26 L11 11 L11 -15 L0 -24 L-11 -15 L-11 11 Z"/>
<path class="d" fill="var(--card)" d="M-11 -15 L0 -5 L11 -15 L11 11 L0 3 L-11 11 Z"/>
<path class="d" d="M0 -24 V-5 M0 3 V26" opacity=".7"/></g></g></svg>
<style>
#river{{position:absolute;left:0;top:0;width:100%;pointer-events:none;z-index:0;overflow:visible}}
#rv{{opacity:.84}}
.bank{{fill:none;stroke:var(--pen);stroke-width:1.6;stroke-linecap:round;opacity:.9}}
.shine.s3{{stroke-width:1.2;stroke-dasharray:10 70;animation-duration:5s;opacity:.28}}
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
<p class="te">{TE_NAME}</p>
<p class="te">ఇంగ్లీష్ మరియు తెలుగు కవితలు · Poems in English &amp; Telugu</p>
</div>
</header>

<style>
.feat{{position:relative;z-index:1;max-width:560px;margin:26px auto 0;padding:26px 22px;text-align:center;background:var(--card);border:1px solid var(--line);box-shadow:0 6px 28px rgb(0 0 0/.07)}}
.feat q{{display:block;font-style:italic;font-size:clamp(22px,5.8vw,29px);line-height:1.35;color:var(--pen);quotes:none}}
.feat a{{display:inline-block;margin-top:12px;font-size:16px}}
.hint{{margin:14px 0 0;color:var(--muted);font-style:italic;font-size:16px}}
</style>
<section class="feat" aria-label="A line from Naivedyam">
<q>We could not offer You a single thing<br>You gave us<br>in its purest form.</q>
<a href="poems/naivedyam.html">Read “Naivedyam”</a>
<p class="hint">Scroll down and follow the paper boat. Wherever you stop, it docks — and a fish leaps onto that poem.</p>
</section>

<style>
.journey{{position:relative;z-index:1;list-style:none;margin:0 auto;padding:210px 18px 40px;max-width:760px}}
.stop{{margin:0 0 210px}}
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
.stop{{position:relative}}
.go{{display:inline-block;margin-top:14px;font-size:16px;color:var(--pen);opacity:.6;transition:opacity .4s}}
.go b{{display:inline-block;font-weight:400;transition:transform .4s}}
.called .card{{box-shadow:0 0 0 2px var(--pen),0 10px 34px rgb(0 0 0/.14);transform:rotate(0)}}
.called .go{{opacity:1}}.called .go b{{animation:nudge 1s ease-in-out infinite}}
@keyframes nudge{{50%{{transform:translateX(6px)}}}}
.jumper{{position:absolute;left:var(--fx,50%);top:-34px;width:40px;height:22px;margin-left:-20px;opacity:0;pointer-events:none;z-index:3}}
.jumper svg{{display:block;width:100%;height:100%}}
.called .jumper{{animation:leap 3.2s ease-in-out .3s infinite}}
@keyframes leap{{0%{{transform:translate(0,12px) rotate(-70deg);opacity:0}}8%{{opacity:1}}38%{{transform:translate(var(--dx),-60px) rotate(0deg)}}62%{{transform:translate(calc(var(--dx) * 2),44px) rotate(60deg);opacity:1}}68%{{transform:translate(calc(var(--dx) * 2),36px) rotate(40deg)}}74%{{transform:translate(calc(var(--dx) * 2),44px) rotate(60deg)}}80%{{transform:translate(calc(var(--dx) * 2),40px) rotate(50deg)}}92%{{opacity:1}}100%{{transform:translate(calc(var(--dx) * 2),44px) rotate(60deg);opacity:0}}}}
.splash{{position:absolute;left:var(--fx,50%);top:-26px;width:36px;height:10px;margin-left:-18px;border:1.6px solid var(--pen);border-radius:50%;opacity:0;pointer-events:none;z-index:2}}
.called .splash{{animation:splash 3.2s ease-out .3s infinite}}
@keyframes splash{{0%{{transform:scale(.3);opacity:.9}}25%{{transform:scale(1.4);opacity:0}}100%{{opacity:0}}}}
.intro{{position:relative;z-index:1;text-align:center;color:var(--muted);font-style:italic;margin:130px 20px -70px;font-size:17px}}
</style>
<main>
<ol class="journey" id="journey">
{cards}</ol>

<style>
.about{{position:relative;z-index:1;max-width:560px;margin:170px auto 0;padding:24px 24px 10px;background:var(--card);border:1px solid var(--line)}}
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
<script src="scenes.js"></script><script src="river.js"></script>
<script>{{fetch('{VOTES_API}').then(r=>r.json()).then(d=>{{if(!d.ok)return;for(const el of document.querySelectorAll('.vc')){{const c=(d.poems||{{}})[el.dataset.s];if(c&&(+c.like||+c.dislike))el.textContent='👍 '+(+c.like||0)+'  👎 '+(+c.dislike||0)+' · '}}}}).catch(()=>{{}})}}</script>
</body>
</html>
"""
open(f"{OUT}/index.html", "w").write(home)

# ---------------- about ----------------
avg = [sum(R[p['slug']][0][i] for p in POEMS) / len(POEMS) for i in range(5)]
order_d = sorted(range(5), key=lambda i: -avg[i])
top3 = sorted(POEMS, key=lambda p: -sum(R[p['slug']][0]))[:3]
bars = "".join(f'<div class="bar"><span class="k">{DIMS[i][0]}</span><span class="track"><b style="width:{avg[i] / 5 * 100:.0f}%"></b></span><span class="v">{avg[i]:.1f}</span><small>{DIMS[i][1]}</small></div>' for i in range(5))
about_profile = f'''<h2 id="profile">Poetic profile</h2>
<p>Every poem here carries a short “poem profile”: an honest reading on five dimensions, each from 1 to 5. Across all {len(POEMS)} poems, the averages look like this:</p>
<div class="bars">{bars}</div>
<p><b>Strongest:</b> {DIMS[order_d[0]][0].lower()} and {DIMS[order_d[1]][0].lower()} — these poems go far in thought and their endings land. <b>Signature move:</b> a closing turn that reframes everything before it. <b>Growing edge:</b> {DIMS[order_d[-1]][0].lower()} — some poems state their idea where a picture would hit harder.</p>
<p><b>Highest-rated so far:</b> {", ".join(f'<a href="poems/{p["slug"]}.html" class="{"te" if p["lang"] == "te" else ""}">{E(p["title"])}</a>' for p in top3)}.</p>
<p class="muted"><i>These readings are by Claude (AI) — one critic’s view, not a final word. Readers’ own ratings will sit beside them.</i></p>'''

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
.bars{{margin:18px 0}}
.bar{{display:grid;grid-template-columns:7.5em minmax(0,1fr) 2.4em;gap:4px 10px;align-items:center;margin:10px 0}}
.bar .k{{font-weight:600}}
.track{{height:10px;border-radius:5px;background:var(--line);overflow:hidden}}
.track b{{display:block;height:100%;background:var(--pen);border-radius:5px}}
.bar .v{{text-align:right;color:var(--pen);font-weight:600}}
.bar small{{grid-column:1/-1;color:var(--muted);font-size:14px;margin-top:-4px}}
.muted{{color:var(--muted)}}
</style>
<main class="ab">
<h1>{NAME}</h1>
<p class="aka">Also written as {SHORT} · <span class="te">{TE_NAME}</span> · Poet · Hyderabad, India</p>
<p>{NAME} writes poetry in English and Telugu. His poems ask questions — of faith and of power, of the Constitution and of ourselves, and of what we have done with the world we were given.</p>
<p>An engineer by profession and a student of law, he writes the way he thinks: by questioning. His poems are collected here under the name <a href="index.html">Bleeding Ink</a>.</p>
<p>He writes his poems by hand first, in a spiral notebook, often under the heading <i>Sphoorthi Oum</i>. Wherever a handwritten page survives, it is shown on that poem’s page — marked <b>✍ handwritten original</b> — along with earlier drafts where he kept them. The designed poem images shared on social media were made later, from the written poems.</p>
{about_profile}
<h2>Poems</h2>
<ul>{plist}</ul>
<h2>Find Durga online</h2>
<ul><li><a href="https://www.linkedin.com/in/durgapedagopu-pmp" rel="me noopener" target="_blank">LinkedIn — Durga Pedagopu</a></li><li><a href="https://www.instagram.com/durgapedagopu/" rel="me noopener" target="_blank">Instagram — @durgapedagopu</a></li><li><a href="https://www.threads.com/@durgapedagopu" rel="me noopener" target="_blank">Threads — @durgapedagopu</a></li></ul>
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
            fig = lambda k, cap: f'<figure><img src="../images/{k}.jpg" alt="{E(p["title"])} — handwritten by {NAME}" loading="lazy" decoding="async"><figcaption>{E(cap)}</figcaption></figure>'
    hand_html = (f'<section class="hand"><h2>✍ In Durga’s own handwriting</h2><p class="hnote">This poem was first written by hand in his notebook. The typed text above is copied from these pages.</p>{"".join(fig(k, c) for k, c in hand)}</section>') if hand else ''
    draft_html = (f'<section class="hand drafts"><h2>How this poem grew on paper</h2><p class="hnote">Earlier drafts — crossings-out and all — before the final version.</p>{"".join(fig(k, c) for k, c in drafts)}</section>') if drafts else ''
    imgs = "".join(f"<image:image><image:loc>{BASE}/images/{k}.jpg</image:loc></image:image>" for k in p["img"])
    sm += f"<url><loc>{u}</loc><lastmod>{TODAY}</lastmod><priority>{pr}</priority>{imgs}</url>\n"
open(f"{OUT}/sitemap.xml", "w").write(sm + "</urlset>\n")
open(f"{OUT}/robots.txt", "w").write(f"User-agent: *\nAllow: /\n\nSitemap: {BASE}/sitemap.xml\n")
open(f"{OUT}/CNAME", "w").write("durga.pedagopu.com\n")
print("built", len(POEMS), "poems")
