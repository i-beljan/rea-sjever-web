function (p, svg, U) {
  const { range, smooth, lerp } = U;
  if (!svg._init) {
    svg._init = true;
    const q = (s) => svg.querySelector(s), qa = (s) => [...svg.querySelectorAll(s)];
    svg._e = { aq: q('[data-aq]'), rip: q('[data-ripple]'), wells: q('[data-wells]'), w: [q('[data-w1]'), q('[data-w2]')], pipes: q('[data-pipes]'), flow: qa('[data-flow]'), hp: q('[data-hp]'), fan: [q('[data-fan]'), q('[data-fan2]')], heat: q('[data-heat]'), win: qa('[data-win]'), pv: qa('[data-pv]'), pvl: q('[data-pvlbl]'), p1: q('[data-p1]'), p2: q('[data-p2]') };
    svg._lb = qa('[data-fs]').map((el) => [el, +el.dataset.fs]);
  }
  const w = svg.getBoundingClientRect().width;
  if (w && w !== svg._w) { svg._w = w; const k = 800 / w; svg._lb.forEach(([el, b]) => { el.style.fontSize = Math.max(b, 12.5 * k).toFixed(1) + 'px'; }); }
  const E = svg._e, op = (el, v) => el.setAttribute('opacity', v.toFixed(3));
  // 1 · podzemne vode Drave i Dunava
  op(E.aq, smooth(range(p, 0.02, 0.12)));
  E.rip.setAttribute('transform', `translate(${(lerp(-14, 14, p)).toFixed(1)} 0)`);
  // 2 · crpni i upojni zdenac
  op(E.wells, smooth(range(p, 0.26, 0.3)));
  const d = 210 * smooth(range(p, 0.28, 0.46));
  E.w.forEach((r) => r.setAttribute('height', d.toFixed(1)));
  // 3 · voda teče kroz dizalicu topline (Varaždin), sunčana elektrana
  op(E.pipes, smooth(range(p, 0.5, 0.55)));
  const off = (-(Math.max(0, p - 0.5)) * 1100).toFixed(1);
  E.flow.forEach((f) => f.setAttribute('stroke-dashoffset', off));
  const on = p > 0.55, c = on ? '#7FBE41' : '#a9bccb';
  E.hp.setAttribute('stroke', c); E.fan.forEach((f) => f.setAttribute('stroke', c));
  const h = smooth(range(p, 0.56, 0.64));
  op(E.heat, h);
  E.win.forEach((r) => r.style.fill = `rgb(${Math.round(lerp(4, 127, h * 0.35))} ${Math.round(lerp(26, 190, h * 0.35))} ${Math.round(lerp(44, 65, h * 0.35))})`);
  const s = smooth(range(p, 0.6, 0.68));
  E.pv.forEach((x) => x.setAttribute('fill', s > 0.5 ? '#7FBE41' : '#0a2b46'));
  op(E.pvl, s);
  op(E.p1, smooth(range(p, 0.52, 0.57)));
  // 4 · Mohač
  op(E.p2, smooth(range(p, 0.77, 0.83)));
}
