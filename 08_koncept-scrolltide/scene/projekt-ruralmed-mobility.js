function (p, svg, U) {
  const { range, smooth } = U, NS = 'http://www.w3.org/2000/svg';
  if (!svg._init) {
    svg._init = true;
    const marks = svg.querySelector('[data-marks]');
    svg._m = ['Gola', 'Ferdinandovac', 'Kalnik', 'Gornja Rijeka'].map((n) => {
      const el = svg.querySelector(`[data-n="${n}"]`), b = el.getBBox(), cx = b.x + b.width / 2, cy = b.y + b.height / 2;
      const g = document.createElementNS(NS, 'g'); g.setAttribute('class', 'sc-pin'); g.setAttribute('transform', `translate(${cx} ${cy})`);
      g.innerHTML = '<circle r="15"/><path d="M-3 -8 L5 -1 L-1 0 L3 8 L-5 1 L1 0 Z"/>';
      const t = document.createElementNS(NS, 'text'); t.setAttribute('class', 'sc-t rm-lbl'); t.setAttribute('x', cx); t.setAttribute('y', cy + 40); t.setAttribute('text-anchor', 'middle'); t.textContent = n;
      marks.append(g, t); return { el, g, t };
    });
  }
  const win = [[0.25, 0.34], [0.34, 0.45], [0.5, 0.59], [0.59, 0.7]];
  svg._m.forEach((m, i) => {
    const k = smooth(range(p, ...win[i]));
    m.g.style.opacity = k; m.t.style.opacity = k;
    m.g.firstElementChild.setAttribute('r', (15 * (0.5 + 0.5 * k)).toFixed(2));
    m.el.style.fill = `rgb(127 190 65 / ${(0.06 + 0.84 * k).toFixed(3)})`;
  });
  svg.querySelector('[data-kw]').setAttribute('opacity', smooth(range(p, 0.3, 0.38)).toFixed(2));
  svg.querySelector('[data-map]').style.opacity = (0.55 + 0.45 * smooth(range(p, 0, 0.2))).toFixed(2);
}
