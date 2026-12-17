function (p, svg, U) {
  const { range, smooth } = U;
  if (!svg._init) {
    svg._init = true;
    const a = (s) => [...svg.querySelectorAll(s)], q = (s) => svg.querySelector(s);
    svg._e = { co2: q('[data-co2]'), ul: a('[data-ul]'), pl: q('[data-pl]'), band: a('[data-band]').map((g) => [g.querySelector('[data-bl]'), g.querySelector('[data-bm]'), g.querySelector('[data-br]')]), bt: a('[data-bt]'), crack: a('[data-crack]'), shield: q('[data-shield]'), sl: q('[data-sl]'), doc: q('[data-doc]') };
  }
  const e = svg._e, o = (el, v) => el.setAttribute('opacity', v.toFixed(3));
  // 1 · ublažavanje: emisije iz izgradnje i korištenja
  const kc = smooth(range(p, 0.03, 0.16));
  o(e.co2, kc); e.co2.setAttribute('transform', `translate(0 ${((1 - kc) * 30).toFixed(1)})`);
  e.ul.forEach((t) => o(t, smooth(range(p, 0.1, 0.16))));
  // 2 · slojevi rizika prolaze kroz projekt (slijeva nadesno)
  o(e.pl, smooth(range(p, 0.26, 0.3)));
  const sh = smooth(range(p, 0.52, 0.64));
  e.band.forEach(([l, m, r], i) => {
    const k = smooth(range(p, 0.27 + i * 0.04, 0.37 + i * 0.04)), x = 640 * k;
    l.setAttribute('width', Math.min(250, x).toFixed(1));
    m.setAttribute('width', Math.max(0, Math.min(160, x - 250)).toFixed(1));
    r.setAttribute('width', Math.max(0, x - 410).toFixed(1));
    o(m, 1 - sh);
    o(e.bt[i], smooth(range(p, 0.3 + i * 0.04, 0.35 + i * 0.04)));
  });
  e.crack.forEach((c) => o(c, smooth(range(p, 0.42, 0.47))));
  // 3 · mjere prilagodbe štite projekt
  e.shield.setAttribute('stroke-dashoffset', (1 - sh).toFixed(3));
  o(e.sl, smooth(range(p, 0.6, 0.66)));
  // 4 · dokument: usklađenost s DNSH
  const kd = smooth(range(p, 0.77, 0.85)); o(e.doc, kd); e.doc.setAttribute('transform', `translate(0 ${((1 - kd) * 12).toFixed(1)})`);
}
