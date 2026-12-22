function (p, svg, U) { const { range, smooth } = U, q = (s) => svg.querySelector(s), op = (s, v) => { q(s).style.opacity = v.toFixed(3); };
 if (!svg._d) { svg._d = [...svg.querySelectorAll('[data-d]')]; svg._p = [...svg.querySelectorAll('[data-p]')]; }
 svg._d.forEach((g, i) => { const a = smooth(range(p, 0.005 * i, 0.005 * i + 0.06)), l = smooth(range(p, 0.24 + i * 0.006, 0.36 + i * 0.006)); g.style.opacity = (0.25 + 0.75 * a).toFixed(3); g.firstChild.style.strokeDashoffset = (1 - l).toFixed(3); });
 op('[data-n20]', smooth(range(p, 0.15, 0.19)) * (1 - smooth(range(p, 0.24, 0.3)))); op('[data-node]', smooth(range(p, 0.38, 0.47)));
 q('[data-out]').style.strokeDashoffset = (1 - smooth(range(p, 0.5, 0.62))).toFixed(3);
 const lab = smooth(range(p, 0.58, 0.66)); op('[data-l1]', lab); op('[data-l2]', lab); op('[data-pan]', smooth(range(p, 0.52, 0.64)));
 svg._p.forEach((r, i) => { const k = smooth(range(p, 0.74 + i * 0.0045, 0.77 + i * 0.0045)); r.style.fill = k > 0.5 ? 'var(--green)' : ''; }); op('[data-big]', smooth(range(p, 0.93, 0.97))); }