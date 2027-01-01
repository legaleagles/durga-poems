"""Makes the Instagram pictures (1080x1350) for each poem. The whole poem is always shown, never trimmed:
short poems fit one picture, longer ones continue over several to swipe through.
When a poem is added or edited:  python3 insta.py [slug ...] && python3 build.py   (needs playwright)"""
import glob, html, os, sys
from poems import POEMS

E = html.escape
FOOT = 92      # colour band with the site address
CSS = """body{width:1080px;height:1350px;margin:0;background:#f6f1e6;color:#17213a;overflow:hidden;text-align:center}
.card{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center}
.p{flex:none;margin-top:16px;aspect-ratio:3/2}.p svg{width:100%;display:block}
h1{font-size:66px;color:var(--i);margin:8px 40px 0;flex:none;line-height:1.05}h1.te{font-size:54px;line-height:1.4;margin-top:0}
.hd{flex:none;margin-top:38px;font-size:32px;font-style:italic;color:var(--i)}.hd.te{font-style:normal;font-size:28px}
.q{flex:1;display:flex;flex-direction:column;justify-content:center;min-height:0;width:980px}
.q p,#m p{margin:0 0 .5em;line-height:1.27;text-wrap:balance}.q p:last-child{margin-bottom:0}
.te.q p,#m.te p{line-height:1.62}.q em,#m em{color:var(--i)}
#m{width:980px;position:absolute;visibility:hidden}
.n{flex:none;font-size:30px;font-style:italic;color:var(--i);margin:0 0 16px}.n.te{font-style:normal;font-size:27px}
.sw{flex:none;font-size:28px;color:#5d6478;margin:0 0 16px}
.f{flex:none;width:100%;height:92px;display:grid;place-content:center;background:var(--i);color:#fffdf8;font-size:38px;font-weight:600}"""


def split(hs, gap, first, rest, last):
    """Fewest pictures that hold every stanza, filled as evenly as possible."""
    n = len(hs); best = {0: (0, 0, [])}
    for i in range(1, n + 1):
        for j in range(i):
            if j not in best: continue
            h = sum(hs[j:i]) + gap * (i - j - 1); cap = first if j == 0 else rest - (last if i == n else 0)
            if h > cap: continue
            c = (best[j][0] + 1, best[j][1] + (1 - h / cap) ** 2, best[j][2] + [(j, i)])
            if i not in best or c[:2] < best[i][:2]: best[i] = c
    return best[n][2]


def main(only):
    from playwright.sync_api import sync_playwright
    from build import ink, stanzas
    here = os.path.dirname(os.path.abspath(__file__)); out = here + "/images/insta"; os.makedirs(out, exist_ok=True); tmp = here + "/_insta.html"
    with sync_playwright() as pw:
        b = pw.chromium.launch(); g = b.new_page(viewport=dict(width=1080, height=1350), reduced_motion="reduce")

        def page(body, cls):
            open(tmp, "w").write(f'<!DOCTYPE html><html data-theme="light"><meta charset="utf-8"><link rel="stylesheet" href="paint.css"><link rel="stylesheet" href="style.css"><style>{CSS}</style><script src="paintings.js"></script><body class="{cls}">{body}')
            g.goto("file://" + tmp); g.evaluate("document.fonts.ready"); g.wait_for_timeout(200)

        for p in POEMS:
            slug = p["slug"]
            if only and slug not in only: continue
            te = "te" if p["lang"] == "te" else ""; ps = stanzas(p["text"]).split("\n")
            page(f'<h1 class="{te}" id="t">{E(p["title"])}</h1><div id="m" class="{te}">{"".join(ps)}</div>', ink(p))
            th = g.evaluate("t.offsetHeight") + 8
            def measure(fs): return g.evaluate("fs=>{m.style.fontSize=fs+'px';return [...m.querySelectorAll('p')].map(x=>x.getBoundingClientRect().height)}", fs)
            room = 1350 - FOOT - 16 - th      # painting + text + line under the text
            big, small = (40, 34) if te else (48, 37); plan = None
            for fs in range(big, small - 1, -1):
                hs = measure(fs); T = sum(hs) + fs * .5 * (len(hs) - 1)
                if room - 54 - T - 30 >= 330: plan = [(0, len(hs))]; break
            if not plan:
                fs = big; hs = measure(fs); plan = split(hs, fs * .5, room - 54 - 30 - 400, 1350 - FOOT - 80 - 54 - 60, 0)
            for f in glob.glob(f"{out}/{slug}.jpg") + glob.glob(f"{out}/{slug}-[0-9]*.jpg"): os.remove(f)
            N = len(plan); name = "దుర్గ శంకర్ పెదగోపు" if te else "Durga Sankar Pedagopu"
            for k, (i, j) in enumerate(plan):
                T = sum(hs[i:j]) + fs * .5 * (j - i - 1)
                if k == 0:
                    ph = min(600, room - 54 - 30 - T); top = f'<div class="p" id="p" style="height:{ph:.0f}px"></div><h1 class="{te}">{E(p["title"])}</h1>'
                else: top = f'<div class="hd {te}">{E(p["title"])}</div>'
                end = f'<div class="n {te}">— {name}</div>' if k == N - 1 else f'<div class="sw">{k + 1} / {N} · swipe →</div>'
                page(f'<div class="card">{top}<div class="q {te}" style="font-size:{fs}px">{"".join(ps[i:j])}</div>{end}<div class="f">durga.pedagopu.com</div></div><script>const e=document.getElementById("p");if(e)e.innerHTML=Paint.painting("{slug}")</script>', ink(p))
                o = g.evaluate("(()=>{const q=document.querySelector('.q');return q.scrollHeight-q.clientHeight})()")
                if o > 0: print("overflow", slug, k + 1, o)
                g.screenshot(path=f"{out}/{slug}-{k + 1}.jpg", type="jpeg", quality=86)
            assert [x for a, c in plan for x in range(a, c)] == list(range(len(ps))), slug    # nothing trimmed
            print(slug, N, fs)
        b.close()
    os.remove(tmp)


if __name__ == "__main__":
    main(sys.argv[1:])
