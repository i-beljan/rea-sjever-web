function (p, svg, U) {
  const { range, smooth } = U;
  const b = (k) => svg.querySelector(`[data-b="${k}"]`);
  const show = (k, a, z) => { const el = b(k), t = smooth(range(p, a, z)); el.style.opacity = t; el.setAttribute('transform', `translate(0 ${((1 - t) * 14).toFixed(1)})`); return t; };
  show('q1', 0.02, 0.1);
  const dots = smooth(range(p, 0.12, 0.17)) * (1 - smooth(range(p, 0.24, 0.27)));
  b('dots').style.opacity = dots;
  b('dots').querySelectorAll('circle').forEach((c, i) => c.style.opacity = 0.35 + 0.65 * (Math.sin(p * 120 + i) * 0.5 + 0.5));
  show('a1', 0.26, 0.34);
  const src = b('a1').querySelector('.pt-src'); src.style.fill = p > 0.5 && p < 0.76 ? '#7FBE41' : '';
  show('q2', 0.55, 0.62); show('a2', 0.64, 0.72);
  // mobitel: isti razgovor u većem tekstu, jedno pitanje po ekranu
  const swap = smooth(range(p, 0.55, 0.6)); show('q1m', 0.02, 0.1); show('a1m', 0.26, 0.34); if (swap > 0) ['q1m', 'a1m'].forEach((k) => { b(k).style.opacity = 1 - swap; }); show('q2m', 0.6, 0.66); show('a2m', 0.68, 0.75);
  const L = ['HR', 'HU', 'EN'], li = p < 0.76 ? 0 : Math.min(2, Math.floor((p - 0.76) / 0.08));
  svg.querySelectorAll('[data-lang]').forEach((g, i) => g.classList.toggle('on', i === li));
}
