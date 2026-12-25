/* Bleeding Ink — poem-page banner: the nib drips, the river runs sideways under the poem's own painting. */
{
const svg = document.getElementById('vig');
if (svg && window.Ink) {
  const { d } = window.Ink;
  const pic = document.getElementById('pic');
  if (pic && window.Paint) pic.innerHTML = window.Paint.painting(svg.dataset.slug);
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
  s += `<path fill="none" stroke="var(--bg)" stroke-width="1" stroke-linecap="round" opacity=".55" stroke-dasharray="80 36 30 50" d="${f(C.filter(p => p[0] > X0 + 30))}"><animate attributeName="stroke-dashoffset" values="0;-196" dur="5.4s" repeatCount="indefinite"/></path>`;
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
  /* the poem's painting stands above; here the folded paper boat floats by at the pace of the stream */
  const path = f(C.filter(p => p[0] > X0 + 26).map(p => [p[0], p[1] - 3])), dur = 11;
  s += `<g opacity="0"><animateMotion path="${path}" dur="${dur}s" repeatCount="indefinite"/><animate attributeName="opacity" values="0;1;1;0" keyTimes="0;.12;.94;1" dur="${dur}s" repeatCount="indefinite"/>` +
    `<g transform="scale(.36) translate(-60 -66)"><path d="M60 4L88 46H32Z" fill="#fffdf8"/><path d="M60 4V46H32Z" fill="#d5d9e4"/><path d="M2 36L34 76H86L118 36L77 48H43Z" fill="#fffdf8"/><path d="M2 36L34 76H60V48H43Z" fill="#e3e6ee"/><path d="M43 48L60 62L77 48Z" fill="#b9c0d1"/><path d="M2 36L34 76H86L118 36L77 48L60 4L43 48Z" fill="none" stroke="#17213a" stroke-opacity=".45" stroke-width="2" stroke-linejoin="round"/></g></g>`;
  svg.innerHTML = s;
  if (matchMedia('(prefers-reduced-motion: reduce)').matches && svg.pauseAnimations) svg.pauseAnimations();
}
}
