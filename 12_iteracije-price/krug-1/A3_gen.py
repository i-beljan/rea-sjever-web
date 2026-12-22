import json,re,html,pathlib
R=pathlib.Path('/home/claude/rea-sjever-web'); e=html.escape
rm=json.load(open(R/'08_koncept-scrolltide/scene/projekt-ruralmed-mobility.json'))['svg']
MAP=re.search(r'<g data-map>.*?</g>',rm,re.S).group(0)
P={n:d for d,n in re.findall(r'<path d="([^"]+)" class="rm-m[^"]*" data-n="([^"]+)"',rm)}
S={}
# 1 elektrane
import math
dots=''.join(f'<g data-d><path class="ln" d="M{60+(i%2)*44} {50+i*21} C 210 {50+i*21}, 200 250, 292 250" pathLength="1"/><circle cx="{60+(i%2)*44}" cy="{50+i*21}" r="8"/></g>' for i in range(20))
pan=''
for i in range(36):
    if i<29: x,y=404+(i%6)*38,60+(i//6)*32
    else: j=i-29; x,y=404+(j%6)*38,300+(j//6)*32
    pan+=f'<rect data-p x="{x}" y="{y}" width="32" height="24" rx="3"/>'
S['prica-elektrane']=dict(eyebrow='Ishod u jednoj slici',title='Dvadeset naručitelja, jedan postupak.',vb='0 0 640 520',note='Shematski prikaz',steps=[
 dict(h='20 naručitelja',p='Među ostalima Đakovo, Beli Manastir, Hvar, Varaždin, Koprivnica, Križevci, Ludbreg, Vrbovec i Virovitica.'),
 dict(h='Jedan postupak nabave',p='Agencija ga provodi za sve, kao središnje tijelo za javnu nabavu.'),
 dict(h='Dva projekta',p='29 elektrana u projektu One Sun i 7 u projektu Solar Roofs for Green Virovitica.'),
 dict(h='36 sunčanih elektrana',p='Na javnim zgradama, u 23 mjeseca. Ukupna vršna snaga veća je od 1,6 MWp.')],
 svg=f'<g data-dots>{dots}</g><path data-out class="sc-green-s" d="M330 250 H366 M366 250 V136 H392 M366 250 V326 H392" pathLength="1"/><g data-node><circle cx="311" cy="250" r="19" class="sc-green"/><text x="311" y="257" text-anchor="middle" style="font:700 20px var(--font);fill:var(--ink)">1</text><text x="311" y="296" text-anchor="middle" class="sc-s">postupak</text></g><g data-pan>{pan}</g><text data-l1 class="sc-s" x="404" y="46">One Sun · 29</text><text data-l2 class="sc-s" x="404" y="286">Green Virovitica · 7</text><text data-big class="pr-big" x="400" y="466">36</text><text data-n20 class="pr-big" x="180" y="120">20</text>',
 js='''function (p, svg, U) { const { range, smooth } = U, q = (s) => svg.querySelector(s), op = (s, v) => { q(s).style.opacity = v.toFixed(3); };
 if (!svg._d) { svg._d = [...svg.querySelectorAll('[data-d]')]; svg._p = [...svg.querySelectorAll('[data-p]')]; }
 svg._d.forEach((g, i) => { const a = smooth(range(p, 0.005 * i, 0.005 * i + 0.06)), l = smooth(range(p, 0.24 + i * 0.006, 0.36 + i * 0.006)); g.style.opacity = (0.25 + 0.75 * a).toFixed(3); g.firstChild.style.strokeDashoffset = (1 - l).toFixed(3); });
 op('[data-n20]', 1 - smooth(range(p, 0.24, 0.3))); op('[data-node]', smooth(range(p, 0.38, 0.47)));
 q('[data-out]').style.strokeDashoffset = (1 - smooth(range(p, 0.5, 0.62))).toFixed(3);
 const lab = smooth(range(p, 0.58, 0.66)); op('[data-l1]', lab); op('[data-l2]', lab); op('[data-pan]', smooth(range(p, 0.52, 0.64)));
 svg._p.forEach((r, i) => { const k = smooth(range(p, 0.74 + i * 0.0045, 0.77 + i * 0.0045)); r.style.fill = k > 0.5 ? 'var(--green)' : ''; }); op('[data-big]', smooth(range(p, 0.86, 0.94))); }''')
# 2 punionice
tk=''.join(f'<rect data-t x="{28+i*11.95:.2f}" y="430" width="8" height="34" rx="2"/>' for i in range(49))
S['prica-punionice']=dict(eyebrow='Ishod u jednoj slici',title='Četiri mjesta, 49 punjenja.',vb='0 0 640 520',note='Jedna crtica = jedno punjenje, bez rasporeda po danima i općinama · Granice: geoBoundaries / © OpenStreetMap',steps=[
 dict(h='Četiri općine, četiri razloga',p='Kalnik je poznato izletište, Gola je blizu granice s Mađarskom, Ferdinandovac blizu podravske magistrale, a Gornja Rijeka rijetko je naseljena.'),
 dict(h='49 punjenja',p='U 95 dana rada četiriju punionica. Punjenje je besplatno i otvoreno za sve.'),
 dict(h='914 kWh isporučene energije',p='Procjena za isto razdoblje: oko 1.010 kg CO₂ manje.')],
 svg=f'<g transform="translate(34 -8) scale(.715)">{MAP}<g data-marks></g></g><g data-ticks>{tk}</g><rect data-bar x="28" y="430" width="582" height="34" rx="4" class="sc-green"/><text data-a class="sc-t" x="28" y="500">49 punjenja u 95 dana</text><text data-b class="sc-t" x="28" y="500">914 kWh</text>',
 js='''function (p, svg, U) { const { range, smooth } = U, NS = 'http://www.w3.org/2000/svg';
 if (!svg._m) { const marks = svg.querySelector('[data-marks]'); svg._t = [...svg.querySelectorAll('[data-t]')];
  svg._m = [['Kalnik',-24],['Gola',44],['Ferdinandovac',44],['Gornja Rijeka',44]].map(([n,dy]) => { const el = svg.querySelector(`[data-n="${n}"]`), b = el.getBBox(), cx = b.x + b.width / 2, cy = b.y + b.height / 2, g = document.createElementNS(NS, 'g');
   g.innerHTML = `<circle cx="${cx}" cy="${cy}" r="13" fill="#eef2f5" stroke="#041a2c" stroke-width="3"/><text class="pr-lbl rm-lbl" x="${cx}" y="${cy + dy}" text-anchor="middle">${n}</text>`; marks.append(g); return { el, g }; }); }
 svg._m.forEach((m, i) => { const k = smooth(range(p, 0.03 + i * 0.065, 0.1 + i * 0.065)); m.g.style.opacity = k; m.el.style.fill = `rgb(127 190 65 / ${(0.05 + 0.85 * k).toFixed(3)})`; });
 svg._t.forEach((r, i) => { r.style.fill = p > 0.35 + i * 0.0058 ? 'var(--green)' : ''; });
 const m = smooth(range(p, 0.68, 0.86)); svg.querySelector('[data-bar]').style.clipPath = `inset(0 ${((1 - m) * 100).toFixed(2)}% 0 0)`;
 svg.querySelector('[data-a]').style.opacity = smooth(range(p, 0.35, 0.42)) * (1 - smooth(range(p, 0.68, 0.73))); svg.querySelector('[data-b]').style.opacity = smooth(range(p, 0.74, 0.82)); }''')
# 3 loptica: kuca x 30-370, zid y 150-360, krov vrh 70
house='M30 360 V170 L200 80 L370 170 V360 Z'
S['prica-loptica']=dict(eyebrow='Prije i poslije obnove',title='Ista zgrada, 61\u00a0% manje topline.',vb='0 0 640 520',note='Zeleno = ušteda · visine u omjeru objavljenih postotaka (dugoročni učinak)',steps=[
 dict(h='Prije obnove',p='Montažna drvena zgrada od 820 m², stara 35 godina, s ozbiljnim građevinskim nedostacima.'),
 dict(h='61 % manje toplinske energije',p='Na godinu, nakon obnove prema načelu „projektiraj i gradi”.'),
 dict(h='66 % manje primarne energije i CO₂',p='Zgrada nije srušena. Vijek joj je produljen za više od 25 godina.'),
 dict(h='Manje od pola cijene nove zgrade',p='Obnova je stajala manje od 500 € po m².')],
 svg=f'<defs><clipPath id="lk"><path d="{house}"/></clipPath></defs><g clip-path="url(#lk)"><rect data-sv x="30" y="80" width="340" height="280" class="pr-save"/><rect data-lvl x="30" y="80" width="340" height="280" class="pr-pre"/></g><path d="{house}" class="pr-out"/><path d="M14 180 L200 80 L386 180" class="pr-roof"/><g data-lab61><text x="200" y="224" text-anchor="middle" class="pr-big">−61 %</text></g><g data-cols><rect x="424" y="80" width="76" height="280" class="pr-gh pr-save"/><rect data-c1 x="424" y="80" width="76" height="280" class="pr-pre"/><rect x="534" y="80" width="76" height="280" class="pr-gh pr-save"/><rect data-c2 x="534" y="80" width="76" height="280" class="pr-pre"/><text x="462" y="388" text-anchor="middle" class="sc-s">primarna energija</text><text x="572" y="388" text-anchor="middle" class="sc-s">CO₂</text><g data-lab66><text x="462" y="180" text-anchor="middle" class="sc-t">−66 %</text><text x="572" y="180" text-anchor="middle" class="sc-t">−66 %</text></g></g><text x="200" y="388" text-anchor="middle" class="sc-s">toplinska energija</text><g data-cost><rect x="30" y="430" width="580" height="30" class="pr-gh pr-save"/><rect data-cb x="30" y="430" width="290" height="30" class="pr-pre"/><text x="30" y="490" class="sc-s">obnova: manje od 50 %</text><text x="610" y="490" text-anchor="end" class="sc-s">cijena nove zgrade</text></g>',
 js='''function (p, svg, U) { const { range, smooth, lerp } = U, q = (s) => svg.querySelector(s), op = (s, v) => { q(s).style.opacity = v.toFixed(3); };
 const lvl = (s, k, end) => { const h = 280 * lerp(1, end, k), r = q(s); r.setAttribute('y', (360 - h).toFixed(1)); r.setAttribute('height', h.toFixed(1));  };
 const a = smooth(range(p, 0.27, 0.46)), b = smooth(range(p, 0.54, 0.7));
 lvl('[data-lvl]', a, 0.39); op('[data-lab61]', smooth(range(p, 0.4, 0.48)));
 op('[data-cols]', smooth(range(p, 0.5, 0.55))); lvl('[data-c1]', b, 0.34); lvl('[data-c2]', b, 0.34); op('[data-lab66]', smooth(range(p, 0.64, 0.71)));
 op('[data-cost]', smooth(range(p, 0.75, 0.8))); q('[data-cb]').setAttribute('width', (290 * smooth(range(p, 0.8, 0.93))).toFixed(1)); }''')
# 4 secap
SEV=['Legrad','Đelekovec','Koprivnički Ivanec','Peteranec','Gola','Hlebine','Novigrad Podravski']
sm=''.join(f'<path d="{P[n]}" data-s="{n}"/>' for n in SEV)
doc='<g data-doc><path d="M-13 -17 H7 L13 -11 V17 H-13 Z" class="sc-paper"/><path d="M-7 -4 H7 M-7 3 H7 M-7 10 H3" stroke="#02528A" stroke-width="2.4"/></g>'
S['prica-secap']=dict(eyebrow='Ishod u jednoj slici',title='Sedam općina, jedan dokument.',vb='0 0 640 520',note='Granice: geoBoundaries / © OpenStreetMap',steps=[
 dict(h='Svaka općina za sebe',p='Samostalna izrada za manju općinu znači sav trošak i sav administrativni teret.'),
 dict(h='Jedan zajednički SECAP',p='Legrad, Đelekovec, Hlebine, Gola, Novigrad Podravski, Peteranec i Koprivnički Ivanec dijele trošak i posao.'),
 dict(h='Podloga za prijavu projekata',p='Dokument je izrađen 2022. i služi za prijavu na nacionalne i EU izvore.')],
 svg=f'<g data-cam transform="translate(-361.613 52.326) scale(1.104)"><g data-union class="pr-union">{sm}</g><g data-sep class="pr-sep">{sm}</g></g><g data-docs>{doc*7}</g><g data-one transform="translate(520 250)"><path d="M-78 -120 H50 L78 -92 V120 H-78 Z" class="sc-paper"/><path d="M50 -120 V-92 H78" fill="none" stroke="#02528A" stroke-width="2"/><text x="-60" y="-68" style="font:700 24px var(--font);fill:#02528A">SECAP</text><g data-rows style="font:500 14px var(--font);fill:#0b1e2d"><text x="-60" y="-16">Inventar emisija</text><text x="-60" y="22">Klimatski rizici</text><text x="-60" y="60">Plan mjera</text></g></g>',
 js='''function (p, svg, U) { const { range, smooth, lerp } = U;
 if (!svg._i) { svg._i = 1; const g = svg.querySelector('[data-sep]'), b = g.getBBox(), s = Math.min(400 / b.width, 490 / b.height), tx = 12 - b.x * s, ty = 260 - (b.y + b.height / 2) * s; svg.querySelector('[data-cam]').setAttribute('transform', `translate(${tx} ${ty}) scale(${s})`);
  svg._c = [...g.children].map((el) => { const r = el.getBBox(); return [(r.x + r.width / 2) * s + tx, (r.y + r.height / 2) * s + ty]; }); svg._docs = [...svg.querySelectorAll('[data-doc]')]; }
 svg._docs.forEach((d, i) => { const k = smooth(range(p, 0.34 + i * 0.022, 0.46 + i * 0.022)), a = smooth(range(p, 0.02 + i * 0.03, 0.07 + i * 0.03)), [x, y] = svg._c[i]; d.setAttribute('transform', `translate(${lerp(x, 520, k).toFixed(1)} ${lerp(y, 250, k).toFixed(1)})`); d.style.opacity = (a * (1 - smooth(range(k, 0.85, 1)))).toFixed(3); });
 const u = smooth(range(p, 0.5, 0.64)); svg.querySelector('[data-union]').style.opacity = u; svg.querySelector('[data-sep]').style.opacity = 1 - u;
 svg.querySelector('[data-one]').style.opacity = smooth(range(p, 0.42, 0.56));
 [...svg.querySelector('[data-rows]').children].forEach((t, i) => { t.style.opacity = smooth(range(p, 0.7 + i * 0.07, 0.76 + i * 0.07)); }); }''')
# 5 virovitica
win=''.join(f'<rect x="{145+c*62}" y="{130+r*66}" width="40" height="38" rx="2" class="pr-win"/>' for r in range(3) for c in range(6))
sen=''.join(f'<circle cx="{165+c*62}" cy="{149+r*66}" r="6" class="sc-green"/>' for r in range(3) for c in range(6))
los=''.join(f'<path d="M{x} {y} h{d}"/>' for y in (150,216,282) for x,d in ((112,-46),(528,46)))
S['prica-virovitica']=dict(eyebrow='Plan obnove po koracima',title='Do 2050. u tri koraka.',vb='0 0 640 520',note='Shematski prikaz plana, ne izvedenih radova · koraci iz smjernica za Glazbenu školu Jan Vlašimsky i OŠ Vladimir Nazor',steps=[
 dict(h='2025. – 2030.',p='Manji toplinski gubici kroz ovojnicu zgrade.'),
 dict(h='2030. – 2040.',p='Visokoučinkoviti sustavi na obnovljive izvore.'),
 dict(h='2040. – 2050.',p='Pametno upravljanje energijom. Cilj je standard zgrade nultih emisija (ZEB).')],
 svg=f'<rect x="126" y="106" width="388" height="234" class="sc-wall"/>{win}<g data-loss class="pr-loss">{los}</g><path data-env d="M126 340 V106 H514 V340" class="pr-env" pathLength="1"/><g data-sys>'+''.join(f'<path d="M{145+i*62} 98 l14 -26 h34 l-14 26 Z" class="sc-green"/>' for i in range(6))+f'</g><g data-sen><path d="M165 149 H475 M165 215 H475 M165 281 H475 M165 149 V340" stroke="#7FBE41" stroke-width="2" fill="none"/>{sen}</g><path d="M40 341 H600" class="sc-line"/><g transform="translate(0 430)"><path d="M60 0 H580" stroke="rgb(238 242 245 / .3)" stroke-width="4"/><path data-ax d="M60 0 H580" stroke="#7FBE41" stroke-width="4"/>'+''.join(f'<g data-yr><circle cx="{60+520*(y-2025)/25}" r="8"/><text x="{60+520*(y-2025)/25}" y="42" text-anchor="middle" class="sc-t">{y}.</text></g>' for y in (2025,2030,2040,2050))+'</g>',
 js='''function (p, svg, U) { const { range, smooth } = U, q = (s) => svg.querySelector(s), a = smooth(range(p, 0.05, 0.28)), b = smooth(range(p, 0.38, 0.6)), c = smooth(range(p, 0.71, 0.93));
 q('[data-env]').style.strokeDashoffset = (1 - a).toFixed(3); q('[data-loss]').style.opacity = (1 - a).toFixed(3);
 [...q('[data-sys]').children].forEach((el, i) => { el.style.opacity = smooth(range(b, i * 0.13, i * 0.13 + 0.3)); }); q('[data-sen]').style.opacity = c;
 const t = (a * 5 + b * 10 + c * 10) / 25; q('[data-ax]').setAttribute('d', `M60 0 H${(60 + 520 * t).toFixed(1)}`);
 svg.querySelectorAll('[data-yr]').forEach((g, i) => g.classList.toggle('on', t >= [0, 0.199, 0.599, 0.999][i])); }''')
# 6 varazdin
rf=''
for i in range(120):
    c,r=i%12,i//12; x,y=14+c*49+(c//4)*14,8+r*39+(r//5)*18
    rot=(i*7+r*3)%5 in (0,3)
    rf+=f'<g data-r transform="translate({x} {y})">'+('<rect x="4" width="15" height="32"/><rect x="20" width="15" height="32"/>' if rot else '<rect width="40" height="14"/><rect y="15" width="40" height="14"/>')+'</g>'
S['prica-varazdin']=dict(eyebrow='Ishod u jednoj slici',title='Od krova na mapi do upita.',vb='0 0 640 520',note='Shematski prikaz, nije snimka mape · 1 krov = 1 upit',steps=[
 dict(h='Pronađite svoj krov',p='Mapa obuhvaća grad Varaždin i svih devet prigradskih naselja.'),
 dict(h='Pročitajte izračun',p='Preporučena snaga, investicijski trošak, ušteda energije i emisija CO₂ te isplativost ulaganja.'),
 dict(h='Više od 120 upita građana',p='Agenciji o sljedećim koracima prema elektrani, od predstavljanja mape do lipnja 2022.')],
 svg=f'<g data-roofs>{rf}</g><rect data-sel x="218" y="119" width="52" height="41" rx="4" fill="none" stroke="#fff" stroke-width="3"/><g data-card transform="translate(290 70)"><rect width="320" height="236" rx="6" class="sc-paper"/><g data-rows style="font:600 20px var(--font);fill:#0b1e2d">'+''.join(f'<g><circle cx="30" cy="{42+i*50}" r="7" class="sc-green"/><text x="52" y="{49+i*50}">{t}</text></g>' for i,t in enumerate(['Preporučena snaga','Investicijski trošak','Ušteda energije i CO₂','Isplativost ulaganja']))+'</g></g><text data-n class="pr-big" x="22" y="486">120+</text><text data-nl class="sc-s" x="176" y="484">upita građana</text>',
 js='''function (p, svg, U) { const { range, smooth } = U, q = (s) => svg.querySelector(s), op = (s, v) => { q(s).style.opacity = v.toFixed(3); };
 if (!svg._r) svg._r = [...svg.querySelectorAll('[data-r]')].map((g) => [g.children[0], g.children[1]]);
 const sun = range(p, 0.02, 0.24), dim = smooth(range(p, 0.33, 0.4)) * (1 - smooth(range(p, 0.64, 0.7)));
 svg._r.forEach(([n, s], i) => { const c = i % 12, r = (i / 12) | 0, k = smooth(range(sun, (c + r) / 26, (c + r) / 26 + 0.2)), on = p > 0.7 + ((i * 47) % 120) * 0.0018;
  n.style.fill = on ? '#5f9430' : '#143a58'; s.style.fill = on ? 'var(--green)' : `rgb(207 230 182 / ${(0.12 + 0.5 * k).toFixed(3)})`; });
 q('[data-roofs]').style.opacity = 1 - 0.65 * dim; op('[data-sel]', smooth(range(p, 0.24, 0.3)) * (1 - smooth(range(p, 0.66, 0.7)))); op('[data-card]', smooth(range(p, 0.35, 0.41)) * (1 - smooth(range(p, 0.62, 0.68))));
 [...q('[data-rows]').children].forEach((g, i) => { g.style.opacity = smooth(range(p, 0.4 + i * 0.045, 0.45 + i * 0.045)); });
 const f = smooth(range(p, 0.9, 0.96)); op('[data-n]', f); op('[data-nl]', f); }''')
CSS='''<style>
.scene svg .pr-big{font:700 72px var(--font);fill:var(--green);letter-spacing:-.05em}
.scene svg .pr-lbl{font:700 21px var(--font);fill:#fff}
[data-d] .ln{fill:none;stroke:#cfe6b6;stroke-width:1.6;stroke-dasharray:1;opacity:.7}[data-d] circle{fill:#eef2f5}
[data-out],[data-env]{stroke-dasharray:1}[data-out]{fill:none}
[data-p],[data-t]{fill:rgb(255 255 255/.14)}
.pr-out{fill:none;stroke:#cfe6b6;stroke-width:1.5}.pr-roof{fill:none;stroke:#eef2f5;stroke-width:7;stroke-linejoin:round;stroke-linecap:round}
.pr-gh{fill:rgb(255 255 255/.05);stroke:rgb(238 242 245/.45);stroke-width:1.5;stroke-dasharray:5 5}
.pr-sep path{fill:#0f3a5e;stroke:#cfe6b6;stroke-width:1.2;vector-effect:non-scaling-stroke}
.pr-union path{fill:var(--green);stroke:var(--green);stroke-width:1.5;vector-effect:non-scaling-stroke}
.pr-win{fill:#cfe6b6;opacity:.35}.pr-env{fill:none;stroke:var(--green);stroke-width:12}.pr-loss path{stroke:#eef2f5;stroke-width:3;stroke-dasharray:8 7}
[data-yr] circle{fill:#041a2c;stroke:#a9bccb;stroke-width:3}[data-yr].on circle{fill:var(--green);stroke:var(--green)}
.scene__note{max-width:34rem;line-height:1.5}
@media(max-width:880px){.scene svg .sc-s{font-size:20px}.scene svg .sc-t{font-size:25px}.scene svg .pr-lbl{font-size:32px}}
/* mobitel: staticno zavrsno stanje */
@media(max-width:880px){.scene.price{height:auto}.scene.price .scene__pin{position:relative;height:auto;padding-block:3.5rem}.scene.price .scene__steps li{display:block;opacity:1}.scene.price .scene__steps p{display:block}.scene.price .scene__art svg{max-height:none}.scene.price .scene__steps li::before{background:none!important;color:var(--on-dark-2)!important;box-shadow:inset 0 0 0 1.5px rgb(238 242 245/.4)!important}}
.pr-pre{fill:#8fa6b6}.pr-save{fill:rgb(127 190 65/.22);stroke:var(--green)}
.scene.price{height:calc(var(--n)*70svh + 100svh)}
@media(min-width:881px) and (min-height:720px){.scene.price .scene__steps li{opacity:.78}.scene.price .scene__steps li.on{opacity:1}.scene.price .scene__steps p{display:block}}
/* bez JS-a: završno stanje */
html:not(.js) .price :is([data-n20],[data-a],[data-docs],[data-loss],[data-sep],[data-sel],[data-card]){display:none}
html:not(.js) .price :is([data-p],[data-t],[data-r] rect){fill:var(--green)}
html:not(.js) .price .rm-on{fill:var(--green)}html:not(.js) .price [data-lvl]{y:250.8px;height:109.2px}html:not(.js) .price :is([data-c1],[data-c2]){y:264.8px;height:95.2px}
.rm .scene.price,html:not(.js) .scene.price{height:auto}
@media(max-width:880px){.scene.price{height:auto}.scene.price [data-one] [data-rows]{display:none}}
</style>'''
T=open(R/'10_koncept-price/dist/projekt-cross-ev.html',encoding='utf8').read()
for k,d in S.items():
    st=''.join(f'<li data-n="{i+1}"><h3>{e(x["h"])}</h3><p>{e(x["p"])}</p></li>' for i,x in enumerate(d['steps']))
    sec=f'<section class="scene price" data-scene="{k}" style="--n:{len(d["steps"])}"><div class="scene__pin"><div class="wrap scene__grid"><div class="scene__copy"><p class="eyebrow">{d["eyebrow"]}</p><h2>{d["title"]}</h2><ol class="scene__steps">{st}</ol><p class="scene__note">{d["note"]}</p></div><div class="scene__art"><svg viewBox="{d["vb"]}" role="img" data-scene-svg>{d["svg"]}</svg></div></div></div></section>'
    t=re.sub(r'<section class="scene".*?</section>',lambda m:CSS+sec,T,count=1,flags=re.S)
    i=t.index('SCENE["projekt-cross-ev"] ='); j=t.index("document.querySelectorAll('[data-scene]')",i)
    t=t[:i]+f'SCENE["{k}"] = {d["js"]};\n'+t[j:]
    t=t.replace('set(0); drive(sec, set);',"const still = matchMedia('(max-width: 880px)'); const go = (p) => set(still.matches ? 1 : p); go(0); drive(sec, go);")
    open(f'/tmp/a3p/{k}.html','w',encoding='utf8').write(t)
print(list(S))

SL=dict(zip(['prica-elektrane','prica-punionice','prica-loptica','prica-secap','prica-virovitica','prica-varazdin'],['objedinjena-nabava-36-suncanih-elektrana','punionice-cetiri-ruralne-opcine','vrtic-loptica-nabava-inovacija','zajednicki-secap-sedam-opcina','virovitica-putovnice-za-obnovu','varazdin-mapa-solarnog-potencijala']))
ALT={'prica-elektrane':'Shema: 20 naručitelja spaja se u jedan postupak nabave, iz kojeg nastaje 36 sunčanih elektrana, 29 u projektu One Sun i 7 u projektu Solar Roofs for Green Virovitica.',
'prica-punionice':'Karta Koprivničko-križevačke županije s općinama Kalnik, Gornja Rijeka, Gola i Ferdinandovac te traka od 49 punjenja, ukupno 914 kWh.',
'prica-loptica':'Shema vrtića prije i poslije obnove: 61 % manje toplinske energije, 66 % manje primarne energije i CO₂, za manje od 50 % cijene nove zgrade.',
'prica-secap':'Karta sedam općina čiji se zasebni dokumenti spajaju u jedan zajednički SECAP.',
'prica-virovitica':'Shema zgrade i vremenska crta: ovojnica 2025.–2030., sustavi na obnovljive izvore 2030.–2040., pametno upravljanje 2040.–2050.',
'prica-varazdin':'Shema 120 krovova: jedan se odabere, prikažu se podaci iz izračuna, a zatim svi pozelene kao više od 120 upita građana.'}
for k,d in S.items():
    n='prica-'+SL[k]; o={**{a:b for a,b in d.items() if a!='js'},'alt':ALT[k]}
    open(f'/tmp/a3p/scene/{n}.json','w',encoding='utf8').write(json.dumps(o,ensure_ascii=False,indent=1)); open(f'/tmp/a3p/scene/{n}.js','w',encoding='utf8').write(d['js'])
open('/tmp/a3p/scene/price-scene.css','w').write(CSS.replace('<style>','').replace('</style>','').strip())
