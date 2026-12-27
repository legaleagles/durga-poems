/* Bleeding Ink — small pen drawings between stanzas, drawn in the poem's own ink as you scroll.
   SK[slug][n] is the drawing that follows stanza n (counting from 0). Poems without an entry get none. */
window.Sketch = (() => {
const { d, ink, at, circ, K } = window.Ink;
const wash = (x, y, rx, ry, a) => `<ellipse fill="var(--pen)" opacity="${a}" cx="${x}" cy="${y}" rx="${rx}" ry="${ry}"/>`;
const txt = (x, y, s, size = 11) => `<text x="${x}" y="${y}" text-anchor="middle" font-size="${size}" font-weight="700" font-family="Georgia,serif" fill="var(--pen)">${s}</text>`;
const ground = w => d(`M${-w} 0 H${w}`) + d(`M${-w * .7} 4 h${w * .3} M${w * .2} 4 h${w * .4}`).replace('class="d"', 'class="d" opacity=".5"');
/* pieces */
const tom = (x, y, r, a) => wash(x, y, r * 1.1, r, a) + `<ellipse class="d" cx="${x}" cy="${y}" rx="${r * 1.1}" ry="${r}"/>` +
  d(`M${x - r * .55} ${y - r * .8} L${x} ${y - r * .55} L${x + r * .55} ${y - r * .8} M${x} ${y - r * .6} V${y - r * 1.25}`) +
  `<path fill="var(--card)" opacity=".8" d="M${x - r * .62} ${y - r * .3} q${r * .2} ${-r * .34} ${r * .5} ${-r * .36}"/>`;
const tag = (x, y, n) => { const w = 12 + n * 8; return d(`M${x} ${y} v-9`) + d(`M${x - w / 2} ${y} h${w} v15 h${-w} Z`, 1) + txt(x, y + 11.5, '₹'.repeat(n)); };
const walker = (x, y, s, sack) => at(x, y, s, circ(-1.5, -31, 4.6, 1) + d('M-3 -36.5 Q0 -39 3.5 -36') +
  d('M0 -26 Q1 -18 0 -11 M0 -11 L-6 0 M0 -11 L5 0 M0 -22 L-5 -13 M0 -22 L5 -14') + d('M-7 -14 L-11 0') +
  (sack ? d('M5 -24 Q16 -26 16 -14 Q16 -6 7 -8 Q4 -16 5 -24 Z', 1) : d('M4 -14 h10 l-2 6 h-6 Z', 1)));
const bottle = (x, y, s) => at(x, y, s, d('M-9 0 V-26 Q-9 -32 -4 -36 V-46 H4 V-36 Q9 -32 9 -26 V0 Z', 1) + d('M-5 -50 h10 v4 h-10 Z', 1) +
  `<path fill="var(--pen)" opacity=".75" d="M-9 -2 V-20 H9 V-2 Z"/>` + d('M-6 -16 h12 v8 h-12 Z', 1));
const plate = (w) => `<ellipse class="d" fill="var(--card)" cx="0" cy="-3" rx="${w}" ry="${w * .22}"/>` + `<ellipse class="d" opacity=".5" cx="0" cy="-3" rx="${w * .72}" ry="${w * .14}"/>`;
const drops = pts => pts.map(([x, y, r = 2.2]) => ink(`M${x} ${y - r * 1.8} Q${x + r} ${y - r * .3} ${x + r} ${y} A${r} ${r} 0 0 1 ${x - r} ${y} Q${x - r} ${y - r * .3} ${x} ${y - r * 1.8} Z`)).join('');
const hands = (inner) => d('M-34 0 Q-38 -18 -22 -22 Q-8 -24 -2 -10 Q0 -4 0 0 M34 0 Q38 -18 22 -22 Q8 -24 2 -10 Q0 -4 0 0', 1) + d('M-30 -8 q8 -6 16 -4 M30 -8 q-8 -6 -16 -4') + inner;
const hex = (x, y, r, f) => { let p = ''; for (let i = 0; i < 6; i++) { const a = Math.PI / 6 + i * Math.PI / 3; p += (i ? 'L' : 'M') + (x + Math.cos(a) * r).toFixed(1) + ' ' + (y + Math.sin(a) * r).toFixed(1); } return (f ? `<path fill="var(--pen)" opacity="${f}" d="${p}Z"/>` : '') + d(p + 'Z'); };
const bee = (x, y) => at(x, y, 1, `<ellipse class="d" fill="var(--card)" cx="0" cy="0" rx="7" ry="4.5"/>` + d('M-2 -4 V4 M2 -4 V4') + `<ellipse class="d" fill="var(--card)" cx="-2" cy="-8" rx="4" ry="5" transform="rotate(-20 -2 -8)"/>` + `<ellipse class="d" fill="var(--card)" cx="3" cy="-8" rx="4" ry="5" transform="rotate(20 3 -8)"/>` + circ(-8, -1, 2.4, 1));
const smoke = (x, y, k = 1) => d(`M${x} ${y} q${-6 * k} ${-8 * k} 0 ${-14 * k} t0 ${-14 * k} M${x + 10 * k} ${y - 4 * k} q${-6 * k} ${-8 * k} 0 ${-14 * k} t0 ${-12 * k}`).replace('class="d"', 'class="d" opacity=".6"');

const SK = {
  'naivedyam': {
    /* milk: the cow injected for more, the calf left hungry */
    0: () => ground(80) + at(-22, 0, 1.9, K.cow()) + d('M14 -57 h26 v10 h-26 Z', 1) + d('M20 -57 v4 M26 -57 v4 M32 -57 v4 M40 -52 h10 M50 -57 v10 M14 -52 h-12') +
      at(60, 0, .85, K.cow()),
    /* ghee: something poured in that no cow ever gave */
    1: () => ground(60) + d('M-24 0 Q-36 -14 -22 -28 H22 Q36 -14 24 0 Z', 1) + d('M-24 -28 H24 M-18 -16 h36') +
      at(30, -40, 1, d('M-18 -20 L4 -6 L-2 2 L-24 -12 Z', 1) + d('M-10 -14 h6')) + drops([[6, -30], [2, -18, 1.8]]),
    /* fruits: ripened in chemicals, sprayed with poison */
    2: () => ground(70) + d('M-34 -16 H22 L14 0 H-26 Z', 1) + d('M-28 -10 h46 M-24 -5 h38') +
      circ(-20, -24, 8, 1) + circ(-4, -26, 9, 1) + circ(12, -23, 7, 1) + d('M-4 -35 q3 -5 7 -6 M12 -30 q2 -4 5 -4') +
      at(52, -6, 1, d('M-6 0 V-24 H6 V0 Z', 1) + d('M-4 -24 V-30 H4 V-24 M4 -28 H12 l2 3') ) +
      [[36, -38], [30, -32], [26, -40], [22, -34], [32, -44], [18, -40]].map(([x, y]) => `<circle fill="var(--pen)" opacity=".6" cx="${x}" cy="${y}" r="1.4"/>`).join(''),
    /* honey: the smoke and fear the bees have been through */
    3: () => hex(-24, -30, 10, .55) + hex(-6, -30, 10) + hex(-15, -14, 10, .35) + hex(3, -14, 10) + hex(-33, -14, 10) +
      bee(36, -44) + d('M26 -38 q-6 6 -2 10', 0).replace('class="d"', 'class="d" stroke-dasharray="2 4"') + smoke(48, -4, 1.1) + smoke(62, -2, .9),
    /* water: the river carries what factories and homes throw away */
    4: () => d('M-80 -10 q10 -5 20 0 t20 0 t20 0 t20 0 t20 0 t20 0 t20 0 t20 0') + d('M-70 -2 q10 -5 20 0 t20 0 t20 0 t20 0 t20 0 t20 0 t20 0').replace('class="d"', 'class="d" opacity=".6"') +
      d('M-80 -50 H-40 Q-30 -50 -30 -40 V-30', 0) + d('M-80 -56 H-40 Q-24 -56 -24 -40 V-30') + drops([[-27, -20, 2.6], [-30, -11, 2]]) + at(46, -14, 1, K.house()) + d('M34 -14 L22 -8') + ink('M18 -8 a3 2 0 1 0 .1 0z'),
    /* air: we haven't spared that either */
    5: () => ground(70) + at(-14, 0, .95, K.factory()) + d('M30 -40 q14 -10 28 -4 q10 -12 24 -6').replace('class="d"', 'class="d" opacity=".5"'),
    /* nothing left to offer in its purest form: an empty plate */
    6: () => plate(52) + `<ellipse class="d" fill="var(--card)" cx="-26" cy="-6" rx="9" ry="3"/>` + `<ellipse class="d" fill="var(--card)" cx="0" cy="-8" rx="9" ry="3"/>` + `<ellipse class="d" fill="var(--card)" cx="26" cy="-6" rx="9" ry="3"/>`,
    /* what little purity remains, passed on */
    7: () => hands(d('M0 -20 V-44') + d('M0 -34 Q-14 -40 -18 -52 Q-4 -50 0 -38 Z', 1) + d('M0 -40 Q12 -48 18 -60 Q4 -58 0 -44 Z', 1))
  },
  'too-good': {
    /* the cheapest seeds */
    0: () => at(-12, 0, 1, d('M-20 0 V-46 H20 V0 Z', 1) + d('M-20 -38 H20') + tom(0, -20, 9, .5)) + tag(30, -46, 1) +
      [[34, -6], [42, -4], [50, -7], [40, -10]].map(([x, y]) => `<ellipse fill="var(--pen)" cx="${x}" cy="${y}" rx="2" ry="1.2"/>`).join('') + ground(60),
    /* water before he took any himself */
    1: () => ground(70) + at(-30, -26, 1, d('M-16 -10 H10 L14 12 H-20 Z', 1) + d('M-16 -6 Q-28 -12 -22 2') + d('M10 -4 L32 -14') + d('M30 -18 l6 8')) +
      drops([[14, -32, 1.6], [20, -26, 1.6], [14, -20, 1.6]]) + d('M30 0 V-32 M30 -14 Q20 -18 18 -26 M30 -22 Q40 -26 42 -34') + tom(38, -10, 5.5, .2) + circ(64, -52, 7, 1),
    /* red and round */
    2: () => d('M-70 -54 Q0 -70 70 -54') + d('M-40 -60 V-44 M0 -64 V-46 M40 -60 V-44') + tom(-40, -36, 9, .45) + tom(0, -36, 12, .85) + tom(40, -36, 8, .3),
    /* he leaves the market gate with a grim face */
    3: () => ground(80) + d('M10 0 V-56 Q36 -74 62 -56 V0', 1) + d('M18 0 V-50 Q36 -64 54 -50 V0') + txt(36, -36, '₹', 10) + walker(-34, 0, 1.15),
    /* first floor: a light blush */
    4: () => tom(-14, -22, 18, .2) + tag(30, -36, 1) + d('M-60 0 H60'),
    /* next floor: shy */
    5: () => tom(-14, -22, 18, .5) + tag(32, -36, 2) + d('M-60 0 H60 M-60 -4 H60'),
    /* top floor: shame */
    6: () => tom(-14, -22, 18, .9) + tag(36, -36, 3) + d('M-60 0 H60 M-60 -4 H60 M-60 -8 H60'),
    /* sealed in a bottle */
    7: () => d('M-50 0 H50') + bottle(-22, 0, 1.15) + bottle(4, 0, 1.15) + bottle(30, 0, 1.15),
    /* papa walking home, slow and helpless */
    8: () => ground(80) + walker(-6, 0, 1, true) + at(-58, 0, 1.2, K.house()) + d('M60 0 V-40 H80 V0').replace('class="d"', 'class="d" opacity=".5"') + d('M14 -2 h30').replace('class="d"', 'class="d" stroke-dasharray="2 5" opacity=".6"'),
    /* a fast-food plate: ketchup and French fries */
    11: () => plate(56) + at(-14, -6, 1.1, [0, 1, 2, 3, 4, 5].map(i => d(`M${-12 + i * 5} 0 L${-14 + i * 5 + (i % 2) * 3} -28`)).join('') + d('M-16 -12 H16 L12 4 H-12 Z', 1)) +
      wash(26, -6, 13, 4, .8) + d('M14 -6 q12 -6 24 0'),
    /* every hand but our fathers' */
    12: () => d('M-40 0 H-14 V-12 H16 V-24 H46 V-36 H92') + tag(-27, -28, 1) + tag(1, -40, 2) + tag(31, -52, 3) + tag(70, -64, 4) +
      d('M-92 -10 Q-74 6 -54 -10') + d('M-92 -10 q-3 -6 2 -8 M-54 -10 q3 -6 8 -5') + `<circle fill="var(--pen)" cx="-73" cy="-7" r="3.6"/>` + d('M-100 0 H-46')
  }
};
/* every stroke draws itself in: give each outline a unit length */
const draw = s => s.replace(/<(path|circle|ellipse|rect) class="d"/g, '<$1 pathLength="1" class="d"');
function place(slug) {
  const set = SK[slug]; if (!set) return [];
  const ps = [...document.querySelectorAll('.body > p')], out = [];
  for (const k of Object.keys(set)) {
    const p = ps[+k]; if (!p) continue;
    const el = document.createElement('div');
    el.className = 'sk'; el.setAttribute('aria-hidden', 'true');
    el.innerHTML = `<svg viewBox="-100 -74 200 84">${draw(set[k]())}</svg>`;
    p.after(el); out.push(el);
  }
  return out;
}
return { place, SK };
})();
