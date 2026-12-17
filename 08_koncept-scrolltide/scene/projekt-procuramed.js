function (p, svg, U) {
  const { range, smooth } = U;
  if (!svg._init) {
    svg._init = true;
    const a = (s) => [...svg.querySelectorAll(s)], q = (s) => svg.querySelector(s);
    svg._e = { cw: a('[data-cw]'), offer: a('[data-offer]'), ow: a('[data-ow]'), win: q('[data-win]'), gate: q('[data-gate]'), gatel: q('[data-gatel]'), t1: q('[data-t1]'), t2: q('[data-t2]'), check: q('[data-check]'), frame: q('[data-frame]'), flbl: q('[data-flbl]'), cl: a('[data-cl]'), cn: a('[data-cn]'), hub: q('[data-hub]'), clbl: q('[data-clbl]') };
  }
  const e = svg._e, o = (el, v) => el.setAttribute('opacity', v.toFixed(3)), dr = (el, k) => el.setAttribute('stroke-dashoffset', (1 - k).toFixed(3));
  // 1 · potrebe gradova vode u javnu nabavu
  e.cw.forEach((w, i) => dr(w, smooth(range(p, 0.03 + i * 0.04, 0.12 + i * 0.04))));
  // 2 · ponude MSP-a, kriteriji, jedna postaje ugovor
  const pick = smooth(range(p, 0.4, 0.45)), CH = 2;
  e.offer.forEach((g, i) => { const k = smooth(range(p, 0.26 + i * 0.02, 0.3 + i * 0.02)); o(g, k * (i === CH ? 1 : 1 - 0.65 * pick)); });
  e.ow.forEach((l, i) => o(l, smooth(range(p, 0.3 + i * 0.015, 0.34 + i * 0.015)) * (i === CH ? 1 : 1 - 0.7 * pick)));
  const ch = e.offer[CH]; ch.querySelector('[data-ob]').setAttribute('stroke', pick > 0.5 ? '#7FBE41' : '#eef2f5'); ch.querySelector('[data-ob]').setAttribute('stroke-opacity', pick > 0.5 ? '1' : '.35'); ch.querySelector('[data-oi]').setAttribute('fill', pick > 0.5 ? '#7FBE41' : '#eef2f5');
  e.ow[CH].setAttribute('stroke', pick > 0.5 ? '#7FBE41' : '#eef2f5');
  const kg = smooth(range(p, 0.34, 0.39)); o(e.gate, kg); o(e.gatel, kg);
  dr(e.win, smooth(range(p, 0.43, 0.48)));
  const kc = smooth(range(p, 0.46, 0.5)); o(e.check, kc); o(e.t1, 1 - kc); o(e.t2, kc);
  // 3 · platforma obuhvaća cijeli tijek
  dr(e.frame, smooth(range(p, 0.52, 0.68))); o(e.flbl, smooth(range(p, 0.64, 0.7)));
  // 4 · Euro-MED koalicija
  e.cn.forEach((g, i) => o(g, smooth(range(p, 0.76 + i * 0.012, 0.8 + i * 0.012))));
  e.cl.forEach((l, i) => dr(l, smooth(range(p, 0.82 + i * 0.008, 0.88 + i * 0.008))));
  const kh = smooth(range(p, 0.86, 0.9)); o(e.hub, kh); o(e.clbl, kh);
}
