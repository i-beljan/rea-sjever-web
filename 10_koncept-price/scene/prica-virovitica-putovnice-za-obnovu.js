function (p, svg, U) { const { range, smooth } = U, q = (s) => svg.querySelector(s), a = smooth(range(p, 0.05, 0.28)), b = smooth(range(p, 0.38, 0.6)), c = smooth(range(p, 0.71, 0.93));
 q('[data-env]').style.strokeDashoffset = (1 - a).toFixed(3); q('[data-loss]').style.opacity = (1 - a).toFixed(3);
 [...q('[data-sys]').children].forEach((el, i) => { el.style.opacity = smooth(range(b, i * 0.13, i * 0.13 + 0.3)); }); q('[data-sen]').style.opacity = c;
 const t = (a * 5 + b * 10 + c * 10) / 25; q('[data-ax]').setAttribute('d', `M60 0 H${(60 + 520 * t).toFixed(1)}`);
 svg.querySelectorAll('[data-yr]').forEach((g, i) => g.classList.toggle('on', t >= [0, 0.199, 0.599, 0.999][i])); }