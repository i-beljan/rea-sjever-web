"""Koncept v6: priče iz prakse (po uzoru na case studies Commercial Services Group), u stilu prvog koncepta.

Gradi dist/: sve stranice koncepta 08 (naslovnice A i B, usluge, skupine, projekti...) + stranicu
„Priče iz prakse” + jednu stranicu po priči. Sadržaj priča: sadrzaj/<slug>.json (A2).
Fotografije priča preuzimaju se jednom s rea-sjever.hr u img/ (vlasništvo REA Sjever).
Scene priča: scene/prica-<slug>.json + .js i price-scene.css (A3). Nazivi izvora: izvori_nazivi.json.
Upotreba: [DIST=/druga/mapa] python3 build.py [mapa_sa_sadrzajem]   (zadano: dist/)
"""
import json, os, re, sys, shutil, pathlib, urllib.request, io
HERE = pathlib.Path(__file__).resolve().parent
K = HERE.parent / '08_koncept-scrolltide'
sys.path.insert(0, str(K))
import build_podstranice as P            # gradi 08/stranice i daje predložak (page, crumbs, contact...)
from PIL import Image
P.SC = HERE / 'scene'                   # od ovdje dalje predložak čita scene priča (stranice 08 već su izgrađene)
# broj i jedinica ne smiju se prelomiti u dva reda („61 %”, „914 kWh”)
_e = P.e
e = P.e = lambda s: re.sub(r'(?<=\d) (?=(?:%|€|kWh|MWh|MWp?|kWp?|kg|km|m²)(?![\w]))', '\u00a0', _e(s))
SAD = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / 'sadrzaj'
DIST = pathlib.Path(os.environ.get('DIST') or HERE / 'dist').resolve(); IMG = HERE / 'img'
stories = [json.loads(f.read_text(encoding='utf-8')) for f in sorted(SAD.glob('*.json'))]
ORDER = [s.strip() for s in (SAD / 'REDOSLIJED.txt').read_text(encoding='utf-8').split()] if (SAD / 'REDOSLIJED.txt').exists() else []
stories.sort(key=lambda s: ORDER.index(s['slug']) if s['slug'] in ORDER else 99)
BY = {s['slug']: s for s in stories}
short = lambda s: s.get('kratki_naziv') or s['naslov']
IZVORI = json.loads((HERE / 'izvori_nazivi.json').read_text(encoding='utf-8'))
# naslovnice: prva je istaknuta, ostale su kartice
HOME = {'index.html': ['objedinjena-nabava-36-suncanih-elektrana', 'vrtic-loptica-nabava-inovacija', 'varazdin-mapa-solarnog-potencijala', 'virovitica-putovnice-za-obnovu'],
        'index-kkz.html': ['punionice-cetiri-ruralne-opcine', 'zajednicki-secap-sedam-opcina', 'vrtic-loptica-nabava-inovacija', 'objedinjena-nabava-36-suncanih-elektrana']}
# natpis poveznice govori kamo vodi; polje „usluga” bez točnog odredišta (npr. „projekti”) nema poveznicu
CTA = {'objedinjena-javna-nabava-elektricne-energije-i-prirodnog-plina': 'O usluzi: objedinjena nabava struje i plina',
       'akcijski-plan-energetski-i-klimatski-odrzivog-razvitka-secap': 'O usluzi: SECAP',
       'projekt-ruralmed-mobility': 'O projektu RuralMED Mobility', 'projekt-redesign': 'O projektu REDESIGN', 'projekt-i-proder': 'O projektu I-PRODER',
       'gradani': 'Savjetovanje za građane', 'javne-ustanove': 'Što radimo za javne ustanove'}

# ---------- fotografije ----------
def fetch(url, name, w=1600):
    out = IMG / f'{name}.jpg'
    if out.exists(): return out.name
    if url.startswith('file://'): data = pathlib.Path(url[7:]).read_bytes()
    else:
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0 (koncept REA Sjever)'})
        data = urllib.request.urlopen(req, timeout=60).read()
    im = Image.open(io.BytesIO(data)).convert('RGB')
    if im.width > w: im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
    im.save(out, 'JPEG', quality=80, progressive=True)
    return out.name
for s in stories:
    s['_img'] = fetch(s['slika']['url'], f'prica-{s["slug"]}') if s.get('slika', {}).get('url') else None
    s['_extra'] = [(fetch(x['url'], f'prica-{s["slug"]}-{i+2}'), x.get('alt', '')) for i, x in list(enumerate(s.get('slike_dodatne') or []))[:1] if x.get('url')]

# izrezi (lijevo, gore, desno, dolje) iz izvornika u img/; img/ se ne mijenja, izrezana i smanjena slika ide samo u DIST/img
CROP = {'prica-vrtic-loptica-nabava-inovacija.jpg': (592, 8, 1582, 750),      # tim s nagradom, bez kolaža
        'prica-varazdin-mapa-solarnog-potencijala.jpg': (640, 140, 1200, 560),  # obris grada, bez prerezanog sučelja
        'prica-virovitica-sedam-suncanih-elektrana.jpg': (70, 0, 1000, 545),    # bez sjena fotografa na dnu
        'prica-punionice-cetiri-ruralne-opcine-2.jpg': (0, 480, 1200, 1380), 'prica-virovitica-putovnice-za-obnovu-2.jpg': (0, 165, 1600, 1365)}   # 4:3, s punionicom / govornikom u sredini
ALT = {'prica-vrtic-loptica-nabava-inovacija.jpg': 'Tim s priznanjem Procura+ Awards 2020 za Grad Koprivnicu',
       'prica-varazdin-mapa-solarnog-potencijala.jpg': 'Mapa solarnog potencijala: obris Grada Varaždina s krovovima označenima žutom bojom'}
SIZE = {}; HIGH = 'fetchpriority="high"'; HALF = '(max-width: 900px) 92vw, 48vw'; FULL = '92vw'; LAZY = 'loading="lazy"'
def prep_images(out):
    for f in IMG.glob('prica-*.jpg'):
        im = Image.open(f).convert('RGB')
        if f.name in CROP: im = im.crop(CROP[f.name])
        if im.width > 1280: im = im.resize((1280, round(im.height * 1280 / im.width)), Image.LANCZOS)
        im.save(out / f.name, 'JPEG', quality=70, progressive=True, optimize=True); SIZE[f.name] = im.size
        if im.width > 900: im.resize((720, round(im.height * 720 / im.width)), Image.LANCZOS).save(out / f'{f.stem}-720.jpg', 'JPEG', quality=70, progressive=True, optimize=True)
def pic(fn, alt='', extra='loading="lazy"', sizes='(max-width: 620px) 92vw, (max-width: 1000px) 46vw, 32vw'):
    w, h = SIZE[fn]; ss = f' srcset="img/{fn[:-4]}-720.jpg 720w, img/{fn} {w}w" sizes="{sizes}"' if w > 900 else ''
    return f'<img src="img/{fn}" alt="{e(alt)}" width="{w}" height="{h}"{ss} decoding="async" {extra} />'
def main_alt(s): return ALT.get(s['_img']) or s['slika'].get('alt')

CASE_CSS = r"""<style>
  /* --- priča --- */
  .case-hero { background: radial-gradient(120% 120% at 80% 30%, #0a2e4c 0%, var(--ink) 60%); color: var(--on-dark); padding: clamp(6.5rem, 9vw, 8rem) 0 clamp(3rem, 5vw, 4.5rem); }
  .case-hero .crumbs ol { margin-bottom: 1.4rem; }
  .case-hero__grid { display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1fr); gap: clamp(2rem, 5vw, 5rem); align-items: center; }
  .case-hero .eyebrow { color: var(--green); }
  .case-hero h1 { font-size: clamp(2.1rem, 3.5vw, 3.3rem); line-height: 1.04; letter-spacing: -0.04em; text-wrap: balance; }
  .case-hero .who { margin: 1.4rem 0 0; color: var(--on-dark-2); max-width: 34rem; }
  .case-hero .did { margin: 1.5rem 0 0; font-size: clamp(1.1rem, 1.35vw, 1.25rem); line-height: 1.45; color: #fff; max-width: 36rem; }
  .case-hero .did b { color: var(--green); font-weight: 600; }
  .case-hero .did, .stories-grid p, .feature p { text-wrap: pretty; }
  .contact h2 .g { white-space: nowrap; }
  .case-hero .who { font-size: 0.98rem; line-height: 1.5; }
  .case-hero .who b { color: #fff; font-weight: 600; }
  .case-hero .who span { display: block; }
  .case-hero .mini-figs { display: flex; flex-wrap: wrap; gap: 1.2rem 2.4rem; margin: 1.6rem 0 0; padding: 1.4rem 0 0; border-top: 1px solid var(--line-dark); list-style: none; max-width: 36rem; }
  .case-hero .mini-figs li { flex: 1 1 13rem; }
  .case-hero .mini-figs b { display: block; font-size: clamp(2.4rem, 4vw, 3.4rem); line-height: 0.95; letter-spacing: -0.05em; color: var(--green); white-space: nowrap; }
  .case-hero .mini-figs span { display: block; margin-top: 0.4rem; color: var(--on-dark-2); font-size: 0.95rem; line-height: 1.4; }
  .case-hero__img { border-radius: 28px; overflow: hidden; aspect-ratio: 4 / 3; position: relative; }
  .case-hero__img img { width: 100%; height: 100%; object-fit: cover; }
  .case-hero__img::after { content: ''; position: absolute; inset: 0; background: linear-gradient(200deg, rgb(2 82 138 / 0) 50%, rgb(2 82 138 / 0.55) 100%); }
  @media (max-width: 900px) { .case-hero__grid { grid-template-columns: 1fr; } .case-hero__img { order: -1; aspect-ratio: 16 / 10; } }
  .case-sec { display: grid; grid-template-columns: minmax(0, 0.42fr) minmax(0, 1fr); gap: clamp(1.5rem, 5vw, 5rem); align-items: start; }
  .case-sec h2 { font-size: clamp(2rem, 3.4vw, 3rem); line-height: 1; }
  .case-sec .prose p.sub { margin: 0 0 1.2rem; line-height: 1.5; font-family: var(--mono); font-size: 0.74rem; letter-spacing: 0.14em; text-transform: uppercase; color: var(--blue); }
  .case-sec .prose p { max-width: 44rem; }
  .case-sec .prose p.sub + p { color: var(--text); font-size: clamp(1.15rem, 1.5vw, 1.35rem); line-height: 1.45; letter-spacing: -0.012em; }
  .s-head p.eyebrow { font-size: 0.72rem; margin: 0 0 1.2rem; color: var(--green-ink); }
  .case-sec ul.ticks { list-style: none; margin: 1.2rem 0 0; padding: 0; max-width: 44rem; }
  .case-sec ul.ticks li { position: relative; padding: 0.75rem 0 0.75rem 2rem; border-top: 1px solid var(--line); }
  .case-sec ul.ticks li::before { content: ''; position: absolute; left: 0; top: 1.15rem; width: 12px; height: 12px; border-radius: 50%; background: var(--green); }
  @media (max-width: 860px) { .case-sec { grid-template-columns: 1fr; } }
  .case-figs { display: grid; grid-template-columns: repeat(auto-fit, minmax(14rem, 1fr)); gap: 1rem; }
  .case-figs div { background: var(--blue); color: #fff; border-radius: 28px; padding: clamp(1.6rem, 3vw, 2.4rem); min-height: 13rem; display: flex; flex-direction: column; justify-content: space-between; gap: 1rem; }
  .case-figs div:nth-child(2) { background: var(--ink); }
  .case-figs b { white-space: nowrap; font-size: clamp(4rem, 9vw, 8rem); line-height: 0.82; letter-spacing: -0.06em; font-weight: 700; color: var(--green); font-variant-numeric: tabular-nums; }
  .case-figs > div > span { font-size: 1.1rem; color: #d7e4ee; max-width: 22rem; }
  .case-fig { margin: 0; }
  .case-photo { border-radius: 28px; overflow: hidden; aspect-ratio: 16 / 9; }
  .case-photo img { width: 100%; height: 100%; object-fit: cover; display: block; }
  .case-fig figcaption { margin-top: 0.8rem; color: var(--muted); font-size: 0.95rem; }
  @media (max-width: 700px) { .case-photo { aspect-ratio: 4 / 3; } }
  .results { list-style: none; margin: 0; padding: 0; border-top: 1px solid var(--text); }
  .results li { padding: 1.3rem 0; border-bottom: 1px solid var(--line); font-size: clamp(1.1rem, 1.6vw, 1.35rem); line-height: 1.4; letter-spacing: -0.01em; }
  .results b { color: var(--blue); font-weight: 700; }
  .more { display: inline-block; margin-top: 1.6rem; font-weight: 600; color: var(--blue); text-underline-offset: 5px; }
  .sources { list-style: none; margin: 0; padding: 0; border-top: 1px solid var(--line); max-width: 50rem; }
  .sources li { padding: 0.7rem 0; border-bottom: 1px solid var(--line); font-size: 0.96rem; line-height: 1.45; }
  .sources a { color: var(--blue); text-underline-offset: 3px; text-decoration-thickness: 1px; }
  .case-src h2 { font-size: clamp(1.5rem, 2.2vw, 1.9rem); }
  .quote { background: var(--paper-2); border-radius: 28px; padding: clamp(2rem, 5vw, 4rem); position: relative; }
  .quote blockquote { margin: 0; font-size: clamp(1.4rem, 2.4vw, 2.1rem); line-height: 1.3; letter-spacing: -0.025em; max-width: 54rem; }
  .quote blockquote::before { content: '„'; display: block; font-family: Georgia, 'Times New Roman', serif; font-size: 5rem; line-height: 1; height: 3.2rem; margin: -2.6rem 0 3rem -0.2rem; color: var(--green); font-weight: 700; }
  .quote figcaption { margin-top: 1.6rem; color: var(--muted); }
  .quote figcaption b { display: block; color: var(--text); font-size: 1.05rem; }
  .quote figcaption a { color: var(--blue); }
  .stories-grid { display: grid; grid-template-columns: repeat(6, minmax(0, 1fr)); gap: clamp(1rem, 2vw, 1.6rem); list-style: none; margin: 0; padding: 0; }
  .stories-grid li { grid-column: span 2; }
  @media (min-width: 1001px) { .stories-grid li.half { grid-column: span 3; } .stories-grid li.half .im { aspect-ratio: 16 / 9; } }
  .stories-grid a { display: flex; flex-direction: column; gap: 0.9rem; text-decoration: none; height: 100%; }
  .stories-grid .im { border-radius: 24px; overflow: hidden; aspect-ratio: 4 / 3; position: relative; }
  .stories-grid .im img { width: 100%; height: 100%; object-fit: cover; transition: transform 0.8s var(--ease); }
  .stories-grid a:hover .im img { transform: scale(1.05); }
  .stories-grid .fig { position: absolute; left: 0.9rem; bottom: 0.9rem; background: rgb(4 26 44 / 0.85); backdrop-filter: blur(6px); color: #fff; border-radius: 14px; padding: 0.55rem 0.85rem; display: flex; gap: 0.5rem; align-items: baseline; max-width: calc(100% - 1.8rem); }
  .stories-grid .fig b { white-space: nowrap; color: var(--green); font-size: 1.7rem; line-height: 1; letter-spacing: -0.04em; }
  .stories-grid .fig span { font-size: 0.82rem; color: #d7e4ee; }
  .stories-grid .k { font-family: var(--mono); font-size: 0.68rem; letter-spacing: 0.12em; text-transform: uppercase; color: var(--green-ink); }
  .stories-grid h3 { font-size: clamp(1.2rem, 1.7vw, 1.45rem); line-height: 1.15; letter-spacing: -0.025em; color: var(--blue); }
  .stories-grid p { margin: 0; color: var(--muted); font-size: 0.96rem; }
  .stories-grid .go { margin-top: auto; font-weight: 600; color: var(--blue); }
  .stories-grid .go::after { content: ' →'; transition: margin 0.25s; }
  .stories-grid a:hover .go::after { margin-left: 4px; }
  @media (max-width: 1000px) { .stories-grid { grid-template-columns: 1fr 1fr; } .stories-grid li { grid-column: auto; } .stories-grid li:last-child:nth-child(odd) { grid-column: 1 / -1; } .stories-grid li:last-child:nth-child(odd) .im { aspect-ratio: 16 / 9; } }
  @media (max-width: 620px) { .stories-grid { grid-template-columns: 1fr; } .stories-grid li:last-child:nth-child(odd) .im { aspect-ratio: 4 / 3; } }
  .feature { display: grid; grid-template-columns: minmax(0, 1.15fr) minmax(0, 0.85fr); gap: clamp(1.5rem, 4vw, 4rem); align-items: center; text-decoration: none; margin-bottom: clamp(2.5rem, 5vw, 4rem); }
  .feature .im { border-radius: 28px; overflow: hidden; aspect-ratio: 16 / 11; }
  .feature .im img { width: 100%; height: 100%; object-fit: cover; transition: transform 0.8s var(--ease); }
  .feature:hover .im img { transform: scale(1.04); }
  .feature h3 { font-size: clamp(1.7rem, 3vw, 2.6rem); line-height: 1.04; letter-spacing: -0.035em; color: var(--blue); margin-top: 0.6rem; }
  .feature p { color: var(--muted); font-size: 1.05rem; margin: 1rem 0 0; }
  .feature .mini-figs { display: flex; gap: 1.6rem; margin-top: 1.6rem; flex-wrap: wrap; }
  .feature .mini-figs b { display: block; white-space: nowrap; font-size: clamp(2.6rem, 4.5vw, 3.8rem); line-height: 0.9; color: var(--green-ink); letter-spacing: -0.05em; }
  .feature .mini-figs span { color: var(--muted); font-size: 0.9rem; max-width: 12rem; display: block; margin-top: 0.3rem; }
  .feature .go { display: inline-block; margin-top: 1.6rem; font-weight: 600; color: var(--blue); }
  @media (max-width: 900px) { .feature { grid-template-columns: 1fr; } }
  .story-teaser { display: grid; grid-template-columns: minmax(0, 0.9fr) minmax(0, 1.1fr); gap: clamp(1.5rem, 4vw, 3.5rem); align-items: center; background: var(--paper-2); border-radius: 28px; padding: clamp(1rem, 2vw, 1.4rem); text-decoration: none; }
  .story-teaser .im { border-radius: 20px; overflow: hidden; aspect-ratio: 4 / 3; }
  .story-teaser .im img { width: 100%; height: 100%; object-fit: cover; }
  .story-teaser h3 { font-size: clamp(1.4rem, 2.4vw, 2.1rem); line-height: 1.06; color: var(--blue); letter-spacing: -0.03em; margin-top: 0.5rem; }
  .story-teaser .go { display: inline-block; margin-top: 1.2rem; font-weight: 600; color: var(--blue); }
  @media (max-width: 760px) { .story-teaser { grid-template-columns: 1fr; } }
</style>"""

SCENE_PRICE = (HERE / 'scene' / 'price-scene.css').read_text(encoding='utf-8')
STORY_CSS = CASE_CSS.replace('</style>', SCENE_PRICE + '</style>')

def figs_html(brojke):      # zamjena ako priča nema scenu; brojke su uvijek konačne, bez odbrojavanja
    return '<div class="case-figs">' + ''.join(f'<div data-reveal><b>{e(b["v"])}</b><span>{e(b["t"])}</span></div>' for b in brojke[:3]) + '</div>'

def story_scene(s):
    h = P.scene_html(f'prica-{s["slug"]}')
    return h.replace('class="scene"', 'class="scene price"', 1)

def still_scene(page):      # do 880 px scena je mirna (završno stanje); pri promjeni širine ponovno se iscrta
    a = 'set(0); drive(sec, set);'
    assert a in page, 'predložak scene u 08 se promijenio'
    return page.replace(a, "const still = matchMedia('(max-width: 880px)'), go = (p) => set(still.matches ? 1 : p); go(0); const d = drive(sec, go); still.addEventListener('change', () => { go(0); d.force(); });", 1)

def sources(s):             # samo javni http(s) URL-ovi; interne putanje iz istog polja ne ispisuju se
    out = []
    for x in s.get('izvori') or []:
        u = x.split()[0]
        if not re.match(r'https?://', u): continue
        out.append((u, IZVORI.get(u) or re.sub(r'^https?://(www\.)?', '', u).rstrip('/')))
    return list(dict.fromkeys((u, re.sub(r'(?<=\d\.) (?=\d)|(?<=vijest,) ', '\u00a0', n)) for u, n in out))

def related(s, n=3):        # najprije polje „povezane”, zatim ostale po redoslijedu
    pick = [x for x in (s.get('povezane') or []) if x in BY and x != s['slug']]
    pick += [x['slug'] for x in stories if x['slug'] != s['slug'] and x['slug'] not in pick]
    return [BY[x] for x in pick[:n]]

def grid(items):            # uredna mreža za svaki broj kartica: redovi po tri, ostatak u redovima po dvije
    n = len(items); half = {0: 0, 1: 4, 2: 2}[n % 3] if n > 1 else 0
    return '<ul class="stories-grid">' + ''.join(story_card(x, i, i >= n - half) for i, x in enumerate(items)) + '</ul>'

def story_card(s, i=0, half=False):
    sz = {'sizes': '(max-width: 620px) 92vw, 47vw'} if half else {}
    b = (s.get('brojke') or [{}])[0]
    fig = f'<span class="fig"><b>{e(b.get("v"))}</b><span>{e(b.get("t_kartica") or b.get("t"))}</span></span>' if b.get('v') else ''
    img = pic(s['_img'], main_alt(s), **sz) if s.get('_img') else ''
    return f'<li{" class=half" if half else ""} data-reveal style="--i:{i % 3}"><a href="prica-{s["slug"]}.html"><span class="im">{img}{fig}</span><span class="k">{e(s.get("sektor"))}</span><h3>{e(s["naslov"])}</h3><p>{e(s.get("kratko"))}</p><span class="go">Pročitajte priču</span></a></li>'

def story_page(s):
    slug = s['slug']
    others = related(s)
    hero_img = f'<div class="case-hero__img">{pic(s["_img"], main_alt(s), HIGH, HALF)}</div>' if s.get('_img') else ''
    figs = ''.join(f'<li><b>{e(b["v"])}</b><span>{e(b["t"])}</span></li>' for b in (s.get('brojke') or [])[:2])
    parts = [f'''  <section class="case-hero">
    <div class="wrap case-hero__grid">
      <div>
        {P.crumbs([("Naslovnica", "index.html"), ("Priče iz prakse", "price-iz-prakse.html"), (short(s), None)])}
        <p class="eyebrow">Priča iz prakse · {e(s.get("sektor"))}</p>
        <h1>{e(s["naslov"])}</h1>
        <p class="did"><b>Što smo napravili:</b> {e(s["sto_smo_napravili"])}</p>
        <p class="who"><span><b>Za koga:</b> {e(s.get("za_koga") or s.get("naručitelj"))}</span><span><b>Razdoblje:</b> {e(s.get("razdoblje"))}</span></p>
        {f'<ul class="mini-figs" aria-label="Ključne brojke">{figs}</ul>' if figs else ''}
      </div>
      {hero_img}
    </div>
  </section>''']
    iz = s.get('izazov') or {}
    parts.append(f'''  <section class="s" aria-labelledby="iz-h">
    <div class="wrap case-sec">
      <div data-reveal><p class="eyebrow">01</p><h2 id="iz-h">Izazov</h2></div>
      <div class="prose" data-reveal style="--i:1"><p class="sub">{e(iz.get("podnaslov"))}</p>{"".join(f"<p>{e(p)}</p>" for p in iz.get("odlomci") or [])}</div>
    </div>
  </section>''')
    scene = story_scene(s)
    if scene: parts.append(scene)
    elif s.get('brojke'):
        parts.append(f'  <section class="s" aria-label="Ključne brojke" style="padding-top:0"><div class="wrap">{figs_html(s["brojke"])}</div></section>')
    rj = s.get('rjesenje') or {}
    ticks = ''.join(f'<li>{e(t)}</li>' for t in rj.get('natuknice') or [])
    parts.append(f'''  <section class="s" aria-labelledby="rj-h"{'' if scene else ' style="padding-top:0"'}>
    <div class="wrap case-sec">
      <div data-reveal><p class="eyebrow">02</p><h2 id="rj-h">Naše rješenje</h2></div>
      <div class="prose" data-reveal style="--i:1"><p class="sub">{e(rj.get("podnaslov"))}</p>{"".join(f"<p>{e(p)}</p>" for p in rj.get("odlomci") or [])}{f'<ul class="ticks">{ticks}</ul>' if ticks else ''}</div>
    </div>
  </section>''')
    if s.get('_extra'):
        fn, alt = s['_extra'][0]
        parts.append(f'  <section class="s" style="padding-top:0" aria-label="Fotografija"><div class="wrap"><figure class="case-fig" data-reveal><div class="case-photo">{pic(fn, sizes=FULL)}</div><figcaption>{e(alt)}</figcaption></figure></div></section>')
    rz = s.get('rezultati') or {}
    lis = ''.join(f'<li data-reveal><b>{e(n.get("istaknuto"))}</b> {e(n.get("tekst"))}</li>' for n in rz.get('natuknice') or [])
    svc = s.get('usluga') or ''
    more = f'<a class="more" href="{svc}.html">{e(CTA[svc])} <span aria-hidden="true">→</span></a>' if svc in CTA and (P.OUT / f'{svc}.html').exists() else ''
    parts.append(f'''  <section class="s" aria-labelledby="rz-h" style="padding-top:0">
    <div class="wrap case-sec">
      <div data-reveal><p class="eyebrow">03</p><h2 id="rz-h">Rezultati</h2></div>
      <div data-reveal style="--i:1"><ul class="results">{lis}</ul>{more}</div>
    </div>
  </section>''')
    q = s.get('izjava')
    if q and q.get('tekst'):
        parts.append(f'''  <section class="s" style="padding-top:0" aria-label="Izjava naručitelja">
    <div class="wrap"><figure class="quote" data-reveal style="margin:0"><blockquote><p style="margin:0">{e(q["tekst"])}</p></blockquote><figcaption><b>{e(q.get("ime"))}</b>{e(q.get("funkcija"))}{f' · <a href="{e(q["izvor_url"])}" rel="noopener">izvor izjave</a>' if q.get('izvor_url') else ''}</figcaption></figure></div>
  </section>''')
    src = sources(s)
    if src:
        parts.append(f'''  <section class="s" aria-labelledby="iv-h" style="padding-top:0">
    <div class="wrap case-sec case-src">
      <div data-reveal><h2 id="iv-h">Izvori</h2></div>
      <ul class="sources" data-reveal style="--i:1">{"".join(f'<li><a href="{e(u)}" rel="noopener">{e(n)}</a></li>' for u, n in src)}</ul>
    </div>
  </section>''')
    if others:
        parts.append(f'''  <section class="s" aria-labelledby="dr-h" style="padding-top:0">
    <div class="wrap">
      <div class="s-head"><div data-reveal><p class="eyebrow">Priče iz prakse</p><h2 id="dr-h">Još priča.</h2></div><a class="pill pill--line" href="price-iz-prakse.html" data-reveal style="--i:1">Sve priče <span class="arr" aria-hidden="true">→</span></a></div>
      {grid(others)}
    </div>
  </section>''')
    parts.append(P.contact(f'Upit: {short(s)}', 'Želite slično i <span class="g">kod vas</span>?', 'Javite nam se. Upit prosljeđujemo osobi koja vodi uslugu.'))
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "Article", "headline": s['naslov'], "description": s.get('kratko'), "image": f'https://rea-sjever.hr/price-iz-prakse/img/{s["_img"]}', "author": P.org(), "publisher": P.org(), "inLanguage": "hr", "url": f'https://rea-sjever.hr/price-iz-prakse/{slug}/'},
        P.ld_crumbs([("Naslovnica", ""), ("Priče iz prakse", 'price-iz-prakse/'), (s['naslov'], f'price-iz-prakse/{slug}/')], slug)]}
    page = P.page(f'price-iz-prakse/{slug}', f'{short(s)} · Priče iz prakse · REA Sjever', P.desc_of(s.get('kratko')), '\n'.join(parts), 'price', ld)
    return (still_scene(page) if scene else page).replace('</head>', STORY_CSS + '\n</head>', 1)

def list_page():
    if not stories: return ''
    f, rest = stories[0], stories[1:]
    body = f'''  <section class="sub-hero">
    <div class="wrap">
      {P.crumbs([("Naslovnica", "index.html"), ("Priče iz prakse", None)])}
      <p class="eyebrow">Priče iz prakse</p>
      <h1>Stvarni rezultati sa stvarnim partnerima.</h1>
      <p class="lead">Kako smo s gradovima, općinama i ustanovama riješili konkretne izazove: od nabave energije do punionica u selima.</p>
    </div>
  </section>
  <section class="s" aria-labelledby="sve-h">
    <div class="wrap">
      <h2 class="sr-only" id="sve-h">Sve priče</h2>
      {feature_html(f, True)}
      {grid(rest)}
    </div>
  </section>
''' + P.contact('Upit', 'Imate sličan <span class="g">izazov</span>?', 'Javite nam se. Predložit ćemo kako ga zajedno riješiti.')
    ld = {"@context": "https://schema.org", "@graph": [{"@type": "CollectionPage", "name": "Priče iz prakse", "url": 'https://rea-sjever.hr/price-iz-prakse/', "about": P.org()}, P.ld_crumbs([("Naslovnica", ""), ("Priče iz prakse", 'price-iz-prakse/')], 'price')]}
    return P.page('price-iz-prakse', 'Priče iz prakse · REA Sjever', 'Stvarni rezultati REA Sjever s gradovima, općinama i ustanovama: izazov, rješenje, brojke i rezultati.', body, 'price', ld).replace('</head>', CASE_CSS + '\n</head>', 1)

def feature_html(s, first=False):    # first: slika je na prvom ekranu (popis priča), pa se učitava odmah
    figs = ''.join(f'<div><b>{e(b["v"])}</b><span>{e(b["t"])}</span></div>' for b in (s.get('brojke') or [])[:2])
    img = f'<span class="im">{pic(s["_img"], main_alt(s), HIGH if first else LAZY, HALF)}</span>' if s.get('_img') else '<span></span>'
    return f'<a class="feature" href="prica-{s["slug"]}.html" data-reveal>{img}<span><span class="eyebrow" style="color:var(--green-ink)">Istaknuto · {e(s.get("sektor"))}</span><h3>{e(s["naslov"])}</h3><p>{e(s.get("kratko"))}</p><span class="mini-figs">{figs}</span><span class="go">Pročitajte priču →</span></span></a>'

def home_section(name):
    if not stories: return ''
    f, *rest = [BY[x] for x in HOME[name]]
    return f'''  <!-- Priče iz prakse (po uzoru na case studies) -->
  <section class="s" id="price" aria-labelledby="price-h">
    <div class="wrap">
      <div class="s-head"><div data-reveal><p class="eyebrow">Priče iz prakse</p><h2 id="price-h">Stvarni rezultati sa stvarnim partnerima.</h2></div><a class="pill pill--line" href="price-iz-prakse.html" data-reveal style="--i:1">Sve priče ({len(stories)}) <span class="arr" aria-hidden="true">→</span></a></div>
      {feature_html(f)}
      {grid(rest)}
    </div>
  </section>
'''

TEASER = {'javne-ustanove': 'objedinjena-nabava-36-suncanih-elektrana'}   # škole, vrtići, dvorane (A6, nalaz 7)
def teaser_for(svc):
    s = BY.get(TEASER.get(svc)) or next((x for x in stories if x.get('usluga') == svc), None)
    if not s: return ''
    img = f'<span class="im">{pic(s["_img"])}</span>' if s.get('_img') else '<span></span>'
    return f'''  <section class="s" aria-label="Priča iz prakse" style="padding-top:0"><div class="wrap"><a class="story-teaser" href="prica-{s["slug"]}.html" data-reveal>{img}<span><span class="eyebrow" style="color:var(--green-ink)">Priča iz prakse</span><h3>{e(s["naslov"])}</h3><span class="go">Pročitajte priču →</span></span></a></div></section>
'''

# ---------- sastavljanje ----------
if DIST.exists(): shutil.rmtree(DIST)
(DIST / 'img').mkdir(parents=True)
prep_images(DIST / 'img')
for f in P.OUT.glob('*.html'): shutil.copy(f, DIST / f.name)
for s in stories:
    (DIST / f'prica-{s["slug"]}.html').write_text(story_page(s), encoding='utf-8')
if stories: (DIST / 'price-iz-prakse.html').write_text(list_page(), encoding='utf-8')

# vrijedi za sve stranice: fokus ostaje u otvorenom izborniku; bez JS-a gumb „Izbornik” vodi na popis poveznica pri dnu
LINKS = [('usluge', 'Usluge'), ('price-iz-prakse', 'Priče iz prakse'), ('projekti', 'Projekti'), ('novosti', 'Novosti'), ('gradovi-i-opcine', 'Gradovi i općine'), ('javne-ustanove', 'Javne ustanove'), ('gradani', 'Građani'), ('poduzeca', 'Poduzeća'), ('o-nama', 'O nama'), ('kontakt', 'Kontakt')]
SITE_CSS = """<style>
  html { scroll-padding-block: 6rem 7rem; }
  html:not(.js) .menu-btn { display: none; }
  @media (max-height: 560px) { .cue, .mreza .hud { display: none; } aside[aria-label="Verzije naslovnice"] p { bottom: 2px !important; } }
  .njs-btn { display: none; background: var(--blue); color: #fff; border-radius: 999px; padding: 0.85rem 1.2rem; font-weight: 600; font-size: 0.93rem; text-decoration: none; }
  @media (max-width: 1180px) { .njs-btn { display: inline-flex; } }
  .njs { background: var(--ink); color: #fff; padding: 2.5rem var(--pad) 1rem; }
  .njs ul { list-style: none; margin: 0; padding: 0; display: flex; flex-wrap: wrap; gap: 0.4rem 1.6rem; }
  .njs a { display: inline-block; padding: 0.5rem 0; font-weight: 600; }
</style>"""
TRAP = """<script>
(() => {   /* otvoreni izbornik: pozadina je inert (vidi menuInert), a Tab i Shift+Tab kruže unutar njega */
  const m = document.getElementById('menu'); if (!m) return;
  addEventListener('keydown', (e) => {
    if (e.key !== 'Tab' || !m.classList.contains('is-open')) return;
    const f = [...m.querySelectorAll('a[href], button')].filter((x) => x.offsetParent !== null || x.getClientRects().length), a = f[0], z = f[f.length - 1], c = document.activeElement;
    if (!m.contains(c)) { e.preventDefault(); a.focus(); }
    else if (e.shiftKey && c === a) { e.preventDefault(); z.focus(); }
    else if (!e.shiftKey && c === z) { e.preventDefault(); a.focus(); }
  });
})();
(() => {   /* shema nabave: rezervira visinu najduljeg koraka da gumb i crtež ne skaču */
  const box = document.querySelector('.ojn__step'), lis = [...document.querySelectorAll('.o-steps > li')]; if (!box || !lis.length) return;
  const fit = () => {
    if (!box.offsetWidth) return;
    const c = box.cloneNode(true); c.style.cssText = `position:absolute;visibility:hidden;min-height:0;width:${box.offsetWidth}px`; box.parentElement.appendChild(c);
    let h = 0; for (const li of lis) { c.querySelector('[data-o-t]').textContent = li.querySelector('.t').textContent; c.querySelector('[data-o-b]').textContent = li.querySelector('.d').textContent; h = Math.max(h, c.offsetHeight); }
    c.remove(); box.style.minHeight = Math.ceil(h) + 'px';
  };
  fit(); document.fonts?.ready.then(fit); let w = innerWidth; addEventListener('resize', () => { if (innerWidth !== w) { w = innerWidth; fit(); } });
})();
</script>"""
def everywhere(name, t):
    for a, b in (("function closeMenu() { if (!menu.classList.contains('is-open')) return;", "const menuInert = (on) => [...document.body.children].forEach((x) => { if (x !== menu && !/^(SCRIPT|STYLE|NOSCRIPT)$/.test(x.tagName)) x.inert = on; });\n  function closeMenu() { if (!menu.classList.contains('is-open')) return; menuInert(false);"),
                 ("menuBtn.addEventListener('click', () => { menu.classList.add('is-open');", "menuBtn.addEventListener('click', () => { menu.classList.add('is-open'); menuInert(true);")):
        assert t.count(a) == 1, (name, a); t = t.replace(a, b)
    t = t.replace('font-display:swap', 'font-display:block')      # font je ugrađen u stranicu: nema čekanja, a nema ni pomaka pri zamjeni
    t = t.replace('</head>', SITE_CSS + '\n</head>', 1)
    t, k = re.subn(r'(<button class="menu-btn"[^>]*>Izbornik</button>)', r'\1<noscript><a class="njs-btn" href="#izbornik-bez-js">Izbornik</a></noscript>', t, count=1); assert k == 1, name
    nj = '<noscript><nav class="njs" id="izbornik-bez-js" aria-label="Izbornik"><ul>' + ''.join(f'<li><a href="{u}.html">{x}</a></li>' for u, x in LINKS) + '</ul></nav></noscript>\n'
    t = t.replace('<footer>', nj + '<footer>', 1).replace('</body>', TRAP + '\n</body>', 1)
    if name == 'index-kkz.html':      # druga verzija naslovnice: svoj naslov, opis i canonical
        t = re.sub(r'<title>[^<]*</title>', '<title>REA Sjever · Naslovnica B: Koprivničko-križevačka županija</title>', t, count=1)
        t = re.sub(r'<meta name="description" content="[^"]*" />', '<meta name="description" content="Druga verzija naslovnice koncepta, s naglaskom na gradove i općine Koprivničko-križevačke županije." />', t, count=1)
        t = t.replace('<link rel="canonical" href="https://rea-sjever.hr/" />', '<link rel="canonical" href="https://rea-sjever.hr/naslovnica-kkz/" />', 1)
    t = t.replace('<title>Akcijski plan energetske učinkovitosti i godišnja izvješća · Usluge ·', '<title>Akcijski plan energetske učinkovitosti ·', 1)
    if len(re.search(r'<title>([^<]*)', t).group(1)) > 65: t = t.replace(' · Usluge · REA Sjever</title>', ' · REA Sjever</title>', 1)
    return t

# česti zadaci: zadnji red popunjava širinu i kad broj zadataka nije djeljiv s tri
TASKS_CSS = '@media (min-width: 961px) { .tasks-grid li:last-child:nth-child(3n+1) { grid-column: 1 / -1; } .tasks-grid li:last-child:nth-child(3n+1) a { min-height: 0; } .tasks-grid li:last-child:nth-child(3n+2) { grid-column: span 2; } .rel a:last-child:nth-child(3n+1) { grid-column: 1 / -1; min-height: 0; } }'
for f in DIST.glob('*.html'):
    t = f.read_text(encoding='utf-8'); t0 = t
    if not stories: break
    # izbornik: „Priče iz prakse” umjesto „Nabava energije” (nabava ostaje u Uslugama)
    t = re.sub(r'<li><a href="(#ojn|objedinjena-javna-nabava-elektricne-energije-i-prirodnog-plina\.html)"( aria-current="page")?>Nabava energije</a></li>',
               lambda m: '<li><a href="price-iz-prakse.html"' + (' aria-current="page"' if f.name.startswith(('price-', 'prica-')) else '') + '>Priče iz prakse</a></li>', t, count=1)
    t = t.replace('<span class="grp">Što nudimo</span>', '<span class="grp">Što nudimo</span>\n  <a href="price-iz-prakse.html">Priče iz prakse</a>', 1)
    if f.name in ('index.html', 'index-kkz.html'):
        i = t.find('  <!-- Iz prakse -->'); j = t.find('  <!-- Alati -->')
        if i > 0 and j > i: t = t[:i] + home_section(f.name) + t[j:]
        t = t.replace("const mini = document.querySelector('[data-mini]');", "const mini = document.querySelector('[data-mini]'); if (mini) {")
        t = re.sub(r"(const mb = mini\.getBBox\(\); mini\.setAttribute\('viewBox', `[^`]*`\);)", r"\1 }", t)
        t = t.replace('</head>', CASE_CSS + '\n</head>', 1)
    else:
        svc = f.stem
        tz = teaser_for(svc)
        if tz and '<section class="contact dark" id="kontakt"' in t and not f.name.startswith(('prica-', 'price-')):
            t = t.replace('  <section class="contact dark" id="kontakt"', tz + '  <section class="contact dark" id="kontakt"', 1)
            t = t.replace('</head>', CASE_CSS + '\n</head>', 1)
    if f.name == 'gradovi-i-opcine.html':     # „Iz prakse” vodi na priču, ne na uslugu
        t, k = re.subn(r'(<p class="band-p">Zajednički SECAP.*?</p><a class="pill pill--green" href=")[^"]+(">)Više ', r'\1prica-zajednicki-secap-sedam-opcina.html\2Pročitajte priču ', t, count=1, flags=re.S); assert k == 1
    if f.stem == 'objedinjena-javna-nabava-elektricne-energije-i-prirodnog-plina':   # na stranici usluge gumb vodi na kontakt, ne na istu stranicu
        t, k = re.subn(r'(<a class="pill pill--green" href=")[^"]+(">Uključite se u objedinjenu nabavu)', r'\1#kontakt\2', t); assert k == 1
    if f.stem in ('gradovi-i-opcine', 'javne-ustanove'): t = t.replace('</head>', '<style>' + TASKS_CSS + '</style>\n</head>', 1)
    if f.name.startswith(('prica-', 'price-')) and 'claude:search' not in t:
        t = re.sub(r'(</title>)', r'\1\n<meta name="claude:search" content="' + e(P.SEARCH) + '" />\n<meta name="robots" content="noindex, nofollow" />', t, count=1)
        t = t.replace('</body>', P.BADGE + '\n</body>', 1)
    t = everywhere(f.name, t)
    if t != t0: f.write_text(t, encoding='utf-8')
html_all = ''.join(f.read_text(encoding='utf-8') for f in DIST.glob('*.html'))
for f in (DIST / 'img').glob('*.jpg'):
    if f'img/{f.name}' not in html_all: f.unlink()
print(DIST, ':', len(list(DIST.glob('*.html'))), 'stranica ·', len(stories), 'priča ·', len(list((DIST / 'img').glob('*.jpg'))), 'slika')
