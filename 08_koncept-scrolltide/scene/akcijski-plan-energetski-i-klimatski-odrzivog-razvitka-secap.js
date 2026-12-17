function (p, svg, U) {
  const { range, smooth } = U;
  if (!svg._init) {
    svg._init = true;
    const a = (s) => [...svg.querySelectorAll(s)], q = (s) => svg.querySelector(s);
    svg._e = { base: q('[data-base]'), ghost: q('[data-ghost]'), target: q('[data-target]'), pct: q('[data-pct]'), tl: q('[data-tl]'), inv: q('[data-inv]'), invf: q('[data-invf]'), invl: q('[data-invl]'), seg: a('[data-seg]'), segl: a('[data-segl]'), node: a('[data-node]') };
  }
  const e = svg._e, o = (el, v) => el.setAttribute('opacity', v.toFixed(3));
  const bar = (el, h, k) => { el.setAttribute('y', (280 - h * k).toFixed(1)); el.setAttribute('height', (h * k).toFixed(1)); };
  // 1 · pristupanje: početna godina i cilj za 2030. (najmanje −55 %)
  o(e.node[0], smooth(range(p, 0.02, 0.06)));
  bar(e.base, 220, smooth(range(p, 0.03, 0.12)));
  o(e.ghost, smooth(range(p, 0.1, 0.14)));
  bar(e.target, 99, smooth(range(p, 0.12, 0.2)));
  const kp = smooth(range(p, 0.16, 0.22)); o(e.pct, kp); o(e.tl, kp);
  // 2–4 · SECAP, izvješće, revizija na vremenskoj crti
  [0.255, 0.505, 0.755].forEach((t, i) => {
    e.seg[i].setAttribute('stroke-dashoffset', (1 - smooth(range(p, t, t + 0.05))).toFixed(3));
    o(e.segl[i], smooth(range(p, t + 0.02, t + 0.06)));
    o(e.node[i + 1], smooth(range(p, t + 0.04, t + 0.07)));
  });
  // 4 · kontrolni inventar emisija CO₂
  const ki = smooth(range(p, 0.8, 0.88)); bar(e.inv, 150, ki); bar(e.invf, 150, ki); o(e.inv, ki); o(e.invl, ki);
}
