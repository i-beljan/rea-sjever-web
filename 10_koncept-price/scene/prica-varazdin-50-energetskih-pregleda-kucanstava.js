function (p, svg, U) { const { range, smooth, lerp } = U, q = (s) => svg.querySelector(s);
 if (!svg._it) { svg._it = [...svg.querySelectorAll('[data-it]')].map((g) => ({ c: g.querySelector('[data-c]'), t: g.querySelector('text') }));
  svg._w = [...svg.querySelectorAll('[data-w]')].map((el) => ({ el, d: Math.hypot(+el.getAttribute('x') - 266, +el.getAttribute('y') - 166) / 370 })); }
 const z = smooth(range(p, 0.67, 0.86)), s = Math.exp(lerp(Math.log(12), 0, z)), cx = lerp(290.0, 320, z), cy = lerp(182.0, 200, z);
 q('[data-cam]').setAttribute('transform', `translate(320 200) scale(${s.toFixed(4)}) translate(${(-cx).toFixed(2)} ${(-cy).toFixed(2)})`);
 const sc = range(p, 0.03, 0.3); q('[data-scan]').setAttribute('x', (-70 + 670 * sc).toFixed(1)); q('[data-scan]').style.opacity = sc < 1 ? 1 : 0;
 const fade = 1 - smooth(range(p, 0.72, 0.78)); svg._it.forEach((o, i) => { o.c.parentNode.style.opacity = fade.toFixed(3); const k = smooth(range(p, 0.34 + i * 0.045, 0.38 + i * 0.045)); o.c.classList.toggle('on', k > 0.5); o.t.style.opacity = (k * (1 - smooth(range(p, 0.67, 0.71)))).toFixed(3); });
 svg._w.forEach((w) => w.el.classList.toggle('on', p > 0.76 + w.d * 0.14)); q('[data-room]').firstElementChild.style.fill = p > 0.76 ? 'var(--green)' : '';
 q('[data-fin]').style.opacity = smooth(range(p, 0.91, 0.95)); }