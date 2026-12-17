function (p, svg, U) {
  const { range, smooth } = U;
  if (!svg._init) {
    svg._init = true;
    const a = (s) => [...svg.querySelectorAll(s)], q = (s) => svg.querySelector(s);
    svg._e = { loss: a('[data-loss]'), lw: a('[data-lw]'), ring: a('[data-ring]'), clip: q('[data-clip]'), tick: a('[data-tick]'), town: q('[data-town]'), ins: a('[data-ins]'), warm: a('[data-warm]') };
  }
  const e = svg._e, o = (el, v) => el.setAttribute('opacity', v.toFixed(3));
  // 1 · toplina izlazi (crte teku sa skrolom)
  const off = (-p * 260).toFixed(1);
  e.lw.forEach((w) => w.setAttribute('stroke-dashoffset', off));
  const gone = smooth(range(p, 0.8, 0.92));
  e.loss.forEach((g) => o(g, 1 - gone));
  // 2 · energetski pregled označava gubitke
  e.ring.forEach((r, i) => o(r, smooth(range(p, 0.27 + i * 0.03, 0.31 + i * 0.03)) * (1 - gone)));
  o(e.clip, smooth(range(p, 0.3, 0.36)));
  e.tick.forEach((t, i) => o(t, smooth(range(p, 0.36 + i * 0.025, 0.39 + i * 0.025))));
  // 3 · grad ili općina pruža tehničku pomoć
  const kt = smooth(range(p, 0.52, 0.62)); o(e.town, kt); e.town.setAttribute('transform', `translate(${((1 - kt) * -14).toFixed(1)} 0)`);
  // 4 · akcijski plan: izolacija zatvara gubitke, kuća je toplija
  e.ins.forEach((s) => s.setAttribute('stroke-dashoffset', (1 - smooth(range(p, 0.76, 0.88))).toFixed(3)));
  e.warm.forEach((w) => o(w, 0.12 + 0.6 * smooth(range(p, 0.82, 0.94))));
}
