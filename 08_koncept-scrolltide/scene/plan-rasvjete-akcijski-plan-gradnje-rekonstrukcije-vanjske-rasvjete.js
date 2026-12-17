function (p, svg, U) {
  const { range, smooth } = U;
  if (!svg._init) {
    svg._init = true;
    const a = (s) => [...svg.querySelectorAll(s)], q = (s) => svg.querySelector(s);
    svg._e = { glow: q('[data-glow]'), star: a('[data-star]'), old: a('[data-old]'), neu: a('[data-new]'), ring: a('[data-ring]'), zone: a('[data-zone]').map((z) => [z, +z.dataset.zone]), zl: q('[data-zl]'), up: q('[data-up]'), dark: q('[data-dark]') };
  }
  const e = svg._e, o = (el, v) => el.setAttribute('opacity', v.toFixed(3));
  // 1 · plan rasvjete: zone rasvijetljenosti
  e.zone.forEach(([z, w], i) => z.setAttribute('width', (w * smooth(range(p, 0.04 + i * 0.05, 0.12 + i * 0.05))).toFixed(1)));
  o(e.zl, smooth(range(p, 0.14, 0.2)));
  // 2 · ocjena postojećeg stanja: stara tijela svijetle i prema nebu
  const swap = e.old.map((_, i) => smooth(range(p, 0.52 + i * 0.04, 0.58 + i * 0.04)));
  e.ring.forEach((r, i) => o(r, smooth(range(p, 0.27 + i * 0.025, 0.31 + i * 0.025)) * (1 - swap[i])));
  o(e.up, smooth(range(p, 0.33, 0.38)) * (1 - smooth(range(p, 0.6, 0.66))));
  // 3 · rekonstrukcija: tijela se jedno po jedno mijenjaju u usmjerena prema tlu
  e.old.forEach((g, i) => o(g, 1 - swap[i])); e.neu.forEach((g, i) => o(g, swap[i]));
  // 4 · nebo postaje tamnije, vide se zvijezde
  const dk = smooth(range(p, 0.6, 0.9)), mean = swap.reduce((s, v) => s + v, 0) / swap.length;
  o(e.glow, 1 - 0.85 * Math.max(mean * 0.6, dk));
  e.star.forEach((s, i) => o(s, smooth(range(dk, 0.2 + (i % 5) * 0.1, 0.5 + (i % 5) * 0.1)) * (0.55 + (i % 3) * 0.2)));
  o(e.dark, smooth(range(p, 0.8, 0.86)));
}
