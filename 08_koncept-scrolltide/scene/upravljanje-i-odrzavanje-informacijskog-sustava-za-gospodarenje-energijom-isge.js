function (p, svg, U) {
  const { range, smooth, lerp } = U;
  if (!svg._init) {
    svg._init = true;
    const a = (s) => [...svg.querySelectorAll(s)], q = (s) => svg.querySelector(s);
    svg._e = { mchk: a('[data-mchk]'), mw: a('[data-mw]'), bars: a('[data-bar]').map((b) => [b, +b.dataset.bar, +b.dataset.i]), gap: q('[data-gap]'), scan: q('[data-scan]'), rep: q('[data-rep]') };
  }
  const e = svg._e, o = (el, v) => el.setAttribute('opacity', v.toFixed(3));
  // 1 · revizija mjernih mjesta
  e.mchk.forEach((c, i) => o(c, smooth(range(p, 0.05 + i * 0.06, 0.1 + i * 0.06))));
  e.mw.forEach((w, i) => w.setAttribute('stroke-dashoffset', (1 - smooth(range(p, 0.14 + i * 0.03, 0.22 + i * 0.03))).toFixed(3)));
  // 2 · mjesečni unos gradi niz stupaca; srpanj nedostaje
  // 3 · provjera: skener prolazi, stupci postaju potvrđeni, nedostajući mjesec se dopunjuje
  const sx = lerp(214, 620, smooth(range(p, 0.52, 0.7)));
  e.scan.setAttribute('x1', sx.toFixed(1)); e.scan.setAttribute('x2', sx.toFixed(1));
  o(e.scan, Math.min(smooth(range(p, 0.5, 0.53)), 1 - smooth(range(p, 0.69, 0.72))));
  e.bars.forEach(([b, h, i]) => {
    const cx = 214 + i * 34 + 12, ok = smooth(range(sx, cx - 6, cx + 6));
    let k = smooth(range(p, 0.26 + i * 0.017, 0.29 + i * 0.017));
    if (i === 6) k = ok;
    b.setAttribute('y', (300 - h * k).toFixed(1)); b.setAttribute('height', (h * k).toFixed(1));
    b.setAttribute('fill', ok > 0.5 ? '#7FBE41' : '#eef2f5'); b.setAttribute('fill-opacity', ok > 0.5 ? '.9' : '.55');
  });
  o(e.gap, smooth(range(p, 0.36, 0.4)) * (1 - smooth(range(sx, 420, 432))));
  // 4 · godišnje izvješće → APN
  const kr = smooth(range(p, 0.77, 0.86)); o(e.rep, kr); e.rep.setAttribute('transform', `translate(0 ${((1 - kr) * 12).toFixed(1)})`);
}
