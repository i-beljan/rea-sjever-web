function (p, svg, U) {
  const { range, smooth } = U;
  if (!svg._init) {
    svg._init = true;
    const a = (s) => [...svg.querySelectorAll(s)], q = (s) => svg.querySelector(s);
    svg._e = { heat: q('[data-heat]'), abm: q('[data-abm]'), abl1: q('[data-abl1]'), abl2: q('[data-abl2]'), ab: q('[data-ab]'), aw: a('[data-aw]'), tree: a('[data-tree]').map((t) => [t, t.getAttribute('transform').match(/translate\(([^)]+)\)/)[1]]), roof: a('[data-roof]'), zl: q('[data-zl]'), rain: a('[data-rain]').map((r) => [r, +r.getAttribute('y1')]), perm: q('[data-perm]'), inf: a('[data-inf]'), pl: q('[data-pl]') };
  }
  const e = svg._e, o = (el, v) => el.setAttribute('opacity', v.toFixed(3));
  // 1 · rizici i potencijali: toplinski otok, neiskorištena zgrada
  const green = smooth(range(p, 0.27, 0.4));
  o(e.heat, smooth(range(p, 0.03, 0.1)) * (1 - green));
  const reuse = smooth(range(p, 0.78, 0.88));
  o(e.abm, smooth(range(p, 0.12, 0.18)));
  o(e.abl1, smooth(range(p, 0.12, 0.18)) * (1 - reuse)); o(e.abl2, reuse);
  e.abm.setAttribute('stroke-dasharray', reuse > 0.5 ? 'none' : '6 5');
  // 2 · zelena infrastruktura: drvored i zeleni krovovi
  e.tree.forEach(([t, tr], i) => { const k = smooth(range(p, 0.26 + i * 0.02, 0.32 + i * 0.02)); t.setAttribute('transform', `translate(${tr}) scale(${k.toFixed(3)})`); });
  e.roof.forEach((r, i) => o(r, smooth(range(p, 0.36 + i * 0.03, 0.41 + i * 0.03))));
  o(e.zl, smooth(range(p, 0.38, 0.44)));
  // 3 · kiša: površine upijaju vodu
  const kr = range(p, 0.5, 0.74), rv = Math.min(smooth(range(p, 0.5, 0.54)), 1 - smooth(range(p, 0.7, 0.75)));
  e.rain.forEach(([r, y1], i) => { r.setAttribute('transform', `translate(0 ${(kr * 200 + (i % 4) * 8).toFixed(1)})`); o(r, rv * 0.8); });
  o(e.perm, smooth(range(p, 0.56, 0.64)));
  e.inf.forEach((g, i) => o(g, smooth(range(p, 0.6 + i * 0.012, 0.64 + i * 0.012))));
  o(e.pl, smooth(range(p, 0.62, 0.68)));
  // 4 · neiskorištena zgrada dobiva novi javni sadržaj
  o(e.ab, reuse);
  e.aw.forEach((w, i) => { w.setAttribute('fill', reuse > 0.5 ? '#7FBE41' : '#041a2c'); w.setAttribute('fill-opacity', reuse > 0.5 ? '.75' : '1'); w.setAttribute('stroke-opacity', (0.3 * (1 - reuse)).toFixed(2)); });
}
