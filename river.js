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

const { d, ink, at, circ, anim, sway, K, SCENES, FALLBACK } = window.Ink;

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
  x0 = tip.left + scrollX; endY = H;
  const tipY = tip.top + scrollY;
  /* the river begins where the drops land, below the title */
  y0 = Math.max(tipY + 80, document.querySelector('.hero').getBoundingClientRect().bottom + scrollY - 6);
  drip(x0, tipY, y0);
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

/* ink drips from the nib one drop at a time and lands in a small pool */
function drip(x, top, land) {
  const D = (land - top - 6).toFixed(1), kt = '0;.38;.78;1';
  document.getElementById('drip').innerHTML =
    `<g transform="translate(${x.toFixed(1)} ${(top + 6).toFixed(1)})">` +
    `<ellipse cx="0" cy="${D}" rx="7" ry="2.2" fill="var(--pen)" opacity=".85"/>` +
    `<ellipse class="d" cx="0" cy="${D}" rx="3" ry="1" opacity="0">` +
      `<animate attributeName="rx" values="3;3;3;18" keyTimes="${kt}" dur="1.7s" repeatCount="indefinite"/>` +
      `<animate attributeName="ry" values="1;1;1;5" keyTimes="${kt}" dur="1.7s" repeatCount="indefinite"/>` +
      `<animate attributeName="opacity" values="0;0;.9;0" keyTimes="${kt}" dur="1.7s" repeatCount="indefinite"/></ellipse>` +
    `<path fill="var(--pen)" d="M0 -6 C1.6 -3 4 0 4 3 A4 4 0 0 1 -4 3 C-4 0 -1.6 -3 0 -6Z">` +
      `<animateTransform attributeName="transform" type="translate" values="0 0;0 0;0 ${D};0 ${D}" keyTimes="${kt}" calcMode="spline" keySplines="0 0 1 1;.55 0 1 1;0 0 1 1" dur="1.7s" repeatCount="indefinite"/>` +
      `<animateTransform attributeName="transform" type="scale" additive="sum" values="0.2;1;1.1;0" keyTimes="${kt}" dur="1.7s" repeatCount="indefinite"/>` +
      `<animate attributeName="opacity" values="1;1;1;0;0" keyTimes="0;.38;.77;.78;1" dur="1.7s" repeatCount="indefinite"/></path></g>`;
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
