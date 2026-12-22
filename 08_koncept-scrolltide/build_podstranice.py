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

def e(s):       # tvrdi razmaci: „čl. 14.”, „NN 14/19”, „2021. – 2027.” ne lome se u dva reda
    s = H.escape(str(s or ''), quote=True)
    s = re.sub(r'\b(čl\.|st\.|t\.|NN) (?=\d)', '\\1\u00a0', s)
    return re.sub(r'(\d{4}\.) ?– ?(?=\d{4}\.)', '\\1\u00a0–\u00a0', s)
def nw(s):      # zadnja riječ i strelica ostaju zajedno
    h, _, z = e(s).rpartition(' ')
    return (h + ' ' if h else '') + f'<span class="nw">{z}</span>'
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
  .tl::before, .tl::after { content: ''; position: absolute; left: 15px; top: 16px; bottom: 16px; width: 2px; border-radius: 2px; }
  .tl::before { background: rgb(11 30 45 / 0.16); }
  .tl::after { background: var(--blue); transform-origin: top; transform: scaleY(var(--p, 1)); }
  .js .tl { --p: 0; }
  .tl li { position: relative; padding: 0 0 2.4rem; }
  .tl li:last-child { padding-bottom: 0; }
  .tl .n { position: absolute; z-index: 1; left: -4rem; top: 0; width: 32px; height: 32px; border-radius: 50%; display: grid; place-items: center; background: var(--paper-2); box-shadow: inset 0 0 0 2px rgb(11 30 45 / 0.28); font-weight: 700; font-size: 0.9rem; color: var(--muted); transition: background 0.3s, color 0.3s, box-shadow 0.3s; font-variant-numeric: tabular-nums; }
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
  .rel b .nw::after, .obt td.u a .nw::after { content: ' →'; } .nw { white-space: nowrap; }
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
    return f'''<header class="nav">
  <a class="brand" href="index.html" aria-label="Regionalna energetska agencija Sjever, početna"><svg aria-hidden="true"><use href="#rea-logo"/></svg></a>
  <div class="nav-right">
    <nav aria-label="Glavna navigacija"><ul class="nav-links">
      <li><a href="index.html#za-koga">Za koga radimo</a></li>
      <li><a href="usluge.html"{cur('usluge')}>Usluge</a></li>
      <li><a href="{OJN}.html"{cur(OJN)}>Nabava energije</a></li>
      <li><a href="projekti.html"{cur('projekti')}>Projekti</a></li>
      <li><a href="novosti.html"{cur('novosti')}>Novosti</a></li>
      <li class="sep" aria-hidden="true"></li>
      <li><a href="o-nama.html"{cur('o-nama')}>O nama</a></li>
      <li><a href="kontakt.html"{cur('kontakt')}>Kontakt</a></li>
      <li><a href="https://rea-sjever.hr/en/home/" lang="en" hreflang="en">EN</a></li>
    </ul></nav>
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
  <a href="gradovi-i-opcine.html"{cur('gradovi-i-opcine')}>Gradovi i općine</a>
  <a href="javne-ustanove.html"{cur('javne-ustanove')}>Javne ustanove</a>
  <a href="gradani.html"{cur('gradani')}>Građani</a>
  <a href="poduzeca.html"{cur('poduzeca')}>Poduzeća</a>
  <span class="grp">Što nudimo</span>
  <a href="usluge.html"{cur('usluge')}>Usluge</a>
  <a href="{OJN}.html"{cur(OJN)}>Objedinjena nabava struje i plina</a>
  <a href="pitai.html"{cur('pitai')}>PITAI · virtualni asistent općine</a>
  <a href="index.html#alati">Alati</a>
  <a href="projekti.html"{cur('projekti')}>Projekti</a>
  <a href="novosti.html"{cur('novosti')}>Novosti</a>
  <span class="grp">Agencija</span>
  <a href="o-nama.html"{cur('o-nama')}>O nama</a>
  <a href="tim.html"{cur('tim')}>Tim</a>
  <a href="kontakt.html"{cur('kontakt')}>Kontakt</a>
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
    const ink = ol, items = [...ol.querySelectorAll('li')];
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
    return f'''{head}<style>{CSS}{SUB_CSS}{MORE_CSS}{SCENE_CSS}</style>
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
(() => {{{JS_COMMON}{JS_TL}{scene_js(re.findall(r'data-scene="([^"]+)"', body))}{extra_js}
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

# ---------- scene: jedan vizualni trenutak po stranici (scene/<kljuc>.json + scene/<kljuc>.js) ----------
SC = HERE / 'scene'
def scene_html(key):
    jf, sf = SC / f'{key}.json', SC / f'{key}.js'
    if not (jf.exists() and sf.exists()): return ''
    d = json.loads(jf.read_text(encoding='utf-8'))
    steps = ''.join(f'<li data-n="{i+1}"><h3>{e(x["h"])}</h3><p>{e(x.get("p"))}</p></li>' for i, x in enumerate(d['steps']))
    return f'''  <section class="scene" data-scene="{e(key)}" aria-labelledby="sc-{e(key)}-h" style="--n:{len(d["steps"])}">
    <div class="scene__pin">
      <div class="wrap scene__grid">
        <div class="scene__copy">
          <p class="eyebrow">{e(d.get("eyebrow") or "Kako radi")}</p>
          <h2 id="sc-{e(key)}-h">{e(d["title"])}</h2>
          <ol class="scene__steps">{steps}</ol>
          {f'<p class="scene__note">{e(d["note"])}</p>' if d.get('note') else ''}
        </div>
        <div class="scene__art"><svg viewBox="{e(d["vb"])}" role="img" aria-label="{e(d.get("alt") or d["title"])}" data-scene-svg>{d["svg"]}</svg></div>
      </div>
    </div>
  </section>'''

def scene_js(keys):
    fns = []
    for k in keys:
        sf = SC / f'{k}.js'
        if sf.exists(): fns.append(f'SCENE[{json.dumps(k)}] = {sf.read_text(encoding="utf-8").strip().rstrip(";")};')
    if not fns: return ''
    return '''
  /* scene: crtež prati skrol; koraci teksta mijenjaju se po trećinama/četvrtinama */
  const SCENE = {}; const U = { clamp, lerp, range, ease, smooth };
''' + '\n'.join('  ' + f for f in fns) + '''
  document.querySelectorAll('[data-scene]').forEach((sec) => {
    const fn = SCENE[sec.dataset.scene]; if (!fn) return;
    const svg = sec.querySelector('[data-scene-svg]'), lis = [...sec.querySelectorAll('.scene__steps li')], n = lis.length;
    const set = (p) => { try { fn(p, svg, U); } catch (err) { console.error(err); } const i = Math.min(n - 1, Math.floor(p * n * 0.9999)); lis.forEach((li, j) => { li.classList.toggle('on', j === i); li.classList.toggle('done', j < i); }); };
    if (reduced) { set(1); lis.forEach((li) => li.classList.add('on')); return; }
    set(0); drive(sec, set);
  });
'''

SCENE_CSS = r"""
  /* ================= scena (vizualni trenutak) ================= */
  .scene { height: calc(var(--n, 3) * 85svh + 100svh); background: radial-gradient(120% 120% at 75% 40%, #0a2e4c 0%, var(--ink) 62%); color: var(--on-dark); }
  .scene__pin { position: sticky; top: 0; height: 100svh; overflow: hidden; display: flex; align-items: center; }
  .scene__grid { display: grid; grid-template-columns: minmax(0, 0.8fr) minmax(0, 1.2fr); gap: clamp(1.5rem, 5vw, 5rem); align-items: center; width: 100%; }
  .scene .eyebrow { color: var(--green); }
  .scene h2 { font-size: clamp(2rem, 3.6vw, 3.3rem); line-height: 1.02; text-wrap: balance; }
  .scene__steps { list-style: none; margin: clamp(1.4rem, 3vw, 2.2rem) 0 0; padding: 0; counter-reset: s; border-top: 1px solid var(--line-dark); }
  .scene__steps li { counter-increment: s; position: relative; padding: 0.9rem 0 0.9rem 2.6rem; border-bottom: 1px solid var(--line-dark); opacity: 0.38; transition: opacity 0.35s; }
  .scene__steps li::before { content: attr(data-n); position: absolute; left: 0; top: 0.95rem; width: 26px; height: 26px; border-radius: 50%; display: grid; place-items: center; font-size: 0.8rem; font-weight: 700; box-shadow: inset 0 0 0 1.5px rgb(238 242 245 / 0.4); color: var(--on-dark-2); transition: background 0.3s, color 0.3s, box-shadow 0.3s; }
  .scene__steps li.on, .scene__steps li.done { opacity: 1; }
  .scene__steps li.done::before { background: rgb(255 255 255 / 0.14); box-shadow: none; color: #fff; }
  .scene__steps li.on::before { background: var(--green); box-shadow: none; color: var(--ink); }
  .scene__steps h3 { font-size: 1.15rem; letter-spacing: -0.02em; line-height: 1.2; }
  .scene__steps p { margin: 0.3rem 0 0; color: var(--on-dark-2); font-size: 0.95rem; max-width: 30rem; display: none; }
  .scene__steps li.on p { display: block; }
  .scene__note { margin: 1rem 0 0; font-family: var(--mono); font-size: 0.64rem; letter-spacing: 0.12em; text-transform: uppercase; color: var(--on-dark-2); }
  .scene__art svg { width: 100%; height: auto; max-height: 78svh; overflow: visible; display: block; }
  .scene__art text { font-family: var(--font); }
  @media (max-width: 880px) {
    .scene__pin { align-items: flex-start; padding-top: 5rem; }
    .scene__grid { grid-template-columns: 1fr; gap: 1rem; }
    .scene__art { order: -1; }
    .scene__art svg { max-height: 40svh; }
    .scene h2 { font-size: 1.6rem; }
    .scene__steps { margin-top: 0.8rem; }
    .scene__steps li { display: none; padding-top: 0.7rem; padding-bottom: 0.7rem; }
    .scene__steps li.on { display: block; }
  }
  /* zajednička paleta za crteže u scenama (klase sc-*) */
  .scene svg .sc-k { font: 500 12px var(--mono); letter-spacing: 0.12em; text-transform: uppercase; fill: var(--on-dark-2); }
  .scene svg .sc-s { font: 500 13px var(--font); fill: var(--on-dark-2); }
  .scene svg .sc-t { font: 700 18px var(--font); fill: #fff; letter-spacing: -0.02em; }
  .scene svg .sc-big { font: 700 44px var(--font); fill: var(--green); letter-spacing: -0.04em; }
  .scene svg .sc-line { fill: none; stroke: rgb(238 242 245 / 0.35); stroke-width: 1.5; }
  .scene svg .sc-ground { fill: rgb(255 255 255 / 0.045); }
  .scene svg .sc-soil { fill: #0b2338; }
  .scene svg .sc-road { fill: rgb(255 255 255 / 0.06); }
  .scene svg .sc-lane { stroke: rgb(255 255 255 / 0.28); stroke-width: 2; stroke-dasharray: 18 14; }
  .scene svg .sc-wall { fill: #0f3a5e; stroke: #cfe6b6; stroke-width: 1.5; }
  .scene svg .sc-paper { fill: #eef2f5; }
  .scene svg .sc-dark { fill: #041a2c; }
  .scene svg .sc-blue { fill: var(--blue); }
  .scene svg .sc-green { fill: var(--green); }
  .scene svg .sc-green-s { fill: none; stroke: var(--green); stroke-width: 3; stroke-linecap: round; }
  .scene svg .sc-water { fill: #4ea3d9; }
  .scene svg .sc-water-s { fill: none; stroke: #4ea3d9; stroke-width: 4; stroke-linecap: round; }
  .scene svg .sc-muted { fill: rgb(255 255 255 / 0.12); }
  .scene svg .sc-river { fill: none; stroke: #4ea3d9; stroke-width: 6; stroke-linecap: round; opacity: 0.8; }
  .scene svg .sc-pin circle { fill: var(--green); stroke: var(--ink); stroke-width: 2; }
  .scene svg .sc-pin path { fill: var(--ink); }
  .scene svg .sc-pin { opacity: 0; }
  .scene svg .sc-post { fill: #0f3a5e; stroke: #cfe6b6; stroke-width: 1.5; }
  .scene svg .sc-screen, .scene svg .sc-holster { fill: #041a2c; }
  .scene svg .sc-pct { font: 600 15px var(--mono); fill: var(--green); }
  .scene svg .sc-bolt { fill: rgb(255 255 255 / 0.22); } .scene svg .sc-bolt.on { fill: var(--green); }
  .scene svg .sc-cable { fill: none; stroke: #d9dee3; stroke-width: 5; stroke-linecap: round; }
  .scene svg .sc-car { fill: #eef2f5; } .scene svg .sc-glass { fill: #0a2b46; }
  .scene svg .sc-wheel { fill: #041a2c; stroke: #a9bccb; stroke-width: 3; } .scene svg .sc-hub { fill: #a9bccb; }
  .scene svg .sc-port { fill: #041a2c; stroke: #a9bccb; stroke-width: 2; } .scene svg .sc-port.on { stroke: var(--green); fill: rgb(127 190 65 / 0.35); }
  .scene svg .sc-batt { fill: none; stroke: var(--blue); stroke-width: 2; } .scene svg .sc-fill { fill: var(--green); }
  .scene svg .sc-plug { fill: #d9dee3; } .scene svg .sc-prong { fill: #a9bccb; }
  .scene svg .rm-m { fill: rgb(255 255 255 / 0.05); stroke: rgb(238 242 245 / 0.3); stroke-width: 1; }
  .scene svg .rm-out { fill: none; stroke: rgb(238 242 245 / 0.7); stroke-width: 2; }
  .scene svg .rm-lbl { paint-order: stroke; stroke: var(--ink); stroke-width: 5px; stroke-linejoin: round; }
  .scene svg .pt-q { fill: rgb(255 255 255 / 0.12); } .scene svg .pt-a { fill: #0f3a5e; }
  .scene svg .pt-tx { font: 500 16px var(--font); fill: #eef2f5; }
  .scene svg .pt-src { font: 500 12.5px var(--font); fill: #cfe6b6; transition: fill 0.3s; }
  .scene svg .pt-dot { fill: #cfe6b6; }
  .scene svg .pt-b { opacity: 0; }
  .scene svg .pt-lang { fill: none; stroke: rgb(238 242 245 / 0.3); } .scene svg [data-lang].on .pt-lang { fill: var(--green); stroke: var(--green); } .scene svg [data-lang].on .pt-lt { fill: var(--ink); }
  html:not(.js) .scene svg .pt-b { opacity: 1; }
  html:not(.js) .scene, .rm .scene { height: auto; }
  html:not(.js) .scene__pin, .rm .scene__pin { position: relative; height: auto; padding-block: clamp(4rem, 8vw, 6rem); }
  html:not(.js) .scene__steps li, .rm .scene__steps li { display: block; opacity: 1; }
  html:not(.js) .scene__steps p, .rm .scene__steps p { display: block; }
"""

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
    else:
        sc = scene_html(slug)
        if sc: parts.append(sc)
    db = d.get('dobivate')
    if db and db.get('stavke'):
        lis = ''.join(f'<li data-reveal style="--i:{min(i,3)}"><span class="n" aria-hidden="true">{i+1:02d}</span><h3>{e(s["t"])}</h3><p>{e(s.get("d"))}</p></li>' for i, s in enumerate(db['stavke']))
        parts.append(f'''  <section class="s" aria-labelledby="dobivate-h"{' style="padding-top:0"' if z and z.get('odlomci') and slug != OJN and not scene_html(slug) else ''}>
    <div class="wrap">
      <div class="s-head"><div data-reveal><p class="eyebrow">{"Dokumenti" if db["naslov"].startswith("Što dobivate") else "Što dobivate"}</p><h2 id="dobivate-h">{e(db["naslov"])}</h2></div>{f'<p data-reveal style="--i:1">{e(db.get("uvod"))}</p>' if db.get("uvod") else '<span></span>'}</div>
      <ol class="dl-rows">{lis}</ol>
    </div>
  </section>''')
    k = d.get('koraci')
    if k and k.get('stavke') and slug != OJN:
        lis = ''.join(f'<li><span class="n" aria-hidden="true">{i+1}</span><h3>{e(s["t"])}</h3><p>{e(s.get("d"))}</p></li>' for i, s in enumerate(k['stavke']))
        parts.append(f'''  <section class="s steps-sec" aria-labelledby="koraci-h">
    <div class="wrap steps-grid">
      <div class="stick" data-reveal><p class="eyebrow">Kako radimo</p><h2 id="koraci-h">{e(k["naslov"])}</h2>{f"<p>{e(k.get('uvod'))}</p>" if k.get('uvod') else ''}</div>
      <ol class="tl" data-tl aria-label="{e(k['naslov'])}">{lis}</ol>
    </div>
  </section>''')
    r = d.get('reference')
    if r and r.get('skupine'):
        total = sum(len(g.get('stavke') or []) for g in r['skupine'])
        uniq = len({x for g in r['skupine'] for x in g.get('stavke') or []})      # isti naručitelj u dvije skupine (struja i plin) broji se jednom
        refs_u = 'gradova, općina i županija na popisu, od više od 230 naručitelja' if slug == OJN else 'na popisu'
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
      <div class="s-head"><div data-reveal><p class="eyebrow">Reference</p><h2 id="ref-h">{e(r["naslov"])}</h2></div><p data-reveal style="--i:1" class="refs-count">{uniq}<span class="refs-u">{refs_u}</span></p></div>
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
    if d.get('poveznice'):
        links = ''.join(f'<a class="pill pill--line" href="{e(l["url"])}" rel="noopener">{e(l["naziv"])} <span class="arr" aria-hidden="true">↗</span></a>' for l in d['poveznice'])
        parts.append(f'  <section class="s" style="padding-top:0" aria-label="Poveznice"><div class="wrap"><div class="links-row" data-reveal>{links}</div></div></section>')
    rel = [s for s in (d.get('povezano') or []) if s in pages and s != slug][:3]
    if rel:
        cards = ''.join(f'<a href="{s}.html" data-reveal style="--i:{i}"><span class="k">{e(pages[s].get("grupa"))}</span><b>{nw(short(s))}</b></a>' for i, s in enumerate(rel))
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
    return page(slug, f'{d["naslov"]} · Usluge · REA Sjever', desc, '\n'.join(parts), slug, ld, JS_OJN if slug == OJN else '')

# ---------- pregled usluga ----------
def usluge(o):
    chips = ''.join(f'<li><a href="index.html#{e(z.get("sidro"))}">{e(z["naziv"])} <span aria-hidden="true">→</span></a></li>' for z in o.get('za_koga') or [])
    groups = []
    for g in o['grupe']:
        lis = []
        for s in g['usluge']:
            if 'PITAI' in s.get('naziv', '') and pitai_d:
                lis.append(f'<li><a href="pitai.html"><b>{e(s["naziv"])}</b><span>{e(s.get("opis"))}</span><i class="arr" aria-hidden="true">→</i></a></li>')
            elif s.get('slug') and s['slug'] in pages:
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
        ld_crumbs([("Naslovnica", ""), ("Usluge", "usluge/")], 'usluge')] + ([{"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q['p'], "acceptedAnswer": {"@type": "Answer", "text": q['o']}} for q in o['pitanja']]}] if o.get('pitanja') else [])}
    desc = o.get('lead') or ''
    if len(desc) > 158: desc = desc[:155].rsplit(' ', 1)[0] + '…'
    return page('usluge', 'Usluge · REA Sjever', desc, body, 'usluge', ld)

# ---------- ostale stranice (A2: publike, projekti, novosti, o nama, tim, kontakt) ----------
def load(name):
    p = SAD / f'{name}.json'
    return json.loads(p.read_text(encoding='utf-8')) if p.exists() else None
PUBLIKE = ['gradovi-i-opcine', 'javne-ustanove', 'gradani', 'poduzeca']
publike = {s: load(s) for s in PUBLIKE if load(s)}
PROJ = ['cross-ev', 'redesign', 'e-water', 'indigenum', 'geobuilding', 'baunow', 'i-proder', 'our-cee', 'procuramed', 'ruralmed-mobility']
projekti_d = load('projekti')
projekt_d = {s: load(f'projekt-{s}') for s in PROJ if load(f'projekt-{s}')}
novosti_d, onama_d, tim_d, kontakt_d = load('novosti'), load('o-nama'), load('tim'), load('kontakt')

def href(x):
    if not x: return '#'
    if x.startswith(('http', '#', 'mailto:', 'tel:')): return x
    x = x.strip('/')
    return f'{x}.html' if not x.endswith('.html') else x

def desc_of(t):
    t = t or ''
    return t if len(t) <= 158 else t[:155].rsplit(' ', 1)[0] + '…'

def hero(cr, d, facts='', cta=True, faq=False):
    return f'''  <section class="sub-hero">
    <div class="wrap sub-hero__grid">
      <div>
        {crumbs(cr)}
        <p class="eyebrow">{e(d.get("nadnaslov"))}</p>
        <h1>{e(d["naslov"])}</h1>
        <p class="lead">{e(d.get("lead"))}</p>
        {('<div class="cta"><a class="pill pill--green" href="#kontakt">Pošaljite upit <span class="arr" aria-hidden="true">→</span></a>' + ('<a class="pill pill--line" href="#pitanja">Česta pitanja</a>' if faq else '') + '</div>') if cta else ''}
      </div>
      {f'<aside class="facts" aria-label="Ukratko">{facts}</aside>' if facts else ''}
    </div>
  </section>'''

def stat_facts(brojke):
    brojke = [b for b in (brojke or []) if b.get('v')]
    if not brojke: return ''
    first, rest = brojke[0], brojke[1:]
    h = f'<div class="big"><b>{e(first["v"])}</b><span>{e(first.get("t"))}</span></div>'
    if rest: h += '<div class="minis">' + ''.join(f'<div><b>{e(b["v"])}</b><span>{e(b.get("t"))}</span></div>' for b in rest) + '</div>'
    return h

def faq_sec(qs, title='Što nas najčešće pitaju.', top0=True):
    if not qs: return ''
    items = ''.join(f'<details><summary>{e(q["p"])}</summary><div class="a"><p>{e(q["o"])}</p></div></details>' for q in qs)
    return f'''  <section class="s" id="pitanja" aria-labelledby="pitanja-h"{' style="padding-top:0"' if top0 else ''}>
    <div class="wrap split">
      <div data-reveal><p class="eyebrow">Česta pitanja</p><h2 id="pitanja-h">{e(title)}</h2></div>
      <div class="faq" data-reveal style="--i:1">{items}</div>
    </div>
  </section>'''

def rel_sec(slugs, title='Usluge za vas.', eyebrow='Povezane usluge'):
    rel = [s for s in (slugs or []) if s in pages]
    if not rel: return ''
    cards = ''.join(f'<a href="{s}.html" data-reveal style="--i:{i % 3}"><span class="k">{e(pages[s].get("grupa"))}</span><b>{nw(short(s))}</b></a>' for i, s in enumerate(rel))
    return f'''  <section class="s" aria-labelledby="rel-h" style="padding-top:0">
    <div class="wrap">
      <div class="s-head"><div data-reveal><p class="eyebrow">{e(eyebrow)}</p><h2 id="rel-h">{e(title)}</h2></div><a class="pill pill--line" href="usluge.html" data-reveal style="--i:1">Sve usluge <span class="arr" aria-hidden="true">→</span></a></div>
      <div class="rel">{cards}</div>
    </div>
  </section>'''

def ld_page(name, url_slug, cr, typ='WebPage', faqs=None):
    g = [{"@type": typ, "name": name, "url": f'https://rea-sjever.hr/{url_slug}/', "about": org()}, ld_crumbs(cr, url_slug)]
    if faqs: g.append({"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q['p'], "acceptedAnswer": {"@type": "Answer", "text": q['o']}} for q in faqs]})
    return {"@context": "https://schema.org", "@graph": g}

def publika(d):
    s = d['slug']
    cr = [("Naslovnica", "index.html"), ("Za koga radimo", "index.html#za-koga"), (d['naslov'], None)]
    first = ('#obveze', 'Zakonske obveze') if (d.get('obveze') or {}).get('redovi') else ('#zadaci', 'Česti zadaci')
    h = hero(cr, d, stat_facts(d.get('brojke')), cta=False)
    h = h.replace('<p class="lead">' + e(d.get('lead')) + '</p>', '<p class="lead">' + e(d.get('lead')) + f'</p>\n        <div class="cta"><a class="pill pill--green" href="{first[0]}">{first[1]} <span class="arr" aria-hidden="true">↓</span></a><a class="pill pill--line" href="#kontakt">Pošaljite upit</a></div>', 1)
    parts = [h]
    ob = d.get('obveze')
    if ob and ob.get('redovi'):
        rows = ''
        for r in ob['redovi']:
            us = f'<a href="{r["usluga"]}.html">{nw(short(r["usluga"]))}</a>' if r.get('usluga') in pages else '—'
            rows += f'<tr><td data-l="Dokument"><b>{e(r["dokument"])}</b></td><td data-l="Tko mora">{e(r.get("tko"))}</td><td data-l="Učestalost">{e(r.get("ucestalost"))}</td><td data-l="Propis">{e(r.get("propis"))}</td><td class="u" data-l="Naša usluga">{us}</td></tr>'
        parts.append(f'''  <section class="s steps-sec" id="obveze" aria-labelledby="ob-h">
    <div class="wrap">
      <div class="s-head"><div data-reveal><p class="eyebrow">Zakonske obveze</p><h2 id="ob-h">{e(ob["naslov"])}</h2></div>{f'<p data-reveal style="--i:1">{e(ob.get("uvod"))}</p>' if ob.get('uvod') else '<span></span>'}</div>
      <div class="scroll-x" data-reveal><table class="ptable obt"><thead><tr><th scope="col">Dokument</th><th scope="col">Tko mora</th><th scope="col">Učestalost</th><th scope="col">Propis</th><th scope="col">Naša usluga</th></tr></thead><tbody>{rows}</tbody></table></div>
      {f'<p class="refs-note">{e(ob.get("napomena"))}</p>' if ob.get('napomena') else ''}
    </div>
  </section>''')
    if d.get('zadaci'):
        cards = ''
        for i, z in enumerate(d['zadaci']):
            tag = f'<em class="tag">{e(z["oznaka"])}</em>' if z.get('oznaka') else ''
            ext = ' rel="noopener"' if href(z.get('poveznica')).startswith('http') else ''
            cards += f'<li data-reveal style="--i:{i % 3}"><a href="{e(href(z.get("poveznica")))}"{ext}>{tag}<b>{e(z["naslov"])}</b><span>{e(z.get("opis"))}</span><i class="arr" aria-hidden="true">→</i></a></li>'
        parts.append(f'''  <section class="s" id="zadaci" aria-labelledby="zad-h">
    <div class="wrap">
      <div class="s-head"><div data-reveal><p class="eyebrow">Česti zadaci</p><h2 id="zad-h">S čime vam najčešće pomažemo.</h2></div><span></span></div>
      <ul class="tasks-grid">{cards}</ul>
    </div>
  </section>''')
    pr = d.get('primjer')
    if pr and pr.get('naslov'):
        parts.append(f'''  <section class="s band dark" aria-labelledby="pr-h">
    <div class="wrap split">
      <div data-reveal><p class="eyebrow">Iz prakse</p><h2 id="pr-h">{e(pr["naslov"])}</h2></div>
      <div data-reveal style="--i:1"><p class="band-p">{e(pr.get("tekst"))}</p>{f'<a class="pill pill--green" href="{e(href(pr["poveznica"]))}">{"Pročitajte vijest" if "/vijesti/" in pr["poveznica"] else "O klimatskom potvrđivanju" if pr["poveznica"].startswith("klimatsko") else "O usluzi SECAP" if "secap" in pr["poveznica"] else "Više"} <span class="arr" aria-hidden="true">→</span></a>' if pr.get('poveznica') else ''}</div>
    </div>
  </section>''')
    ubs = d.get('usluge_bez_stranice') or []
    for gi, gid in enumerate(dict.fromkeys(u['id'] for u in ubs)):
        items = [u for u in ubs if u['id'] == gid]
        lis = ''
        for u in items:
            if 'PITAI' in u['naziv'] and pitai_d:
                lis += f'<li><a href="pitai.html"><b>{e(u["naziv"])}</b><span>{e(u.get("opis"))}</span><i class="arr" aria-hidden="true">→</i></a></li>'
            elif u.get('poveznica'):
                lis += f'<li><a href="{e(href(u["poveznica"]))}" rel="noopener"><b>{e(u["naziv"])}</b><span>{e(u.get("opis"))}</span><i class="arr" aria-hidden="true">↗</i></a></li>'
            else:
                lis += f'<li><div class="x"><b>{e(u["naziv"])}</b><span>{e(u.get("opis"))}</span><em class="tag">Na upit</em></div></li>'
        parts.append(f'''  <section class="s" id="{e(gid)}" aria-labelledby="{e(gid)}-h"{' style="padding-top:0"' if gi else ''}>
    <div class="wrap split">
      <div data-reveal><p class="eyebrow">Još nudimo</p><h2 id="{e(gid)}-h">{e(items[0].get("grupa"))}</h2></div>
      <ul class="svc-list" data-reveal style="--i:1">{lis}</ul>
    </div>
  </section>''')
    if d.get('alati'):
        lis = ''.join(f'<li><b><a href="{e(a["url"])}" rel="noopener">{e(a["naziv"])}</a></b><span>{e(a.get("opis"))}</span></li>' for a in d['alati'])
        parts.append(f'''  <section class="s" aria-labelledby="al-h">
    <div class="wrap split">
      <div data-reveal><p class="eyebrow">Alati</p><h2 id="al-h">Isprobajte sami.</h2></div>
      <ul class="toollist" data-reveal style="--i:1">{lis}</ul>
    </div>
  </section>''')
    parts.append(rel_sec(d.get('usluge')))
    parts.append(faq_sec(d.get('pitanja')))
    k = d.get('kontakt') or {}
    svc = {'email': k['email_ojn'], 'napomena': k.get('napomena')} if k.get('email_ojn') else None
    parts.append(contact(f'Upit: {d["naslov"]}', 'Recite nam što <span class="g">planirate</span>.', 'Upit prosljeđujemo osobi koja vodi uslugu. Javit ćemo vam se s prijedlogom sljedećeg koraka.', [d.get('nositelj')], svc))
    return page(s, f'{d["naslov"]} · REA Sjever', desc_of(d.get('lead')), '\n'.join(p for p in parts if p), s,
                ld_page(d['naslov'], s, [("Naslovnica", ""), (d['naslov'], f'{s}/')], faqs=d.get('pitanja')))

def projekti(d):
    cr = [("Naslovnica", "index.html"), ("Projekti", None)]
    parts = [hero(cr, d, stat_facts(d.get('brojke')), cta=False)]
    def ptab(lst):
        rows = ''
        for p in lst:
            name = f'<a href="projekt-{p["slug"]}.html">{e(p["naziv"])}</a>' if p.get('slug') in projekt_d else e(p['naziv'])
            role = p.get('uloga') or ''
            rows += f'<tr><td data-l="Projekt"><b>{name}</b><span>{e(p.get("sazetak") or p.get("puni_naziv"))}</span></td><td data-l="Program">{e(p.get("program"))}</td><td data-l="Trajanje">{e(p.get("trajanje"))}</td><td data-l="Uloga"><span class="role{" lead" if role.lower().startswith("vode") else ""}">{e(role)}</span></td></tr>'
        return f'<table class="ptable ptable--proj" data-reveal><thead><tr><th scope="col">Projekt</th><th scope="col">Program</th><th scope="col">Trajanje</th><th scope="col">Uloga REA Sjever</th></tr></thead><tbody>{rows}</tbody></table>'
    akt = d.get('aktualni') or []
    tij = [p for p in akt if (p.get('status') or 'U tijeku') != 'Završen']
    zav = [p for p in akt if p.get('status') == 'Završen']
    parts.append(f'''  <section class="s" id="aktualni" aria-labelledby="akt-h">
    <div class="wrap">
      <div class="s-head"><div data-reveal><p class="eyebrow">U provedbi</p><h2 id="akt-h">Projekti u tijeku</h2></div><p class="refs-count" data-reveal style="--i:1">{len(tij)}<span class="sr-only"> projekata</span></p></div>
      {ptab(tij)}
    </div>
  </section>''')
    if zav:
        parts.append(f'''  <section class="s" id="zavrseni" aria-labelledby="zav-h" style="padding-top:0">
    <div class="wrap">
      <div class="s-head"><div data-reveal><p class="eyebrow">Nedavno završeni</p><h2 id="zav-h">Završeni 2026.</h2></div><p data-reveal style="--i:1">{e(d.get("aktualni_napomena") or "")}</p></div>
      {ptab(zav)}
    </div>
  </section>''')
    prov = d.get('provedeni') or []
    if prov:
        lis = ''
        for p in prov:
            meta = ' · '.join(x for x in [p.get('program'), p.get('razdoblje')] if x)
            nm = f'<a href="{e(p["url"])}" rel="noopener">{e(p["naziv"])}</a>' if p.get('url') else e(p['naziv'])
            lis += f'<li><b>{nm}</b>{f"<span>{e(meta)}</span>" if meta else ""}{f"<span>{e(p.get(chr(115)+chr(97)+chr(122)+chr(101)+chr(116)+chr(97)+chr(107)))}</span>" if p.get("sazetak") else ""}</li>'
        parts.append(f'''  <section class="s" id="provedeni" aria-labelledby="prov-h" style="padding-top:0">
    <div class="wrap">
      <div class="s-head"><div data-reveal><p class="eyebrow">Arhiva</p><h2 id="prov-h">Provedeni projekti</h2></div><p class="refs-count" data-reveal style="--i:1">{len(prov)}<span class="sr-only"> projekata</span></p></div>
      <ul class="plist plist--2" data-reveal>{lis}</ul>
    </div>
  </section>''')
    parts.append(contact('Projektna suradnja', 'Tražite partnera za <span class="g">projekt</span>?', 'Pišite nam kratko o ideji i programu. Javit ćemo se s prijedlogom.'))
    return page('projekti', 'Projekti · REA Sjever', desc_of(d.get('lead')), '\n'.join(parts), 'projekti',
                ld_page(d['naslov'], 'projekti', [("Naslovnica", ""), ("Projekti", 'projekti/')], 'CollectionPage'))

# gdje je projekt sada: crta iz polja „Trajanje”, točke su datirane vijesti s iste stranice; „danas” je dan izrade koncepta
import datetime as _dt
DANAS = _dt.date(2026, 12, 22)
MJ_N = {m: i + 1 for i, m in enumerate(['siječanj', 'veljača', 'ožujak', 'travanj', 'svibanj', 'lipanj', 'srpanj', 'kolovoz', 'rujan', 'listopad', 'studeni', 'prosinac'])}
VIJEST = re.compile(r'\s*\(vijest (\d+)\. (\d+)\. (\d{4})\.\)')
def mjeseci(n): return f'{n} mjesec' if n % 10 == 1 and n % 100 != 11 else f'{n} mjeseca' if n % 10 in (2, 3, 4) and n % 100 not in (12, 13, 14) else f'{n} mjeseci'
def tline(d):
    v = next((m['v'] for m in d.get('meta') or [] if m.get('k') == 'Trajanje'), '')
    m = re.fullmatch(r'(\w+) (\d{4})\. – (\w+) (\d{4})\.', v)
    if not m: return ''
    a = _dt.date(int(m[2]), MJ_N[m[1]], 1); zy, zm = int(m[4]), MJ_N[m[3]]
    z = _dt.date(zy + (zm == 12), zm % 12 + 1, 1) - _dt.timedelta(days=1)
    # „dogadaj” je dan događaja prema tekstu vijesti; gdje ga vijest ne navodi, točka je dan objave i tako je i označena
    def kad(l, x):
        if l.get('dogadaj'): t = _dt.date.fromisoformat(l['dogadaj']); return t, l.get('dogadaj_tekst') or f'{t.day}. {t.month}. {t.year}.'
        t = _dt.date(int(x[3]), int(x[2]), int(x[1])); return t, f'objavljeno {t.day}. {t.month}. {t.year}.'
    ev = sorted((*kad(l, x), VIJEST.sub('', l['naziv']), l['url']) for l in d.get('poveznice') or [] for x in [VIJEST.search(l['naziv'])] if x)
    end = max([z] + [x[0] for x in ev]); pos = lambda t: (t - a).days / (end - a).days * 100
    n = (z.year - a.year) * 12 + z.month - a.month + 1; done = (DANAS.year - a.year) * 12 + DANAS.month - a.month + 1; run = a <= DANAS <= z
    txt = f'Prošlo je <b>{done} od {mjeseci(n)}</b>.' if run and done < n else f'<b>Zadnji od {mjeseci(n)}</b> provedbe.' if run else f'<b>Završen.</b> Trajao je {mjeseci(n)}.'
    bar = f'<i style="left:0;width:{pos(z):.2f}%"></i><i class="done" style="left:0;width:{pos(min(DANAS, z)):.2f}%"></i>'
    if end > z: bar += f'<i class="after" style="left:{pos(z):.2f}%;width:{100 - pos(z):.2f}%"></i>'
    bar += ''.join(f'<u style="left:{pos(t):.2f}%"></u>' for t, *_ in ev)
    near = run and pos(DANAS) > 86
    bar += f'<span style="left:0">{e(m[1])} {m[2]}.</span>' + (f'<span class="r" style="left:{pos(z):.2f}%">{e(m[3])} {m[4]}.</span>' if not near else '')
    if run: bar += f'<u class="now" style="left:{pos(DANAS):.2f}%"></u><span class="{"r" if near else "c"}" style="left:{100 if near else pos(DANAS):.2f}%{";color:var(--green);font-weight:600" if near else ""}">{f"danas · kraj: {e(m[3])} {m[4]}." if near else "danas"}</span>'
    lis = ''.join(f'<li><time datetime="{t.isoformat()}">{e(kd)}</time><a href="{e(u)}" rel="noopener">{e(n_)}</a></li>' for t, kd, n_, u in ev)
    return f'''  <section class="tline dark" aria-labelledby="tl-h">
    <div class="wrap">
      <div class="top"><h2 id="tl-h">Gdje je projekt sada</h2><p>{txt}</p></div>
      <div class="bar" aria-hidden="true">{bar}</div>
      {f'<ol aria-label="Vijesti o projektu, od starije prema novijoj">{lis}</ol>' if lis else ''}
    </div>
  </section>'''

def projekt(d):
    s = d['slug']
    cr = [("Naslovnica", "index.html"), ("Projekti", "projekti.html"), (d['naziv'], None)]
    facts = '<dl>' + ''.join(f'<div><dt>{e(m["k"])}</dt><dd>{e(m["v"])}</dd></div>' for m in (d.get('meta') or []) if m.get('v')) + '</dl>' if d.get('meta') else ''
    hd = dict(d); hd['naslov'] = d['naziv']
    if d.get('puni_naziv') and not d.get('lead'): hd['lead'] = d['puni_naziv']
    parts = [hero(cr, hd, facts, cta=False)]
    tl = tline(d)
    if tl: parts.append(tl)
    sc = scene_html(f'projekt-{s}')
    if sc: parts.append(sc)
    c = d.get('cilj')
    if c and c.get('odlomci'):
        parts.append(f'''  <section class="s" aria-labelledby="cilj-h">
    <div class="wrap split">
      <div data-reveal><p class="eyebrow">{"Zašto" if (c.get("naslov") or "").startswith("Cilj") else "Cilj projekta"}</p><h2 id="cilj-h">{e(c.get("naslov"))}</h2></div>
      <div class="prose" data-reveal style="--i:1">{"".join(f"<p>{e(p)}</p>" for p in c["odlomci"])}</div>
    </div>
  </section>''')
    a = d.get('aktivnosti')
    if a and a.get('stavke'):
        lis = ''.join(f'<li data-reveal style="--i:{min(i,3)}"><span class="n" aria-hidden="true">{i+1:02d}</span><h3>{e(x["t"])}</h3><p>{e(x.get("d"))}</p></li>' for i, x in enumerate(a['stavke']))
        parts.append(f'''  <section class="s" aria-labelledby="akt-h" style="padding-top:0">
    <div class="wrap">
      <div class="s-head"><div data-reveal><p class="eyebrow">Što radimo</p><h2 id="akt-h">{e(a.get("naslov"))}</h2></div><span></span></div>
      <ol class="dl-rows">{lis}</ol>
    </div>
  </section>''')
    if d.get('rezultati'):
        lis = ''.join(f'<li>{e(x)}</li>' for x in d['rezultati'])
        parts.append(f'''  <section class="s steps-sec" aria-labelledby="rez-h">
    <div class="wrap split">
      <div data-reveal><p class="eyebrow">Rezultati</p><h2 id="rez-h">{"Što je dosad napravljeno." if any(m.get("k") == "Status" and m.get("v") == "U tijeku" for m in d.get("meta") or []) else "Što ostaje nakon projekta."}</h2></div>
      <ul class="checks" data-reveal style="--i:1">{lis}</ul>
    </div>
  </section>''')
    if d.get('partneri'):
        lis = ''.join(f'<li><b>{e(p["naziv"])}</b>{f"<span>{e(p.get(chr(100)+chr(114)+chr(122)+chr(97)+chr(118)+chr(97)))}</span>" if p.get("drzava") else ""}</li>' for p in d['partneri'])
        parts.append(f'''  <section class="s" aria-labelledby="par-h">
    <div class="wrap">
      <div class="s-head"><div data-reveal><p class="eyebrow">Partneri</p><h2 id="par-h">S kim radimo.</h2></div><p class="refs-count" data-reveal style="--i:1">{len(d["partneri"])}<span class="sr-only"> partnera</span></p></div>
      <ul class="plist cols" data-reveal>{lis}</ul>
    </div>
  </section>''')
    ost = [l for l in d.get('poveznice') or [] if not (tl and VIJEST.search(l['naziv']))]      # datirane vijesti već su na vremenskoj crti
    if ost:
        links = ''.join(f'<a class="pill pill--line" href="{e(l["url"])}" rel="noopener">{e(l["naziv"])} <span class="arr" aria-hidden="true">↗</span></a>' for l in ost)
        parts.append(f'  <section class="s" style="padding-top:0"><div class="wrap"><div class="links-row" data-reveal>{links}</div></div></section>')
    others = [x for x in PROJ if x in projekt_d and x != s][:3]
    if others:
        cards = ''.join(f'<a href="projekt-{x}.html" data-reveal style="--i:{i}"><span class="k">{e((projekt_d[x].get("meta") or [{}])[0].get("v", "Projekt"))}</span><b>{nw(projekt_d[x]["naziv"])}</b></a>' for i, x in enumerate(others))
        parts.append(f'''  <section class="s" aria-labelledby="dr-h" style="padding-top:0">
    <div class="wrap">
      <div class="s-head"><div data-reveal><p class="eyebrow">Drugi projekti</p><h2 id="dr-h">Projekti u provedbi.</h2></div><a class="pill pill--line" href="projekti.html" data-reveal style="--i:1">Svi projekti <span class="arr" aria-hidden="true">→</span></a></div>
      <div class="rel">{cards}</div>
    </div>
  </section>''')
    parts.append(contact(f'Projekt {d["naziv"]}', f'Pitanje o projektu <span class="g">{e(d["naziv"])}</span>?', 'Pišite nam. Upit prosljeđujemo voditelju projekta.'))
    return page(f'projekti/aktualni-projekti/{s}', f'{d["naziv"]} · Projekti · REA Sjever', desc_of(d.get('lead') or d.get('puni_naziv')), '\n'.join(parts), 'projekti',
                ld_page(d['naziv'], f'projekti/aktualni-projekti/{s}', [("Naslovnica", ""), ("Projekti", 'projekti/'), (d['naziv'], f'projekti/aktualni-projekti/{s}/')]))

MJ = ['siječnja', 'veljače', 'ožujka', 'travnja', 'svibnja', 'lipnja', 'srpnja', 'kolovoza', 'rujna', 'listopada', 'studenoga', 'prosinca']
def hr_date(iso):
    try:
        y, m, dd = iso.split('-'); return f'{int(dd)}. {int(m)}. {y}.'
    except Exception: return iso or ''

def novosti(d):
    cr = [("Naslovnica", "index.html"), ("Novosti", None)]
    cards = ''.join(f'<a href="{e(n["url"])}" rel="noopener" data-reveal style="--i:{i % 3}"><time datetime="{e(n.get("datum"))}">{e(hr_date(n.get("datum")))}{f" · {e(n.get(chr(111)+chr(122)+chr(110)+chr(97)+chr(107)+chr(97)))}" if n.get("oznaka") else ""}</time><h3>{e(n["naslov"])}</h3><p>{e(n.get("sazetak"))}</p><span class="ext">Pročitajte na rea-sjever.hr ↗</span></a>' for i, n in enumerate(d.get('stavke') or []))
    body = hero(cr, d, cta=False) + f'''
  <section class="s" aria-labelledby="nv-h">
    <div class="wrap">
      <h2 class="sr-only" id="nv-h">Najnovije vijesti</h2>
      <div class="news news--all">{cards}</div>
      <p class="refs-note">U konceptu vijesti vode na izvorne članke na sadašnjoj stranici.</p>
    </div>
  </section>
''' + contact('Upit', 'Imate <span class="g">pitanje</span>?', 'Pišite nam. Za medije: Nikola Terzić, nikola.terzic@rea-sjever.hr.')
    return page('novosti', 'Novosti · REA Sjever', desc_of(d.get('lead')), body, 'novosti',
                ld_page(d['naslov'], 'novosti', [("Naslovnica", ""), ("Novosti", 'novosti/')], 'CollectionPage'))

def onama(d):
    cr = [("Naslovnica", "index.html"), ("O nama", None)]
    parts = [hero(cr, d, stat_facts(d.get('brojke')), cta=False)]
    if d.get('odlomci'):
        parts.append(f'''  <section class="s" aria-labelledby="tko-h">
    <div class="wrap split">
      <div data-reveal><p class="eyebrow">Tko smo</p><h2 id="tko-h">Javna ustanova triju gradova.</h2></div>
      <div class="prose" data-reveal style="--i:1">{"".join(f"<p>{e(p)}</p>" for p in d["odlomci"])}</div>
    </div>
  </section>''')
    if d.get('vrijednosti'):
        lis = ''.join(f'<li>{e(v if isinstance(v, str) else v.get("t"))}</li>' for v in d['vrijednosti'])
        parts.append(f'  <section class="s" style="padding-top:0" aria-labelledby="vr-h"><div class="wrap"><div class="s-head"><div data-reveal><p class="eyebrow">Kako radimo</p><h2 id="vr-h">Naše vrijednosti</h2></div><span></span></div><ul class="vals" data-reveal>{lis}</ul></div></section>')
    cols = []
    if d.get('osnivaci'):
        cols.append('<div data-reveal><p class="refs-k">Osnivači</p><ul class="plist">' + ''.join(f'<li><b>{e(o if isinstance(o, str) else o.get("naziv"))}</b></li>' for o in d['osnivaci']) + '</ul></div>')
    if d.get('ravnatelj') and d['ravnatelj'].get('ime'):
        cols.append(f'<div data-reveal style="--i:1"><p class="refs-k">Ravnatelj</p><ul class="plist"><li><b>{e(d["ravnatelj"]["ime"])}</b><span>{e(d["ravnatelj"].get("uloga"))}</span></li></ul></div>')
    if d.get('upravno_vijece'):
        cols.append('<div data-reveal style="--i:2"><p class="refs-k">Upravno vijeće</p><ul class="plist">' + ''.join(f'<li><b>{e(u["ime"])}</b><span>{e(u.get("uloga"))}</span></li>' for u in d['upravno_vijece']) + '</ul></div>')
    if cols:
        parts.append(f'''  <section class="s steps-sec" aria-labelledby="up-h">
    <div class="wrap">
      <div class="s-head"><div data-reveal><p class="eyebrow">Upravljanje</p><h2 id="up-h">Osnivači i upravljanje</h2></div><a class="pill pill--line" href="tim.html" data-reveal style="--i:1">Naš tim <span class="arr" aria-hidden="true">→</span></a></div>
      <div class="cols3">{"".join(cols)}</div>
    </div>
  </section>''')
    if d.get('dokumenti'):
        lis = ''.join(f'<li><a href="{e(x["url"])}" rel="noopener"><b>{e(x["naziv"])}</b><i class="arr" aria-hidden="true">↗</i></a></li>' for x in d['dokumenti'])
        parts.append(f'''  <section class="s" aria-labelledby="dok-h">
    <div class="wrap split">
      <div data-reveal><p class="eyebrow">Dokumenti</p><h2 id="dok-h">Službeni dokumenti i informacije</h2></div>
      <ul class="svc-list" data-reveal style="--i:1">{lis}</ul>
    </div>
  </section>''')
    parts.append(contact('Upit', 'Recite nam što vaša općina ili grad <span class="g">planira</span>.', 'Predložit ćemo kako to zajedno pripremiti.'))
    return page('o-nama', 'O nama · REA Sjever', desc_of(d.get('lead')), '\n'.join(parts), 'o-nama',
                ld_page(d['naslov'], 'o-nama', [("Naslovnica", ""), ("O nama", 'o-nama/')], 'AboutPage'))

def initials(n):
    w = [x for x in re.split(r'\s+', n.strip()) if x]
    return (w[0][0] + (w[-1][0] if len(w) > 1 else '')).upper()

def tim(d):
    cr = [("Naslovnica", "index.html"), ("O nama", "o-nama.html"), ("Tim", None)]
    cards = ''
    for i, c in enumerate(d.get('clanovi') or []):
        links = ''.join([f'<a href="mailto:{e(c["email"])}">{e(c["email"])}</a>' if c.get('email') else '',
                         f'<a href="tel:{e(re.sub(r"[^0-9+]", "", c["tel"]))}">{e(c["tel"])}</a>' if c.get('tel') else ''])
        pod = f'<p class="pod">{e(", ".join(c["podrucja"]))}</p>' if c.get('podrucja') else ''
        cards += f'<li data-reveal style="--i:{i % 3}"><span class="av" aria-hidden="true">{e(initials(c["ime"]))}</span><b>{e(c["ime"])}</b><span class="ul">{e(c.get("uloga"))}</span>{pod}<div class="ct">{links}</div></li>'
    z = d.get('zaposljavanje') or {}
    body = hero(cr, d, cta=False) + f'''
  <section class="s" aria-label="Članovi tima">
    <div class="wrap">
      <ul class="people">{cards}</ul>
      <p class="refs-note">Ne vidite osobu za svoju temu (npr. objedinjena nabava ili pitanja građana)? Javite se na opći kontakt: <a href="tel:048289245">048 289 245</a>, <a href="mailto:info@rea-sjever.hr">info@rea-sjever.hr</a>. Upit prosljeđujemo osobi koja vodi temu.</p>
      <p class="refs-note">U konceptu su fotografije zamijenjene inicijalima.</p>
    </div>
  </section>
''' + (f'''  <section class="s band dark" aria-labelledby="zap-h">
    <div class="wrap split">
      <div data-reveal><p class="eyebrow">Zapošljavanje</p><h2 id="zap-h">Rad u REA Sjever</h2></div>
      <div data-reveal style="--i:1"><p class="band-p">{e(z.get("tekst"))}</p>{f'<a class="pill pill--green" href="{e(z["url"])}" rel="noopener">Otvoreni natječaji <span class="arr" aria-hidden="true">↗</span></a>' if z.get('url') else ''}</div>
    </div>
  </section>
''' if z.get('tekst') else '') + contact('Upit', 'Ne znate kome se <span class="g">javiti</span>?', 'Pišite na opću adresu. Upit prosljeđujemo osobi koja vodi uslugu.')
    return page('tim', 'Tim · REA Sjever', desc_of(d.get('lead')), body, 'o-nama',
                ld_page(d['naslov'], 'tim', [("Naslovnica", ""), ("O nama", 'o-nama/'), ("Tim", 'tim/')]))

OPCI_TEL = '048 289 245'          # teme bez imenovane osobe vode na opći kontakt
def kontakt(d):
    cr = [("Naslovnica", "index.html"), ("Kontakt", None)]
    offices = ''
    for i, u in enumerate(d.get('uredi') or []):
        tels = ''.join(f'<a href="tel:{e(re.sub(r"[^0-9+]", "", t))}">{e(t)}</a>' for t in (u.get('tel') or []))
        offices += f'<div class="office-card" data-reveal style="--i:{i}"><p class="refs-k">{e(u["naziv"])}</p><address>{"<br />".join(e(x) for x in (u.get("adresa") or []))}</address>{tels}{f"<a href={chr(34)}mailto:{e(u[chr(101)+chr(109)+chr(97)+chr(105)+chr(108)])}{chr(34)}>{e(u[chr(101)+chr(109)+chr(97)+chr(105)+chr(108)])}</a>" if u.get("email") else ""}{f"<p class={chr(34)}rv{chr(34)}>{e(u.get(chr(114)+chr(97)+chr(100)+chr(110)+chr(111)+chr(95)+chr(118)+chr(114)+chr(105)+chr(106)+chr(101)+chr(109)+chr(101)))}</p>" if u.get("radno_vrijeme") else ""}</div>'
    rows = ''
    for k in d.get('kontakti') or []:
        n = k.get('tel') or ('' if k.get('ime') else OPCI_TEL)
        tel = f'<td data-l="Telefon"><a href="tel:{re.sub("[^0-9+]", "", n)}">{e(n)}</a></td>' if n else '<td></td>'
        rows += f'<tr><td data-l="Za"><b>{e(k.get("za"))}</b></td><td data-l="Osoba">{e(k.get("ime")) if k.get("ime") else "Opći kontakt agencije"}</td><td data-l="E-pošta"><a href="mailto:{e(k.get("email"))}">{e(k.get("email"))}</a></td>{tel}</tr>'
    m = d.get('mediji') or {}
    body = hero(cr, d, cta=False) + f'''
  <section class="s" id="kontakt" aria-labelledby="ur-h">
    <div class="wrap">
      <div class="s-head"><div data-reveal><p class="eyebrow">Uredi</p><h2 id="ur-h">Dođite ili nazovite.</h2></div><a class="pill pill--green" href="mailto:info@rea-sjever.hr" data-reveal style="--i:1">info@rea-sjever.hr <span class="arr" aria-hidden="true">→</span></a></div>
      <div class="offices">{offices}</div>
    </div>
  </section>
''' + (f'''  <section class="s" aria-labelledby="kt-h" style="padding-top:0">
    <div class="wrap">
      <div class="s-head"><div data-reveal><p class="eyebrow">Po uslugama</p><h2 id="kt-h">Izravni kontakti</h2></div>{f'<p data-reveal style="--i:1">Za medije: {e(m.get("ime"))}, <a href="mailto:{e(m.get("email"))}">{e(m.get("email"))}</a></p>' if m.get('email') else '<span></span>'}</div>
      <table class="ptable" data-reveal><thead><tr><th scope="col">Za</th><th scope="col">Osoba</th><th scope="col">E-pošta</th><th scope="col">Telefon</th></tr></thead><tbody>{rows}</tbody></table>
    </div>
  </section>
''' if rows else '') + faq_sec(d.get('pitanja')) + '''  <section class="contact dark" aria-hidden="true"><div class="wordbox"><span class="wordmark" data-fit>REA <span class="g">Sjever</span></span></div></section>'''
    return page('kontakt', 'Kontakt · REA Sjever', desc_of(d.get('lead')), body, 'kontakt',
                ld_page(d['naslov'], 'kontakt', [("Naslovnica", ""), ("Kontakt", 'kontakt/')], 'ContactPage', d.get('pitanja')))

MORE_CSS = r"""
  /* krug 3: sitni popravci */
  .refs-u { display: block; margin-top: 0.7rem; font-size: 0.95rem; font-weight: 500; letter-spacing: 0; line-height: 1.35; color: var(--muted); }
  .refs-more summary { gap: 0.45em; }
  .steps-grid .stick p.eyebrow { color: var(--green-ink); margin: 0 0 1.2rem; max-width: none; }
  .vals { list-style: none; margin: 0; padding: 0; display: flex; flex-wrap: wrap; gap: 0.4rem clamp(2rem, 6vw, 6rem); font-size: clamp(1.8rem, 3.6vw, 3.2rem); font-weight: 700; letter-spacing: -0.035em; line-height: 1.1; color: var(--blue); }
  @media (min-width: 761px) { .ptable--proj th:nth-child(3), .ptable--proj td:nth-child(3) { width: 15.5rem; } .ptable--proj th:nth-child(2), .ptable--proj td:nth-child(2) { width: 12rem; } .ptable--proj th:nth-child(4), .ptable--proj td:nth-child(4) { width: 10rem; } }
  @media (min-width: 1000px) { .plist--2 { columns: 2; column-gap: clamp(2rem, 5vw, 5rem); border-top: 0; } }
  .links-row .pill--line:hover, .links-row .pill--line:focus-visible { background: var(--text); color: #fff; box-shadow: none; }
  .svc-list .tag, .tasks-grid .tag { font-style: normal; }
  @media (max-width: 960px) {
    .obt thead { display: none; } .obt tr { display: block; padding: 1rem 0; border-bottom: 1px solid var(--line); } .obt td { display: block; border: 0; padding: 0.15rem 0; }
    .obt td[data-l]::before { content: attr(data-l); display: block; font-family: var(--mono); font-size: 0.62rem; letter-spacing: 0.12em; text-transform: uppercase; color: var(--muted); margin: 0.5rem 0 0.1rem; } .obt td[data-l]:first-child::before { display: none; }
  }
  /* gdje je projekt sada */
  .tline { background: var(--ink); color: var(--on-dark); padding: 0 0 clamp(3rem, 6vw, 5rem); }
  .tline .top { display: flex; flex-wrap: wrap; justify-content: space-between; align-items: baseline; gap: 0.4rem 2rem; border-top: 1px solid var(--line-dark); padding-top: 1.6rem; }
  .tline h2 { font-size: clamp(1.35rem, 2vw, 1.7rem); letter-spacing: -0.03em; } .tline .top p { margin: 0; color: var(--on-dark-2); }
  .tline .top b { color: #fff; font-weight: 600; }
  .tline .bar { position: relative; height: 3.4rem; margin-top: 1.4rem; }
  .tline .bar i { position: absolute; top: 0.6rem; height: 4px; border-radius: 4px; background: rgb(238 242 245 / 0.18); } .tline .bar i.done { background: var(--green); }
  .tline .bar i.after { background: repeating-linear-gradient(90deg, rgb(238 242 245 / 0.45) 0 5px, transparent 5px 11px); height: 2px; top: 0.68rem; }
  .tline .bar u { position: absolute; top: 0.72rem; width: 13px; height: 13px; margin: -6px 0 0 -6px; border-radius: 50%; background: #eef2f5; box-shadow: 0 0 0 4px var(--ink); text-decoration: none; }
  .tline .bar u.now { background: var(--green); width: 17px; height: 17px; margin: -8px 0 0 -8px; }
  .tline .bar span { position: absolute; top: 1.7rem; font-size: 0.86rem; color: var(--on-dark-2); white-space: nowrap; } .tline .bar span.r { transform: translateX(-100%); } .tline .bar span.c { transform: translateX(-50%); color: var(--green); font-weight: 600; }
  .tline ol { list-style: none; margin: 1.4rem 0 0; padding: 0; display: grid; grid-template-columns: repeat(auto-fit, minmax(13rem, 1fr)); gap: 1.2rem clamp(1.2rem, 2.5vw, 2.4rem); }
  .tline li { border-top: 1px solid var(--line-dark); padding-top: 0.8rem; } .tline li time { display: block; font-size: 0.88rem; color: var(--green); } .tline li a { display: inline-block; margin-top: 0.2rem; line-height: 1.35; color: #fff; text-underline-offset: 4px; text-decoration-thickness: 1px; text-decoration-color: rgb(238 242 245 / 0.45); } .tline li a:hover { text-decoration-color: currentColor; }
  @media (max-width: 700px) { .tline ol { position: relative; grid-template-columns: 1fr; gap: 0; padding-left: 1.6rem; } .tline ol::before { content: ''; position: absolute; left: 5px; top: 1rem; bottom: 1.2rem; width: 2px; background: rgb(238 242 245 / 0.25); } .tline li { position: relative; border: 0; padding: 0.6rem 0; } .tline li::before { content: ''; position: absolute; left: -1.6rem; top: 0.95rem; width: 12px; height: 12px; border-radius: 50%; background: #eef2f5; box-shadow: 0 0 0 4px var(--ink); } .tline li a { padding: 0.2rem 0; } }
  .facts .minis { display: grid; grid-template-columns: 1fr 1fr; gap: 0; }
  .facts .minis div { padding: 0.9rem 0; border-bottom: 1px solid var(--line-dark); }
  .facts .minis b { display: block; font-size: clamp(1.7rem, 2.6vw, 2.3rem); line-height: 1; letter-spacing: -0.04em; color: var(--green); }
  .facts .minis span { display: block; margin-top: 0.3rem; font-size: 0.88rem; color: var(--on-dark-2); padding-right: 0.8rem; }
  .tasks-grid { list-style: none; margin: 0; padding: 0; display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 1rem; }
  .tasks-grid a { position: relative; display: flex; flex-direction: column; gap: 0.6rem; height: 100%; min-height: 11rem; background: var(--paper-2); border-radius: 24px; padding: 1.5rem 1.5rem 3.2rem; text-decoration: none; transition: background 0.25s; }
  .tasks-grid a:hover, .tasks-grid a:focus-visible { background: #dcd7ca; }
  .tasks-grid b { font-size: 1.3rem; line-height: 1.12; letter-spacing: -0.025em; color: var(--blue); }
  .tasks-grid span { color: var(--muted); font-size: 0.95rem; }
  .tasks-grid .tag { align-self: flex-start; font-style: normal; font-family: var(--mono); font-size: 0.64rem; letter-spacing: 0.1em; text-transform: uppercase; background: var(--blue); color: #fff; border-radius: 4px; padding: 0.22rem 0.5rem; }
  .tasks-grid .arr { position: absolute; left: 1.5rem; bottom: 1.2rem; font-style: normal; color: var(--blue); font-size: 1.3rem; transition: transform 0.25s var(--ease); }
  .tasks-grid a:hover .arr { transform: translateX(6px); }
  @media (max-width: 960px) { .tasks-grid { grid-template-columns: 1fr 1fr; } }
  @media (max-width: 600px) { .tasks-grid { grid-template-columns: 1fr; } .tasks-grid a { min-height: 0; } }
  .obt td.u a { color: var(--blue); font-weight: 600; text-decoration: none; } .obt td.u a:hover { text-decoration: underline; }
  .band { background: var(--blue); color: #fff; }
  .band .eyebrow { color: #cfe6b6; }
  .band h2 { font-size: clamp(2rem, 3.8vw, 3.3rem); line-height: 1.02; }
  .band-p { color: #d7e4ee; font-size: 1.12rem; margin: 0 0 1.6rem; max-width: 36rem; }
  .plist { list-style: none; margin: 0; padding: 0; border-top: 1px solid var(--line); }
  .plist li { padding: 0.85rem 0; border-bottom: 1px solid var(--line); break-inside: avoid; }
  .plist b { display: block; font-weight: 600; letter-spacing: -0.015em; }
  .plist b a { text-decoration: none; color: var(--blue); } .plist b a:hover { text-decoration: underline; }
  .plist span { display: block; color: var(--muted); font-size: 0.92rem; margin-top: 0.15rem; }
  .plist.cols { columns: 3 15rem; column-gap: clamp(1.5rem, 4vw, 3.5rem); border-top: 0; }
  .cols3 { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: clamp(1.5rem, 4vw, 3.5rem); }
  @media (max-width: 860px) { .cols3 { grid-template-columns: 1fr; } }
  .checks { list-style: none; margin: 0; padding: 0; }
  .checks li { position: relative; padding: 0.9rem 0 0.9rem 2.2rem; border-bottom: 1px solid var(--line); font-size: 1.05rem; }
  .checks li::before { content: ''; position: absolute; left: 0; top: 1.25rem; width: 14px; height: 14px; border-radius: 50%; background: var(--green); }
  .links-row { display: flex; flex-wrap: wrap; gap: 0.6rem; }
  .news--all { row-gap: clamp(2.5rem, 5vw, 4rem); }
  .news .ext { margin-top: 1rem; font-family: var(--mono); font-size: 0.66rem; letter-spacing: 0.1em; text-transform: uppercase; color: var(--blue); }
  .people { list-style: none; margin: 0; padding: 0; display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 1rem; }
  .people li { background: var(--paper-2); border-radius: 24px; padding: 1.6rem; display: flex; flex-direction: column; gap: 0.25rem; }
  .people .av { width: 64px; height: 64px; border-radius: 50%; display: grid; place-items: center; background: var(--blue); color: #fff; font-weight: 700; font-size: 1.3rem; letter-spacing: -0.02em; margin-bottom: 1rem; }
  .people b { font-size: 1.3rem; letter-spacing: -0.025em; }
  .people .ul { color: var(--muted); }
  .people .pod { margin: 0.6rem 0 0; font-size: 0.9rem; color: var(--text); }
  .people .ct { margin-top: auto; padding-top: 1rem; display: flex; flex-direction: column; gap: 0.15rem; font-size: 0.92rem; }
  .people .ct a { color: var(--blue); text-decoration: none; overflow-wrap: anywhere; } .people .ct a:hover { text-decoration: underline; }
  @media (max-width: 960px) { .people { grid-template-columns: 1fr 1fr; } }
  @media (max-width: 600px) { .people { grid-template-columns: 1fr; } }
  .offices { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 1rem; }
  .office-card { background: var(--paper-2); border-radius: 28px; padding: clamp(1.5rem, 3vw, 2.4rem); }
  .office-card address { font-style: normal; font-size: clamp(1.3rem, 2.2vw, 1.8rem); line-height: 1.3; letter-spacing: -0.025em; font-weight: 600; margin-bottom: 1rem; }
  .office-card a { display: block; color: var(--blue); text-decoration: none; padding: 0.15rem 0; } .office-card a:hover { text-decoration: underline; }
  .office-card .rv { color: var(--muted); margin: 0.8rem 0 0; font-size: 0.95rem; }
  @media (max-width: 760px) { .offices { grid-template-columns: 1fr; } }
  .scroll-x { overflow-x: auto; }
  @media (max-width: 760px) { .ptable td[data-l]::before { content: attr(data-l); display: block; font-family: var(--mono); font-size: 0.62rem; letter-spacing: 0.12em; text-transform: uppercase; color: var(--muted); margin: 0.5rem 0 0.1rem; } .ptable td[data-l]:first-child::before { display: none; } }
  .contact[aria-hidden="true"] .wordbox { padding-top: clamp(2rem, 5vw, 4rem); }
"""

def pitai_page(d):
    cr = [("Naslovnica", "index.html"), ("Usluge", "usluge.html"), ("PITAI", None)]
    facts = '<dl>' + ''.join(f'<div><dt>{e(m["k"])}</dt><dd>{e(m["v"])}</dd></div>' for m in d['meta']) + '</dl>'
    h = hero(cr, d, facts, cta=False).replace('<p class="lead">' + e(d['lead']) + '</p>', '<p class="lead">' + e(d['lead']) + '</p>\n        <div class="cta"><a class="pill pill--green" href="#kontakt">Želim PITAI za svoju općinu <span class="arr" aria-hidden="true">→</span></a><a class="pill pill--line" href="' + e(d['praksa']['url']) + '" rel="noopener">Isprobajte PITAI Legrad ↗</a></div>', 1)
    parts = [h, scene_html('pitai')]
    lis = ''.join(f'<li data-reveal style="--i:{min(i,3)}"><span class="n" aria-hidden="true">{i+1:02d}</span><h3>{e(x["t"])}</h3><p>{e(x["d"])}</p></li>' for i, x in enumerate(d['radi']))
    parts.append(f'''  <section class="s" aria-labelledby="radi-h">
    <div class="wrap">
      <div class="s-head"><div data-reveal><p class="eyebrow">Što PITAI radi</p><h2 id="radi-h">Odgovara, sažima, povezuje.</h2></div><p data-reveal style="--i:1">Odgovara samo iz javnih dokumenata općine · ne čuva povijest razgovora · infrastruktura u EU, u skladu s GDPR-om.</p></div>
      <ol class="dl-rows">{lis}</ol>
    </div>
  </section>''')
    tl = ''.join(f'<li><span class="n" aria-hidden="true">{i+1}</span><h3>{e(x["t"])}</h3><p>{e(x["d"])}</p></li>' for i, x in enumerate(d['koraci']))
    parts.append(f'''  <section class="s steps-sec" aria-labelledby="kor-h">
    <div class="wrap steps-grid">
      <div class="stick" data-reveal><p class="eyebrow">Kako uspostaviti PITAI</p><h2 id="kor-h">I u vašoj općini, u tri koraka.</h2></div>
      <ol class="tl" data-tl aria-label="Tri koraka uvođenja">{tl}</ol>
    </div>
  </section>''')
    pr = d['praksa']
    parts.append(f'''  <section class="s band dark" aria-labelledby="pr-h">
    <div class="wrap split">
      <div data-reveal><p class="eyebrow">Iz prakse</p><h2 id="pr-h">{e(pr["naslov"])}</h2></div>
      <div data-reveal style="--i:1"><p class="band-p">{e(pr["tekst"])}</p><a class="pill pill--green" href="{e(pr["url"])}" rel="noopener">pitai.opcinalegrad.hr <span class="arr" aria-hidden="true">↗</span></a></div>
    </div>
  </section>''')
    parts.append(faq_sec(d.get('pitanja'), top0=False))
    parts.append(rel_sec(['akcijski-plan-energetski-i-klimatski-odrzivog-razvitka-secap', 'upravljanje-i-odrzavanje-informacijskog-sustava-za-gospodarenje-energijom-isge'], 'I druge usluge za općine.'))
    parts.append(contact('Upit: PITAI', 'Želite PITAI za svoju <span class="g">općinu</span>?', 'Javite nam se. Dogovorit ćemo odabir dokumenata i rok pokretanja.', [d.get('nositelj')]))
    ld = ld_page(d['naslov'], 'pitai', [("Naslovnica", ""), ("Usluge", 'usluge/'), ("PITAI", 'pitai/')], 'WebPage', d.get('pitanja'))
    ld['@graph'].insert(0, {"@type": "Service", "name": "PITAI: virtualni asistent općine", "description": d['lead'], "provider": org(), "areaServed": {"@type": "Country", "name": "Hrvatska"}})
    return page('pitai', 'PITAI: virtualni asistent općine · REA Sjever', desc_of(d['lead']), '\n'.join(p for p in parts if p), 'pitai', ld)
pitai_d = load('pitai')

# ---------- naslovnica u paketu: poveznice na nove stranice ----------
HOMES = ['index.html', 'index-kkz.html']          # A: osnivači i cijela Hrvatska · B: fokus Koprivničko-križevačka županija
for hn in HOMES:
    if not (HERE / hn).exists(): continue
    home = (HERE / hn).read_text(encoding='utf-8')
    for s in pages:
        home = home.replace(f'https://rea-sjever.hr/{s}/', f'{s}.html')
    if overview:
        home = home.replace('https://rea-sjever.hr/usluge/', 'usluge.html')
    (OUT / hn).write_text(home, encoding='utf-8')
if overview:
    (OUT / 'usluge.html').write_text(usluge(overview), encoding='utf-8')
for s, d in pages.items():
    (OUT / f'{s}.html').write_text(service(d), encoding='utf-8')
for s, d in publike.items():
    (OUT / f'{s}.html').write_text(publika(d), encoding='utf-8')
if projekti_d: (OUT / 'projekti.html').write_text(projekti(projekti_d), encoding='utf-8')
for s, d in projekt_d.items():
    (OUT / f'projekt-{s}.html').write_text(projekt(d), encoding='utf-8')
if novosti_d: (OUT / 'novosti.html').write_text(novosti(novosti_d), encoding='utf-8')
if onama_d: (OUT / 'o-nama.html').write_text(onama(onama_d), encoding='utf-8')
if tim_d: (OUT / 'tim.html').write_text(tim(tim_d), encoding='utf-8')
if kontakt_d: (OUT / 'kontakt.html').write_text(kontakt(kontakt_d), encoding='utf-8')
if pitai_d: (OUT / 'pitai.html').write_text(pitai_page(pitai_d), encoding='utf-8')

# ---------- poveznice na postojeću stranicu → lokalne stranice, gdje postoje ----------
LOCAL = {'https://rea-sjever.hr/projekti/': 'projekti.html', 'https://rea-sjever.hr/vijesti/': 'novosti.html', 'https://rea-sjever.hr/novosti/': 'novosti.html',
         'https://rea-sjever.hr/o-nama/': 'o-nama.html', 'https://rea-sjever.hr/tim/': 'tim.html', 'https://rea-sjever.hr/kontakt/': 'kontakt.html'}
for x in PROJ: LOCAL[f'https://rea-sjever.hr/projekti/aktualni-projekti/{x}/'] = f'projekt-{x}.html'
for f in OUT.glob('*.html'):
    t = f.read_text(encoding='utf-8'); t0 = t
    if (OUT / 'pitai.html').exists():   # PITAI u popisu usluga naslovnice vodi na svoju stranicu
        t = t.replace('<a class="svc" href="#alati"><b>PITAI', '<a class="svc" href="pitai.html"><b>PITAI')
    for u, loc in LOCAL.items():
        if (OUT / loc).exists(): t = re.sub(r'(<a\b[^>]*?\shref=")' + re.escape(u) + '"', lambda m: m.group(1) + loc + '"', t)
    t = re.sub(r'href="[^"]*" data-planned="/([a-z-]+)/"', lambda m: f'href="{m.group(1)}.html"' if (OUT / f'{m.group(1)}.html').exists() else m.group(0), t)
    if t != t0: f.write_text(t, encoding='utf-8')

# naslovnica u paketu: gumbi u uvodu vode ravno na stranice skupina
for hp in [OUT / h for h in HOMES if (OUT / h).exists()]:
  t = hp.read_text(encoding='utf-8')
  m = re.search(r'<ul class="who".*?</ul>', t, re.S)
  if m:
    blk = m.group(0)
    for a_, b_ in (('#za-gradove', 'gradovi-i-opcine'), ('#za-ustanove', 'javne-ustanove'), ('#za-gradane', 'gradani'), ('#za-poduzeca', 'poduzeca')):
        if (OUT / f'{b_}.html').exists(): blk = blk.replace(f'href="{a_}"', f'href="{b_}.html"')
    hp.write_text(t.replace(m.group(0), blk), encoding='utf-8')

# ---------- oznaka koncepta (paket za interni pregled) ----------
SEARCH = ('Koncept nove web stranice Regionalne energetske agencije Sjever za interni pregled: naslovnica, pregled usluga i sedam stranica usluga. '
          'Posjetitelj skrola kroz kartu suradnje i animiranu shemu objedinjene nabave te otvara stranice usluga. '
          'Plava i zelena boja agencije, tamni uvod i svijetle sekcije. Redizajn institucionalne web stranice.')
BADGE = ('<aside aria-label="Napomena"><p style="position:fixed;right:10px;bottom:10px;opacity:.88;z-index:45;margin:0;padding:6px 10px;border-radius:999px;'
         'background:#041a2c;color:#cfe6b6;font:500 11px/1.2 ui-monospace,Menlo,Consolas,monospace;letter-spacing:.08em;'
         'text-transform:uppercase;box-shadow:0 4px 16px rgb(0 0 0/.25);pointer-events:none">Koncept · interni pregled</p></aside>')
for f in OUT.glob('*.html'):
    t = f.read_text(encoding='utf-8')
    if 'claude:search' not in t:
        t = re.sub(r'(</title>)', r'\1\n<meta name="claude:search" content="' + e(SEARCH) + '" />\n<meta name="robots" content="noindex, nofollow" />', t, count=1)
        badge = BADGE
        if f.name in HOMES:   # na naslovnicama: sklopka između dviju verzija
            cur = 'A' if f.name == 'index.html' else 'B'
            pill = lambda v, href, txt: (f'<a href="{href}" aria-current="page" style="color:#041a2c;background:#7FBE41;border-radius:999px;padding:3px 8px;text-decoration:none">{txt}</a>' if v == cur
                                         else f'<a href="{href}" style="color:#cfe6b6;padding:3px 8px;text-decoration:underline;text-underline-offset:3px">{txt}</a>')
            badge = ('<aside aria-label="Verzije naslovnice"><p style="position:fixed;right:10px;bottom:56px;z-index:45;margin:0;padding:5px 6px 5px 10px;border-radius:999px;'
                     'background:#041a2c;color:#cfe6b6;font:500 11px/1.2 ui-monospace,Menlo,Consolas,monospace;letter-spacing:.06em;text-transform:uppercase;'
                     'box-shadow:0 4px 16px rgb(0 0 0/.25);display:flex;align-items:center;gap:4px">Koncept · naslovnica: '
                     + pill('A', 'index.html', 'A · Hrvatska') + pill('B', 'index-kkz.html', 'B · KKŽ') + '</p></aside>')
        t = t.replace('</body>', badge + '\n</body>', 1)   # iza sadržaja, da poveznica „Preskoči na sadržaj” ostane prva
        f.write_text(t, encoding='utf-8')
for f in sorted(OUT.glob('*.html')):
    print(f.name, round(f.stat().st_size / 1024), 'kB')
