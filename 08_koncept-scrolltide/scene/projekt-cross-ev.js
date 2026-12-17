function (p, svg, U) {
  const { range, ease, smooth, lerp } = U;
  const q = (s) => svg.querySelector(s);
  // 1 · auto dolazi (0–0.22)
  const carX = lerp(560, 300, ease(range(p, 0, 0.22)));
  q('[data-car]').setAttribute('transform', `translate(${carX.toFixed(1)} 0)`);
  // 2 · pet punionica na karti (0.25–0.45), utikač ide prema autu (0.3–0.5)
  svg.querySelectorAll('[data-pin]').forEach((g, i) => { const k = smooth(range(p, 0.25 + i * 0.035, 0.3 + i * 0.035)); g.style.opacity = k; g.style.transformBox = 'fill-box'; g.style.transformOrigin = 'center'; g.firstElementChild.setAttribute('r', (13 * (0.4 + 0.6 * k)).toFixed(2)); });
  q('[data-pins-label]').setAttribute('opacity', smooth(range(p, 0.42, 0.48)).toFixed(2));
  const t = smooth(range(p, 0.3, 0.5));
  const hx = 194, hy = 395, px = carX - 1, py = 395;
  const x = lerp(hx, px, t), y = lerp(hy, py, t) - Math.sin(t * Math.PI) * 60;
  q("[data-plug]").setAttribute("transform", `translate(${x.toFixed(1)} ${y.toFixed(1)})`);
  const sag = 40 + 30 * (1 - Math.abs(0.5 - t) * 2);
  q("[data-cable]").setAttribute("d", `M190 400 C 170 480, ${x - 40} ${y + sag}, ${x - 17} ${y}`);
  // 3–4 · punjenje (0.5–0.92)
  const c = range(p, 0.52, 0.92);
  q('[data-fill]').setAttribute('width', (58 * c).toFixed(1));
  q('[data-pct]').textContent = (p < 0.5 ? 0 : Math.round(c * 100)) + ' %';
  q('[data-port]').classList.toggle('on', p >= 0.5);
  q('[data-bolt]').classList.toggle('on', p >= 0.5 && c < 1);
}
