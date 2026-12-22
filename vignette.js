/* Bleeding Ink — poem-page banner: the nib drips, the river runs sideways under the poem's own scene. */
{
const svg = document.getElementById('vig');
if (svg && window.Ink) {
  const { d, at, K, SCENES, FALLBACK } = window.Ink;
  const S = SCENES[svg.dataset.slug] || FALLBACK;
  const cl = (v, a, b) => Math.max(a, Math.min(b, v));
  const W = 400, TX = 41, TY = 50, X0 = TX, Y0 = 124;          // nib tip, pool
  const t = x => cl((x - X0) / (W + 10 - X0), 0, 1);
  const cy = x => Y0 + 6 * Math.sin(t(x) * Math.PI * 2.2) * Math.min(1, t(x) * 4) + 8 * t(x);
  const wd = x => 4 + 30 * (1 - Math.pow(1 - t(x), 1.8));
  const T = [], B = [], C = [];
  for (let x = X0; x <= W + 12; x += 4) { const c = cy(x), w = wd(x); T.push([x, c - w / 2]); B.push([x, c + w / 2]); C.push([x, c + w * .1]); }
  const f = a => a.map((p, i) => (i ? 'L' : 'M') + p[0].toFixed(1) + ' ' + p[1].toFixed(1)).join('');
  const top = x => cy(x) - wd(x) / 2;
  let s = '';
  /* nib (same drawing as the home page) */
  s += '<g transform="translate(14 -2) scale(.45) rotate(-28 30 60)" fill="var(--pen)"><rect x="4" y="-40" width="52" height="40" rx="3" opacity=".45"/><path d="M4 0h52v30l-12 50l-14 44l-14-44l-12-50z"/><path d="M30 120V58" stroke="var(--bg)" stroke-width="2.4"/><circle cx="30" cy="54" r="6" fill="var(--bg)"/></g>';
  /* river */
  s += `<path fill="var(--pen)" opacity=".84" d="${f(T)}${B.slice().reverse().map(p => 'L' + p[0].toFixed(1) + ' ' + p[1].toFixed(1)).join('')}Z"/>`;
  s += `<path class="d" d="${f(T.map(p => [p[0], p[1] - 2]))}"/><path class="d" d="${f(B.map(p => [p[0], p[1] + 2]))}"/>`;
  s += `<path fill="none" stroke="var(--bg)" stroke-width="1.6" stroke-linecap="round" opacity=".45" stroke-dasharray="18 34" d="${f(C.filter(p => p[0] > X0 + 30))}"><animate attributeName="stroke-dashoffset" values="0;-52" dur="2.6s" repeatCount="indefinite"/></path>`;
  s += d(`M60 ${(cy(60) + wd(60) / 2 + 9).toFixed(1)} h24 M150 ${(cy(150) + wd(150) / 2 + 9).toFixed(1)} h30 M290 ${(cy(290) + wd(290) / 2 + 9).toFixed(1)} h26`).replace('class="d"', 'class="d" opacity=".45"');
  /* drip: a drop forms at the nib, falls, lands with a ripple */
  const D = (Y0 - TY - 4).toFixed(1), kt = '0;.38;.78;1';
  s += `<g transform="translate(${TX} ${TY + 4})"><ellipse class="d" cx="0" cy="${D}" rx="3" ry="1" opacity="0">` +
    `<animate attributeName="rx" values="3;3;3;14" keyTimes="${kt}" dur="1.7s" repeatCount="indefinite"/>` +
    `<animate attributeName="opacity" values="0;0;.9;0" keyTimes="${kt}" dur="1.7s" repeatCount="indefinite"/></ellipse>` +
    `<path fill="var(--pen)" d="M0 -5 C1.3 -2.5 3.3 0 3.3 2.5 A3.3 3.3 0 0 1 -3.3 2.5 C-3.3 0 -1.3 -2.5 0 -5Z">` +
    `<animateTransform attributeName="transform" type="translate" values="0 0;0 0;0 ${D};0 ${D}" keyTimes="${kt}" calcMode="spline" keySplines="0 0 1 1;.55 0 1 1;0 0 1 1" dur="1.7s" repeatCount="indefinite"/>` +
    `<animateTransform attributeName="transform" type="scale" additive="sum" values="0.2;1;1.1;0" keyTimes="${kt}" dur="1.7s" repeatCount="indefinite"/>` +
    `<animate attributeName="opacity" values="1;1;1;0;0" keyTimes="0;.38;.77;.78;1" dur="1.7s" repeatCount="indefinite"/></path></g>`;
  /* the poem's scene, standing on the far bank */
  const [mf, mw, ef, ew] = S.main, [of, ow] = S.other;
  const sky = S.sky === 'eclipse' || S.sky === 'eye';
  const mx = 150, ms = cl(118 / (mw + (ef ? ew + 8 : 0)), .5, 1);
  s += at(mx - (ef ? (ew * ms) / 2 + 4 : 0), top(mx) - 3, ms, mf());
  if (ef) s += at(mx + (mw / 2 + 6) * ms, top(mx + 40) - 3, ms, ef());
  const ox = S.dam ? 330 : 310, os = cl(80 / (ow + 10), .5, sky ? .85 : 1);
  s += at(ox, top(ox) - 3, os, of(), of === K.cow);
  if (S.extra === 'calf') s += at(ox + 30 * os, top(ox + 30) - 3, os * .62, K.cow(), true);
  if (S.sky === 'birds') s += at(250, 30, 1, K.birds());
  if (S.sky === 'eclipse') s += at(250, 34, .8, K.eclipse());
  if (S.sky === 'eye') s += at(245, 40, .7, K.eyeSun());
  if (S.dam) s += `<g transform="translate(248 ${cy(248).toFixed(1)}) rotate(90)">${K.dam(wd(248))}</g>`;
  /* paper boat sailing right (bow points downstream) */
  const bx = S.dam ? 205 : 92;
  s += `<g transform="translate(${bx} ${cy(bx).toFixed(1)}) rotate(-90) scale(${(.45 + .35 * t(bx)).toFixed(2)})"><g><animateTransform attributeName="transform" type="translate" values="0 0;2 0;0 0" dur="2.6s" repeatCount="indefinite"/>` +
    d('M0 26 L11 11 L11 -15 L0 -24 L-11 -15 L-11 11 Z', 1) + d('M-11 -15 L0 -5 L11 -15 L11 11 L0 3 L-11 11 Z', 1) + '</g></g>';
  svg.innerHTML = s;
  if (matchMedia('(prefers-reduced-motion: reduce)').matches && svg.pauseAnimations) svg.pauseAnimations();
}
}
