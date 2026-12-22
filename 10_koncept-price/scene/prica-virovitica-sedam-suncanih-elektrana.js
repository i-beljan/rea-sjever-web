function (p, svg, U) { const { range, smooth, lerp } = U, q = (s) => svg.querySelector(s);
 if (!svg._b) svg._b = [...svg.querySelectorAll('[data-b]')].map((g) => ({ x: +g.dataset.x, pv: [...g.querySelectorAll('[data-pv]')], w: g.querySelector('.vt-win') }));
 const t = lerp(0.02, 0.78, smooth(range(p, 0.04, 0.64))), sx = 20 + 600 * t, sy = (1 - t) ** 2 * 300 - 300 * t * (1 - t) + t * t * 300;
 q('[data-sun]').setAttribute('transform', `translate(${sx.toFixed(1)} ${sy.toFixed(1)})`);
 const k0 = range(p, 0.32, 0.62) * 7; let n = 0;
 svg._b.forEach((b) => { let on = 0; b.pv.forEach((el) => { const k = smooth(range(k0, n, n + 1)); n++; el.style.opacity = k; el.style.transform = `translateY(${((1 - k) * -14).toFixed(1)}px)`; on = Math.max(on, k); }); b.w.style.fill = on > 0.5 ? '#cfe6b6' : ''; });
 q('[data-7]').style.opacity = smooth(range(p, 0.62, 0.66)); q('[data-fin]').style.opacity = smooth(range(p, 0.68, 0.73));
 q('[data-f]').setAttribute('width', (527 * smooth(range(p, 0.73, 0.9))).toFixed(1)); q('[data-ft]').style.opacity = smooth(range(p, 0.89, 0.94)); }