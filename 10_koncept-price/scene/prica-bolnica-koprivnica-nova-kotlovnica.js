function (p, svg, U) { const { range, smooth, lerp } = U, q = (s) => svg.querySelector(s), op = (s, v) => { q(s).style.opacity = v.toFixed(3); };   // 1 MW = 10.000 jedinica površine; površina se pri podjeli ne mijenja
 if (!svg._b) { svg._b = [...svg.querySelectorAll('[data-b]')]; svg._s = [...q('[data-st]').children]; svg._s.forEach((c) => { c.style.fill = 'rgb(238 242 245/.16)'; }); }
 const a = smooth(range(p, 0.24, 0.35)), b = smooth(range(p, 0.35, 0.45)), old = 1 - smooth(range(p, 0.35, 0.36));
 const h = lerp(250, 250 / 3, a), o = q('[data-old]'); o.setAttribute('y', (380 - h).toFixed(1)); o.setAttribute('height', h.toFixed(1)); o.style.opacity = old.toFixed(3);
 const off = 1 - smooth(range(p, 0.22, 0.26)); op('[data-od]', off); op('[data-ol]', off); op('[data-stack]', 1 - smooth(range(p, 0.24, 0.3)));
 svg._s.forEach((c, i) => { const k = (p * 9 + i * 0.33) % 1; c.setAttribute('transform', `translate(${(k * 26).toFixed(1)} ${(-k * 20).toFixed(1)})`); c.style.opacity = Math.sin(Math.PI * k).toFixed(3); });
 op('[data-new]', 1 - old); svg._b.forEach((r, i) => { const w = lerp(140, 108, b), H = 35000 / 3 / w; r.setAttribute('x', lerp(30 + i * 140, 54 + i * 132, b).toFixed(1)); r.setAttribute('width', w.toFixed(1)); r.setAttribute('height', H.toFixed(1)); r.setAttribute('y', (380 - H).toFixed(1)); r.style.fill = `color-mix(in srgb, var(--green) ${(b * 100).toFixed(0)}%, #8fa6b6)`; });
 const l = smooth(range(p, 0.42, 0.48)); op('[data-ic]', l); op('[data-bl]', l); op('[data-nl]', smooth(range(p, 0.38, 0.44)));
 op('[data-sol]', lerp(0.4, 1, smooth(range(p, 0.5, 0.55)))); q('[data-halo]').setAttribute('r', lerp(22, 34, smooth(range(p, 0.5, 0.6))).toFixed(1));
 const s = smooth(range(p, 0.53, 0.61)); q('[data-link]').style.strokeDashoffset = (1 - s).toFixed(3); op('[data-link]', s > 0.01 ? 1 : 0); op('[data-la]', smooth(range(p, 0.6, 0.62)));
 const k = smooth(range(p, 0.62, 0.71)); op('[data-kon]', smooth(range(p, 0.61, 0.64))); q('[data-kp]').style.strokeDashoffset = (1 - k).toFixed(3); op('[data-ka]', smooth(range(p, 0.7, 0.72)));
 op('[data-eur]', smooth(range(p, 0.77, 0.83))); }
