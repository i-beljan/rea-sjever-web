"""Gradi paket stranica koncepta: naslovnica + pregled usluga + stranice usluga.

Izvor izgleda je izvor.html (isti CSS, izbornik, kontakt, podnožje i petlja skrolanja),
sadržaj je u podstranice/sadrzaj/<slug>.json (A2). Svaka stranica je samostalna datoteka
(fontovi, logo i Lenis ugrađeni), a međusobno se povezuju relativnim poveznicama.
Izlaz: stranice/*.html
"""
import json, pathlib, re, sys, html as H
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import build as B  # ugrađeni fontovi, logo, Lenis, favicon (i usput osvježi index.html)

HERE = pathlib.Path(__file__).resolve().parent
SRC = (HERE / 'izvor.html').read_text(encoding='utf-8')
SAD = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / 'podstranice' / 'sadrzaj'
OUT = HERE / 'stranice'
OUT.mkdir(exist_ok=True)

ORDER = [
    'objedinjena-javna-nabava-elektricne-energije-i-prirodnog-plina',
    'upravljanje-i-odrzavanje-informacijskog-sustava-za-gospodarenje-energijom-isge',
    'plan-rasvjete-akcijski-plan-gradnje-rekonstrukcije-vanjske-rasvjete',
    'akcijski-plan-energetske-ucinkovitosti',
    'akcijski-plan-energetski-i-klimatski-odrzivog-razvitka-secap',
    'klimatsko-potvrdivanje',
    'strategija-zelene-urbane-obnove',
]
OJN = ORDER[0]
pages = {s: json.loads((SAD / f'{s}.json').read_text(encoding='utf-8')) for s in ORDER if (SAD / f'{s}.json').exists()}
overview = json.loads((SAD / 'usluge.json').read_text(encoding='utf-8')) if (SAD / 'usluge.json').exists() else None

e = lambda s: H.escape(str(s or ''), quote=True)
def between(s, a, b):
    i = s.index(a); j = s.index(b, i); return s[i:j]

# ---------- dijelovi naslovnice ----------
CSS = between(SRC, '<style>', '</style>')[len('<style>'):]
CSS = CSS.replace('{{LENIS_CSS}}', B.lenis_css).replace('{{FONTS}}', B.fonts)
JS_COMMON = between(SRC, '(() => {', '  /* ================= THE STAGE ================= */')[len('(() => {'):]
JS_OJN = between(SRC, '  /* ================= SECOND MOMENT: OJN ================= */', '  /* mini map for the case study */')
OJN_SECTION = between(SRC, '  <!-- ======== SECOND MOMENT', '  <!-- Iz prakse -->')
CONTACT_OFFICES = between(SRC, '      <div class="office" data-reveal style="--i:1">', '    <div class="wordbox"')

SUB_CSS = r"""
  /* ================= podstranice ================= */
  .sub-hero { background: radial-gradient(120% 120% at 80% 30%, #0a2e4c 0%, var(--ink) 60%); color: var(--on-dark); padding: clamp(7.5rem, 13vw, 10.5rem) 0 clamp(3.5rem, 7vw, 6rem); position: relative; overflow: hidden; }
  .sub-hero .eyebrow { color: var(--green); }
  .sub-hero__grid { display: grid; grid-template-columns: minmax(0, 1.35fr) minmax(0, 1fr); gap: clamp(2rem, 6vw, 6rem); align-items: end; }
  .sub-hero h1 { font-size: clamp(2.5rem, 5.2vw, 5rem); line-height: 0.98; letter-spacing: -0.045em; max-width: 15em; text-wrap: balance; }
  .sub-hero .lead { margin: 1.4rem 0 0; font-size: clamp(1.05rem, 1.3vw, 1.22rem); color: var(--on-dark-2); max-width: 38rem; }
  .sub-hero .cta { display: flex; flex-wrap: wrap; gap: 0.6rem; margin-top: 2rem; }
  .sub-hero .pill--line { color: #fff; }
  .crumbs ol { display: flex; flex-wrap: wrap; gap: 0.3rem 0.6rem; list-style: none; margin: 0 0 2rem; padding: 0; font-family: var(--mono); font-size: 0.7rem; letter-spacing: 0.12em; text-transform: uppercase; color: var(--on-dark-2); }
  .crumbs li + li::before { content: '/'; margin-right: 0.6rem; opacity: 0.5; }
  .crumbs a { text-decoration: none; } .crumbs a:hover { color: #fff; text-decoration: underline; text-underline-offset: 4px; }
  .facts { border-top: 1px solid var(--line-dark); }
  .facts .big { padding: 1.3rem 0 1.1rem; border-bottom: 1px solid var(--line-dark); }
  .facts .big b { display: block; font-size: clamp(3.4rem, 7vw, 6rem); line-height: 0.85; letter-spacing: -0.06em; color: var(--green); font-variant-numeric: tabular-nums; }
  .facts .big span { display: block; margin-top: 0.6rem; color: var(--on-dark-2); max-width: 22rem; }
  .facts dl { margin: 0; }
  .facts dl div { display: grid; grid-template-columns: 9.5rem minmax(0, 1fr); gap: 1rem; padding: 0.95rem 0; border-bottom: 1px solid var(--line-dark); }
  .facts dt { font-family: var(--mono); font-size: 0.68rem; letter-spacing: 0.12em; text-transform: uppercase; color: #cfe6b6; padding-top: 0.2em; }
  .facts dd { margin: 0; color: var(--on-dark); font-size: 0.98rem; line-height: 1.45; }
  .hero-n { position: absolute; right: var(--pad); top: 5.2rem; font-family: var(--mono); font-size: 0.7rem; letter-spacing: 0.16em; color: var(--on-dark-2); text-transform: uppercase; }
  @media (max-width: 960px) { .sub-hero__grid { grid-template-columns: 1fr; } .hero-n { display: none; } }
  @media (max-width: 560px) { .facts dl div { grid-template-columns: 1fr; gap: 0.2rem; } }

  .split { display: grid; grid-template-columns: minmax(0, 0.8fr) minmax(0, 1.2fr); gap: clamp(2rem, 6vw, 6rem); align-items: start; }
  .split h2 { font-size: clamp(2rem, 3.6vw, 3.3rem); line-height: 1.02; text-wrap: balance; }
  .prose p { margin: 0 0 1.1rem; color: var(--muted); font-size: 1.06rem; max-width: 40rem; }
  .prose p:first-child { color: var(--text); font-size: clamp(1.2rem, 1.7vw, 1.5rem); line-height: 1.4; letter-spacing: -0.015em; }
  @media (max-width: 860px) { .split { grid-template-columns: 1fr; } }

  .dl-rows { list-style: none; margin: 0; padding: 0; border-top: 1px solid var(--text); counter-reset: d; }
  .dl-rows li { display: grid; grid-template-columns: 4.5rem minmax(0, 1fr) minmax(0, 1.1fr); gap: 1.5rem; align-items: baseline; padding: 1.6rem 0; border-bottom: 1px solid var(--line); }
  .dl-rows .n { font-family: var(--mono); font-size: 0.75rem; letter-spacing: 0.1em; color: var(--green-ink); }
  .dl-rows h3 { font-size: clamp(1.35rem, 2.2vw, 1.9rem); line-height: 1.08; letter-spacing: -0.03em; }
  .dl-rows p { margin: 0; color: var(--muted); }
  @media (max-width: 860px) { .dl-rows li { grid-template-columns: 2.4rem 1fr; gap: 0.5rem 1rem; } .dl-rows p { grid-column: 2; } }

  /* koraci: crta se ispisuje dok skrolate, korak po korak */
  .steps-sec { background: var(--paper-2); }
  .tl { position: relative; list-style: none; margin: 0; padding: 0 0 0 4rem; max-width: 46rem; }
  .tl::before, .tl .ink { content: ''; position: absolute; left: 15px; top: 16px; bottom: 16px; width: 2px; border-radius: 2px; }
  .tl::before { background: rgb(11 30 45 / 0.16); }
  .tl .ink { background: var(--blue); transform-origin: top; transform: scaleY(var(--p, 1)); }
  .js .tl .ink { --p: 0; }
  .tl li { position: relative; padding: 0 0 2.4rem; }
  .tl li:last-child { padding-bottom: 0; }
  .tl .n { position: absolute; left: -4rem; top: 0; width: 32px; height: 32px; border-radius: 50%; display: grid; place-items: center; background: var(--paper-2); box-shadow: inset 0 0 0 2px rgb(11 30 45 / 0.28); font-weight: 700; font-size: 0.9rem; color: var(--muted); transition: background 0.3s, color 0.3s, box-shadow 0.3s; font-variant-numeric: tabular-nums; }
  .tl li.done .n, html:not(.js) .tl .n { background: var(--blue); color: #fff; box-shadow: none; }
  .tl li.on .n { background: var(--green); color: var(--ink); box-shadow: 0 0 0 6px rgb(127 190 65 / 0.25); }
  .tl h3 { font-size: clamp(1.3rem, 2vw, 1.7rem); line-height: 1.1; letter-spacing: -0.03em; padding-top: 0.1rem; }
  .tl p { margin: 0.5rem 0 0; color: var(--muted); }
  .steps-grid { display: grid; grid-template-columns: minmax(0, 0.8fr) minmax(0, 1.2fr); gap: clamp(2rem, 6vw, 6rem); align-items: start; }
  .steps-grid .stick { position: sticky; top: 7rem; }
  .steps-grid .stick p { color: var(--muted); max-width: 24rem; margin: 1.2rem 0 0; }
  @media (max-width: 860px) { .steps-grid { grid-template-columns: 1fr; } .steps-grid .stick { position: static; } .tl { padding-left: 3.2rem; } .tl .n { left: -3.2rem; } }

  .refs { columns: 3 15rem; column-gap: clamp(1.5rem, 4vw, 3.5rem); }
  .refs-k { font-family: var(--mono); font-size: 0.7rem; letter-spacing: 0.14em; text-transform: uppercase; color: var(--green-ink); margin: 2.2rem 0 0.8rem; }
  .refs-k:first-of-type { margin-top: 0; }
  .refs ul { list-style: none; margin: 0; padding: 0; }
  .refs li { break-inside: avoid; padding: 0.42rem 0; border-bottom: 1px solid var(--line); font-size: 0.98rem; }
  .refs-more summary { cursor: pointer; display: inline-flex; margin-top: 1.4rem; font-weight: 600; color: var(--blue); list-style: none; }
  .refs-more summary::-webkit-details-marker { display: none; }
  .refs-more summary::after { content: ' ↓'; } .refs-more[open] summary::after { content: ' ↑'; }
  .refs-more[open] summary .closed, .refs-more:not([open]) summary .opened { display: none; }
  .refs-note { color: var(--muted); font-size: 0.92rem; margin-top: 1.6rem; max-width: 46rem; }
  .s-head .refs-count { max-width: none; margin: 0; font-size: clamp(3rem, 6vw, 5.2rem); font-weight: 700; line-height: 0.85; letter-spacing: -0.06em; color: var(--blue); font-variant-numeric: tabular-nums; }

  .faq { border-top: 1px solid var(--text); }
  .faq details { border-bottom: 1px solid var(--line); }
  .faq summary { cursor: pointer; list-style: none; display: grid; grid-template-columns: minmax(0, 1fr) auto; gap: 1rem; align-items: baseline; padding: 1.35rem 0; font-size: clamp(1.15rem, 1.7vw, 1.45rem); font-weight: 600; letter-spacing: -0.02em; }
  .faq summary::-webkit-details-marker { display: none; }
  .faq summary::after { content: '+'; font-weight: 400; font-size: 1.6rem; line-height: 1; color: var(--blue); transition: transform 0.25s var(--ease); }
  .faq details[open] summary::after { transform: rotate(45deg); }
  .faq summary:hover { color: var(--blue); }
  .faq .a { padding: 0 0 1.5rem; color: var(--muted); max-width: 46rem; }
  .faq .a p { margin: 0; }

  .rel { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 1rem; }
  .rel a { display: flex; flex-direction: column; justify-content: space-between; gap: 2rem; min-height: 12rem; background: var(--paper-2); border-radius: 24px; padding: 1.6rem; text-decoration: none; transition: background 0.25s; }
  .rel a:hover, .rel a:focus-visible { background: #dcd7ca; }
  .rel .k { font-family: var(--mono); font-size: 0.68rem; letter-spacing: 0.12em; text-transform: uppercase; color: var(--green-ink); }
  .rel b { font-size: 1.35rem; line-height: 1.12; letter-spacing: -0.025em; color: var(--blue); }
  .rel b::after { content: ' →'; }
  @media (max-width: 860px) { .rel { grid-template-columns: 1fr; } .rel a { min-height: 0; } }

  /* pregled usluga: lijevo naslov skupine stoji, desno prolaze usluge */
  .grp { display: grid; grid-template-columns: minmax(0, 0.85fr) minmax(0, 1.15fr); gap: clamp(2rem, 6vw, 6rem); padding: clamp(3rem, 6vw, 5rem) 0; border-top: 1px solid var(--text); }
  .grp:first-child { border-top: 0; padding-top: 0; }
  .grp .stick { position: sticky; top: 7rem; align-self: start; }
  .grp .gn { font-family: var(--mono); font-size: 0.8rem; color: var(--green-ink); letter-spacing: 0.1em; }
  .grp h2 { font-size: clamp(2rem, 3.8vw, 3.4rem); line-height: 1; margin-top: 0.8rem; text-wrap: balance; }
  .grp .stick p { color: var(--muted); max-width: 26rem; margin: 1rem 0 0; }
  .svc-list { list-style: none; margin: 0; padding: 0; border-top: 1px solid var(--line); }
  .svc-list li { border-bottom: 1px solid var(--line); }
  .svc-list a, .svc-list .x { display: grid; grid-template-columns: minmax(0, 1fr) auto; gap: 0.3rem 1.5rem; padding: 1.5rem 0; text-decoration: none; }
  .svc-list b { font-size: clamp(1.3rem, 2.1vw, 1.8rem); line-height: 1.1; letter-spacing: -0.03em; }
  .svc-list a b { color: var(--blue); }
  .svc-list span { grid-column: 1; color: var(--muted); max-width: 34rem; }
  .svc-list .arr { grid-row: 1 / span 2; grid-column: 2; align-self: center; font-size: 1.5rem; color: var(--blue); transition: transform 0.25s var(--ease); }
  .svc-list a:hover b, .svc-list a:focus-visible b { text-decoration: underline; text-underline-offset: 5px; text-decoration-thickness: 2px; }
  .svc-list a:hover .arr { transform: translateX(6px); }
  .svc-list .tag { grid-row: 1 / span 2; grid-column: 2; align-self: center; font-family: var(--mono); font-size: 0.64rem; letter-spacing: 0.12em; text-transform: uppercase; color: var(--muted); box-shadow: inset 0 0 0 1px var(--line); border-radius: 4px; padding: 0.25rem 0.5rem; }
  .who-chips { display: flex; flex-wrap: wrap; gap: 0.5rem; margin: 2rem 0 0; padding: 0; list-style: none; }
  .who-chips a { display: inline-flex; gap: 0.45rem; padding: 0.7rem 1.05rem; border-radius: 999px; background: rgb(255 255 255 / 0.08); box-shadow: inset 0 0 0 1px rgb(255 255 255 / 0.16); text-decoration: none; font-weight: 600; font-size: 0.95rem; }
  .who-chips a:hover { background: rgb(255 255 255 / 0.16); }
  .who-chips span { color: var(--green); }
  @media (max-width: 860px) { .grp { grid-template-columns: 1fr; gap: 1.5rem; } .grp .stick { position: static; } }

  .contact .person { margin-top: 2rem; padding-top: 1.2rem; border-top: 1px solid rgb(255 255 255 / 0.2); }
  .contact .person b { display: block; font-size: 1.15rem; }
  .contact .person span { display: block; color: #d7e4ee; font-size: 0.95rem; }
  .contact .who-p + .who-p { margin-top: 1rem; }
  .ojn-wrap .stage.ojn { margin-bottom: 0; }
"""

# ---------- zajednički dijelovi ----------
def nav(active):
    cur = lambda k: ' aria-current="page"' if k == active else ''
    return f'''<header class="nav" aria-label="Glavna navigacija">
  <a class="brand" href="index.html" aria-label="Regionalna energetska agencija Sjever, početna"><svg aria-hidden="true"><use href="#rea-logo"/></svg></a>
  <div class="nav-right">
    <ul class="nav-links">
      <li><a href="index.html#za-koga">Za koga radimo</a></li>
      <li><a href="usluge.html"{cur('usluge')}>Usluge</a></li>
      <li><a href="{OJN}.html"{cur(OJN)}>Nabava energije</a></li>
      <li><a href="index.html#projekti">Projekti</a></li>
      <li><a href="index.html#novosti">Novosti</a></li>
      <li class="sep" aria-hidden="true"></li>
      <li><a href="https://rea-sjever.hr/o-nama/">O nama</a></li>
      <li><a href="#kontakt">Kontakt</a></li>
      <li><a href="https://rea-sjever.hr/en/home/" lang="en" hreflang="en">EN</a></li>
    </ul>
    <a class="pill pill--green" href="#kontakt">Pošaljite upit <span class="arr" aria-hidden="true">→</span></a>
    <button class="menu-btn" type="button" aria-expanded="false" aria-controls="menu">Izbornik</button>
  </div>
</header>
<div class="menu" id="menu" data-lenis-prevent role="dialog" aria-modal="true" aria-label="Izbornik">
  <div class="menu-top">
    <a class="pill pill--green menu-cta" href="#kontakt">Pošaljite upit <span class="arr" aria-hidden="true">→</span></a>
    <a class="menu-en" href="https://rea-sjever.hr/en/home/" lang="en" hreflang="en">EN</a>
    <button class="close" type="button">Zatvori</button>
  </div>
  <span class="grp">Za koga</span>
  <a href="index.html#za-gradove">Gradovi i općine</a>
  <a href="index.html#za-ustanove">Javne ustanove</a>
  <a href="index.html#za-gradane">Građani</a>
  <a href="index.html#za-poduzeca">Poduzeća</a>
  <span class="grp">Što nudimo</span>
  <a href="usluge.html"{cur('usluge')}>Usluge</a>
  <a href="{OJN}.html"{cur(OJN)}>Objedinjena nabava struje i plina</a>
  <a href="index.html#alati">Alati</a>
  <a href="index.html#projekti">Projekti</a>
  <a href="index.html#novosti">Novosti</a>
  <span class="grp">Agencija</span>
  <a href="https://rea-sjever.hr/o-nama/">O nama</a>
  <a href="#kontakt">Kontakt</a>
</div>'''

def contact(subject, heading_html, lead, persons=None, svc=None):
    mail = f'mailto:info@rea-sjever.hr?subject={e(subject).replace(" ", "%20")}'
    p = ''
    persons = [x for x in (persons or []) if x and x.get('ime')]
    if persons:
        blocks = []
        for x in persons:
            links = ''.join([f'<a href="mailto:{e(x["email"])}">{e(x["email"])}</a>' if x.get('email') else '',
                             f'<a href="tel:{e(re.sub(r"[^0-9+]", "", x["tel"]))}">{e(x["tel"])}</a>' if x.get('tel') else ''])
            blocks.append(f'<div class="who-p"><b>{e(x["ime"])}</b>{f"<span>{e(x.get(chr(117)+chr(108)+chr(111)+chr(103)+chr(97)))}</span>" if x.get("uloga") else ""}{links}</div>')
        p = f'<div class="person office"><h3>{"Voditelji usluge" if len(persons) > 1 else "Voditelj usluge"}</h3>{"".join(blocks)}</div>'
    if svc and svc.get('email'):
        p += f'<div class="person office"><h3>Uključivanje u nabavu</h3><a href="mailto:{e(svc["email"])}">{e(svc["email"])}</a>{f"<span>{e(svc.get(chr(110)+chr(97)+chr(112)+chr(111)+chr(109)+chr(101)+chr(110)+chr(97)))}</span>" if svc.get("napomena") else ""}</div>'
    return f'''  <section class="contact dark" id="kontakt" aria-labelledby="kontakt-h">
    <div class="wrap contact__grid">
      <div data-reveal>
        <p class="eyebrow">Kontakt</p>
        <h2 id="kontakt-h">{heading_html}</h2>
        <p class="lead">{e(lead)}</p>
        <a class="pill pill--green" href="{mail}">info@rea-sjever.hr <span class="arr" aria-hidden="true">→</span></a>
        {p}
      </div>
{CONTACT_OFFICES}    <div class="wordbox" aria-hidden="true"><span class="wordmark" data-fit>REA <span class="g">Sjever</span></span></div>
  </section>'''

FOOTER = between(SRC, '<footer>', '</footer>') + '</footer>'

JS_TL = r"""
  /* koraci: crta i čvorovi prate skrol (bez prikvačivanja) */
  document.querySelectorAll('[data-tl]').forEach((ol) => {
    const ink = ol.querySelector('.ink'), items = [...ol.querySelectorAll('li')];
    const set = (p) => {
      ink.style.setProperty('--p', p.toFixed(4));
      const r = ol.getBoundingClientRect(), y = r.top + p * r.height;
      items.forEach((li, i) => { const t = li.getBoundingClientRect().top + 16; li.classList.toggle('done', t < y - 8 && (i < items.length - 1 ? items[i + 1].getBoundingClientRect().top + 16 < y : p > 0.999)); li.classList.toggle('on', t <= y + 1 && !li.classList.contains('done')); });
    };
    if (reduced) { set(1); return; }
    let last = -1;
    subs.add(() => { const r = ol.getBoundingClientRect(); if (r.bottom < -100 || r.top > innerHeight + 100) return; const p = clamp((innerHeight * 0.62 - r.top) / Math.max(1, r.height - 32)); if (Math.abs(p - last) < 0.0005) return; last = p; set(p); });
  });
"""

def page(slug, title, desc, body, active, jsonld, extra_js=''):
    head = between(SRC, '<!DOCTYPE html>', '<style>')
    head = re.sub(r'<title>.*?</title>', f'<title>{e(title)}</title>', head)
    head = re.sub(r'<meta name="description" content="[^"]*" />', f'<meta name="description" content="{e(desc)}" />', head)
    head = re.sub(r'<meta property="og:title" content="[^"]*" />', f'<meta property="og:title" content="{e(title)}" />', head)
    head = re.sub(r'<meta property="og:description" content="[^"]*" />', f'<meta property="og:description" content="{e(desc)}" />', head)
    url = f'https://rea-sjever.hr/{slug}/'
    head = head.replace('<link rel="canonical" href="https://rea-sjever.hr/" />', f'<link rel="canonical" href="{url}" />').replace('<meta property="og:url" content="https://rea-sjever.hr/" />', f'<meta property="og:url" content="{url}" />')
    head = re.sub(r'<script type="application/ld\+json">.*?</script>', '<script type="application/ld+json">' + json.dumps(jsonld, ensure_ascii=False).replace('</', '<\\/') + '</script>', head, flags=re.S)
    head = head.replace('{{FAVICON}}', B.favicon)
    return f'''{head}<style>{CSS}{SUB_CSS}</style>
</head>
<body>
{B.symbol}
<a class="skip" href="#sadrzaj">Preskoči na sadržaj</a>
{nav(active)}
<main id="sadrzaj">
{body}
</main>
{FOOTER}
<script>{B.lenis_js}</script>
<script>
(() => {{{JS_COMMON}{JS_TL}{extra_js}
}})();
</script>
</body>
</html>
'''

def org():
    return {"@type": "GovernmentOrganization", "name": "Regionalna energetska agencija Sjever", "url": "https://rea-sjever.hr/"}

def crumbs(items):
    lis = ''.join(f'<li><a href="{h}">{e(t)}</a></li>' if h else f'<li aria-current="page">{e(t)}</li>' for t, h in items)
    return f'<nav class="crumbs" aria-label="Putanja"><ol>{lis}</ol></nav>'

def ld_crumbs(items, slug):
    return {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": t, "item": f'https://rea-sjever.hr/{u}'} for i, (t, u) in enumerate(items)]}

def short(slug):
    d = pages.get(slug, {})
    return d.get('naslov') or d.get('sluzbeni_naziv') or slug

# ---------- stranica usluge ----------
def service(d):
    slug = d['slug']; ime = d.get('sluzbeni_naziv') or d['naslov']
    hero_facts = ''
    if d.get('brojka') and d['brojka'].get('v'):
        hero_facts += f'<div class="big"><b>{e(d["brojka"]["v"])}</b><span>{e(d["brojka"].get("t"))}</span></div>'
    if d.get('meta'):
        hero_facts += '<dl>' + ''.join(f'<div><dt>{e(m["k"])}</dt><dd>{e(m["v"])}</dd></div>' for m in d['meta'] if m.get('v')) + '</dl>'
    parts = [f'''  <section class="sub-hero">
    <div class="wrap sub-hero__grid">
      <div>
        {crumbs([("Naslovnica", "index.html"), ("Usluge", "usluge.html"), (d["naslov"], None)])}
        <p class="eyebrow">{e(d.get("nadnaslov"))}</p>
        <h1>{e(d["naslov"])}</h1>
        <p class="lead">{e(d.get("lead"))}</p>
        <div class="cta"><a class="pill pill--green" href="#kontakt">Pošaljite upit <span class="arr" aria-hidden="true">→</span></a>{'<a class="pill pill--line" href="#pitanja">Česta pitanja</a>' if d.get("pitanja") else ''}</div>
      </div>
      {f'<aside class="facts" aria-label="Ukratko">{hero_facts}</aside>' if hero_facts else ''}
    </div>
  </section>''']
    z = d.get('zasto')
    if z and z.get('odlomci'):
        parts.append(f'''  <section class="s" aria-labelledby="zasto-h">
    <div class="wrap split">
      <div data-reveal><p class="eyebrow">{e(z.get("nadnaslov") or "Zašto")}</p><h2 id="zasto-h">{e(z["naslov"])}</h2></div>
      <div class="prose" data-reveal style="--i:1">{"".join(f"<p>{e(p)}</p>" for p in z["odlomci"])}</div>
    </div>
  </section>''')
    if slug == OJN:
        parts.append('  <div class="ojn-wrap">\n' + OJN_SECTION + '  </div>')
    db = d.get('dobivate')
    if db and db.get('stavke'):
        lis = ''.join(f'<li data-reveal style="--i:{min(i,3)}"><span class="n" aria-hidden="true">{i+1:02d}</span><h3>{e(s["t"])}</h3><p>{e(s.get("d"))}</p></li>' for i, s in enumerate(db['stavke']))
        parts.append(f'''  <section class="s" aria-labelledby="dobivate-h"{' style="padding-top:0"' if z and z.get('odlomci') and slug != OJN else ''}>
    <div class="wrap">
      <div class="s-head"><div data-reveal><p class="eyebrow">Što dobivate</p><h2 id="dobivate-h">{e(db["naslov"])}</h2></div>{f'<p data-reveal style="--i:1">{e(db.get("uvod"))}</p>' if db.get("uvod") else '<span></span>'}</div>
      <ol class="dl-rows">{lis}</ol>
    </div>
  </section>''')
    k = d.get('koraci')
    if k and k.get('stavke') and slug != OJN:
        lis = ''.join(f'<li><span class="n" aria-hidden="true">{i+1}</span><h3>{e(s["t"])}</h3><p>{e(s.get("d"))}</p></li>' for i, s in enumerate(k['stavke']))
        parts.append(f'''  <section class="s steps-sec" aria-labelledby="koraci-h">
    <div class="wrap steps-grid">
      <div class="stick" data-reveal><p class="eyebrow">Kako radimo</p><h2 id="koraci-h">{e(k["naslov"])}</h2>{f"<p>{e(k.get('uvod'))}</p>" if k.get('uvod') else ''}</div>
      <ol class="tl" data-tl aria-label="{e(k['naslov'])}"><span class="ink" aria-hidden="true"></span>{lis}</ol>
    </div>
  </section>''')
    r = d.get('reference')
    if r and r.get('skupine'):
        total = sum(len(g.get('stavke') or []) for g in r['skupine'])
        blocks = []
        for g in r['skupine']:
            st = g.get('stavke') or []
            if not st: continue
            vis, rest = (st, []) if total <= 48 else (st[:min(len(st), 30)], st[min(len(st), 30):])
            ul = '<ul>' + ''.join(f'<li>{e(x)}</li>' for x in vis) + '</ul>'
            more = ''
            if rest:
                more = f'<details class="refs-more"><summary><span class="closed">Prikaži još {len(rest)}</span><span class="opened">Sakrij</span></summary><div class="refs"><ul>' + ''.join(f'<li>{e(x)}</li>' for x in rest) + '</ul></div></details>'
            blocks.append(f'<p class="refs-k">{e(g.get("k"))} · {len(st)}</p><div class="refs">{ul}</div>{more}')
        parts.append(f'''  <section class="s" id="reference" aria-labelledby="ref-h"{' style="padding-top:0"' if not (k and k.get('stavke')) or slug == OJN else ''}>
    <div class="wrap">
      <div class="s-head"><div data-reveal><p class="eyebrow">Reference</p><h2 id="ref-h">{e(r["naslov"])}</h2></div><p data-reveal style="--i:1" class="refs-count" aria-label="{total} na popisu">{total}<span class="sr-only"> na popisu</span></p></div>
      <div data-reveal>{"".join(blocks)}</div>
      {f'<p class="refs-note">{e(r.get("napomena"))}</p>' if r.get('napomena') else ''}
    </div>
  </section>''')
    if d.get('pitanja'):
        qs = ''.join(f'<details><summary>{e(q["p"])}</summary><div class="a"><p>{e(q["o"])}</p></div></details>' for q in d['pitanja'])
        parts.append(f'''  <section class="s" id="pitanja" aria-labelledby="pitanja-h"{' style="padding-top:0"' if not (r and r.get('skupine')) and not (k and k.get('stavke') and slug != OJN) else ''}>
    <div class="wrap split">
      <div data-reveal><p class="eyebrow">Česta pitanja</p><h2 id="pitanja-h">Što nas najčešće pitaju.</h2></div>
      <div class="faq" data-reveal style="--i:1">{qs}</div>
    </div>
  </section>''')
    rel = [s for s in (d.get('povezano') or []) if s in pages and s != slug][:3]
    if rel:
        cards = ''.join(f'<a href="{s}.html" data-reveal style="--i:{i}"><span class="k">{e(pages[s].get("grupa"))}</span><b>{e(short(s))}</b></a>' for i, s in enumerate(rel))
        parts.append(f'''  <section class="s" aria-labelledby="rel-h" style="padding-top:0">
    <div class="wrap">
      <div class="s-head"><div data-reveal><p class="eyebrow">Povezane usluge</p><h2 id="rel-h">Često ide zajedno.</h2></div><a class="pill pill--line" href="usluge.html" data-reveal style="--i:1">Sve usluge <span class="arr" aria-hidden="true">→</span></a></div>
      <div class="rel">{cards}</div>
    </div>
  </section>''')
    parts.append(contact(f'Upit: {ime}', f'Pitanje o usluzi? <span class="g">Pišite nam</span>.', 'Upit prosljeđujemo osobi koja vodi uslugu. Javit ćemo vam se s prijedlogom sljedećeg koraka.', d.get('nositelji') or [d.get('nositelj')], d.get('kontakt_usluge')))
    desc = d.get('lead') or ''
    if len(desc) > 158: desc = desc[:155].rsplit(' ', 1)[0] + '…'
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "Service", "name": ime, "description": d.get('lead'), "url": f'https://rea-sjever.hr/{slug}/', "provider": org(), "areaServed": {"@type": "Country", "name": "Hrvatska"}},
        ld_crumbs([("Naslovnica", ""), ("Usluge", "usluge/"), (d['naslov'], f'{slug}/')], slug)]}
    if d.get('pitanja'):
        ld['@graph'].append({"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q['p'], "acceptedAnswer": {"@type": "Answer", "text": q['o']}} for q in d['pitanja']]})
    return page(slug, f'{d["naslov"]} · REA Sjever', desc, '\n'.join(parts), slug, ld, JS_OJN if slug == OJN else '')

# ---------- pregled usluga ----------
def usluge(o):
    chips = ''.join(f'<li><a href="index.html#{e(z.get("sidro"))}">{e(z["naziv"])} <span aria-hidden="true">→</span></a></li>' for z in o.get('za_koga') or [])
    groups = []
    for g in o['grupe']:
        lis = []
        for s in g['usluge']:
            if s.get('slug') and s['slug'] in pages:
                lis.append(f'<li><a href="{s["slug"]}.html"><b>{e(s["naziv"])}</b><span>{e(s.get("opis"))}</span><i class="arr" aria-hidden="true">→</i></a></li>')
            else:
                lis.append(f'<li><div class="x"><b>{e(s["naziv"])}</b><span>{e(s.get("opis"))}</span><em class="tag">Na upit</em></div></li>')
        groups.append(f'''      <div class="grp" id="skupina-{e(g["n"])}">
        <div class="stick" data-reveal><span class="gn">{e(g["n"])}</span><h2>{e(g["naslov"])}</h2>{f"<p>{e(g.get('opis'))}</p>" if g.get('opis') else ''}</div>
        <ul class="svc-list" data-reveal style="--i:1">{"".join(lis)}</ul>
      </div>''')
    faq = ''
    if o.get('pitanja'):
        qs = ''.join(f'<details><summary>{e(q["p"])}</summary><div class="a"><p>{e(q["o"])}</p></div></details>' for q in o['pitanja'])
        faq = f'''  <section class="s" id="pitanja" aria-labelledby="pitanja-h" style="padding-top:0">
    <div class="wrap split">
      <div data-reveal><p class="eyebrow">Česta pitanja</p><h2 id="pitanja-h">Prije nego što nam se javite.</h2></div>
      <div class="faq" data-reveal style="--i:1">{qs}</div>
    </div>
  </section>'''
    body = f'''  <section class="sub-hero">
    <div class="wrap">
      {crumbs([("Naslovnica", "index.html"), ("Usluge", None)])}
      <p class="eyebrow">{e(o.get("nadnaslov"))}</p>
      <h1>{e(o["naslov"])}</h1>
      <p class="lead">{e(o.get("lead"))}</p>
      {f'<ul class="who-chips" aria-label="Za koga radimo">{chips}</ul>' if chips else ''}
    </div>
  </section>
  <section class="s" aria-label="Skupine usluga">
    <div class="wrap">
{chr(10).join(groups)}
    </div>
  </section>
{faq}
{contact("Upit o uslugama", 'Niste sigurni koja vam usluga treba? <span class="g">Pitajte nas</span>.', 'Opišite što vaša općina, grad ili ustanova planira. Predložit ćemo kako to zajedno pripremiti.')}'''
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "CollectionPage", "name": o['naslov'], "url": 'https://rea-sjever.hr/usluge/', "about": org()},
        ld_crumbs([("Naslovnica", ""), ("Usluge", "usluge/")], 'usluge')]}
    desc = o.get('lead') or ''
    if len(desc) > 158: desc = desc[:155].rsplit(' ', 1)[0] + '…'
    return page('usluge', 'Usluge · REA Sjever', desc, body, 'usluge', ld)

# ---------- naslovnica u paketu: poveznice na nove stranice ----------
home = (HERE / 'index.html').read_text(encoding='utf-8')
for s in pages:
    home = home.replace(f'https://rea-sjever.hr/{s}/', f'{s}.html')
if overview:
    home = home.replace('https://rea-sjever.hr/usluge/', 'usluge.html')
(OUT / 'index.html').write_text(home, encoding='utf-8')
if overview:
    (OUT / 'usluge.html').write_text(usluge(overview), encoding='utf-8')
for s, d in pages.items():
    (OUT / f'{s}.html').write_text(service(d), encoding='utf-8')

# ---------- oznaka koncepta (paket za interni pregled) ----------
SEARCH = ('Koncept nove web stranice Regionalne energetske agencije Sjever za interni pregled: naslovnica, pregled usluga i sedam stranica usluga. '
          'Posjetitelj skrola kroz kartu suradnje i animiranu shemu objedinjene nabave te otvara stranice usluga. '
          'Plava i zelena boja agencije, tamni uvod i svijetle sekcije. Redizajn institucionalne web stranice.')
BADGE = ('<p style="position:fixed;left:12px;bottom:12px;z-index:45;margin:0;padding:6px 10px;border-radius:999px;'
         'background:#041a2c;color:#cfe6b6;font:500 11px/1.2 ui-monospace,Menlo,Consolas,monospace;letter-spacing:.08em;'
         'text-transform:uppercase;box-shadow:0 4px 16px rgb(0 0 0/.25);pointer-events:none">Koncept · interni pregled</p>')
for f in OUT.glob('*.html'):
    t = f.read_text(encoding='utf-8')
    if 'claude:search' not in t:
        t = re.sub(r'(</title>)', r'\1\n<meta name="claude:search" content="' + e(SEARCH) + '" />\n<meta name="robots" content="noindex, nofollow" />', t, count=1)
        t = t.replace('<body>', '<body>\n' + BADGE, 1)
        f.write_text(t, encoding='utf-8')
for f in sorted(OUT.glob('*.html')):
    print(f.name, round(f.stat().st_size / 1024), 'kB')
