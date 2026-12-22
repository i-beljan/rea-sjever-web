function (p, svg, U) { const { range, smooth, lerp } = U, q = (s) => svg.querySelector(s), op = (s, v) => { q(s).style.opacity = v.toFixed(3); };
 const lvl = (s, k, end) => { const h = 280 * lerp(1, end, k), r = q(s); r.setAttribute('y', (360 - h).toFixed(1)); r.setAttribute('height', h.toFixed(1));  };
 const a = smooth(range(p, 0.27, 0.46)), b = smooth(range(p, 0.54, 0.7));
 lvl('[data-lvl]', a, 0.39); op('[data-lab61]', smooth(range(p, 0.455, 0.49)));
 op('[data-cols]', smooth(range(p, 0.5, 0.55))); lvl('[data-c1]', b, 0.34); lvl('[data-c2]', b, 0.34); op('[data-lab66]', smooth(range(p, 0.695, 0.735)));
 op('[data-cl]', smooth(range(p, 0.92, 0.95))); op('[data-cost]', smooth(range(p, 0.75, 0.8))); q('[data-cb]').setAttribute('width', (290 * smooth(range(p, 0.8, 0.93))).toFixed(1)); }