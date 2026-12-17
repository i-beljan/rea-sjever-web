function (p, svg, U) {
  const { range, smooth, lerp } = U;
  if (!svg._init) {
    svg._init = true;
    const q = (s) => svg.querySelector(s), qa = (s) => [...svg.querySelectorAll(s)];
    svg._e = { tags: [1, 2, 3].map((k) => q(`[data-tag="${k}"]`)), bars: qa('[data-bar]'), mclip: q('[data-mclip]'), mepsl: q('[data-mepsl]'), lvl: q('[data-lvl]'), mk: q('[data-mk]'), skin: q('[data-skin]'), win: qa('[data-win]'), uclip: q('[data-uclip]'), uph: q('[data-uph]') };
    svg._lb = qa('[data-fs]').map((el) => [el, +el.dataset.fs]);
  }
  /* oznake ne manje od ~12,5 px na zaslonu (i na mobitelu) */
  const w = svg.getBoundingClientRect().width;
  if (w && w !== svg._w) { svg._w = w; const k = 800 / w; svg._lb.forEach(([el, b]) => { el.style.fontSize = Math.max(b, 12.5 * k).toFixed(1) + 'px'; }); }
  const E = svg._e, op = (el, v) => el.setAttribute('opacity', v.toFixed(3));
  // 1 · MEPS: prag se ucrtava preko ljestvice; zgrada je na najlošijem razredu
  op(E.tags[0], smooth(range(p, 0.03, 0.08)));
  E.mclip.setAttribute('width', (370 * smooth(range(p, 0.06, 0.2))).toFixed(1));
  op(E.mepsl, smooth(range(p, 0.18, 0.23)));
  // 2 · lokalni plan obnove i putovnica za obnovu
  op(E.tags[1], smooth(range(p, 0.28, 0.34)));
  op(E.tags[2], smooth(range(p, 0.36, 0.42)));
  // 3 · obnova: ovojnica i prozori; oznaka se diže iznad praga MEPS
  E.skin.setAttribute('stroke-dashoffset', (1 - smooth(range(p, 0.52, 0.66))).toFixed(3));
  E.win.forEach((x, i) => { const k = range(p, 0.55 + i * 0.008, 0.6 + i * 0.008); x.style.fill = k > 0.5 ? 'rgb(78 163 217 / 0.45)' : ''; });
  const y = lerp(437, 325, smooth(range(p, 0.6, 0.73)));
  E.mk.setAttribute('transform', `translate(0 ${(y - 437).toFixed(1)})`);
  E.lvl.setAttribute('y1', y.toFixed(1)); E.lvl.setAttribute('y2', y.toFixed(1));
  const cur = Math.round((y - 101) / 56);
  E.bars.forEach((b, i) => { const on = i === cur; b.setAttribute('stroke-opacity', on ? 1 : (i >= 4 ? 0.5 : 0)); b.setAttribute('stroke-width', on ? 2.5 : 1.2); b.setAttribute('stroke', on ? '#eef2f5' : '#a9bccb'); });
  // 4 · prema boljem razredu (bez tvrdnje o konačnom razredu)
  const u = smooth(range(p, 0.78, 0.92));
  E.uclip.setAttribute('y', (300 - 214 * u).toFixed(1)); E.uclip.setAttribute('height', (214 * u).toFixed(1));
  op(E.uph, smooth(range(p, 0.88, 0.93)));
}
