function (p, svg, U) { const { range, smooth, lerp } = U, mob = svg.hasAttribute('data-mob');   // mobitel: jedan kadar sa sedam dokumenata i zajedničkim SECAP-om
 if (mob) p = 0.33;
 if (!svg._i) { svg._i = 1; const g = svg.querySelector('[data-sep]'), b = g.getBBox(), s = Math.min(400 / b.width, 490 / b.height), tx = 12 - b.x * s, ty = 260 - (b.y + b.height / 2) * s; svg.querySelector('[data-cam]').setAttribute('transform', `translate(${tx} ${ty}) scale(${s})`);
  svg._c = [...g.children].map((el) => { const r = el.getBBox(); return [(r.x + r.width / 2) * s + tx, (r.y + r.height / 2) * s + ty]; }); svg._docs = [...svg.querySelectorAll('[data-doc]')];
  svg.insertAdjacentHTML('beforeend', '<g data-mobl><text class="pr-lbl" x="12" y="508">umjesto 7 zasebnih</text><text class="pr-lbl" x="598" y="508" text-anchor="end">1 zajednički</text></g>'); }
 svg._docs.forEach((d, i) => { const k = smooth(range(p, 0.34 + i * 0.022, 0.46 + i * 0.022)), a = smooth(range(p, 0.02 + i * 0.03, 0.07 + i * 0.03)), [x, y] = svg._c[i]; d.setAttribute('transform', `translate(${lerp(x, 520, k).toFixed(1)} ${lerp(y, 250, k).toFixed(1)})`); d.style.opacity = (a * (1 - smooth(range(k, 0.85, 1)))).toFixed(3); });
 const u = smooth(range(p, 0.5, 0.64)); svg.querySelector('[data-union]').style.opacity = u; svg.querySelector('[data-sep]').style.opacity = 1 - u;
 svg.querySelector('[data-one]').style.opacity = mob ? 1 : smooth(range(p, 0.42, 0.56));
 [...svg.querySelector('[data-rows]').children].forEach((t, i) => { t.style.opacity = smooth(range(p, 0.7 + i * 0.07, 0.76 + i * 0.07)); }); }