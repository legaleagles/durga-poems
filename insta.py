"""Makes the Instagram picture (1080x1350) for each poem: painting, a few lines, the site address.
Run after build.py when a poem is added:  python3 insta.py [slug ...]   (needs playwright)
LINES must be copied exactly from the poem; "/" starts a new line, "//" a gap."""
import html, os, sys
from poems import POEMS

LINES = {
 "naivedyam": "We could not offer You a single thing/You gave us/in its purest form.",
 "republic-day": "What is August 15,/If we couldn’t achieve January 26?",
 "prashniste": "అర్ధ సత్యాలు… అంధ విశ్వాసాలు…/కళ్లతో వింటారు… చెవులతో చూస్తారు…",
 "accomplices": "We are not silent spectators./We are Accomplices.",
 "if-i-believe-in-god": "If I believe in God —/why should I worry/about my religion?",
 "vidyarthula-poratam": "ఆ చేతులకు సంకెళ్లు కాదు,/సమాధానాలు కావాలి.",
 "i-must-be-god": "I must be God but people call me/Tree and they pledge to save me./I am the one saving them.",
 "i-am-the-endless-ocean": "I am the endless ocean./Yet I am too tiny/before human greed.",
 "not-for-yourself": "Drain Yourself of You —/Like a cup emptied,/You can hold the rain.",
 "andaru-rajulaite": "అందరూ రాజులైతే… మరి సేవకులు ఎవరు?",
 "the-destroyers-song": "Birds fly — the dance of air./Birds chirp — the song of sound.//Human vision — the birth of greed.",
 "mana-kosame": "దేవుడు నిజమే అయితే, అందరూ తన బిడ్డలే అయితే…/అందరిలోనూ దేవుడే ఉన్నట్టయితే…/మరి ఎందుకు ఈ తారతమ్యాలు…!",
 "rahuvata-ketuvata": "రాహు ప్రభావం కొన్ని నిమిషాలే;/‘అతి’ నీతి నాయకుల అధికారం/మనకు అంధకారం, భవిష్యత్తు బానిసత్వం.",
 "punyam": "Punyam is not a reward point/you earn for good deeds/and redeem for the bad.",
 "understand-the-constitution": "The Constitution isn’t broken./The system is.",
 "repati-mana-kashtaniki": "రేపు అనేది ఒక కల,/నిన్న అనేది ఒక కథ,",
 "future-the-biggest-fear": "We cry about the unhappy past,/And worry about the uncertain future,/And forget the present.",
 "eye": "Eyes are not only windows;/They are mirrors that return your own reflection.",
 "believe-in-god": "Religion needs you — not the other way around.",
 "chutney": "As we reach the last idli,/we have plenty of chutney/but no idlis left.",
 "fastag": "So many names for one small sticker,/and I am still in the queue.",
 "too-good": "On the top floor, they named my price./My shyness turned to shame./“Too good for the hungry.”",
 "happy-new-year-2027": "Like the Earth,/moving from darkness towards light,//Let’s move/with purpose and hope,/empowering those in need.",
 "we-the-people": "It begins with “We, the People” –/not “We, the Well-Connected.”",
}
COL = dict(faith="#7a4a12", power="#8e1b2e", law="#1d3a9a", self="#55307f", earth="#14604a")
CSS = """body{width:1080px;height:1350px;margin:0;background:#f6f1e6;color:#17213a;overflow:hidden;text-align:center}
.card{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center}
.p{width:930px;height:618px;margin-top:10px;flex:none}.p svg{width:100%;display:block}
h1{font-size:64px;color:var(--i);margin:16px 50px 0;flex:none;line-height:1.05}h1.te{font-size:54px;line-height:1.45;margin-top:2px}
.q{flex:1;display:flex;flex-direction:column;justify-content:center;font-style:italic;font-size:60px;line-height:1.26;padding:0 64px;text-wrap:balance}
.q.te{font-style:normal;font-size:50px;line-height:1.62}.q i{height:22px}
.f{flex:none;width:100%;box-sizing:border-box;background:var(--i);color:#fffdf8;padding:24px 50px 28px;font-size:31px;line-height:1.35}.f b{display:block;font-size:45px;line-height:1.2;letter-spacing:.01em}
.n{flex:none;font-size:31px;color:#5d6478;margin:0 0 26px}"""


def check():
    for p in POEMS:
        have = {l.lstrip("_").replace("*", "") for l in p["text"].split("\n")}
        for l in LINES[p["slug"]].replace("//", "/").split("/"):
            assert l in have, (p["slug"], l)


def main(only):
    from playwright.sync_api import sync_playwright
    from build import ink
    here = os.path.dirname(os.path.abspath(__file__)); os.makedirs(here + "/images/insta", exist_ok=True); tmp = here + "/_insta.html"
    with sync_playwright() as pw:
        b = pw.chromium.launch(); g = b.new_page(viewport=dict(width=1080, height=1350), reduced_motion="reduce")
        for p in POEMS:
            if only and p["slug"] not in only: continue
            te = "te" if p["lang"] == "te" else ""; E = html.escape
            q = "<i></i>".join("".join(f"<div>{E(l)}</div>" for l in s.split("/")) for s in LINES[p["slug"]].split("//"))
            name = "దుర్గ శంకర్ పెదగోపు" if te else "Durga Sankar Pedagopu"
            open(tmp, "w").write(f'<!DOCTYPE html><html data-theme="light"><meta charset="utf-8"><link rel="stylesheet" href="paint.css"><link rel="stylesheet" href="style.css"><style>{CSS}</style><script src="paintings.js"></script><body class="{ink(p)}"><div class="card"><div class="p" id="p"></div><h1 class="{te}">{E(p["title"])}</h1><div class="q {te}">{q}</div><div class="n {te}">— {name}</div><div class="f">Read the full poem at<b>durga.pedagopu.com</b></div></div><script>document.getElementById("p").innerHTML=Paint.painting("{p["slug"]}")</script>')
            g.goto("file://" + tmp); g.evaluate("document.fonts.ready"); g.wait_for_timeout(250)
            # long lines: shrink a little so the poet's own line breaks are kept
            g.evaluate("""(()=>{const q=document.querySelector('.q'),d=[...q.querySelectorAll('div')];d.forEach(x=>{x.style.whiteSpace='nowrap';x.style.width='max-content';x.style.alignSelf='center'});
              let s=parseFloat(getComputedStyle(q).fontSize);while(s>34&&(d.reduce((h,x)=>h+x.offsetHeight,0)+22*q.querySelectorAll('i').length>q.clientHeight-50||d.some(x=>x.offsetWidth>950)))q.style.fontSize=--s+'px'})()""")
            o = g.evaluate("(()=>{const q=document.querySelector('.q');return [q.scrollHeight-q.clientHeight,document.documentElement.scrollWidth]})()")
            if o[0] > 0 or o[1] > 1080: print("overflow", p["slug"], o)
            g.screenshot(path=f"{here}/images/insta/{p['slug']}.jpg", type="jpeg", quality=86)
        b.close()
    os.remove(tmp)


if __name__ == "__main__":
    check(); main(sys.argv[1:])
