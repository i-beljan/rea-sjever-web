function (p, svg, U) {
  const { range, smooth, lerp } = U;
  if (!svg._init) {
    svg._init = true;
    const q = (s) => svg.querySelector(s);
    svg._e = { bore: q('[data-bore]'), bit: q('[data-bit]'), rig: q('[data-rig]'), pin: q('[data-pin]'), loc: q('[data-loclbl]'), voss: q('[data-voss]'), rows: [...svg.querySelectorAll('[data-row]')], docs: q('[data-docs]'), b: [...svg.querySelectorAll('[data-b]')], loop: q('[data-loop]'), flow: q('[data-flow]'), looplbl: q('[data-looplbl]'), hplbl: q('[data-hplbl]'), heat: q('[data-heat]'), win: [...svg.querySelectorAll('[data-win] rect')], pilot: q('[data-pilot]'), hp: q('[data-hpbox]'), fan: q('[data-fan]') };
    svg._lb = [...svg.querySelectorAll('[data-fs]')].map((el) => [el, +el.dataset.fs]);
  }
  /* oznake ne manje od ~12,5 px na zaslonu (i na mobitelu) */
  const w = svg.getBoundingClientRect().width;
  if (w && w !== svg._w) { svg._w = w; const k = 800 / w; svg._lb.forEach(([el, b]) => { el.style.fontSize = Math.max(b, 12.5 * k).toFixed(1) + 'px'; }); }
  const E = svg._e, op = (el, v) => el.setAttribute('opacity', v.toFixed(3));
  // 1 · lokacija s potencijalom, bušenje u dubinu
  op(E.pin, smooth(range(p, 0.02, 0.07)) * (1 - smooth(range(p, 0.76, 0.8))));
  op(E.loc, smooth(range(p, 0.04, 0.09)));
  op(E.rig, smooth(range(p, 0.06, 0.1)) * (1 - smooth(range(p, 0.75, 0.79))));
  const depth = 282 * smooth(range(p, 0.09, 0.24));
  E.bore.setAttribute('height', depth.toFixed(1));
  E.bit.setAttribute('transform', `translate(0 ${depth.toFixed(1)})`);
  op(E.bit, (depth > 1 ? 1 : 0) * (1 - smooth(range(p, 0.75, 0.79))));
  // 2 · vOSS: tehničke, pravne, financijske informacije
  op(E.voss, smooth(range(p, 0.26, 0.31)));
  E.rows.forEach((r, i) => { const k = smooth(range(p, 0.31 + i * 0.05, 0.35 + i * 0.05)); op(r, 0.25 + 0.75 * k); r.firstElementChild.setAttribute('fill', k > 0.5 ? '#7FBE41' : 'none'); });
  // 3 · dokumentacija za 16 zgrada (8 HR + 8 HU)
  op(E.docs, smooth(range(p, 0.5, 0.54)));
  E.b.forEach((b, i) => { const k = smooth(range(p, 0.53 + i * 0.011, 0.56 + i * 0.011)); b.setAttribute('fill', k > 0.5 ? '#7FBE41' : '#eef2f5'); op(b, lerp(0.14, 0.9, k)); });
  // 4 · pilot: sonda u bušotini, toplina do dizalice topline i u zgradu
  op(E.loop, smooth(range(p, 0.77, 0.82)));
  op(E.looplbl, smooth(range(p, 0.8, 0.85)));
  op(E.hplbl, smooth(range(p, 0.82, 0.86)));
  E.flow.setAttribute('stroke-dashoffset', (-(Math.max(0, p - 0.77)) * 900).toFixed(1));
  const h = smooth(range(p, 0.85, 0.93));
  op(E.heat, h); op(E.pilot, smooth(range(p, 0.86, 0.9)));
  E.win.forEach((r) => r.style.fill = `rgb(${Math.round(lerp(4, 127, h * 0.35))} ${Math.round(lerp(26, 190, h * 0.35))} ${Math.round(lerp(44, 65, h * 0.35))})`);
  E.hp.setAttribute('stroke', p > 0.82 ? '#7FBE41' : '#a9bccb'); E.fan.setAttribute('stroke', p > 0.82 ? '#7FBE41' : '#a9bccb');
}
