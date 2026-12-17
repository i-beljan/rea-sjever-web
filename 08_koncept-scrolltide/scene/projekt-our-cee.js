function (p, svg, U) {
  const { range, smooth } = U;
  if (!svg._init) {
    svg._init = true;
    const q = (s) => svg.querySelector(s), qa = (s) => [...svg.querySelectorAll(s)];
    svg._e = { c1: q('[data-c1]'), c2: q('[data-c2]'), gap: q('[data-gap]'), l1: q('[data-l1]'), l2: q('[data-l2]'), br: q('[data-br]'), fix: q('[data-fix]'), cty: q('[data-cty]'), ch: q('[data-ch]'), c: qa('[data-c]') };
    svg._lb = qa('[data-fs]').map((el) => [el, +el.dataset.fs]);
  }
  /* oznake ne manje od ~12,5 px na zaslonu (i na mobitelu) */
  const w = svg.getBoundingClientRect().width;
  if (w && w !== svg._w) { svg._w = w; const k = 800 / w; svg._lb.forEach(([el, b]) => { el.style.fontSize = Math.max(b, 12.5 * k).toFixed(1) + 'px'; }); }
  const E = svg._e, op = (el, v) => el.setAttribute('opacity', v.toFixed(3));
  // 1 · studija stanja u četiri zemlje; potrošnja prije obnove
  E.c1.setAttribute('width', (250 * smooth(range(p, 0.03, 0.18))).toFixed(1));
  op(E.cty, smooth(range(p, 0.08, 0.14)) * (1 - smooth(range(p, 0.5, 0.54))));
  // 2 · nakon obnove projektirano i stvarno se razilaze; jaz do 30 %
  E.c2.setAttribute('width', (490 * smooth(range(p, 0.26, 0.42))).toFixed(1));
  op(E.l1, smooth(range(p, 0.36, 0.41))); op(E.l2, smooth(range(p, 0.36, 0.41)));
  op(E.gap, smooth(range(p, 0.4, 0.46))); op(E.br, smooth(range(p, 0.42, 0.48)));
  // 3 · četiri uzroka
  op(E.ch, smooth(range(p, 0.52, 0.56)));
  E.c.forEach((g, i) => op(g, smooth(range(p, 0.53 + i * 0.045, 0.57 + i * 0.045))));
  // 4 · smjernice za zatvaranje jaza
  op(E.fix, smooth(range(p, 0.78, 0.85)));
}
