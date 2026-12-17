function (p, svg, U) {
  const { range, smooth } = U;
  if (!svg._init) {
    svg._init = true;
    const a = (s) => [...svg.querySelectorAll(s)];
    svg._e = { wire: a('[data-wire]'), person: a('[data-person]'), plbl: a('[data-plbl]'), node: svg.querySelector('[data-nodeg]'), ai: svg.querySelector('[data-ailbl]'), q: svg.querySelector('[data-q]'), a: svg.querySelector('[data-a]'), src: svg.querySelector('[data-src]'), hl: svg.querySelector('[data-dochl]'), plan: svg.querySelector('[data-plan]') };
  }
  const e = svg._e, o = (el, v) => el.setAttribute('opacity', v.toFixed(3));
  // 1 · dokumenti s obje strane granice slijevaju se u AI rješenje
  e.wire.forEach((w, i) => w.setAttribute('stroke-dashoffset', (1 - smooth(range(p, 0.01 + i * 0.022, 0.1 + i * 0.022))).toFixed(3)));
  const k1 = smooth(range(p, 0.13, 0.21)); o(e.node, k1); o(e.ai, k1);
  // 2 · pitanje građanina → odgovor s izvorom
  const kq = smooth(range(p, 0.27, 0.33)), ka = smooth(range(p, 0.35, 0.41)), ks = smooth(range(p, 0.42, 0.48));
  o(e.q, kq); e.q.setAttribute('transform', `translate(0 ${(1 - kq) * 12})`);
  o(e.a, ka); e.a.setAttribute('transform', `translate(0 ${(1 - ka) * 12})`);
  o(e.src, ks); o(e.hl, ks);
  // 3 · službenici s obje strane
  e.person.forEach((g, i) => o(g, smooth(range(p, 0.52 + i * 0.03, 0.58 + i * 0.03))));
  e.plbl.forEach((t) => o(t, smooth(range(p, 0.62, 0.68))));
  // 4 · akcijski plan na granici
  const kp = smooth(range(p, 0.77, 0.86)); o(e.plan, kp); e.plan.setAttribute('transform', `translate(0 ${(1 - kp) * 10})`);
}
