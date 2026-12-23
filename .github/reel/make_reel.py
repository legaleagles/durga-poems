#!/usr/bin/env python3
"""Make a 1080x1920 Instagram reel for one poem from poems.py.

Usage: python3 make_reel.py <repo_dir> <slug> <out.mp4> [<still.jpg>]
The optional still is a 1080x1920 picture of the first page, used for Stories
when the reel is longer than a Story allows (60 seconds).
"""
import html, json, subprocess, sys, wave, os, pathlib
import numpy as np
from playwright.sync_api import sync_playwright

REPO, SLUG, OUT = pathlib.Path(sys.argv[1]).resolve(), sys.argv[2], pathlib.Path(sys.argv[3]).resolve()
STILL = pathlib.Path(sys.argv[4]).resolve() if len(sys.argv) > 4 else None
sys.dont_write_bytecode = True
sys.path.insert(0, str(REPO))
import poems  # noqa: E402

P = next(p for p in poems.POEMS if p['slug'] == SLUG)
FPS = 30
W, H = 1080, 1920


def stanzas(text):
    out, cur = [], []
    for ln in text.strip('\n').split('\n'):
        if not ln.strip():
            if cur: out.append(cur); cur = []
        else:
            cur.append(ln)
    if cur: out.append(cur)
    return out


def line_html(ln):
    if ln.startswith('_'):
        return f'<em>{html.escape(ln[1:])}</em>'
    return html.escape(ln)


te = P['lang'] == 'te'
title_te = te or P['title'] != P['title'].encode('ascii', 'ignore').decode()
st_html = ''.join(
    '<p class="st">' + '<br>'.join(line_html(l) for l in s) + '</p>' for s in stanzas(P['text'])
)
sub = f'<p class="sub">{html.escape(P["sub"])}</p>' if P.get('sub') else ''
fonts = (REPO / 'fonts').as_uri()

PAGE = f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:"EB Garamond";src:url({fonts}/eb-garamond-latin-400-normal.woff2);font-weight:400}}
@font-face{{font-family:"EB Garamond";src:url({fonts}/eb-garamond-latin-600-normal.woff2);font-weight:600}}
@font-face{{font-family:"EB Garamond";src:url({fonts}/eb-garamond-latin-400-italic.woff2);font-weight:400;font-style:italic}}
@font-face{{font-family:"Noto Serif Telugu";src:url({fonts}/noto-serif-telugu-telugu-400-normal.woff2);font-weight:400}}
@font-face{{font-family:"Noto Serif Telugu";src:url({fonts}/noto-serif-telugu-telugu-600-normal.woff2);font-weight:600}}
*{{box-sizing:border-box;margin:0}}
:root{{--bg:#f6f1e6;--card:#fffdf8;--pen:#1d3a9a;--ink:#17213a}}
.d{{stroke:var(--pen);fill:none;stroke-width:1.7;stroke-linecap:round;stroke-linejoin:round}}
.vig{{position:absolute;left:40px;top:205px;width:1000px;height:400px;overflow:visible}}
html,body{{width:{W}px;height:{H}px;overflow:hidden}}
body{{background:#f6f1e6;color:#17213a;font-family:"EB Garamond",serif;position:relative}}
.paper{{position:absolute;inset:0;background:
  radial-gradient(ellipse at 50% 40%,rgba(255,253,246,.9),rgba(246,241,230,0) 60%),
  radial-gradient(ellipse at 50% 50%,rgba(0,0,0,0) 55%,rgba(120,90,40,.16) 100%)}}
.head{{position:absolute;top:150px;left:0;right:0;text-align:center;font-size:34px;font-weight:600;color:#17213a;letter-spacing:.5px}}
.head svg{{width:22px;height:30px;vertical-align:-4px;margin-right:10px;color:#1d3a9a}}
.ink{{position:absolute;left:44px;top:0;width:5px;height:100%;background:#1d3a9a;opacity:.55;transform-origin:top;transform:scaleY(0);border-radius:3px}}
.stage{{position:absolute;left:96px;right:96px;top:640px;bottom:440px}}
.pg{{position:absolute;inset:0;display:flex;flex-direction:column;justify-content:center;text-align:center}}
h1{{font-size:{'84px' if title_te else '100px'};font-weight:600;line-height:{1.4 if title_te else 1.08};{'font-family:"Noto Serif Telugu",serif;' if title_te else ''}}}
.sub{{font-style:italic;color:#5d6478;font-size:40px;margin-top:10px}}
.orn{{width:200px;height:24px;margin:34px auto 40px;color:#1d3a9a;display:block}}
.st{{font-size:{'54px' if te else '58px'};line-height:{1.95 if te else 1.55};margin-bottom:.9em;{'font-family:"Noto Serif Telugu",serif;' if te else ''}}}
.st:last-child{{margin-bottom:0}}
em{{color:#1d3a9a;font-style:{'normal' if te else 'italic'}}}
.end .big{{font-size:46px;color:#5d6478;font-style:italic}}
.end .url{{font-size:78px;font-weight:600;color:#1d3a9a;margin:18px 0 26px;line-height:1.1}}
.end .bio{{display:inline-block;font-size:40px;border:3px solid #1d3a9a;color:#1d3a9a;border-radius:999px;padding:10px 38px}}
.end .who{{font-size:44px;margin-top:60px;font-style:italic}}
.fx{{opacity:0}}
</style></head><body><div class="paper"></div><div class="ink" id="ink"></div>
<div class="head"><svg viewBox="0 0 24 32"><path d="M3 2h18v6l-4 12l-5 10l-5-10l-4-12z" fill="currentColor"/><path d="M12 29V15" stroke="#f6f1e6" stroke-width="1.4"/><circle cx="12" cy="13" r="2.2" fill="#f6f1e6"/></svg>Bleeding Ink</div>
<svg class="vig" id="vig" data-slug="{SLUG}" viewBox="0 0 400 160"></svg>
<script src="{(REPO/"scenes.js").as_uri()}"></script><script src="{(REPO/"vignette.js").as_uri()}"></script>
<div class="stage" id="stage"></div>
<div id="src" style="display:none">
 <div class="intro"><h1>{html.escape(P['title'])}</h1>{sub}
 <svg class="orn" viewBox="0 0 130 16"><path d="M2 8h48M80 8h48" stroke="currentColor" stroke-width="1.4"/><path d="M65 2l6 6-6 6-6-6z" fill="currentColor"/></svg></div>
 {st_html}
</div>
<script>
const TE={'true' if te else 'false'};
const stage=document.getElementById('stage'), src=document.getElementById('src');
const items=[...src.children];
// Paginate: greedily fill pages with stanzas measured in the stage.
const pages=[]; let pg=null;
function newPage(){{pg=document.createElement('div');pg.className='pg';stage.appendChild(pg);pages.push(pg);}}
newPage();
for(const it of items){{
  pg.appendChild(it);
  if(pg.scrollHeight>stage.clientHeight+2 && pg.children.length>1){{pg.removeChild(it);newPage();pg.appendChild(it);}}
}}
const endPg=document.createElement('div');endPg.className='pg end';
endPg.innerHTML='<p class="big">Read the full poem</p><p class="url">durga.pedagopu.com</p><p><span class="bio">link in bio</span></p><p class="who">Durga Sankar Pedagopu</p>';
stage.appendChild(endPg);pages.push(endPg);
// Timeline
const perLine=TE?2.3:1.9, fadeIn=1.2, fadeOut=0.8;
const ev=[]; let t=0.6;
pages.forEach((p,i)=>{{
  const start=t;
  [...p.children].forEach(el=>{{
    el.classList.add('fx');
    let lines=el.classList.contains('st')?el.querySelectorAll('br').length+1:(el.classList.contains('intro')?1.4:0.5);
    ev.push({{el,at:t}}); t+=Math.max(1.0,lines*perLine);
  }});
  t+= (p.classList.contains('end')?1.5:1.2);
  if(i===0) window.STILL_T=t-0.05;
  ev.push({{page:p,start,out:t}}); t+=fadeOut+0.2;
}});
window.DURATION=+(t).toFixed(2);
const ease=x=>x<0?0:x>1?1:x*x*(3-2*x);
window.render=function(T){{
  for(const e of ev){{
    if(e.el){{const k=ease((T-e.at)/fadeIn);e.el.style.opacity=k;e.el.style.filter=k<1?`blur(${{(1-k)*8}}px)`:'none';e.el.style.transform=`translateY(${{(1-k)*14}}px)`;}}
    else{{const k=1-ease((T-e.out)/fadeOut);e.page.style.opacity=(T<e.start?0:k);}}
  }}
  const V=document.getElementById('vig');if(V.pauseAnimations){{V.pauseAnimations();V.setCurrentTime(T);}}
  document.getElementById('ink').style.transform=`scaleY(${{Math.min(1,T/window.DURATION)}})`;
}};
</script></body></html>"""

import tempfile
OUT.parent.mkdir(parents=True, exist_ok=True)
work = pathlib.Path(tempfile.mkdtemp(prefix=f'reel-{SLUG}-'))
work.mkdir(parents=True, exist_ok=True)
(work / 'reel.html').write_text(PAGE, encoding='utf-8')


def music(dur, path, sr=44100):
    """Soft tanpura-style drone (Pa-Sa-Sa-Sa) + warm pad. Synthesised here, so it is copyright-free."""
    n = int(dur * sr)
    out = np.zeros(n + sr * 4)
    sa = 138.59  # C#3
    rng = np.random.default_rng(7)

    def pluck(freq, length):
        N = int(sr / freq); buf = rng.uniform(-1, 1, N); m = int(length * sr)
        y = np.empty(m); idx = 0
        for i in range(m):
            y[i] = buf[idx]; nxt = (idx + 1) % N
            buf[idx] = 0.4985 * (buf[idx] + buf[nxt]); idx = nxt
        return y * np.exp(-np.linspace(0, 2.2, m))

    cycle = [sa * 0.75, sa, sa, sa / 2]  # Pa, Sa, Sa, low Sa
    notes = {f: pluck(f, 3.6) for f in set(cycle)}
    t, i = 0.0, 0
    while t < dur:
        s = int(t * sr); y = notes[cycle[i % 4]]
        out[s:s + len(y)] += y * 0.32
        t += 1.05 if i % 4 != 3 else 1.6; i += 1
    tt = np.arange(len(out)) / sr
    pad = sum(a * np.sin(2 * np.pi * f * tt) for f, a in
              [(sa, .10), (sa * 1.5, .06), (sa * 2, .05), (sa * 3, .02), (sa / 2, .08)])
    pad *= 0.6 + 0.4 * np.sin(2 * np.pi * tt / 9)
    out += pad
    out = out[:n]
    env = np.minimum(1, np.minimum(np.arange(n) / (2.5 * sr), (n - np.arange(n)) / (3 * sr)))
    out *= env
    out = out / np.max(np.abs(out)) * 0.28
    st = np.stack([out, np.roll(out, int(0.012 * sr))], 1)
    with wave.open(str(path), 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr)
        w.writeframes((st * 32767).astype('<i2').tobytes())


with sync_playwright() as pw:
    b = pw.chromium.launch()
    page = b.new_page(viewport={'width': W, 'height': H}, device_scale_factor=1)
    page.goto((work / 'reel.html').as_uri())
    page.evaluate('document.fonts.ready')
    page.wait_for_timeout(300)
    dur = page.evaluate('window.DURATION')
    music(dur, work / 'music.wav')
    frames = int(dur * FPS)
    ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', str(FPS),
                           '-c:v', 'mjpeg', '-i', '-', '-i', str(work / 'music.wav'),
                           '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p',
                           '-c:a', 'aac', '-b:a', '160k', '-shortest', '-movflags', '+faststart', str(OUT)],
                          stdin=subprocess.PIPE)
    for f in range(frames):
        page.evaluate(f'render({f / FPS})')
        ff.stdin.write(page.screenshot(type='jpeg', quality=92))
    ff.stdin.close(); ff.wait()
    if ff.returncode: sys.exit('ffmpeg failed')
    if STILL:
        page.evaluate(f"render({page.evaluate('window.STILL_T')})")
        STILL.write_bytes(page.screenshot(type='jpeg', quality=92))
    b.close()
print(json.dumps({'slug': SLUG, 'seconds': dur, 'out': str(OUT)}))
