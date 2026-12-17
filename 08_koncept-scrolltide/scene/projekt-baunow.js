function (p, svg, U) {
  const { range, smooth, lerp } = U;
  if (!svg._init) {
    svg._init = true;
    const a = (s) => [...svg.querySelectorAll(s)], q = (s) => svg.querySelector(s);
    svg._e = { face: a('[data-face]').map((r) => [r, +r.dataset.face]), scan: q('[data-scan]'), legend: q('[data-legend]'), sel: q('[data-sel]'), vir: q('[data-vir]'), c1: q('[data-c1]'), fund: q('[data-fund]'), loop: q('[data-loop]'), c2: q('[data-c2]'), gjt: q('[data-gjt]'), dots: a('[data-dot]').map((d) => { const [r, c] = d.dataset.dot.split('-').map(Number); return [d, r, c]; }) };
  }
  const e = svg._e, o = (el, v) => el.setAttribute('opacity', v.toFixed(3));
  // 1 · skener prelazi kartu i krovovi dobivaju boju prema potencijalu
  const sx = lerp(20, 620, smooth(range(p, 0.02, 0.2)));
  e.scan.setAttribute('x1', sx.toFixed(1)); e.scan.setAttribute('x2', sx.toFixed(1));
  o(e.scan, Math.min(smooth(range(p, 0.0, 0.03)), 1 - smooth(range(p, 0.19, 0.22))));
  e.face.forEach(([r, cx]) => o(r, smooth(range(sx, cx - 30, cx + 10))));
  o(e.legend, smooth(range(p, 0.16, 0.22)));
  // 2 · kuća pita VIREAS
  o(e.sel, smooth(range(p, 0.27, 0.32)));
  o(e.c1, smooth(range(p, 0.31, 0.36)));
  const kv = smooth(range(p, 0.34, 0.42)); o(e.vir, kv); e.vir.setAttribute('transform', `translate(0 ${(1 - kv) * 10})`);
  // 3 · revolving fond: ulaganje i povrat
  o(e.c2, smooth(range(p, 0.52, 0.57)));
  o(e.fund, smooth(range(p, 0.54, 0.6)));
  e.loop.setAttribute('transform', `rotate(${(smooth(range(p, 0.54, 0.74)) * 180).toFixed(1)} 320 432)`);
  // 4 · GJT Dashboard: projekti kroz životni ciklus
  o(e.gjt, smooth(range(p, 0.77, 0.82)));
  const stage = [4, 3, 2, 3, 1, 2, 4];
  e.dots.forEach(([d, r, c]) => { const on = c < stage[r] ? smooth(range(p, 0.8 + r * 0.012 + c * 0.008, 0.83 + r * 0.012 + c * 0.008)) : 0; d.setAttribute('fill', on > 0.5 ? '#7FBE41' : '#eef2f5'); d.setAttribute('fill-opacity', (0.18 + 0.82 * on).toFixed(2)); });
}
