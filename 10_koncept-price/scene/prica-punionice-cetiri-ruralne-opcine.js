function (p, svg, U) { const { range, smooth } = U, NS = 'http://www.w3.org/2000/svg';
 if (!svg._m) { const marks = svg.querySelector('[data-marks]'); svg._t = [...svg.querySelectorAll('[data-t]')];
  svg._m = [['Kalnik',-24],['Gola',44],['Ferdinandovac',44],['Gornja Rijeka',44]].map(([n,dy]) => { const el = svg.querySelector(`[data-n="${n}"]`), b = el.getBBox(), cx = b.x + b.width / 2, cy = b.y + b.height / 2, g = document.createElementNS(NS, 'g');
   g.innerHTML = `<circle cx="${cx}" cy="${cy}" r="13" fill="#eef2f5" stroke="#041a2c" stroke-width="3"/><text class="pr-lbl rm-lbl" x="${cx}" y="${cy + dy}" text-anchor="middle">${n}</text>`; marks.append(g); return { el, g }; }); }
 svg._m.forEach((m, i) => { const k = smooth(range(p, 0.03 + i * 0.065, 0.1 + i * 0.065)); m.g.style.opacity = k; m.el.style.fill = `rgb(127 190 65 / ${(0.05 + 0.85 * k).toFixed(3)})`; });
 svg._t.forEach((r, i) => { r.style.fill = p > 0.35 + i * 0.0058 ? 'var(--green)' : ''; });
 const m = smooth(range(p, 0.68, 0.86)); svg.querySelector('[data-bar]').style.clipPath = `inset(0 ${((1 - m) * 100).toFixed(2)}% 0 0)`;
 svg.querySelector('[data-a]').style.opacity = smooth(range(p, 0.63, 0.66)) * (1 - smooth(range(p, 0.69, 0.73))); svg.querySelector('[data-b]').style.opacity = smooth(range(p, 0.86, 0.91)); }