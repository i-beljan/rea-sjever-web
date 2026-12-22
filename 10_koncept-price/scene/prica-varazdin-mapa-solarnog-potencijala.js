function (p, svg, U) { const { range, smooth } = U, q = (s) => svg.querySelector(s), op = (s, v) => { q(s).style.opacity = v.toFixed(3); };
 if (!svg._r) svg._r = [...svg.querySelectorAll('[data-r]')].map((g) => [g.children[0], g.children[1]]);
 const sun = range(p, 0.02, 0.24), dim = smooth(range(p, 0.33, 0.4)), done = p > 0.68;
 svg._r.forEach(([n, s], i) => { const c = i % 12, r = (i / 12) | 0, k = smooth(range(sun, (c + r) / 26, (c + r) / 26 + 0.2)), sel = i === 40;
  n.style.fill = sel && done ? '#5f9430' : '#143a58'; s.style.fill = sel && done ? 'var(--green)' : `rgb(207 230 182 / ${(0.12 + 0.5 * k).toFixed(3)})`; n.parentNode.style.opacity = sel ? 1 : (1 - 0.6 * dim).toFixed(3); });
 op('[data-sel]', smooth(range(p, 0.24, 0.3))); op('[data-card]', smooth(range(p, 0.35, 0.41)) * (1 - smooth(range(p, 0.68, 0.73))));
 [...q('[data-rows]').children].forEach((g, i) => { g.style.opacity = smooth(range(p, 0.4 + i * 0.045, 0.45 + i * 0.045)); });
 op('[data-n]', smooth(range(p, 0.74, 0.82))); }