import html, json, os
from poems import POEMS

BASE = "https://durga.pedagopu.com"
NAME = "Durga Sankar Pedagopu"
OUT = os.path.dirname(os.path.abspath(__file__))
FONTS = ''
E = html.escape

def stanzas(text):
    out = []
    for block in text.strip().split("\n\n"):
        lines = []
        for ln in block.split("\n"):
            if ln.startswith("_"):
                lines.append(f"<em>{E(ln[1:])}</em>")
            else:
                lines.append(E(ln))
        out.append("<p>" + "<br>".join(lines) + "</p>")
    return "\n".join(out)

def plain(text):
    return "\n".join(l.lstrip("_") for l in text.strip().split("\n"))

def first_lines(p, n=2):
    ls = [l.lstrip("_") for l in p["text"].strip().split("\n") if l.strip()]
    return " / ".join(ls[:n])

def head(title, desc, url, img, extra="", lang="en", search=""):
    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)}</title>
<meta name="claude:search" content="{E(search)}">
<meta name="description" content="{E(desc)}">
<meta name="author" content="{NAME}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="article">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{img}">
<meta property="og:site_name" content="Bleeding Ink — {NAME}">
<meta name="twitter:card" content="summary_large_image">
{FONTS}
<link rel="stylesheet" href="{'' if url.endswith('/') else '../'}style.css">
{extra}
</head>
"""

FOOT = f"""<footer>© 2026 {NAME}. All poems are his original work.<br>Please share them freely — with his name.</footer>"""

# ---------- poem pages ----------
os.makedirs(f"{OUT}/poems", exist_ok=True)
for i, p in enumerate(POEMS):
    url = f"{BASE}/poems/{p['slug']}.html"
    img = f"{BASE}/images/{p['img'][0]}.jpg"
    te = p["lang"] == "te"
    t_disp = p["title"] + (f" ({p['sub']})" if te and p.get("sub") else "")
    title = f"{t_disp} — a poem by {NAME}"
    lang_word = "Telugu" if te else "English"
    desc = f"{lang_word} poem by {NAME}: {first_lines(p)}…"
    ld = {"@context": "https://schema.org", "@type": "CreativeWork", "genre": "Poetry",
          "name": p["title"], "inLanguage": p["lang"], "url": url, "image": img,
          "author": {"@type": "Person", "name": NAME, "url": BASE + "/"},
          "text": plain(p["text"])}
    if p.get("sub"): ld["alternateName"] = p["sub"]
    extra = f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>'
    search = f"A single poem page on a personal poetry website: the poem set as text on warm paper with deep blue ink, followed by the original shared image and share buttons. {lang_word} poetry."
    prev = POEMS[i - 1] if i > 0 else None
    nxt = POEMS[i + 1] if i + 1 < len(POEMS) else None
    share_text = f"“{p['title']}” — a poem by {NAME}\n{url}"
    wa = "https://wa.me/?text=" + html.escape(__import__('urllib.parse').parse.quote(share_text))
    imgs = "".join(
        f'<img src="../images/{k}.jpg" alt="{E(p["title"])} by {NAME}{" — handwritten original" if "handwritten" in k else ""}" loading="lazy">'
        for k in p["img"])
    nav = ""
    if prev: nav += f'<a href="{prev["slug"]}.html"><small>Previous</small><span class="{"te" if prev["lang"]=="te" else ""}">{E(prev["title"])}</span></a>'
    else: nav += "<span></span>"
    if nxt: nav += f'<a class="r" href="{nxt["slug"]}.html"><small>Next</small><span class="{"te" if nxt["lang"]=="te" else ""}">{E(nxt["title"])}</span></a>'
    page = head(title, desc, url, img, extra, "te" if te else "en", search) + f"""<body>
<header class="top"><a href="../index.html">Bleeding Ink</a><span>{NAME}</span></header>
<style>
.poem{{padding:28px 20px 8px;max-width:680px;margin:0 auto;text-align:center}}
.ded{{color:var(--muted);font-style:italic;font-size:16px;margin:0 0 6px}}
.poem h1{{font-size:clamp(34px,8vw,50px);color:var(--ink)}}
.sub{{color:var(--muted);font-style:italic;margin:8px 0 0}}
.orn{{width:120px;height:14px;margin:22px auto 26px;display:block;color:var(--pen)}}
.body{{font-size:clamp(19px,4.6vw,22px);line-height:1.6}}
.body[lang=te]{{font-size:clamp(18px,4.4vw,21px);line-height:1.95}}
.body p{{margin:0 0 1.15em}}
.body em{{color:var(--pen)}}
.sign{{margin:26px 0 4px;font-style:italic;color:var(--pen);font-size:19px}}
.date{{color:var(--muted);font-size:16px;margin:0}}
.share{{display:flex;flex-wrap:wrap;gap:10px;justify-content:center;margin:28px 0 0}}
.orig{{max-width:680px;margin:48px auto 0;padding:0 20px}}
.orig h2{{font-size:20px;font-weight:400;font-style:italic;color:var(--muted);text-align:center;margin-bottom:16px}}
.orig img{{display:block;width:100%;height:auto;border-radius:6px;margin:0 auto 18px;box-shadow:0 2px 14px rgb(0 0 0/.12)}}
.pn{{max-width:680px;margin:40px auto 0;padding:0 20px;display:grid;grid-template-columns:1fr 1fr;gap:12px}}
.pn a{{display:block;padding:14px 0;text-decoration:none;color:var(--ink);border-top:1px solid var(--line)}}
.pn small{{display:block;color:var(--muted);font-size:14px}}
.pn .r{{text-align:right}}
</style>
<main>
<article class="poem">
{f'<p class="ded">{E(p["ded"])}</p>' if p.get("ded") else ''}
<h1 class="{'te' if te else ''}">{E(p['title'])}</h1>
{f'<p class="sub te">{E(p["te_title"])}</p>' if p.get("te_title") else ''}{f'<p class="sub">{E(p["sub"])}</p>' if p.get("sub") else ''}
<svg class="orn" viewBox="0 0 120 14" aria-hidden="true"><path d="M2 7h44M74 7h44" stroke="currentColor" stroke-width="1"/><path d="M60 1c3 4 3 8 0 12c-3-4-3-8 0-12z" fill="currentColor"/></svg>
<div class="body" lang="{p['lang']}">
{stanzas(p['text'])}
</div>
<p class="sign">— {NAME}</p>
{f'<p class="date">{E(p["date"])}</p>' if p.get("date") else ''}
<div class="share">
<a class="btn fill" href="{wa}" target="_blank" rel="noopener">Share on WhatsApp</a>
<button class="btn" id="copy" type="button" data-url="{url}">Copy link</button>
</div>
</article>
<section class="orig">
<h2>As first shared</h2>
{imgs}
</section>
<nav class="pn">{nav}</nav>
</main>
{FOOT}
<script>{{const b=document.getElementById('copy');b.addEventListener('click',async()=>{{try{{await navigator.clipboard.writeText(b.dataset.url);b.textContent='Link copied'}}catch(e){{b.textContent=b.dataset.url}}}})}}</script>
</body>
</html>
"""
    open(f"{OUT}/poems/{p['slug']}.html", "w").write(page)

# ---------- home ----------
rows = ""
for p in POEMS:
    te = p["lang"] == "te"
    rows += f"""<li><a href="poems/{p['slug']}.html">
<span class="lg">{'తెలుగు' if te else 'English'}</span>
<h2 class="{'te' if te else ''}">{E(p['title'])}</h2>
{f'<span class="s">{E(p["sub"])}</span>' if p.get('sub') else ''}
<span class="fl {'te' if te else ''}">{E(first_lines(p))}…</span>
</a></li>
"""

ld_home = {"@context": "https://schema.org", "@graph": [
    {"@type": "Person", "@id": BASE + "/#durga", "name": NAME,
     "alternateName": ["Durga Sankar", "Durga Pedagopu", "Pedagopu Durga Sankar"],
     "url": BASE + "/", "jobTitle": "Poet", "knowsLanguage": ["en", "te"], "homeLocation": {"@type": "Place", "name": "Hyderabad, India"}},
    {"@type": "WebSite", "name": "Bleeding Ink", "url": BASE + "/", "author": {"@id": BASE + "/#durga"}, "inLanguage": ["en", "te"]}]}

home = head(f"{NAME} — Poems | Bleeding Ink",
            f"Bleeding Ink: poems in English and Telugu by {NAME} — on faith, power, the Constitution, conscience and the world we were given.",
            BASE + "/", BASE + "/images/naivedyam.jpg",
            f'<script type="application/ld+json">{json.dumps(ld_home, ensure_ascii=False)}</script>', "en",
            "Bleeding Ink is a personal poetry website with poems in English and Telugu, each on its own page. Warm paper colours with deep blue fountain-pen ink and a drawing of a pen nib whose ink flows into a river. A poetry collection, anthology or poet's homepage.") + f"""<body>
<style>
.hero{{text-align:center;padding:8px 0 20px}}
.hero svg{{display:block;width:100%;max-width:760px;height:auto;max-height:46vh;margin:0 auto;color:var(--pen)}}
.drop{{animation:fall 3.2s ease-in infinite}}
.drop.d2{{animation-delay:1.1s}}.drop.d3{{animation-delay:2.2s}}
@keyframes fall{{0%{{transform:translateY(0);opacity:0}}12%{{opacity:1}}85%{{opacity:1}}100%{{transform:translateY(50px);opacity:0}}}}
.hero h1{{font-size:clamp(44px,11vw,72px);letter-spacing:-.01em;margin-top:-6px}}
.by{{font-size:clamp(18px,4.6vw,22px);margin:8px 0 0}}
.by b{{font-weight:600}}
.hero .te{{color:var(--muted);font-size:16px;margin:4px 0 0}}
</style>
<header class="hero">
<svg viewBox="0 0 760 330" role="img" aria-label="A fountain pen nib dripping ink that flows into a river">
<g transform="translate(80 40) rotate(20)">
<path d="M-6-34h64v32h-64z" fill="currentColor" opacity=".5"/>
<path d="M0 0h52v34l-12 54l-14 40l-14-40l-12-54z" fill="currentColor" opacity=".92"/>
<path d="M26 126V64" stroke="var(--bg)" stroke-width="2.4"/>
<circle cx="26" cy="60" r="5.5" fill="var(--bg)"/>
</g>
<circle class="drop" cx="61" cy="174" r="5" fill="currentColor"/>
<circle class="drop d2" cx="61" cy="174" r="4" fill="currentColor"/>
<circle class="drop d3" cx="61" cy="174" r="3.5" fill="currentColor"/>
<g transform="translate(0 30)">
<path d="M42 196c40-6 70 12 120 14c70 4 110-34 190-30c90 5 120 60 220 64c70 3 120-20 188-16v26c-70 0-118 26-192 22c-106-6-132-58-218-60c-76-2-116 38-190 32c-52-4-80-26-118-24z" fill="currentColor" opacity=".9"/>
<path d="M80 205c60 8 100-6 150-14M370 196c60 10 90 40 150 46M600 244c40 4 80-2 120-8" stroke="var(--bg)" stroke-width="2" fill="none" opacity=".55" stroke-linecap="round"/>
</g>
</svg>
<div class="wrap">
<h1>Bleeding Ink</h1>
<p class="by">Poems by <b>{NAME}</b></p>
<p class="te">ఇంగ్లీష్ మరియు తెలుగు కవితలు</p>
</div>
</header>

<style>
.feat{{max-width:680px;margin:6px auto 0;padding:26px 20px;text-align:center;border-block:1px solid var(--line)}}
.feat q{{display:block;font-style:italic;font-size:clamp(22px,5.6vw,28px);line-height:1.35;color:var(--pen);quotes:none}}
.feat a{{display:inline-block;margin-top:10px;font-size:16px}}
</style>
<section class="feat">
<q>We could not offer You a single thing<br>You gave us<br>in its purest form.</q>
<a href="poems/naivedyam.html">Read “Naivedyam”</a>
</section>

<style>
.list{{list-style:none;margin:18px auto 0;padding:0 20px;max-width:680px}}
.list li{{border-bottom:1px solid var(--line)}}
.list a{{display:block;padding:20px 0;text-decoration:none;color:var(--ink)}}
.lg{{display:block;font-size:14px;color:var(--muted)}}
.list h2{{font-size:clamp(26px,6.4vw,32px);margin:2px 0 0}}
.list h2.te{{font-size:clamp(23px,5.8vw,28px);line-height:1.4}}
.s{{display:block;font-style:italic;color:var(--muted);font-size:17px}}
.fl{{display:block;margin-top:6px;font-size:17px;color:var(--muted);line-height:1.5}}
.fl.te{{font-size:15.5px;line-height:1.7}}
.list a:hover h2,.list a:focus-visible h2{{color:var(--pen)}}
.sec{{max-width:680px;margin:40px auto 0;padding:0 20px}}
.sec>h2{{font-size:28px}}
</style>
<main>
<div class="sec"><h2>Poems</h2></div>
<ul class="list">
{rows}</ul>

<section class="sec about">
<h2>About</h2>
<p><b>{NAME}</b> writes poetry in English and Telugu from Hyderabad. His poems ask questions — of faith and of power, of the Constitution and of ourselves, and of what we have done with the world we were given.</p>
<p>An engineer by profession and a student of law, he writes the way he thinks: by questioning.</p>
</section>
</main>
{FOOT}
</body>
</html>
"""
open(f"{OUT}/index.html", "w").write(home)

# ---------- extras ----------
urls = [BASE + "/"] + [f"{BASE}/poems/{p['slug']}.html" for p in POEMS]
open(f"{OUT}/sitemap.xml", "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
    "".join(f"<url><loc>{u}</loc><lastmod>2026-12-13</lastmod></url>\n" for u in urls) + "</urlset>\n")
open(f"{OUT}/robots.txt", "w").write(f"User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.xml\n")
open(f"{OUT}/CNAME", "w").write("durga.pedagopu.com\n")
print("built", len(POEMS), "poems")
