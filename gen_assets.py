from playwright.sync_api import sync_playwright
import os
import os; S=os.path.dirname(os.path.abspath(__file__))
drop='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><rect width="32" height="32" rx="7" fill="#f6f1e6"/><path d="M16 4C16 4 7 15.5 7 21a9 9 0 0 0 18 0C25 15.5 16 4 16 4z" fill="#1d3a9a"/><path d="M12 21.5a4 4 0 0 0 4 4" stroke="#f6f1e6" stroke-width="1.6" fill="none" stroke-linecap="round" opacity=".7"/></svg>'
open(S+'/favicon.svg','w').write(drop)
card=f'''<html><head><style>
@font-face{{font-family:G;src:url(file://{S}/fonts/eb-garamond-latin-600-normal.woff2)}}
@font-face{{font-family:GI;src:url(file://{S}/fonts/eb-garamond-latin-400-italic.woff2)}}
@font-face{{font-family:T;src:url(file://{S}/fonts/noto-serif-telugu-telugu-400-normal.woff2)}}
body{{margin:0;width:1200px;height:630px;background:#f6f1e6;position:relative;overflow:hidden;font-family:G;color:#17213a}}
svg{{position:absolute;inset:0}}
.t{{position:absolute;left:330px;top:170px}}
h1{{font-size:118px;margin:0;line-height:1;letter-spacing:-1px}}
p{{font-family:GI;font-size:44px;margin:18px 0 0;color:#1d3a9a}}
.te{{font-family:T;font-size:28px;color:#5d6478;margin-top:16px}}
</style></head><body>
<svg viewBox="0 0 1200 630"><g transform="translate(90 40) rotate(-28 30 60) scale(1.6)"><rect x="4" y="-40" width="52" height="40" rx="3" fill="#1d3a9a" opacity=".45"/><path d="M4 0h52v30l-12 50l-14 44l-14-44l-12-50z" fill="#1d3a9a"/><path d="M30 120V58" stroke="#f6f1e6" stroke-width="2.4"/><circle cx="30" cy="54" r="6" fill="#f6f1e6"/></g>
<path d="M118 238 C 130 330 90 420 210 470 C 380 540 600 470 800 520 C 960 560 1080 540 1220 560 L1220 640 C 1060 610 960 640 790 600 C 590 550 380 610 190 540 C 60 490 110 330 112 238 Z" fill="#1d3a9a" opacity=".9"/>
<path d="M240 505 C 400 560 560 500 760 545 M860 575 C 960 590 1060 580 1180 590" stroke="#f6f1e6" stroke-width="3" fill="none" opacity=".45" stroke-linecap="round"/>
<g transform="translate(640 492)" stroke="#1d3a9a" stroke-width="3" fill="#fffdf8" stroke-linejoin="round"><path d="M-42 -6 L-22 14 L22 14 L42 -6 L15 -6 L0 -36 L-15 -6 Z"/><path d="M-15 -6 L0 14 L15 -6" fill="none"/></g>
</svg>
<div class="t"><h1>Bleeding Ink</h1><p>Poems by Durga Sankar Pedagopu</p><div class="te">ఇంగ్లీష్ మరియు తెలుగు కవితలు · durga.pedagopu.com</div></div>
</body></html>'''
open('/home/claude/card.html','w').write(card)
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':1200,'height':630})
    pg.goto('file:///home/claude/card.html');pg.wait_for_timeout(600);pg.screenshot(path=S+'/images/share-card.jpg',type='jpeg',quality=88)
    for size,name in [(32,'favicon-32.png'),(180,'apple-touch-icon.png')]:
        pg.set_viewport_size({'width':size,'height':size});pg.set_content(f'<html><body style="margin:0">{drop.replace("<svg ",f"<svg width=\"{size}\" height=\"{size}\" ")}</body></html>');pg.screenshot(path=S+'/'+name,omit_background=True)
    b.close()
print('ok')
