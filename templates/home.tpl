<style>
@font-face{font-family:EBG;src:url(fonts/eb-garamond-latin-400-normal.woff2);font-weight:400}
@font-face{font-family:EBG;src:url(fonts/eb-garamond-latin-600-normal.woff2);font-weight:600}
@font-face{font-family:EBG;src:url(fonts/eb-garamond-latin-400-italic.woff2);font-weight:400;font-style:italic}
@font-face{font-family:NST;src:url(fonts/noto-serif-telugu-telugu-400-normal.woff2);font-weight:400;unicode-range:U+C00-C7F,U+200C-200D}
@font-face{font-family:NST;src:url(fonts/noto-serif-telugu-telugu-600-normal.woff2);font-weight:600;unicode-range:U+C00-C7F,U+200C-200D}
:root{color-scheme:light;--bg:#f6f1e6;--card:#fffdf8;--ink:#17213a;--pen:#1d3a9a;--muted:#5d6478;--line:#e1d7c3;--gold:#e2a32b;}
:root[data-theme=dark]{color-scheme:dark;--bg:#0e1422;--card:#18213a;--ink:#ece6d8;--pen:#7f9ff5;--muted:#a9b0c3;--line:#2b3658;--gold:#f2b544}
*{box-sizing:border-box;min-width:0}[hidden]{display:none!important}
body{margin:0;background:var(--bg);color:var(--ink);font:18px/1.6 EBG,NST,Georgia,"Noto Serif Telugu",serif;overflow-x:clip;transition:background .5s,color .5s}
h1,h2,h3{font-weight:600;line-height:1.08;margin:0}p{margin:0}button{font:inherit;color:inherit;cursor:pointer}
[lang=te]{line-height:1.8}a{color:inherit;text-underline-offset:3px}
:focus-visible{outline:3px solid var(--gold);outline-offset:3px}
.wrap{max-width:1120px;margin:0 auto;padding:0 20px}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
%%HEADEND%%<body class="all">

<style>
.hero{position:relative;overflow:clip}
#world{position:relative;overflow-x:clip}
.hero .wrap{position:relative;z-index:2;padding-top:26px;min-height:0}
.hero h1{font-size:clamp(58px,17.5vw,150px);letter-spacing:-.025em;line-height:.9;margin-top:10px;padding-right:0}
.by{font-size:21px;margin-top:14px}.by b{font-weight:600}.by span{display:block;color:var(--muted);font-size:17px}
#lamp{position:absolute;right:14px;top:0;width:66px;padding:0;border:0;background:none;z-index:3}
#lamp svg{display:block;width:100%;overflow:visible}
#lamp .lit{opacity:0;transition:opacity .5s}[data-theme=dark] #lamp .lit{opacity:1}
.glow{position:absolute;right:-240px;top:-190px;width:640px;height:640px;border-radius:50%;background:radial-gradient(#f2b54455,#f2b54414 45%,transparent 68%);opacity:0;transition:opacity .6s;pointer-events:none}[data-theme=dark] .glow{opacity:1}
.write{--t:calc(min(88vw,520px)*.48 - 62px);position:relative;height:calc(var(--t) + min(70vw,400px) - 4px);margin-top:-34px}
.big{position:absolute;left:50%;top:var(--t);width:min(112vw,640px);translate:-50%;color:#fffdf8}
.big>svg{display:block;width:100%;overflow:visible}.big path{fill:var(--i)}
[data-theme=dark] .big path{fill:color-mix(in srgb,var(--i),#7f9ff5 14%)}
.big.go>svg{animation:bleed .9s cubic-bezier(.2,.9,.3,1)}@keyframes bleed{from{transform:scale(.04)}to{transform:none}}.big>svg{transform-origin:50% 20%}
.verse{position:absolute;inset:0;display:grid;place-content:center;text-align:center;padding:0 13%;text-decoration:none;color:#fffdf8;font-size:clamp(17px,5.4vw,31px);line-height:1.28;font-style:italic}
.verse[lang=te]{font-style:normal;font-size:clamp(17px,4.4vw,24px);line-height:1.6}
.verse small{font-style:normal;font-size:17px;text-decoration:underline;text-underline-offset:4px;margin-top:12px}
.big.go .verse{animation:show 1.1s}@keyframes show{0%,55%{opacity:0}}
#pen{position:absolute;z-index:2;left:50%;top:0;width:min(88vw,520px);border:0;background:none;padding:0;transform-origin:0 100%;margin-left:-6px}
#pen svg{display:block;width:100%;overflow:visible;filter:drop-shadow(10px 16px 9px #17213a45);transition:transform .16s}
#pen:active svg,#pen.go svg{transform:translate(-5px,9px)}
.hint{color:var(--muted);font-size:18px;line-height:1.4;font-style:italic;max-width:15em;margin-top:8px}
@media(min-width:800px){.hero .wrap{padding-top:50px;min-height:0}#lamp{right:30px;width:96px}.write{height:560px;margin-top:-30px}.big{top:150px}}
</style>
<div id="world">
<svg id="river" aria-hidden="true"></svg><div id="life" aria-hidden="true"></div>
<header class="hero"><div class="glow"></div><div class="wrap">
<button id="lamp" aria-pressed="false" aria-label="Light the lamp to read at night"></button>
<h1>Bleeding<br>Ink</h1>
<p class="by">Poems by <b>Durga Sankar Pedagopu</b><span lang="te">దుర్గ శంకర్ పెదగోపు</span></p>
<p class="hint">Press the pen for another line, then follow the paper boat.</p>
<div class="write"><button id="pen" aria-label="Press the pen for another line"></button><div class="big" id="big"></div></div>
</div></header>

<style>
.desk{position:relative;margin-top:clamp(40px,16vw - 22px,110px);color:#fbf0dc;background:repeating-linear-gradient(91deg,#0000 0 38px,#0000001c 39px 41px,#0000 42px 97px,#ffffff0b 98px 100px),linear-gradient(#5b3820,#3d2413);padding:34px 0 30px;box-shadow:inset 0 9px 0 #7c5231,inset 0 11px 5px #0005,inset 0 -8px 0 #29170b}
.desk .wrap{position:relative;z-index:2}
.desk h2{font-size:clamp(36px,9vw,56px)}.desk p{font-size:19px;margin-top:4px}
.bottles{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:20px 8px;margin-top:20px}
.bottles button{border:0;background:none;padding:0;color:#fbf0dc;font-size:18px;line-height:1.15}
.bottles svg{display:block;width:min(100%,124px);margin:0 auto 5px;overflow:visible;filter:drop-shadow(0 9px 6px #0008)}
.bottles small{display:block;font-size:15px;color:#e2c9a4}
.cap{transition:transform .4s cubic-bezier(.3,1.5,.6,1)}[aria-pressed=true] .cap{transform:translate(30px,-13px) rotate(28deg)}
.bottles .halo{opacity:0;transition:opacity .4s}[aria-pressed=true] .halo{opacity:1}
.bottles [aria-pressed=true] b{text-decoration:underline;text-decoration-color:var(--gold);text-decoration-thickness:3px;text-underline-offset:5px}
.langs{display:flex;flex-wrap:wrap;gap:12px;margin-top:26px}
.langs button{min-height:48px;padding:6px 20px;border:0;background:#fffaf0;color:#3d2413;font-weight:600;--h:radial-gradient(circle at 5px 5px,#0000 3.4px,#000 3.8px);-webkit-mask:var(--h) -5px -5px/10px 10px,linear-gradient(#000 0 0) center/calc(100% - 9px) calc(100% - 9px) no-repeat;mask:var(--h) -5px -5px/10px 10px,linear-gradient(#000 0 0) center/calc(100% - 9px) calc(100% - 9px) no-repeat}
.langs [aria-pressed=true]{background:var(--gold)}
@media(min-width:800px){.bottles{grid-template-columns:repeat(6,minmax(0,1fr))}.desk{padding:50px 0 44px}}
</style>
<section class="desk" aria-labelledby="dT"><div class="wrap">
<h2 id="dT">Choose an ink</h2><p>Each bottle holds the poems on one subject.</p>
<div class="bottles" id="bottles" role="group" aria-label="Subjects"></div>
<div class="langs" id="langs" role="group" aria-label="Language"></div>
</div></section>

<style>
.flow{position:relative;padding:170px 0 250px}
#river{position:absolute;left:0;top:0;z-index:1;pointer-events:none;display:block}#life{position:absolute;inset:0;z-index:1;pointer-events:none}
#river .body,.sea{transition:fill .9s,background .9s}#river .body{fill:var(--i)}[data-theme=dark] #river .body{fill:color-mix(in srgb,var(--i),#7f9ff5 14%)}
#river .edge,#river .cur{fill:none;stroke-linecap:round}
#river .edge{stroke:#fff;opacity:.22;stroke-width:3}#river .cur{stroke:#cfdcff;stroke-width:1.5;opacity:.5;stroke-dasharray:120 70 40 90;animation:cur 8.9s linear infinite}#river .deep{fill:#000;opacity:.17}
#river .cur.k{stroke-width:1.1;opacity:.38;stroke-dasharray:70 130 100 20;animation-duration:8.9s}
@keyframes cur{to{stroke-dashoffset:-320}}
.swim{position:absolute;left:0;top:0;width:0;height:0;opacity:0;transition:opacity 1.2s}.swim.in{opacity:1}
.swim svg{position:absolute;overflow:visible}.swim .hull{width:64px;left:-32px;top:-40px}
.rock{transform-box:fill-box;transform-origin:50% 50%;animation:rock 3.2s infinite alternate ease-in-out}@keyframes rock{from{transform:rotate(-3deg)}to{transform:rotate(3deg)}}
.wake{animation:wk 2.4s infinite}@keyframes wk{0%{opacity:0;transform:translateX(6px)}40%{opacity:.8}100%{opacity:0;transform:translateX(-14px)}}
.koi{width:22px;left:-11px;top:-28px}.koi .shade{opacity:.22;fill:#000}
.tail{transform-box:fill-box;transform-origin:50% 100%;animation:tl2 .55s infinite alternate ease-in-out}@keyframes tl2{from{transform:rotate(-17deg)}to{transform:rotate(17deg)}}
.ring{position:absolute;width:44px;height:44px;margin:-22px;border:2px solid #dbe5ff;border-radius:50%;opacity:0;animation:ring 1.3s ease-out forwards}@keyframes ring{from{opacity:.8;transform:scale(.15)}to{opacity:0;transform:scale(1.15)}}
.stops{list-style:none;margin:0 auto;padding:0;max-width:1180px;position:relative;z-index:2}
.stop{position:relative;padding:0 8px;margin-bottom:210px}.stop:last-child{margin-bottom:0}
.paint{display:block;width:calc(100% - 50px);max-width:640px;opacity:0;transform:scale(.12) rotate(-14deg);transition:transform 1s cubic-bezier(.2,.9,.3,1),opacity .35s}
.on .paint{opacity:1;transform:none}.paint{aspect-ratio:3/2}.paint svg{display:block;width:108%;margin-left:-4%;overflow:visible}
.note{position:relative;display:block;width:min(calc(100% - 78px),440px);margin:-26px 0 0 6px;padding:22px 24px 20px;background:var(--card);text-decoration:none;color:var(--ink);box-shadow:0 1px 0 var(--line),0 16px 26px #17213a2e;clip-path:polygon(0 0,100% 0,100% calc(100% - 26px),calc(100% - 26px) 100%,0 100%);transform:rotate(-1.2deg);border:0;text-align:left;font:inherit}
.stop.r .note{transform:rotate(1.1deg);margin-left:auto;margin-right:6px}.stop.r .paint{margin-left:auto}
.note::after{content:"";position:absolute;right:0;bottom:0;width:26px;height:26px;background:linear-gradient(135deg,color-mix(in srgb,var(--i),var(--card) 55%) 50%,transparent 51%)}
.note h3{font-size:32px;color:var(--l,var(--i))}.note h3[lang=te]{font-size:26px;line-height:1.5}.note em{display:block;color:var(--muted)}.note small{display:block;color:var(--muted);font-size:15px;margin-bottom:4px}.note p{margin-top:8px;font-size:19px}.note u{display:block;margin-top:10px;color:var(--l,var(--i));font-weight:600;text-underline-offset:4px}
@media(min-width:900px){.stop{display:grid;grid-template-columns:1.2fr 190px 1fr;align-items:center;margin-bottom:130px;padding:0 24px}.stop.r{grid-template-columns:1fr 190px 1.2fr}.stop .paint,.stop.r .paint{grid-area:1/1;width:100%;margin:0}.stop .note,.stop.r .note{grid-area:1/3;width:100%;margin:0}.stop.r .paint{grid-area:1/3}.stop.r .note{grid-area:1/1;justify-self:end}}
</style>
<main class="flow" id="flow">
<ol class="stops" id="stops">
%%STOPS%%</ol>
</main>
</div>

<style>
.about{position:relative;z-index:2;background:var(--i);color:#fffdf8;padding:20px 0 44px;margin-top:-1px}[data-theme=dark] .about{background:color-mix(in srgb,var(--i),#7f9ff5 14%)}
.about .in{max-width:680px}.about h2{font-size:clamp(36px,9vw,54px);margin-bottom:12px}.about p{font-size:20px;margin-top:10px}
.close{display:flex;align-items:center;gap:20px;width:100%;max-width:520px;margin-top:30px;padding:16px 20px;border:0;border-radius:6px;background:#0000003d;color:#fffdf8;text-align:left;font-size:20px;font-weight:600}
.close svg{flex:none;width:120px;overflow:visible}.close:hover .cp{transform:translateX(-16px)}.cp{transition:transform .3s}
footer{margin-top:34px;padding-top:20px;border-top:1px solid #ffffff40;font-size:17px;color:#dfe6fb}footer a{margin-right:16px}footer p{font-size:17px!important}
#flood{position:fixed;inset:0;z-index:20;border:0;width:100%;padding:0;background:none;color:#fffdf8;overflow:clip}
#flood svg{position:absolute;left:0;top:0;width:100%;height:calc(100% + 90px);transform:translateY(104%);transition:transform 1.1s cubic-bezier(.5,0,.2,1)}#flood.on svg{transform:translateY(-80px)}
#flood span{position:relative;display:grid;justify-items:center;gap:8px;opacity:0;transition:opacity .5s .7s;font-size:20px;padding:0 24px}#flood.on span{opacity:1}#flood b{font-size:clamp(38px,11vw,72px);line-height:1.1;font-weight:600}
@media (prefers-reduced-motion:reduce){#flood span{transition:none}}
</style>
<section class="about sea"><div class="wrap"><div class="in">
<h2>About the poet</h2>
<p><b>Durga Sankar Pedagopu</b> writes poetry in English and Telugu from Hyderabad. His poems ask questions — of faith and of power, of the Constitution and of ourselves, and of what we have done with the world we were given.</p>
<p>An engineer by profession and a student of law, he writes the way he thinks: by questioning. <a href="about.html">More about Durga</a></p>
<button class="close" id="capit"><svg viewBox="0 0 240 60" aria-hidden="true"><path d="M40 22L4 30L40 38Z" fill="#e2a32b"/><path d="M4 30H34" stroke="#132a75" stroke-width="2"/><rect x="40" y="18" width="44" height="24" rx="4" fill="#0b1020"/><rect x="84" y="14" width="20" height="32" fill="#4f74e8"/><g class="cp"><rect x="112" y="11" width="112" height="38" rx="8" fill="#6d8df2"/><rect x="112" y="11" width="12" height="38" fill="#e2a32b"/><path d="M140 9H206" stroke="#e2a32b" stroke-width="5" stroke-linecap="round"/></g></svg>Done reading? Cap the pen.</button>
<footer><p><a href="about.html">Durga Sankar Pedagopu</a> <a href="https://www.linkedin.com/in/durgapedagopu-pmp" target="_blank" rel="me noopener">LinkedIn</a> <a href="https://www.instagram.com/durgapedagopu/" target="_blank" rel="me noopener">Instagram</a> <a href="https://www.threads.com/@durgapedagopu" target="_blank" rel="me noopener">Threads</a></p><p>© 2026. All poems are his original work. Share them freely, with his name.</p></footer>
</div></div></section>
<button id="flood" aria-label="Uncap the pen and go back to the top" hidden><svg viewBox="0 0 400 800" preserveAspectRatio="none" aria-hidden="true"><path style="fill:var(--i)" d="M0 60Q25 10 60 46T130 30T190 62T262 24T330 58T400 34V800H0Z"/></svg><span><b lang="te">దుర్గ శంకర్ పెదగోపు</b>The pen is resting.<u>Tap to uncap it</u></span></button>

<script src="paintings.js"></script>
<script>
{
const {painting,blot}=window.Paint,$=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)];
const esc=s=>String(s).replace(/[&<>"']/g,c=>`&#${c.charCodeAt(0)};`);
const still=matchMedia('(prefers-reduced-motion:reduce)').matches,root=document.documentElement;
const INKS={all:'All inks',faith:'Faith',power:'Power',law:'Constitution',self:'Ourselves',earth:'Earth'};
let ink='all',lang='both';

/* ---------- lamp ---------- */
$('#lamp').innerHTML=`<svg viewBox="0 0 80 150" aria-hidden="true"><path d="M40-30V22" stroke="#7a5a2c" stroke-width="3"/><path d="M14 64Q8 22 40 20Q72 22 66 64" fill="none" stroke="#b98a35" stroke-width="4"/><path d="M26 44H54L60 56H20Z" fill="#c9983f"/><path d="M22 56Q8 82 22 106H58Q72 82 58 56Z" fill="#bcd0d8" opacity=".45"/><g class="lit"><path d="M22 56Q8 82 22 106H58Q72 82 58 56Z" fill="#ffd98a" opacity=".75"/><g transform="translate(40 104) scale(.5)"><g class="flame"><path d="M0-70Q32-26 0 0Q-32-26 0-70Z" fill="#ff9d2e"/><path d="M0-36Q12-12 0-2Q-12-12 0-36Z" fill="#fff6dc"/></g></g></g><path d="M28 62Q20 82 28 100" stroke="#fff" stroke-width="4" fill="none" opacity=".7" stroke-linecap="round"/><path d="M36 106V98H44V106Z" fill="#5a4420"/><path d="M18 106H62L68 134Q40 142 12 134Z" fill="#c9983f"/><path d="M18 106H62L63 113H17Z" fill="#8f6722"/><path d="M12 134Q40 142 68 134V140Q40 148 12 140Z" fill="#8f6722"/><circle cx="70" cy="118" r="5" fill="#8f6722"/></svg>`;
const night=on=>{root.dataset.theme=on?'dark':'light';$('#lamp').setAttribute('aria-pressed',on);$('#lamp').setAttribute('aria-label',on?'Put out the lamp':'Light the lamp to read at night')};
night(root.dataset.theme==='dark');$('#lamp').onclick=()=>{night(root.dataset.theme!=='dark');try{localStorage.setItem('bi-lamp',root.dataset.theme)}catch(e){}};

/* ---------- pen and the bleeding verse ---------- */
$('#pen').innerHTML=`<svg viewBox="0 0 520 250" aria-hidden="true"><defs><linearGradient id="br" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#132a75"/><stop offset=".22" stop-color="#6f90f7"/><stop offset=".34" stop-color="#2b4fc4"/><stop offset=".72" stop-color="#132a75"/><stop offset="1" stop-color="#0a1540"/></linearGradient><linearGradient id="gd" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#a87418"/><stop offset=".3" stop-color="#ffe9a8"/><stop offset=".6" stop-color="#d99a26"/><stop offset="1" stop-color="#7e5410"/></linearGradient><linearGradient id="bk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#23293a"/><stop offset=".28" stop-color="#8088a0"/><stop offset=".45" stop-color="#1a1f2e"/><stop offset="1" stop-color="#05070d"/></linearGradient></defs><g transform="translate(8 238) rotate(-24)"><path d="M0 0Q34-9 62-27Q92-33 118-20V20Q92 33 62 27Q34 9 0 0Z" fill="url(#gd)"/><path d="M50-15Q80-25 112-14V14Q80 25 50 15Q34 8 26 0Q34-8 50-15Z" fill="#e9eef5" opacity=".55"/><path d="M2 0H74" stroke="#3a2606" stroke-width="2.2"/><circle cx="78" cy="0" r="5.5" fill="#3a2606"/><path d="M112-22Q150-25 196-31V31Q150 25 112 22Z" fill="url(#bk)"/><rect x="196" y="-34" width="13" height="68" rx="3" fill="url(#gd)"/><path d="M209-34Q330-42 520-37Q548-30 548 0Q548 30 520 37Q330 42 209 34Z" fill="url(#br)"/><path d="M222-20Q350-28 512-23" stroke="#fff" stroke-width="5" opacity=".45" fill="none" stroke-linecap="round"/><rect x="430" y="-40" width="10" height="80" rx="3" fill="url(#gd)"/><rect x="446" y="-40" width="5" height="80" rx="2" fill="url(#gd)"/></g></svg>`;
const LINES=[['naivedyam',['We could not offer You a single thing','You gave us','in its purest form.']],['accomplices',['We are not silent spectators.','We are Accomplices.']],['i-must-be-god',['I must be God but people call me','Tree and they pledge to save me.','I am the one saving them.']],['andaru-rajulaite',['నన్ను నేను నమ్ముకుంటే చేరుస్తుంది కదా మన గమ్యం!']],['i-am-the-endless-ocean',['I am the endless ocean.','Yet I am too tiny','before human greed.']],['eye',['Eyes are not only windows;','They are mirrors that return your own reflection.']],['understand-the-constitution',['The Constitution isn’t broken.','The system is.']],['vidyarthula-poratam',['ఆ చేతులకు సంకెళ్లు కాదు,','సమాధానాలు కావాలి.']],['chutney',['we have plenty of resources','but nothing left to spend them on.']]];
const ALL=$$('.stop'),poem=s=>{const e=ALL.find(x=>x.dataset.slug===s),t=e.querySelector('h3');return{title:t.textContent,lang:t.lang}};let li=0;
function bleed(go){const[s,t]=LINES[li],x=poem(s),B=$('#big');B.className='big';
  B.innerHTML=`<svg viewBox="0 0 640 400" aria-hidden="true"><path d="${blot(40+li*7,320,190,262,156,14)}"/></svg><a class="verse" href="poems/${s}.html" lang="${x.lang}">${t.map(esc).join('<br>')}<small lang="${x.lang}">Read ${x.lang==='te'?esc(x.title):`“${esc(x.title)}”`}</small></a>`;
  if(go){void B.offsetWidth;B.classList.add('go')}}
$('#pen').onclick=()=>{li=(li+1)%LINES.length;$('#pen').classList.add('go');setTimeout(()=>$('#pen').classList.remove('go'),220);bleed(true)};bleed();

/* ---------- bottles and stamps ---------- */
const bottle=k=>`<svg viewBox="0 0 120 128" class="${k}" aria-hidden="true"><ellipse class="halo" cx="60" cy="78" rx="66" ry="56" fill="#f2b544" opacity=".3"/><path d="M42 36H78V48Q106 52 108 72V112Q108 122 98 122H22Q12 122 12 112V72Q14 52 42 48Z" fill="#e8f1f4" opacity=".34"/><path d="M18 74Q20 66 34 64H86Q100 66 102 74V110Q102 116 96 116H24Q18 116 18 110Z" fill="${k==='all'?'url(#mix)':'var(--i)'}"/><ellipse cx="60" cy="66" rx="36" ry="5" fill="#fff" opacity=".25"/><rect x="34" y="80" width="52" height="27" rx="2" fill="#fff6e2"/><path d="M60 84Q69 95 60 102Q51 95 60 84Z" fill="${k==='all'?'#17213a':'var(--i)'}"/><path d="M22 72V106" stroke="#fff" stroke-width="5" stroke-linecap="round" opacity=".65"/><path d="M42 36H78V48H42Z" fill="#fff" opacity=".35"/><g class="cap" style="transform-origin:60px 24px"><rect x="36" y="10" width="48" height="28" rx="5" fill="#15100c"/><path d="M44 14V34M52 14V34M60 14V34M68 14V34M76 14V34" stroke="#ffffff30" stroke-width="2.5"/><rect x="36" y="32" width="48" height="6" fill="#c9983f"/></g>${k==='all'?'<defs><linearGradient id="mix"><stop offset="0" stop-color="#7a4a12"/><stop offset=".25" stop-color="#8e1b2e"/><stop offset=".5" stop-color="#1d3a9a"/><stop offset=".75" stop-color="#55307f"/><stop offset="1" stop-color="#14604a"/></linearGradient></defs>':''}</svg>`;
const count=k=>ALL.filter(x=>k==='all'||x.dataset.ink===k).length;
$('#bottles').innerHTML=Object.entries(INKS).map(([k,n])=>`<button data-ink="${k}" aria-pressed="${k==='all'}">${bottle(k)}<b>${n}</b><small>${count(k)} poems</small></button>`).join('');
$('#langs').innerHTML=[['both','Both languages'],['en','English'],['te','తెలుగు']].map(([k,n])=>`<button data-lang="${k}" aria-pressed="${k==='both'}">${n}</button>`).join('');
$('.desk').onclick=e=>{const b=e.target.closest('[data-ink],[data-lang]');if(!b)return;if(b.dataset.ink){ink=b.dataset.ink;if(lang!=='both'&&!ALL.some(fits))lang='both'}else{lang=b.dataset.lang;if(!ALL.some(fits))ink='all'}
  $$('[data-ink]').forEach(x=>x.setAttribute('aria-pressed',x.dataset.ink===ink));$$('[data-lang]').forEach(x=>x.setAttribute('aria-pressed',x.dataset.lang===lang));document.body.className=ink;list()};
const fits=x=>(ink==='all'||x.dataset.ink===ink)&&(lang==='both'||x.dataset.lang===lang);

/* ---------- poems along the river ---------- */
const seen=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('on');seen.unobserve(e.target)}}),{rootMargin:'0px 0px -12% 0px'});
ALL.forEach(s=>{s.querySelector('.paint').innerHTML=painting(s.dataset.slug)});
function list(){let n=0;ALL.forEach(s=>{s.hidden=!fits(s);if(!s.hidden)s.classList.toggle('r',n++%2===1);seen.observe(s)});flow()}
/* One river: it leaves the blot under the nib, runs across the desk, passes beside every poem and opens into the sea.
   It never starts again and is never fully covered. */
let cx=()=>0,wide=()=>20,H=0,W=0,Y0=0,shown=0,want=0,clip;
function flow(){
  const N=$('#world'),nt=N.getBoundingClientRect().top,rel=e=>{const q=e.getBoundingClientRect();return{t:q.top-nt,b:q.bottom-nt,l:q.left,r:q.right}};
  W=N.clientWidth;H=N.offsetHeight;const small=W<900,bl=rel($('#big')),dk=rel($('.desk')),st=ALL.filter(s=>!s.hidden);
  Y0=bl.t+(bl.b-bl.t)*.6;
  const pts=[[Y0,W/2],[bl.b-14,W*.53],...(small?[[dk.t+72,W*.92]]:[]),[dk.t+(dk.b-dk.t)*(small?.5:.3),W*(small?.67:.6)],[dk.t+(dk.b-dk.t)*.72,W*(small?.36:.42)],[dk.b+60,W*.5]];
  /* offsetTop-style boxes ignore the bloom animation, so the river never jumps */
  st.forEach((s,i)=>{const a=rel(s),odd=i%2,n=s.querySelector('.note');let x;
    if(small)x=odd?27:W-27;else{const o=s.firstElementChild,L=odd?n:o;x=a.l+L.offsetLeft+L.offsetWidth+95}
    const h=a.b-a.t;pts.push([a.t+h*.3,x],[a.b-h*.22,x]);});
  pts.push([H-90,W/2],[H+4,W/2]);
  const base=y=>{if(y<=pts[0][0])return pts[0][1];for(let i=1;i<pts.length;i++)if(y<=pts[i][0]){const[a,p]=pts[i-1],[b,q]=pts[i],k=(y-a)/(b-a||1);return p+(q-p)*(k*k*(3-2*k))}return W/2};
  cx=y=>base(y)+Math.sin(y/97)*(small?5:13);
  const max=small?70:122,wd=y=>{const t=Math.max(0,Math.min(1,(y-Y0)/(H-Y0))),w=16+max*(1-Math.pow(1-t,3.2)),e=Math.min(1.3,Math.max(0,(y-(H-250))/250));return w+e*e*e*(W*1.25)};wide=wd;
  const lane=(k,wob=0,per=50)=>{let d='';for(let y=Y0;y<=H+110;y+=6){const v=(cx(y+10)-cx(y-10))/20,n=Math.hypot(1,v),o=wd(y)*(k+wob*Math.sin(y/per));d+=(d?'L':'M')+(cx(y)+o/n).toFixed(1)+' '+(y-o*v/n).toFixed(1)}return d};
  const rev=k=>lane(k).slice(1).split('L').reverse().join('L'),back=lane(.5).slice(1).split('L').reverse().join('L');
  const R=$('#river');R.setAttribute('width',W);R.setAttribute('height',H+40);R.setAttribute('viewBox',`0 0 ${W} ${H+40}`);
  R.innerHTML=`<clipPath id="wet"><rect width="${W}" height="${still?H:shown}"/></clipPath><g clip-path="url(#wet)"><path class="body" d="${lane(-.5)}L${back}Z"/><path class="deep" d="${lane(.3,.03,70)}L${rev(.5)}Z"/><path class="edge" d="${lane(-.39)}"/><path class="cur" d="${lane(.1,.07,46)}"/><path class="cur k" d="${lane(-.16,.07,38)}"/><path class="cur k" d="${lane(.27,.05,61)}"/></g>`;
  clip=R.querySelector('#wet rect');
  wet()}
/* the ink runs ahead of you as you scroll, just as before */
let wr=0;function wet(){want=Math.max(want,-$('#world').getBoundingClientRect().top+innerHeight*1.02);if(!wr)wr=requestAnimationFrame(run)}
function run(){wr=0;shown+=still?want-shown:(want-shown)*.09;clip?.setAttribute('height',Math.max(0,shown));if(want-shown>1)wr=requestAnimationFrame(run)}
/* Everything on the water floats at the speed of the stream, always downstream, head first.
   Nothing chases the reader: when one drifts out of sight, the next comes down from upstream. */
const STREAM=36;   /* px a second, the same pace as the current lines */
const HULL='<svg class="hull" viewBox="0 0 120 92" aria-hidden="true"><g fill="none" stroke="#dbe5ff" stroke-linecap="round" class="wake"><path d="M-2 74Q-16 78-30 74M4 84Q-12 90-28 86" stroke-width="3"/></g><ellipse cx="60" cy="76" rx="44" ry="8" fill="#000" opacity=".28"/><g class="rock"><path d="M60 4L88 46H32Z" fill="#fffdf8"/><path d="M60 4V46H32Z" fill="#d5d9e4"/><path d="M2 36L34 76H86L118 36L77 48H43Z" fill="#fffdf8"/><path d="M2 36L34 76H60V48H43Z" fill="#e3e6ee"/><path d="M43 48L60 62L77 48Z" fill="#b9c0d1"/><path d="M60 62V76M34 76L43 48M86 76L77 48" stroke="#17213a" stroke-opacity=".18" stroke-width="1.4"/><path d="M2 36L34 76H86L118 36L77 48L60 4L43 48Z" fill="none" stroke="#17213a" stroke-opacity=".4" stroke-width="1.6" stroke-linejoin="round"/></g><path d="M24 77Q36 71 48 77T72 77T96 77" fill="none" stroke="#dbe5ff" stroke-width="3" stroke-linecap="round" opacity=".85"/></svg>';
const KOI=(a,b)=>`<svg class="koi" viewBox="0 0 40 100" aria-hidden="true"><path class="shade" d="M20 98Q5 78 9 54Q13 36 20 30Q27 36 31 54Q35 78 20 98Z"/><g class="fishy"><path class="tail" d="M20 36Q8 20 5 2Q15 8 20 16Q25 8 35 2Q32 20 20 36Z" fill="${b}"/><path d="M11 70Q0 66-2 54Q8 54 13 60ZM29 70Q40 66 42 54Q32 54 27 60Z" fill="${b}"/><path d="M20 98Q6 80 10 56Q13 38 20 30Q27 38 30 56Q34 80 20 98Z" fill="${a}"/><path d="M20 38Q24 54 20 74Q16 54 20 38Z" fill="${b}"/><circle cx="13.5" cy="84" r="1.9" fill="#17213a"/><circle cx="26.5" cy="84" r="1.9" fill="#17213a"/></g></svg>`;
const life=$('#life'),swim=[[HULL,1,0,.24,.6],[KOI('#f0b13a','#fff1cf'),1.12,-.17,.46,.4],[KOI('#fffdf8','#f0b13a'),1.2,.17,.6,.38],[KOI('#f0b13a','#c77a16'),1.08,.15,.8,.36]].map(([h,v,lane,at,fit],i)=>{const e=document.createElement('div');e.className='swim';e.innerHTML=h;life.append(e);return{e,v,lane,at,fit,i,y:-1,hop:3+i*2.7,up:0,face:1,turn:1}});life.append(swim[0].e);
let last=0,quiet=0;
addEventListener('scroll',()=>{wet();quiet=performance.now()+450},{passive:true});
const ring=(x,y)=>{const q=document.createElement('i');q.className='ring';q.style.left=x+'px';q.style.top=y+'px';life.append(q);setTimeout(()=>q.remove(),1300)};
function float(now){
  const dt=Math.min(.05,(now-last)/1000||0);last=now;
  const top=-$('#world').getBoundingClientRect().top,vh=innerHeight,end=H-150;
  for(const f of swim){
    const away=f.y<0||f.y<top-90||f.y>top+vh+90||f.y>end;
    if(away){f.e.classList.remove('in');
      if(now<quiet)continue;
      const drifted=f.y>0&&f.y>top+vh+90&&f.y<top+vh+140;      /* left by itself: the next one sails in from the top */
      const y=Math.max(Y0+(f.i?60+f.i*34:95),drifted?top-80:top+vh*f.at);if(y>end||y>shown-40)continue;f.y=y;f.up=0}
    const s=(cx(f.y+8)-cx(f.y-8))/16,n=Math.hypot(1,s);
    if(!still)f.y+=STREAM*f.v*dt/n;
    const w=wide(f.y),off=f.lane*w+(f.i?Math.sin(now/900+f.i*2)*w*.05:0),x=cx(f.y)+off/n,y=f.y-off*s/n;
    let k=Math.min(1.25,Math.max(.42,w*f.fit/(f.i?26:44))),lift=0;
    /* now and then a fish leaps forward, along the stream */
    if(f.i&&!still){f.hop-=dt;if(f.hop<0&&!f.up){f.up=.001;ring(x,y)}
      if(f.up){f.up+=dt/1.05;if(f.up>=1){f.up=0;f.hop=6+f.i*2.3;ring(x,y)}else{lift=Math.sin(Math.PI*f.up);f.y+=STREAM*1.5*dt/n}}
      f.e.querySelector('.fishy').style.transform=`translate(${-lift*13}px,${-lift*22}px)`}
    if(!f.i){   /* the paper boat keeps its folded shape: the bow leads, dips with the slope and turns at each bend */
      if(Math.abs(s)>.12)f.turn=Math.sign(s);f.face+=Math.max(-dt*2.2,Math.min(dt*2.2,f.turn-f.face));
      k=Math.min(1.35,Math.max(.5,w*.86/64));const tilt=Math.min(24,16*Math.min(1.5,Math.abs(s))+5);
      f.e.style.transform=`translate(${x.toFixed(1)}px,${y.toFixed(1)}px) scale(${(k*(Math.abs(f.face)<.12?.12:f.face)).toFixed(3)},${k.toFixed(3)}) rotate(${tilt.toFixed(1)}deg)`;f.e.classList.add('in');continue}
    f.e.style.transform=`translate(${x.toFixed(1)}px,${y.toFixed(1)}px) rotate(${(-Math.atan(s)*57.3).toFixed(1)}deg) scale(${(k*(1+lift*.22)).toFixed(3)})`;
    f.e.classList.add('in')}
  requestAnimationFrame(float)}
requestAnimationFrame(float);
list();const size=new ResizeObserver(flow);size.observe($('#world'));
document.fonts?.ready.then(flow);

/* the eye in “Eye” follows your finger */
addEventListener('pointermove',e=>{for(const g of $$('.look')){const r=g.ownerSVGElement.getBoundingClientRect();if(r.bottom<0||r.top>innerHeight)continue;const a=Math.atan2(e.clientY-r.top-r.height/2,e.clientX-r.left-r.width/2),d=Math.min(46,Math.hypot(e.clientX-r.left-r.width/2,e.clientY-r.top-r.height/2)/5);g.style.transform=`translate(${Math.cos(a)*d}px,${Math.sin(a)*d*.45}px)`}},{passive:true});

/* ---------- cap the pen ---------- */
$('#capit').onclick=()=>{const f=$('#flood');f.hidden=false;void f.offsetWidth;f.classList.add('on');f.focus()};
$('#flood').onclick=()=>{const f=$('#flood');f.classList.remove('on');scrollTo(0,0);setTimeout(()=>{f.hidden=true},still?0:900)};

/* ---------- readers' votes, from the same place as before ---------- */
fetch('%%API%%').then(r=>r.json()).then(d=>{if(!d.ok)return;for(const el of $$('.vc')){const c=(d.poems||{})[el.dataset.s];if(c&&(+c.like||+c.dislike))el.textContent='👍 '+(+c.like||0)+'  👎 '+(+c.dislike||0)+' · '}}).catch(()=>{});
}
</script>
</body>
</html>
