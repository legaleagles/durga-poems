/* Bleeding Ink — the poem's own river-bank scene, drawn above its title. */
{
const svg = document.getElementById('vig');
if (svg && window.Ink) {
  const { d, at, K, SCENES, FALLBACK } = window.Ink;
  const S = SCENES[svg.dataset.slug] || FALLBACK;
  const cl = (v, a, b) => Math.max(a, Math.min(b, v));
  const H = 170, G = 140;
  const cx = y => 150 + 70 * (y / H) + 10 * Math.sin(y / H * Math.PI * 2);
  const wd = y => 16 + 26 * (y / H);
  const L = [], R = [], C = [];
  for (let y = -4; y <= H + 4; y += 4) { const c = cx(y), w = wd(y); L.push([c - w / 2, y]); R.push([c + w / 2, y]); C.push([c + w * .15, y]); }
  const f = a => a.map((p, i) => (i ? 'L' : 'M') + p[0].toFixed(1) + ' ' + p[1].toFixed(1)).join('');
  let s = `<path fill="var(--pen)" opacity=".84" d="${f(L)}${R.slice().reverse().map(p => 'L' + p[0].toFixed(1) + ' ' + p[1].toFixed(1)).join('')}Z"/>`;
  s += `<path class="d" d="${f(L.map(p => [p[0] - 2, p[1]]))}"/><path class="d" d="${f(R.map(p => [p[0] + 2, p[1]]))}"/>`;
  s += `<path fill="none" stroke="var(--bg)" stroke-width="1.6" stroke-linecap="round" opacity=".4" stroke-dasharray="20 40" d="${f(C)}"><animate attributeName="stroke-dashoffset" values="0;-60" dur="3s" repeatCount="indefinite"/></path>`;
  const gl = cx(G) - wd(G) / 2 - 6, gr = cx(G) + wd(G) / 2 + 6;
  s += d(`M8 ${G} H${gl.toFixed(1)} M${gr.toFixed(1)} ${G} H352`);
  s += d(`M24 ${G + 5} h30 M80 ${G + 5} h24 M${gr + 20} ${G + 5} h26`).replace('class="d"', 'class="d" opacity=".5"');
  const [mf, mw, ef, ew] = S.main;
  const leftW = gl - 14, rightW = 346 - gr;
  const total = mw + (ef ? ew + 8 : 0);
  const ms = cl(leftW / (total + 10), .5, 1.35);
  const mcx = 10 + (leftW - total * ms) / 2 + mw * ms / 2;
  s += at(mcx, G, ms, mf());
  if (ef) s += at(mcx + (mw / 2 + 8 + ew / 2) * ms - ew * ms / 2, G, ms, ef());
  const [of, ow] = S.other;
  const sky = S.sky === 'eclipse' || S.sky === 'eye';
  const os = cl(rightW / (ow + 14), .5, sky ? .9 : 1.2);
  const ocx = gr + rightW / 2;
  s += at(ocx, G, os, of(), of === K.cow);
  if (S.extra === 'calf') s += at(ocx + 30 * os, G, os * .62, K.cow(), true);
  if (S.sky === 'birds') s += at(cx(40) + 10, 34, 1, K.birds());
  if (S.sky === 'eclipse') s += at(ocx, 44, .9, K.eclipse());
  if (S.sky === 'eye') s += at(ocx, 52, .75, K.eyeSun());
  if (S.dam) s += at(cx(118), 118, 1, K.dam(wd(118)));
  const by = S.dam ? 86 : 96, ang = Math.atan2(-(cx(by + 6) - cx(by - 6)), 12) * 57.3;
  s += `<g transform="translate(${cx(by).toFixed(1)} ${by}) rotate(${ang.toFixed(1)}) scale(.8)"><g><animateTransform attributeName="transform" type="translate" values="0 0;0 -2;0 0" dur="2.6s" repeatCount="indefinite"/>` +
    d('M0 26 L11 11 L11 -15 L0 -24 L-11 -15 L-11 11 Z', 1) + d('M-11 -15 L0 -5 L11 -15 L11 11 L0 3 L-11 11 Z', 1) + '</g></g>';
  svg.innerHTML = s;
  if (matchMedia('(prefers-reduced-motion: reduce)').matches && svg.pauseAnimations) svg.pauseAnimations();
}
}
