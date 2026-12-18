"""Koncept v7 (treći artifakt): priče iz prakse po uzoru na Commercial Services Group.

Zaglavlje, podnožje, boje i naslovnica dolaze iz koncepta 09 (CSG stil, 09_koncept-csg/dist/index.html,
gradi ga 09_koncept-csg/build.py). Sadržaj priča i fotografije dolaze iz koncepta 10
(10_koncept-price/sadrzaj/*.json, 10_koncept-price/img/). Stranica priče slijedi CSG-ov raspored
(npr. Bristol City Council): oznaka i naslov uz fotografiju, Izazov, brojke, fotografija, Naše rješenje,
Rezultati, izjava, traka „Suradnja je jednostavna”, još priča, poziv.
Gradi dist/: index.html, price-iz-prakse.html, prica-<slug>.html, img/.
"""
import json, re, shutil, subprocess, sys, pathlib, html as H
HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
C09, C10 = ROOT / '09_koncept-csg', ROOT / '10_koncept-price'
subprocess.run([sys.executable, '-I', str(C09 / 'build.py')], check=True, stdout=subprocess.DEVNULL)
base = (C09 / 'dist' / 'index.html').read_text(encoding='utf-8')
e = lambda s: H.escape(str(s or ''), quote=True)

SAD = C10 / 'sadrzaj'
stories = [json.loads(f.read_text(encoding='utf-8')) for f in SAD.glob('*.json')]
ORDER = (SAD / 'REDOSLIJED.txt').read_text(encoding='utf-8').split()
stories.sort(key=lambda s: ORDER.index(s['slug']) if s['slug'] in ORDER else 99)
BY = {s['slug']: s for s in stories}
for s in stories:
    s['_img'] = f'prica-{s["slug"]}.jpg' if (C10 / 'img' / f'prica-{s["slug"]}.jpg').exists() else None
    x = (s.get('slike_dodatne') or [{}])[0]
    s['_extra'] = (f'prica-{s["slug"]}-2.jpg', x.get('alt', '')) if (C10 / 'img' / f'prica-{s["slug"]}-2.jpg').exists() else None

# usluga ili projekt na postojećoj stranici, na koji priča upućuje
USLUGA = {
    'objedinjena-javna-nabava-elektricne-energije-i-prirodnog-plina': ('Objedinjena javna nabava', 'https://rea-sjever.hr/objedinjena-javna-nabava-elektricne-energije-i-prirodnog-plina/'),
    'projekt-ruralmed-mobility': ('Projekt RuralMED Mobility', 'https://rea-sjever.hr/projekti/aktualni-projekti/ruralmed-mobility/'),
    'gradani': ('Sunčana elektrana na krovu', 'https://rea-sjever.hr/solarna-elektrana-na-krovu-vase-kuce/'),
    'projekt-redesign': ('Projekti agencije', 'https://rea-sjever.hr/projekti/'),
    'projekti': ('Projekt Prominent MED', 'https://rea-sjever.hr/projekti/prominent-med/'),
    'akcijski-plan-energetski-i-klimatski-odrzivog-razvitka-secap': ('SECAP', 'https://rea-sjever.hr/akcijski-plan-energetski-i-klimatski-odrzivog-razvitka-secap/'),
}

# ---------- dijelovi predloška iz koncepta 09 ----------
head = base[:base.index('</style>')]
body_head = base[base.index('</head>'):base.index('<main id="sadrzaj">')]
main_home = base[base.index('<main id="sadrzaj">'):base.index('</main>') + 7]
tail = base[base.index('</main>') + 7:]

# „Priče iz prakse” u izbornik (desktop i mobilni), ispred „Projekti”
NAV_LI = '<li><a href="https://rea-sjever.hr/projekti/">Projekti</a></li>'
NAV_PL = '<a class="plain" href="https://rea-sjever.hr/projekti/">Projekti</a>'
assert NAV_LI in body_head and NAV_PL in body_head
def nav(current):
    cur = ' aria-current="page"' if current else ''
    return (body_head.replace(NAV_LI, f'<li><a href="price-iz-prakse.html"{cur}>Priče iz prakse</a></li>' + NAV_LI)
                     .replace(NAV_PL, f'<a class="plain" href="price-iz-prakse.html">Priče iz prakse</a>' + NAV_PL))

def sub(html_):   # poveznice na sidra naslovnice s podstranica
    return (html_.replace('href="#top"', 'href="index.html"').replace('href="#novosti"', 'href="index.html#novosti"')
                 .replace('href="#za-koga"', 'href="index.html#za-koga"'))

CSS = r"""
  /* ---------- priče iz prakse (po uzoru na CSG case studies) ---------- */
  .menu a[aria-current="page"] { color: var(--green); }
  .paper { background: var(--white); color: var(--navy); display: flow-root; }
  .paper :focus-visible { outline-color: var(--blue); }
  .label { margin: 0 0 1rem; color: var(--green); font-size: clamp(1rem, 1.4vw, 1.3rem); font-weight: 700; letter-spacing: 0.14em; text-transform: uppercase; }
  .crumbs { display: flex; flex-wrap: wrap; gap: 0.3rem 0.6rem; list-style: none; margin: 0 0 2rem; padding: 0; font-size: 0.88rem; color: var(--on-navy-2); }
  .crumbs li + li::before { content: '/'; margin-right: 0.6rem; opacity: 0.6; }
  .crumbs a { text-decoration: none; } .crumbs a:hover { color: var(--white); text-decoration: underline; }

  .cs-hero { background: linear-gradient(180deg, var(--navy) 0%, var(--navy) 30%, var(--blue) 78%, var(--blue-2) 100%); padding: clamp(2rem, 4vw, 3rem) 0 clamp(3rem, 6vw, 5rem); }
  .cs-hero__grid { display: grid; grid-template-columns: minmax(0, 0.9fr) minmax(0, 1.1fr); gap: clamp(2rem, 4vw, 4rem); align-items: center; }
  .cs-hero h1 { font-size: clamp(2rem, 3.4vw, 3.15rem); font-weight: 600; line-height: 1.16; letter-spacing: -0.02em; text-wrap: balance; }
  .cs-hero .meta { margin: 1.6rem 0 0; display: grid; gap: 0.3rem; color: #d9e6f1; font-size: 0.98rem; }
  .cs-hero .meta b { color: var(--white); font-weight: 600; }
  .cs-hero__img { position: relative; border-radius: var(--r); overflow: hidden; aspect-ratio: 4 / 3; isolation: isolate; }
  .cs-hero__img img { width: 100%; height: 100%; object-fit: cover; }
  .cs-hero__img::after { content: ''; position: absolute; inset: 0; background: linear-gradient(90deg, rgb(10 109 181 / 0.9) 0%, rgb(10 109 181 / 0.45) 30%, rgb(10 109 181 / 0) 62%, rgb(127 190 65 / 0.12) 100%); }
  @media (max-width: 900px) { .cs-hero__grid { grid-template-columns: 1fr; } .cs-hero__img { aspect-ratio: 16 / 10; } }

  .cs-sec { display: grid; grid-template-columns: minmax(0, 0.38fr) minmax(0, 0.62fr); gap: clamp(1.5rem, 5vw, 6rem); padding-block: clamp(3.5rem, 7vw, 6rem); align-items: start; }
  .cs-sec + .cs-sec { padding-top: 0; }
  .cs-sec h2 { font-size: clamp(1.9rem, 2.8vw, 2.5rem); font-weight: 300; color: var(--navy); }
  .cs-sec .sub { margin: 0.45rem 0 1.4rem; color: var(--blue); font-size: 0.86rem; font-weight: 700; letter-spacing: 0.14em; line-height: 1.5; text-transform: uppercase; }
  .cs-sec p { margin: 0 0 1.1rem; max-width: 46rem; font-size: 1.06rem; line-height: 1.65; color: #23405c; }
  .cs-sec ul { margin: 0.4rem 0 0; padding: 0; list-style: none; max-width: 46rem; }
  .cs-sec li { position: relative; padding: 0.45rem 0 0.45rem 1.6rem; font-size: 1.06rem; line-height: 1.6; color: #23405c; }
  .cs-sec li::before { content: ''; position: absolute; left: 0.2rem; top: 1.05rem; width: 7px; height: 7px; border-radius: 50%; background: var(--blue); }
  .cs-sec li b { color: var(--navy); font-weight: 700; }
  @media (max-width: 860px) { .cs-sec { grid-template-columns: minmax(0, 1fr); gap: 0.6rem; } }

  .cs-stats { display: grid; grid-template-columns: repeat(auto-fit, minmax(min(13rem, 100%), 1fr)); gap: 1.5rem 2.5rem; margin-top: 2.4rem; max-width: 46rem; }
  .cs-stats div { border-top: 3px solid var(--green); padding-top: 1.1rem; }
  .cs-stats b { display: block; font-size: clamp(3.2rem, 6vw, 5.4rem); font-weight: 300; line-height: 1; letter-spacing: -0.04em; color: var(--blue); font-variant-numeric: tabular-nums; }
  .cs-stats span.t { display: block; margin-top: 0.7rem; color: #23405c; font-size: 1rem; line-height: 1.45; }

  .cs-photo { max-width: 1100px; margin: 0 auto; border-radius: var(--r); overflow: hidden; aspect-ratio: 16 / 9; }
  .cs-photo img { width: 100%; height: 100%; object-fit: cover; }
  .cs-photo + .cs-sec { padding-top: clamp(3.5rem, 7vw, 6rem); }

  .cs-quote { margin: 0; }
  .cs-quote blockquote { margin: 0; font-size: clamp(1.3rem, 2vw, 1.8rem); font-weight: 300; line-height: 1.4; letter-spacing: -0.015em; color: var(--blue-2); }
  .cs-quote figcaption { margin-top: 1.4rem; font-size: 0.95rem; color: #4b6075; }
  .cs-quote figcaption b { display: block; color: var(--navy); }
  .cs-quote figcaption a { color: var(--blue); }

  .cs-easy { display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 1rem 2rem; background: var(--navy); color: var(--white); border-radius: calc(var(--r) * 1.6); padding: clamp(1.5rem, 3vw, 2.4rem) clamp(1.6rem, 3.4vw, 3rem); margin-bottom: clamp(3.5rem, 7vw, 6rem); }
  .cs-easy p { margin: 0; font-size: clamp(1.05rem, 1.5vw, 1.3rem); max-width: 42rem; }
  .cs-easy__btns { display: flex; flex-wrap: wrap; gap: 0.6rem; }

  .cs-more { background: linear-gradient(180deg, #ffffff 0%, #e7f1f9 42%, #d4ebbf 100%); color: var(--navy); padding-block: clamp(3.5rem, 7vw, 6rem); }
  .cs-more__head { display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 1rem; margin-bottom: 2rem; }
  .cs-more__head h2 { font-size: clamp(1.5rem, 2.4vw, 2.2rem); font-weight: 300; color: var(--blue); }
  .pill--navy { background: var(--navy); color: var(--white); }
  .pill--navy:hover { background: var(--blue); }

  /* kartice priča: naslov iznad fotografije, kao na CSG */
  .cs-cards { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: clamp(2rem, 4vw, 3.5rem) clamp(1.2rem, 3vw, 2.4rem); list-style: none; margin: 0; padding: 0; }
  .cs-card { display: flex; flex-direction: column; gap: 0.9rem; height: 100%; text-decoration: none; }
  .cs-card .t { font-size: clamp(1.05rem, 1.4vw, 1.25rem); font-weight: 600; line-height: 1.35; letter-spacing: -0.01em; color: var(--navy); max-width: 38rem; margin: 0; }
  .cs-card .d { margin: -0.3rem 0 0; color: #4b6075; font-size: 0.98rem; max-width: 38rem; }
  .cs-card .im { position: relative; margin-top: auto; border-radius: var(--r); overflow: hidden; aspect-ratio: 16 / 11; }
  .cs-card .im img { width: 100%; height: 100%; object-fit: cover; transition: transform 0.8s var(--ease); }
  .cs-card .im::after { content: ''; position: absolute; inset: 0; background: linear-gradient(200deg, rgb(10 109 181 / 0) 50%, rgb(2 82 138 / 0.55) 100%); }
  .cs-card:hover .im img { transform: scale(1.04); }
  .cs-card:hover .t { color: var(--blue); text-decoration: underline; text-underline-offset: 4px; text-decoration-thickness: 1px; }
  .cs-card .tag { position: absolute; z-index: 1; left: 1rem; bottom: 1rem; max-width: calc(100% - 2rem); display: flex; align-items: baseline; gap: 0.7rem; color: var(--white); background: rgb(5 42 76 / 0.84); backdrop-filter: blur(6px); border-radius: 14px; padding: 0.75rem 1rem; }
  .cs-card .tag b { font-size: clamp(1.8rem, 3vw, 2.6rem); font-weight: 300; line-height: 1; letter-spacing: -0.03em; color: var(--green); white-space: nowrap; }
  .cs-card .tag span { font-size: 0.9rem; line-height: 1.35; max-width: 19rem; color: #e3edf5; }
  .stories-wrap .cs-card .t { color: var(--white); }
  .stories-wrap .cs-card:nth-child(even) .t, .stories-wrap li:nth-child(even) .cs-card .t { color: var(--green); }
  .stories-wrap .cs-card .d { color: var(--on-navy-2); }
  .stories-wrap .cs-card:hover .t { color: var(--white); }
  @media (max-width: 760px) { .cs-cards { grid-template-columns: 1fr; } }

  .list-hero { background: linear-gradient(180deg, var(--navy) 0%, var(--navy) 35%, var(--blue) 100%); padding: clamp(2rem, 4vw, 3rem) 0 clamp(3rem, 6vw, 5rem); }
  .list-hero h1 { font-size: clamp(2.6rem, 5.4vw, 4.8rem); font-weight: 300; line-height: 1.05; letter-spacing: -0.03em; }
  .list-hero p { margin: 1.3rem 0 0; font-size: clamp(1.1rem, 1.6vw, 1.4rem); font-weight: 300; max-width: 44rem; color: #e3edf5; }
  .list-body { padding-block: clamp(3.5rem, 7vw, 6rem); }
  .home-stories__foot { margin-top: clamp(2.4rem, 4vw, 3.4rem); display: flex; flex-wrap: wrap; align-items: center; gap: 1rem 1.6rem; }
  .home-stories__foot p { margin: 0; color: var(--on-navy-2); }
  .stories-wrap .intro { margin: 1rem 0 0; color: var(--on-navy-2); max-width: 44rem; font-size: 1.05rem; }
"""

JS = r"""<script>
{ /* brojke na stranici priče odbrojavaju jednom kad uđu u kadar */
  const reduced = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const els = document.querySelectorAll('[data-count]');
  if (!reduced && 'IntersectionObserver' in window) {
    const io = new IntersectionObserver((es) => es.forEach((en) => {
      if (!en.isIntersecting) return; io.unobserve(en.target);
      const el = en.target, to = parseFloat(el.dataset.count), fin = el.dataset.final, t0 = performance.now(), dur = 1400;
      const step = (t) => { const k = Math.min(1, (t - t0) / dur); el.textContent = k < 1 ? Math.round(to * (1 - Math.pow(1 - k, 3))).toLocaleString('hr-HR') : fin; if (k < 1) requestAnimationFrame(step); };
      requestAnimationFrame(step);
    }), { threshold: 0.4 });
    els.forEach((el) => { el.dataset.final = el.textContent; el.textContent = '0'; io.observe(el); });
  }
}
</script>
"""

def page(title, desc, main, current=False, extra_js=''):
    h = head.replace('<title>REA Sjever · Stručni partner općina i gradova za energiju i klimu</title>', f'<title>{e(title)}</title>')
    h = re.sub(r'<meta name="description" content="[^"]*"', f'<meta name="description" content="{e(desc)}"', h)
    h = re.sub(r'<meta name="claude:search" content="[^"]*"', f'<meta name="claude:search" content="{e(desc)}"', h)
    t = tail.replace('</body>', extra_js + '</body>')
    return h + CSS + '</style>\n' + sub(nav(current) + main + t)

def crumbs(items):
    li = ''.join(f'<li><a href="{u}">{e(t)}</a></li>' if u else f'<li aria-current="page">{e(t)}</li>' for t, u in items)
    return f'<nav aria-label="Putanja"><ol class="crumbs">{li}</ol></nav>'

def fig(b):
    v = b['v'].strip()
    m = re.match(r'^(\D*)([\d.,]+)(.*)$', v)
    if not m or re.fullmatch(r'\d{4}\.?', v) or v.endswith('.'):   # godine i redni brojevi se ne odbrojavaju
        return f'<b>{e(v)}</b>'
    pre, num, post = m.groups()
    to = num.replace('.', '').replace(',', '.')
    return f'<b><span aria-hidden="true">{e(pre)}<span data-count="{e(to)}">{e(num)}</span>{e(post)}</span><span class="sr-only">{e(v)}</span></b>'

def bullet(t):   # dio ispred dvotočke podebljan (npr. „Kalnik: …”)
    m = re.match(r'^([^:]{2,40}):\s*(.+)$', t)
    return f'<li><b>{e(m.group(1))}:</b> {e(m.group(2))}</li>' if m else f'<li>{e(t)}</li>'

def card(s, i, heading='h3'):
    b = (s.get('brojke') or [{}])[0]
    tag = f'<span class="tag"><b>{e(b["v"])}</b><span>{e(b["t"])}</span></span>' if b.get('v') else ''
    img = f'<img src="img/{s["_img"]}" alt="" loading="lazy" />' if s.get('_img') else ''
    return (f'<li data-reveal style="--i:{i % 2}"><a class="cs-card" href="prica-{s["slug"]}.html">'
            f'<{heading} class="t">{e(s["naslov"])}</{heading}><p class="d">{e(s.get("kratko"))}</p>'
            f'<span class="im">{img}{tag}</span></a></li>')

def cta_band():
    return ('<section class="cta" id="kontakt" aria-labelledby="cta-h"><div class="wrap"><h2 class="sr-only" id="cta-h">Kontakt</h2>'
            '<p>Recite nam što vaša općina ili grad planira. Predložit ćemo kako to zajedno pripremiti.</p>'
            '<div class="cta__btns"><a class="pill pill--green" href="mailto:info@rea-sjever.hr">info@rea-sjever.hr</a>'
            '<a class="pill pill--line" href="tel:+38548289245">048 289 245</a></div></div></section>')

def story_page(s):
    hero_img = f'<div class="cs-hero__img" data-reveal style="--i:1"><img src="img/{s["_img"]}" alt="{e(s["slika"].get("alt"))}" fetchpriority="high" /></div>' if s.get('_img') else ''
    iz, rj, rz = s['izazov'], s['rjesenje'], s['rezultati']
    stats = ''.join(f'<div data-reveal style="--i:{i}">{fig(b)}<span class="t">{e(b["t"])}</span></div>' for i, b in enumerate(s.get('brojke') or []))
    photo = f'<div class="wrap" data-reveal><div class="cs-photo"><img src="img/{s["_extra"][0]}" alt="{e(s["_extra"][1])}" loading="lazy" /></div></div>' if s.get('_extra') else ''
    q = s.get('izjava')
    quote = (f'<div class="wrap cs-sec"><h2 class="sr-only">Izjava naručitelja</h2><div></div><figure class="cs-quote" data-reveal>'
             f'<blockquote><p style="margin:0;font:inherit;color:inherit;max-width:none">{e(q["tekst"])}</p></blockquote>'
             f'<figcaption><b>{e(q["ime"])}</b>{e(q["funkcija"])} · <a href="{e(q["izvor_url"])}">izvor</a></figcaption></figure></div>') if q else ''
    usl = USLUGA.get(s.get('usluga'))
    usl_btn = f'<a class="pill pill--line" href="{usl[1]}">{e(usl[0])}</a>' if usl else ''
    more = [BY[x] for x in (s.get('povezane') or []) if x in BY][:2] or [x for x in stories if x['slug'] != s['slug']][:2]
    main = f'''<main id="sadrzaj">
  <section class="cs-hero" aria-labelledby="h1">
    <div class="wrap">
      {crumbs([('Naslovnica', 'index.html'), ('Priče iz prakse', 'price-iz-prakse.html'), (s.get('sektor') or 'Priča', None)])}
      <div class="cs-hero__grid">
        <div data-reveal>
          <p class="label">Priča iz prakse</p>
          <h1 id="h1">{e(s["naslov"])}</h1>
          <p class="meta"><span><b>Naručitelj:</b> {e(s.get("naručitelj"))}</span><span><b>Razdoblje:</b> {e(s.get("razdoblje"))}</span></p>
        </div>
        {hero_img}
      </div>
    </div>
  </section>
  <div class="paper">
    <section class="wrap cs-sec" aria-labelledby="izazov-h">
      <h2 id="izazov-h" data-reveal>Izazov</h2>
      <div data-reveal style="--i:1">
        <p class="sub">{e(iz.get("podnaslov"))}</p>
        {''.join(f'<p>{e(p)}</p>' for p in iz.get('odlomci') or [])}
        <div class="cs-stats">{stats}</div>
      </div>
    </section>
    {photo}
    <section class="wrap cs-sec" aria-labelledby="rjesenje-h">
      <h2 id="rjesenje-h" data-reveal>Naše rješenje</h2>
      <div data-reveal style="--i:1">
        <p class="sub">{e(rj.get("podnaslov"))}</p>
        {''.join(f'<p>{e(p)}</p>' for p in rj.get('odlomci') or [])}
        {('<ul>' + ''.join(bullet(t) for t in rj['natuknice']) + '</ul>') if rj.get('natuknice') else ''}
      </div>
    </section>
    <section class="wrap cs-sec" aria-labelledby="rezultati-h">
      <h2 id="rezultati-h" data-reveal>Rezultati</h2>
      <div data-reveal style="--i:1">
        <ul>{''.join(f'<li><b>{e(r["istaknuto"])}</b> {e(r["tekst"])}</li>' for r in rz.get('natuknice') or [])}</ul>
      </div>
    </section>
    {quote}
    <div class="wrap"><div class="cs-easy" data-reveal><p>Suradnja s nama je jednostavna: pošaljite upit, a mi ćemo predložiti kako to pripremiti zajedno s vama.</p><div class="cs-easy__btns"><a class="pill pill--green" href="mailto:info@rea-sjever.hr">Pošaljite upit</a>{usl_btn}</div></div></div>
  </div>
  <section class="cs-more" aria-labelledby="vise-h">
    <div class="wrap">
      <div class="cs-more__head"><h2 id="vise-h">Još priča iz prakse</h2><a class="pill pill--navy pill--small" href="price-iz-prakse.html">Sve priče</a></div>
      <ul class="cs-cards">{''.join(card(x, i) for i, x in enumerate(more))}</ul>
    </div>
  </section>
  {cta_band()}
</main>'''
    return page(f'{s["naslov"]} · REA Sjever', s.get('kratko'), main, True, JS)

def list_page():
    main = f'''<main id="sadrzaj">
  <section class="list-hero" aria-labelledby="h1">
    <div class="wrap">
      {crumbs([('Naslovnica', 'index.html'), ('Priče iz prakse', None)])}
      <p class="label" data-reveal>Priče iz prakse</p>
      <h1 id="h1" data-reveal>Stvarni rezultati sa stvarnim partnerima</h1>
      <p data-reveal style="--i:1">Kako smo s gradovima, općinama, županijama i ustanovama riješili konkretne izazove: od nabave sunčanih elektrana do punionica u selima.</p>
    </div>
  </section>
  <div class="paper"><section class="wrap list-body" aria-label="Sve priče">
    <ul class="cs-cards">{''.join(card(s, i, 'h2') for i, s in enumerate(stories))}</ul>
  </section></div>
  {cta_band()}
</main>'''
    return page('Priče iz prakse · REA Sjever', 'Priče iz prakse Regionalne energetske agencije Sjever: izazov, rješenje i rezultati suradnje s gradovima, općinama, županijama i ustanovama.', main, True)

def home():
    m = main_home
    a, b = m.index('<section class="stories-wrap block"'), None
    b = m.index('</section>', a) + len('</section>')
    sec = f'''<section class="stories-wrap block" id="price" aria-labelledby="praksa-h">
    <div class="wrap">
      <h2 class="kicker" id="praksa-h" data-reveal>Priče iz prakse: stvarni rezultati sa stvarnim partnerima</h2>
      <p class="intro" data-reveal>Izazov, rješenje i rezultat, ispričani onako kako su se dogodili, s brojkama iz objavljenih izvora.</p>
      <ul class="cs-cards" style="margin-top:2.4rem">{''.join(card(s, i) for i, s in enumerate(stories[:4]))}</ul>
      <div class="home-stories__foot" data-reveal><a class="pill pill--green" href="price-iz-prakse.html">Sve priče iz prakse <span class="arrow" aria-hidden="true">→</span></a><p>{len(stories)} priča · gradovi, općine, županije i ustanove</p></div>
    </div>
  </section>'''
    m = m[:a] + sec + m[b:]
    m = m.replace('<a class="pill pill--green" href="#za-koga">Za koga radimo</a>', '<a class="pill pill--green" href="#price">Priče iz prakse</a><a class="pill pill--line" href="#za-koga">Za koga radimo</a>')
    m = m.replace('<a class="pill pill--line" href="#kontakt">Pošaljite upit</a></div>', '</div>', 1)
    return head + CSS + '</style>\n' + nav(False) + m + tail

D = HERE / 'dist'
if D.exists(): shutil.rmtree(D)
(D / 'img').mkdir(parents=True)
(D / 'index.html').write_text(home(), encoding='utf-8')
(D / 'price-iz-prakse.html').write_text(list_page(), encoding='utf-8')
for s in stories: (D / f'prica-{s["slug"]}.html').write_text(story_page(s), encoding='utf-8')
used = set(re.findall(r'img/([\w.-]+\.jpg)', ''.join(f.read_text(encoding='utf-8') for f in D.glob('*.html'))))
for n in used:
    src = C10 / 'img' / n if (C10 / 'img' / n).exists() else C09 / 'img' / n
    shutil.copy(src, D / 'img' / n)
print('dist:', len(list(D.glob('*.html'))), 'stranica ·', len(used), 'slika')
