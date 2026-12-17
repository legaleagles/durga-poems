/* Bleeding Ink — the ink river, its banks, and the paper boat. */
{
const svg = document.getElementById('river'), rv = document.getElementById('rv'),
  s1 = document.getElementById('sh1'), s2 = document.getElementById('sh2'),
  deco = document.getElementById('deco'), fr = document.getElementById('flowRect'),
  boat = document.getElementById('boat'), bk1 = document.getElementById('bk1'), bk2 = document.getElementById('bk2'), s3 = document.getElementById('sh3');
let active = null;
const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
let W, H, y0, x0, endY, maxW, amp, reveal = 0, target = 0, items = [], docks = [];
let by = 0, bTarget = 0, idle = null, scrolling = false, dockEl = null;
const cl = (v, a, b) => Math.max(a, Math.min(b, v));
const t = y => cl((y - y0) / (endY - y0), 0, 1);
function cx(y) { const k = t(y); const base = x0 + (W * 0.8 - x0) * (k - Math.sin(2 * Math.PI * k) / (2 * Math.PI)); return base + amp * Math.min(1, k * 5) * Math.sin(k * Math.PI * 7); }
const wd = y => 2.5 + maxW * (1 - Math.pow(1 - t(y), 2.3));

/* ---------- ink drawing kit (stroke = pen, paper fill) ---------- */
const d = (path, fill) => `<path class="d"${fill ? ' fill="var(--card)"' : ''} d="${path}"/>`;
const ink = path => `<path fill="var(--pen)" d="${path}"/>`;
const at = (x, y, s, inner, flip) => `<g transform="translate(${x.toFixed(1)} ${y.toFixed(1)}) scale(${(flip ? -s : s).toFixed(2)} ${s.toFixed(2)})">${inner}</g>`;
const circ = (x, y, r, fill) => `<circle class="d" cx="${x}" cy="${y}" r="${r}"${fill ? ' fill="var(--card)"' : ''}/>`;
const anim = (attr, vals, dur) => `<animate attributeName="${attr}" values="${vals}" dur="${dur}s" repeatCount="indefinite"/>`;
const sway = (deg, dur, ox, oy) => `<animateTransform attributeName="transform" type="rotate" values="${-deg} ${ox} ${oy};${deg} ${ox} ${oy};${-deg} ${ox} ${oy}" dur="${dur}s" repeatCount="indefinite"/>`;

const K = {
  tree: () => d('M0 0 V-20') + `<g>${sway(2, 5, 0, 0)}` + circ(-8, -26, 10, 1) + circ(8, -27, 10, 1) + circ(0, -38, 11, 1) + '</g>',
  bigTree: () => d('M-6 0 Q-4 -20 -3 -40 M6 0 Q4 -20 3 -40') + d('M-6 0 Q-14 6 -26 8 M-2 0 Q-4 8 -10 14 M2 0 Q6 8 12 14 M6 0 Q16 6 28 8', 0) +
    `<g>${sway(1.5, 6, 0, -40)}` + circ(-22, -50, 15, 1) + circ(22, -50, 15, 1) + circ(-10, -66, 16, 1) + circ(12, -68, 16, 1) + circ(0, -52, 14, 1) + circ(0, -82, 12, 1) + '</g>' +
    ink('M-14 -58a2 2 0 1 0 .1 0z M16 -60a2 2 0 1 0 .1 0z M2 -74a2 2 0 1 0 .1 0z'),
  hills: (w, h) => d(`M0 0 Q${w * .2} ${-h} ${w * .4} ${-h * .3} Q${w * .6} ${-h * .9} ${w * .8} ${-h * .2} Q${w * .9} ${-h * .4} ${w} 0`, 1),
  field: w => { let s = d(`M0 0 H${w}`); for (let r = 0; r < 3; r++) for (let x = 4 + r * 3; x < w - 4; x += 9) s += d(`M${x} ${-3 - r * 7} l2 -5 M${x + 3} ${-3 - r * 7} l-1 -5`); return s; },
  house: () => d('M-12 0 V-14 L0 -25 L12 -14 V0 Z', 1) + d('M-3 0 V-8 H3 V0 M5 -12 h4 v4 h-4z'),
  temple: () => d('M-22 0 V-10 H22 V0 Z', 1) + d('M-14 -10 Q-12 -40 0 -56 Q12 -40 14 -10 Z', 1) + d('M-12 -20 H12 M-10 -30 H10 M-7 -40 H7 M-4 -10 V-4 H4 V-10') + circ(0, -59, 3, 1) +
    `<path class="d" d="M0 -62 V-76"/><path fill="var(--pen)" d="M0 -76 L12 -72 L0 -68 Z">${anim('d', 'M0 -76 L12 -72 L0 -68 Z;M0 -76 L11 -74 L0 -68 Z;M0 -76 L12 -72 L0 -68 Z', 1.6)}</path>`,
  cow: () => `<ellipse class="d" fill="var(--card)" cx="0" cy="-13" rx="14" ry="7"/>` + d('M-9 -7 V0 M-4 -7 V0 M5 -7 V0 M10 -7 V0 M-14 -13 q-6 2 -5 9') +
    `<ellipse class="d" fill="var(--card)" cx="17" cy="-18" rx="5" ry="4"/>` + d('M14 -21 l-2 -4 M20 -21 l2 -4') + ink('M-3 -16a3 2 0 1 0 .1 0z'),
  dome: () => d('M-42 0 V-14 H42 V0 Z', 1) + d('M-36 0 V-14 M-28 0 V-14 M-20 0 V-14 M-12 0 V-14 M-4 0 V-14 M4 0 V-14 M12 0 V-14 M20 0 V-14 M28 0 V-14 M36 0 V-14') +
    d('M-46 -14 H46 M-18 -14 A18 16 0 0 1 18 -14 Z', 1) + d('M0 -30 V-36'),
  flag: () => d('M0 0 V-62') + `<path class="d" fill="var(--card)" d="M1 -61 q8 -4 16 0 q8 4 16 0 V-43 q-8 4 -16 0 q-8 -4 -16 0 Z">${anim('d', 'M1 -61 q8 -4 16 0 q8 4 16 0 V-43 q-8 4 -16 0 q-8 -4 -16 0 Z;M1 -61 q8 4 16 0 q8 -4 16 0 V-43 q-8 -4 -16 0 q-8 4 -16 0 Z;M1 -61 q8 -4 16 0 q8 4 16 0 V-43 q-8 4 -16 0 q-8 -4 -16 0 Z', 2.2)}</path>` + circ(17, -52, 3),
  crowd: n => { let s = ''; for (let i = 0; i < n; i++) { const x = i * 11 - (n - 1) * 5.5, h = i % 2 ? 0 : -2; s += circ(x, -16 + h, 4, 1) + d(`M${x - 6} 0 q0 -10 6 -10 q6 0 6 10`, 1); } return s; },
  phones: n => { let s = ''; for (let i = 0; i < n; i++) { const x = i * 12 - (n - 1) * 6; s += circ(x, -16, 4, 1) + d(`M${x - 6} 0 q0 -10 6 -10 q6 0 6 10`, 1) + `<rect class="d" fill="var(--card)" x="${x + 2}" y="-24" width="6" height="9" rx="1"/>`; } return s +
    `<g>${anim('opacity', '0;1;1;0', 3)}` + d('M-10 -40 h16 v8 h-10 l-4 4 v-4 h-2z', 1) + d('M8 -48 h14 v8 h-4 l4 4 -8 -4 h-6z', 1) + '</g>'; },
  city: () => { let s = ''; [[-30, 30], [-18, 46], [-6, 24], [4, 56], [16, 36], [28, 28]].forEach(([x, h]) => { s += `<rect class="d" fill="var(--card)" x="${x - 6}" y="${-h}" width="12" height="${h}"/>`; for (let y = -h + 5; y < -4; y += 7) s += ink(`M${x - 3} ${y}h2v3h-2z M${x + 1} ${y}h2v3h-2z`); }); return s +
    d('M4 -56 V-70') + `<g>${anim('opacity', '.2;1;.2', 1.8)}` + d('M-2 -74 a8 8 0 0 1 12 0 M-6 -79 a14 14 0 0 1 20 0') + '</g>'; },
  college: () => d('M-40 0 V-22 H-10 V0 Z M10 0 V-22 H40 V0 Z', 1) + d('M-34 0 V-10 a4 4 0 0 1 8 0 V0 M-22 0 V-10 a4 4 0 0 1 8 0 V0 M14 0 V-10 a4 4 0 0 1 8 0 V0 M26 0 V-10 a4 4 0 0 1 8 0 V0') +
    d('M-10 0 V-54 H10 V0 Z', 1) + d('M-12 -54 L0 -68 L12 -54 Z', 1) + circ(0, -42, 5, 1) + d('M0 -42 V-45 M0 -42 h2') + d('M-5 0 V-12 a5 5 0 0 1 10 0 V0') + d('M-42 -22 H42'),
  books: () => d('M-12 0 h24 v-5 h-24z M-10 -5 h22 v-5 h-22z M-13 -10 h24 v-5 h-24z', 1) + d('M-2 -15 Q-8 -20 -14 -18 V-30 Q-8 -32 -2 -27 Q4 -32 10 -30 V-18 Q4 -20 -2 -15 Z M-2 -27 V-15', 1),
  fort: () => { let s = d('M-44 0 V-24 h6 v-5 h6 v5 h6 v-5 h6 v5 h6 v-5 h6 v5 h6 v-5 h6 v5 h6 v-5 h6 v5 h6 v-5 h6 v5 h2 V0 Z', 1); s += d('M-6 0 V-12 a6 6 0 0 1 12 0 V0');
    s += d('M-36 -29 V-44 H-24 V-29 M24 -29 V-44 H36 V-29', 1) + d('M-38 -44 Q-30 -58 -22 -44 Z M22 -44 Q30 -58 38 -44 Z', 1) + d('M-16 -29 V-40 H16 V-29', 1) + d('M-18 -40 Q0 -66 18 -40 Z', 1) + d('M0 -53 V-70');
    return s + `<path fill="var(--pen)" d="M0 -70 l10 3 -10 3z">${anim('d', 'M0 -70 l10 3 -10 3z;M0 -70 l9 1 -9 5z;M0 -70 l10 3 -10 3z', 1.4)}</path>` + d('M-6 -76 l2 -6 2 4 2 -6 2 6 2 -4 2 6 z', 1); },
  eclipse: () => { let s = ''; for (let i = 0; i < 12; i++) { const a = i * Math.PI / 6; s += d(`M${(Math.cos(a) * 19).toFixed(1)} ${(Math.sin(a) * 19).toFixed(1)} L${(Math.cos(a) * 26).toFixed(1)} ${(Math.sin(a) * 26).toFixed(1)}`); }
    return `<g>${anim('opacity', '1;.5;1', 4)}${s}</g>` + circ(0, 0, 15, 1) + `<circle cx="7" cy="-3" r="14" fill="var(--pen)">${anim('cx', '20;0;20', 9)}</circle>`; },
  book: () => d('M0 -6 Q-16 -14 -32 -8 V-36 Q-16 -42 0 -34 Q16 -42 32 -36 V-8 Q16 -14 0 -6 Z', 1) + d('M0 -34 V-6 M-26 -28 q10 -3 20 1 M-26 -22 q10 -3 20 1 M-26 -16 q10 -3 20 1 M6 -27 q10 -4 20 -1 M6 -21 q10 -4 20 -1 M6 -15 q10 -4 20 -1') + d('M-10 0 L0 -6 L10 0'),
  court: () => d('M-30 0 V-6 H30 V0 Z M-26 -6 V-30 M-14 -6 V-30 M-2 -6 V-30 M10 -6 V-30 M22 -6 V-30', 1) + d('M-32 -30 H32 L0 -46 Z', 1) + d('M-6 -37 H6 M0 -42 V-33'),
  eyeSun: () => { let s = ''; for (let i = 0; i < 9; i++) { const a = Math.PI + i * Math.PI / 8; s += d(`M${(Math.cos(a) * 30).toFixed(1)} ${(Math.sin(a) * 22).toFixed(1)} L${(Math.cos(a) * 38).toFixed(1)} ${(Math.sin(a) * 30).toFixed(1)}`); }
    return s + d('M-26 0 Q0 -24 26 0 Q0 24 -26 0 Z', 1) + circ(0, 0, 9) + `<circle cx="0" cy="0" r="5" fill="var(--pen)"><animate attributeName="cx" values="0;0;-5;-5;5;5;0" keyTimes="0;.3;.4;.6;.7;.9;1" dur="7s" repeatCount="indefinite"/></circle>` +
      `<path fill="var(--bg)" d="M-27 0 Q0 -25 27 0 Q0 -25 -27 0 Z"><animate attributeName="d" values="M-27 0 Q0 -25 27 0 Q0 -25 -27 0 Z;M-27 0 Q0 -25 27 0 Q0 -25 -27 0 Z;M-27 0 Q0 -25 27 0 Q0 25 -27 0 Z;M-27 0 Q0 -25 27 0 Q0 -25 -27 0 Z" keyTimes="0;.86;.9;.94" dur="7s" repeatCount="indefinite"/></path>`; },
  temples: () => at(-24, 0, .7, K.temple()) + at(0, 0, 1, K.temple()) + at(26, 0, .75, K.temple()),
  birds: () => { let s = ''; [[-16, 0, 1], [6, -10, .8], [22, 2, .9]].forEach(([x, y, k], i) => { s += `<g transform="translate(${x} ${y}) scale(${k})"><path class="d" d="M-9 0 Q-4 -6 0 0 Q4 -6 9 0">${anim('d', 'M-9 0 Q-4 -6 0 0 Q4 -6 9 0;M-9 -3 Q-4 2 0 0 Q4 2 9 -3;M-9 0 Q-4 -6 0 0 Q4 -6 9 0', 1.1 + i * .2)}</path><animateTransform attributeName="transform" type="translate" additive="sum" values="0 0;8 -4;0 0" dur="${5 + i}s" repeatCount="indefinite"/></g>`; }); return s; },
  fish: () => `<g><animateTransform attributeName="transform" type="rotate" values="-75 0 22;75 0 22;75 0 22" keyTimes="0;.45;1" dur="3.4s" repeatCount="indefinite"/><animate attributeName="opacity" values="0;1;1;0;0" keyTimes="0;.08;.38;.46;1" dur="3.4s" repeatCount="indefinite"/><path fill="var(--pen)" d="M-9 -10 Q0 -17 9 -10 Q0 -3 -9 -10 Z M8 -10 L14 -15 L14 -5 Z"/></g><ellipse class="d" cx="0" cy="22" rx="14" ry="3" opacity=".6"/>`,
  lotus: () => `<ellipse class="d" fill="var(--card)" cx="-14" cy="6" rx="16" ry="5"/>` + d('M6 4 Q0 -10 6 -20 Q12 -10 6 4 Z M6 4 Q-8 -4 -6 -14 Q4 -8 6 4 Z M6 4 Q20 -4 18 -14 Q8 -8 6 4 Z', 1),
  ground: w => d(`M0 0 H${w}`) + d(`M${w * .15} 4 h${w * .2} M${w * .55} 4 h${w * .25}`).replace('class="d"', 'class="d" opacity=".5"')
};

/* extra drawings for later poems */
Object.assign(K, {
  diya: () => d('M-14 -6 Q0 6 14 -6 Z', 1) + d('M-10 -6 H10') + `<path fill="var(--pen)" d="M0 -8 Q-5 -16 0 -26 Q5 -16 0 -8 Z">${anim('d', 'M0 -8 Q-5 -16 0 -26 Q5 -16 0 -8 Z;M0 -8 Q-6 -15 1 -24 Q4 -16 0 -8 Z;M0 -8 Q-5 -16 0 -26 Q5 -16 0 -8 Z', 1.2)}</path>`,
  church: () => d('M-12 0 V-20 L0 -32 L12 -20 V0 Z', 1) + d('M0 -32 V-44 M-5 -39 H5 M-3 0 V-9 a3 3 0 0 1 6 0 V0'),
  mosque: () => d('M-14 0 V-14 H14 V0 Z', 1) + d('M-10 -14 Q0 -36 10 -14 Z', 1) + d('M0 -30 V-36') + d('M18 0 V-34 M15 -34 H21 M18 -34 V-40') + d('M-3 0 V-7 a3 3 0 0 1 6 0 V0'),
  worship: () => at(-30, 0, .62, K.temple()) + at(0, 0, 1, K.church()) + at(30, 0, 1, K.mosque()),
  cup: () => { let s = d('M-14 -24 H14 L10 0 H-10 Z', 1) + d('M14 -18 q8 0 8 6 q0 6 -9 6') + d('M-20 0 H20');
    for (let i = 0; i < 4; i++) s += `<path class="d" d="M${-9 + i * 6} -58 l-2 6"><animateTransform attributeName="transform" type="translate" values="0 0;0 30" dur="1.1s" begin="${i * .27}s" repeatCount="indefinite"/><animate attributeName="opacity" values="1;1;0" dur="1.1s" begin="${i * .27}s" repeatCount="indefinite"/></path>`;
    return s + d('M-22 -62 q4 -10 14 -6 q4 -10 16 -4 q10 -2 10 8 Z', 1); },
  factory: () => { let s = d('M-34 0 V-22 L-20 -14 V-22 L-6 -14 V-22 L8 -14 V0 Z', 1) + d('M12 0 V-46 H22 V0 Z', 1) + d('M-26 -6 h6 v-5 h-6z M-12 -6 h6 v-5 h-6z');
    return s + `<g>${anim('opacity', '.9;.4;.9', 3)}<circle class="d" cx="17" cy="-54" r="5" fill="var(--card)"/><circle class="d" cx="24" cy="-63" r="7" fill="var(--card)"/><circle class="d" cx="34" cy="-74" r="9" fill="var(--card)"/></g>`; },
  hourglass: () => d('M-14 -48 H14 M-14 0 H14 M-11 -48 Q-11 -30 0 -24 Q11 -30 11 -48 M-11 0 Q-11 -18 0 -24 Q11 -18 11 0', 1) +
    `<path fill="var(--pen)" d="M-7 -40 Q0 -30 7 -40 Z"><animate attributeName="d" values="M-7 -40 Q0 -30 7 -40 Z;M-2 -28 Q0 -26 2 -28 Z" dur="5s" repeatCount="indefinite"/></path>` +
    `<path fill="var(--pen)" d="M-2 -2 Q0 -4 2 -2 Z"><animate attributeName="d" values="M-2 -2 Q0 -4 2 -2 Z;M-9 -2 Q0 -14 9 -2 Z" dur="5s" repeatCount="indefinite"/></path>` + d('M0 -24 V-4').replace('class="d"', 'class="d" stroke-dasharray="2 3"'),
  scales: () => d('M0 0 V-44 M-8 0 H8') + `<g>${sway(6, 4, 0, -44)}` + d('M-26 -44 H26') + d('M-26 -44 L-34 -26 M-26 -44 L-18 -26 M26 -44 L18 -26 M26 -44 L34 -26') + d('M-36 -26 Q-26 -18 -16 -26 Z M16 -26 Q26 -18 36 -26 Z', 1) + '</g>' + circ(0, -47, 3, 1),
  coins: () => { let s = ''; for (let i = 0; i < 5; i++) s += `<ellipse class="d" fill="var(--card)" cx="0" cy="${-3 - i * 5}" rx="11" ry="3.5"/>`; for (let i = 0; i < 3; i++) s += `<ellipse class="d" fill="var(--card)" cx="22" cy="${-3 - i * 5}" rx="11" ry="3.5"/>`; return s; },
  pylon: () => d('M-12 0 L0 -60 L12 0 M-8 -18 H8 M-5 -34 H5 M-10 -10 L6 -26 M10 -10 L-6 -26 M-18 -44 H18 M-14 -52 H14') +
    d('M-18 -44 Q-50 -34 -80 -44 M18 -44 Q50 -34 80 -44').replace('class="d"', 'class="d" opacity=".6"') + `<g>${anim('opacity', '.2;1;.2', 1.4)}` + ink('M-2 -66 l4 -8 -1 6 4 0 -5 9 1 -6z') + '</g>',
  dam: w => { const h = w / 2 + 12; let s = `<rect class="d" fill="var(--card)" x="${-h}" y="-12" width="${2 * h}" height="24"/>`;
    for (let i = 0; i < 3; i++) { const gx = -h + 8 + i * ((2 * h - 22) / 2); s += `<rect class="d" x="${gx.toFixed(1)}" y="-6" width="8" height="13"/>`; }
    s += d(`M${-h - 8} -12 H${h + 8} M${-h - 8} -16 H${h + 8}`);
    for (let i = 0; i < 3; i++) s += `<path class="d" stroke-dasharray="3 5" d="M${-6 + i * 6} 13 V30" opacity=".7"><animate attributeName="stroke-dashoffset" values="0;-16" dur="1.6s" repeatCount="indefinite"/></path>`;
    return s; },
  sunrise: () => { let s = ''; for (let i = 0; i < 7; i++) { const a = Math.PI + (i + .5) * Math.PI / 7; s += d(`M${(Math.cos(a) * 20).toFixed(1)} ${(Math.sin(a) * 20).toFixed(1)} L${(Math.cos(a) * 28).toFixed(1)} ${(Math.sin(a) * 28).toFixed(1)}`); }
    return `<g>${anim('opacity', '.4;1;.4', 4)}${s}</g>` + d('M-15 0 A15 15 0 0 1 15 0 Z', 1) + d('M-50 0 Q-30 -14 -14 -2 M14 -2 Q30 -14 50 0'); }
});

/* landmark on the wider bank, second item on the other bank — chosen per poem */
const SCENES = {
  'naivedyam':                   { main: [K.temple, 50, () => K.field(60), 60], other: [K.cow, 40], extra: 'calf' },
  'republic-day':                { main: [K.dome, 96], other: [K.flag, 40] },
  'prashniste':                  { main: [K.city, 76], other: [() => K.phones(3), 40] },
  'accomplices':                 { main: [() => K.crowd(5), 56], other: [() => K.house() + at(26, 0, .8, K.house()), 56] },
  'if-i-believe-in-god':         { main: [K.temple, 50], other: [K.diya, 30] },
  'vidyarthula-poratam':         { main: [K.college, 86], other: [K.books, 30] },
  'i-must-be-god':               { main: [K.bigTree, 64], other: [K.tree, 30], sky: 'birds' },
  'i-am-the-endless-ocean':      { main: [K.pylon, 60], other: [() => K.city(), 76], dam: true },
  'not-for-yourself':            { main: [K.cup, 48], other: [K.tree, 30] },
  'andaru-rajulaite':            { main: [K.fort, 92], other: [() => K.crowd(3), 36] },
  'the-destroyers-song':         { main: [K.factory, 70], other: [K.tree, 30], sky: 'birds' },
  'mana-kosame':                 { main: [K.worship, 92], other: [() => K.crowd(3), 36] },
  'rahuvata-ketuvata':           { main: [() => K.hills(90, 34), 90], other: [K.temple, 50], sky: 'eclipse' },
  'punyam':                      { main: [K.scales, 72], other: [K.diya, 30] },
  'understand-the-constitution': { main: [K.court, 66], other: [K.book, 66] },
  'repati-mana-kashtaniki':      { main: [K.hourglass, 32], other: [K.house, 26] },
  'future-the-biggest-fear':     { main: [K.sunrise, 100], other: [K.coins, 40] },
  'eye':                         { main: [() => K.hills(90, 26), 90], other: [K.tree, 30], sky: 'eye' },
  'believe-in-god':              { main: [K.temples, 82], other: [() => K.house() + at(24, 0, .8, K.house()), 50] }
};
const FALLBACK = { main: [() => K.hills(90, 30), 90], other: [K.tree, 30] };

function scene(i, x, gy, w, slug) {
  const S = SCENES[slug] || FALLBACK, gl = gy + 44;               // ground line
  const L = [10, x - w / 2 - 10], R = [x + w / 2 + 10, W - 10];
  const lw = L[1] - L[0], rw = R[1] - R[0];
  const big = lw >= rw ? L : R, small = lw >= rw ? R : L, bw = Math.max(lw, rw), sw = Math.min(lw, rw);
  let s = '';
  s += `<g transform="translate(${L[0]} ${gl})">${K.ground(Math.max(0, lw))}</g><g transform="translate(${R[0]} ${gl})">${K.ground(Math.max(0, rw))}</g>`;
  const [mf, mw, ef, ew] = S.main;
  const totalW = mw + (ef ? ew + 8 : 0);
  const ms = cl(bw / (totalW + 6), .45, 1.5);
  const mcx = (big[0] + big[1]) / 2 - (ef ? (ew * ms) / 2 + 4 : 0);
  s += at(mcx, gl, ms, mf());
  if (ef && bw > 70) s += at(mcx + (mw / 2 + 8) * ms, gl, ms, ef());
  const [of, ow] = S.other;
  if (sw > 26) {
    const os = cl(sw / (ow + 10), .45, 1.3);
    const ocx = (small[0] + small[1]) / 2;
    s += at(ocx, gl, os, of(), small === R && of === K.cow);
    if (S.extra === 'calf' && sw > 70) s += at(ocx + 26 * os * (small === L ? -1 : 1), gl, os * .62, K.cow(), small === R);
  }
  if (S.dam) s += at(x, gy + 16, 1, K.dam(w));
  if (S.sky === 'birds') s += at(x, gy - 46, 1, K.birds());
  if (S.sky === 'eclipse') s += at((big[0] + big[1]) / 2 + 18, gy - 34, cl(bw / 110, .6, 1), K.eclipse());
  if (S.sky === 'eye') s += at((big[0] + big[1]) / 2, gy - 10, cl(bw / 100, .5, 1), K.eyeSun());
  if (i % 3 === 1) s += at(x, gy + 8, .9, K.fish());
  return s;
}

/* ---------- layout ---------- */
function build() {
  W = document.documentElement.clientWidth;
  H = document.querySelector('footer').offsetTop;
  const tip = document.getElementById('tip').getBoundingClientRect();
  x0 = tip.left + scrollX; y0 = tip.top + scrollY; endY = H;
  maxW = W < 560 ? 74 : 120; amp = Math.min(W * 0.2, 150);
  svg.setAttribute('width', W); svg.setAttribute('height', H + 80); svg.style.height = (H + 80) + 'px';
  svg.setAttribute('viewBox', `0 0 ${W} ${H + 80}`);
  const Lp = [], Rp = [], C1 = [], C2 = [], C3 = [];
  for (let y = y0; y <= endY; y += 6) { const c = cx(y), w = wd(y); Lp.push([c - w / 2, y]); Rp.push([c + w / 2, y]); C1.push([c + w * .16, y]); C2.push([c - w * .24, y]); C3.push([c + w * .36, y]); }
  Lp.push([W + 40, endY + 70]); Rp.push([W + 40, endY + 10]);
  const f = a => a.map((p, i) => (i ? 'L' : 'M') + p[0].toFixed(1) + ' ' + p[1].toFixed(1)).join('');
  bk1.setAttribute('d', f(Lp.map(p => [p[0] - 2, p[1]]))); bk2.setAttribute('d', f(Rp.map(p => [p[0] + 2, p[1]])));
  rv.setAttribute('d', f(Lp) + Rp.reverse().map(p => 'L' + p[0].toFixed(1) + ' ' + p[1].toFixed(1)).join('') + 'Z');
  const sub = a => a.filter(p => t(p[1]) > .12);
  s1.setAttribute('d', f(sub(C1))); s2.setAttribute('d', f(sub(C2))); s3.setAttribute('d', f(sub(C3)));

  const stops = [...document.querySelectorAll('.stop')];
  const feat = document.querySelector('.feat').getBoundingClientRect();
  let html = ''; docks = [];
  stops.forEach((st, i) => {
    const above = i ? stops[i - 1].getBoundingClientRect().bottom : feat.bottom;
    const gy = (above + st.getBoundingClientRect().top) / 2 + scrollY;
    html += `<g class="dk" data-y="${gy}">${scene(i, cx(gy), gy, wd(gy), st.dataset.slug)}</g>`;
    const top = st.getBoundingClientRect().top + scrollY, li = st.getBoundingClientRect();
    docks.push({ y: top - 38, el: st });
    const fx = cx(top - 10) - li.left; st.style.setProperty('--fx', fx.toFixed(0) + 'px'); st.style.setProperty('--dx', (fx > li.width / 2 ? -1 : 1) * 26 + 'px');
  });
  const ab = document.getElementById('about').getBoundingClientRect(), ls = stops[stops.length - 1].getBoundingClientRect();
  const ge = (ls.bottom + ab.top) / 2 + scrollY;
  html += `<g class="dk" data-y="${ge}">${at(cx(ge) - 34, ge + 10, 1, K.lotus())}${at(cx(ge) + 30, ge + 30, .9, K.lotus())}</g>`;
  docks.push({ y: ge + 10, el: null });
  deco.innerHTML = html; items = [...deco.children];
  fr.setAttribute('width', W + 60);
  if (reduce && svg.pauseAnimations) svg.pauseAnimations();
  target = reduce ? H + 80 : Math.max(target, scrollY + innerHeight * 0.92);
  if (reduce || reveal === 0) reveal = Math.min(target, reduce ? H + 80 : innerHeight * 0.92);
  if (!by) by = bTarget = docks[0].y - 160;
  dockNow();
  paint();
}

function paint() {
  fr.setAttribute('height', Math.max(0, reveal));
  for (const g of items) if (+g.dataset.y < reveal + 30) g.classList.add('on');
}
function placeBoat() {
  const y = cl(by, y0 + 40, endY - 10), x = cx(y);
  const ang = Math.atan2(-(cx(y + 6) - cx(y - 6)), 12) * 57.3;   /* bow points downstream */
  boat.setAttribute('transform', `translate(${x.toFixed(1)} ${y.toFixed(1)}) rotate(${ang.toFixed(1)}) scale(${(1.1 + 0.3 * t(y)).toFixed(2)})`);
}
function dockNow() {
  /* glide to the landing of the poem being read */
  const anchor = scrollY + innerHeight * 0.38;
  let best = docks[0], bd = 1e9;
  for (const g of docks) { const dd = Math.abs(g.y - anchor); if (dd < bd && g.y > scrollY + 40 && g.y < scrollY + innerHeight - 120) { bd = dd; best = g; } }
  if (bd === 1e9) for (const g of docks) { const dd = Math.abs(g.y - anchor); if (dd < bd) { bd = dd; best = g; } }
  bTarget = best.y; dockEl = best.el;
}
function tick() {
  if (!reduce) target = Math.max(target, scrollY + innerHeight * 0.92);
  const dr = target - reveal; if (Math.abs(dr) > .5) { reveal += dr * 0.08; paint(); }
  if (scrolling) bTarget = Math.min(scrollY + innerHeight * 0.55, reveal - 30);
  bTarget = Math.min(bTarget, reveal - 20);
  const db = bTarget - by;
  by += reduce ? db : db * (scrolling ? 0.14 : 0.05);
  placeBoat();
  /* docked: a fish leaps onto the poem to invite a tap */
  const docked = !scrolling && Math.abs(db) < 3 && dockEl ? dockEl : null;
  if (docked !== active) { if (active) active.classList.remove('called'); if (docked) docked.classList.add('called'); active = docked; }
  requestAnimationFrame(tick);
}
addEventListener('scroll', () => { scrolling = true; clearTimeout(idle); idle = setTimeout(() => { scrolling = false; dockNow(); }, 220); }, { passive: true });
let to; addEventListener('resize', () => { clearTimeout(to); to = setTimeout(build, 120); });
build();
(document.fonts && document.fonts.ready || Promise.resolve()).then(build);
addEventListener('load', build);
requestAnimationFrame(tick);
}
