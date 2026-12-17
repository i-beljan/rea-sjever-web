function (p, svg, U) {
  const { range, smooth } = U;
  if (!svg._init) {
    svg._init = true;
    const a = (s) => [...svg.querySelectorAll(s)], q = (s) => svg.querySelector(s);
    svg._e = { m: a('[data-m]').map((r) => [r, +r.dataset.m]), sav: q('[data-sav]'), savl: q('[data-savl]'), odl: q('[data-odl]'), odll: q('[data-odll]'), rep: a('[data-rep]') };
  }
  const e = svg._e, o = (el, v) => el.setAttribute('opacity', v.toFixed(3));
  // 1 · mjere po godinama
  e.m.forEach(([r, w], i) => r.setAttribute('width', (w * smooth(range(p, 0.02 + i * 0.022, 0.08 + i * 0.022))).toFixed(1)));
  // 2 · savjetovanje najmanje 30 dana
  e.sav.setAttribute('width', (140 * smooth(range(p, 0.27, 0.42))).toFixed(1));
  o(e.savl, smooth(range(p, 0.38, 0.44)));
  // 3 · odluka do 31. 12.
  const ko = smooth(range(p, 0.52, 0.6)); o(e.odl, ko); o(e.odll, ko);
  e.odl.setAttribute('transform', `translate(0 ${((1 - ko) * 10).toFixed(1)})`);
  // 4 · izvješće svake godine
  e.rep.forEach((g, i) => { const k = smooth(range(p, 0.76 + i * 0.05, 0.81 + i * 0.05)); o(g, k); g.setAttribute('transform', `translate(0 ${((1 - k) * 8).toFixed(1)})`); });
}
