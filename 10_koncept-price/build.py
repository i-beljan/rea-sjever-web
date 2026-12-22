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
        'index-kkz.html': ['punionice-cetiri-ruralne-opcine', 'zajednicki-secap-sedam-opcina', 'vrtic-loptica-nabava-inovacija', 'bolnica-koprivnica-nova-kotlovnica']}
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
# putanja img/… je datoteka iz ovog projekta (kadrovi iz videa agencije), http(s) se preuzima jednom u img/
# izrezi: (lijevo, gore, desno, dolje); d = desktop 4:3, m = mobitel, f = istaknuta priča na popisu
IZREZ = {'ludbreg-vrtic-radost': {'d': (60, 0, 1020, 720), 'm': (0, 70, 1040, 720)},
         'virovitica-dvorac-pejacevic': {'d': (178, 0, 885, 530), 'm': (106, 0, 954, 530), 'f': (150, 0, 921, 530)},
         'loptica-prije-poslije': {'d': (110, 0, 1491, 1036), 'm': (0, 120, 1545, 989)},
         'loptica-ulaz': {'d': (330, 0, 1370, 780)}, 'virovitica-bolnica': {'d': (0, 0, 715, 536)}, 'virovitica-palaca-pejacevic': {'d': (0, 44, 806, 648)},
         'prica-varazdin-mapa-solarnog-potencijala': {'d': (640, 140, 1200, 560)},          # obris grada, bez prerezanog sučelja
         'prica-punionice-cetiri-ruralne-opcine-2': {'d': (0, 480, 1200, 1380)}, 'prica-virovitica-putovnice-za-obnovu-2': {'d': (0, 165, 1600, 1365)}}
ALT = {'varazdin-mapa-solarnog-potencijala': 'Mapa solarnog potencijala: obris Grada Varaždina s krovovima označenima žutom bojom',
       'vrtic-loptica-nabava-inovacija': 'Isti vrtić prije obnove (lijevo) i nakon nje (desno), s novim pročeljem.',
       'bolnica-koprivnica-nova-kotlovnica': 'Crtež: tri bloka kotlova ukupne snage 3,5 MW unutar obrisa prijašnjih kotlova od 10,5 MW'}
POTPIS = {'bolnica-koprivnica-nova-kotlovnica': 'Crtež u omjeru snaga: 10,5 i 3,5 MW'}
# ljudi: potpis ugovora, konferencija i nagrada stoje uz izjavu; izvornici su u img/
LJUDI = {'objedinjena-nabava-36-suncanih-elektrana': ('prica-objedinjena-nabava-36-suncanih-elektrana.jpg', None, 'Završna konferencija projekata ispred Geotehničkog fakulteta u Varaždinu, 10. 4. 2024.'),
         'virovitica-sedam-suncanih-elektrana': ('prica-virovitica-sedam-suncanih-elektrana-2.jpg', None, 'Potpisivanje ugovora za izgradnju elektrana u Virovitici, 31. 5. 2023.'),
         'vrtic-loptica-nabava-inovacija': ('prica-vrtic-loptica-nabava-inovacija.jpg', (592, 8, 1582, 750), 'Tim s priznanjem Procura+ Awards 2020 za Grad Koprivnicu')}
GAL_BEZ = {'img/video/koprivnica-os-antun-nemcic.jpg'}      # ta je fotografija velika slika na naslovnici Hrvatska
SRC, SIZE = {}, {}
HIGH = 'fetchpriority="high"'; HALF = '(max-width: 900px) 92vw, 48vw'; FULL = '92vw'; LAZY = 'loading="lazy"'
def asset(name, path, crop=None):
    SRC[f'{name}.jpg'] = (path, crop); return f'{name}.jpg'
def take(x, name, key='d'):     # x: {url, …} iz JSON-a → ime slike u DIST/img
    u = x['url']; path = HERE / u if u.startswith('img/') else IMG / fetch(u, name)
    return asset(name, path, IZREZ.get(path.stem, {}).get(key))
for s in stories:
    sl, base = s['slug'], f'prica-{s["slug"]}'
    s['_mob'] = s['_feat'] = None
    if (s.get('slika') or {}).get('url'):
        s['_img'] = take(s['slika'], base)
        cr = IZREZ.get(SRC[s['_img']][0].stem, {})
        if 'm' in cr: s['_mob'] = take(s['slika'], base + '-m', 'm')
        if 'f' in cr: s['_feat'] = take(s['slika'], base + '-f', 'f')
    elif (IMG / f'{base}.jpg').exists(): s['_img'] = asset(base, IMG / f'{base}.jpg')      # crtež umjesto fotografije
    else: s['_img'] = None
    dod = list(enumerate(s.get('slike_dodatne') or []))
    s['_extra'], s['_gal'] = [], []
    if s.get('galerija'):
        s['_gal'] = [(take(x, f'{base}-g{i + 1}'), x) for i, x in enumerate([d for _, d in dod] + [g for g in s['galerija'] if g['url'] not in GAL_BEZ])]
    else: s['_extra'] = [(take(x, f'{base}-{i + 2}'), x.get('potpis') or x.get('alt', '')) for i, x in dod[:1] if x.get('url')]
    if sl in LJUDI: s['_ljudi'] = (asset(base + '-ljudi', IMG / LJUDI[sl][0], LJUDI[sl][1]), LJUDI[sl][2])
VELIKA = {'img': asset('naslovna-36-elektrana', HERE / 'img/video/koprivnica-os-antun-nemcic.jpg'), 'm': asset('naslovna-36-elektrana-m', HERE / 'img/video/koprivnica-os-antun-nemcic.jpg', (374, 0, 1031, 493)),
          'alt': 'Sunčani paneli na kosom krovu OŠ Antun Nemčić Gostovinski u Koprivnici, u pozadini grad', 'potpis': 'OŠ Antun Nemčić Gostovinski, Koprivnica: 30,6 kWp'}
def prep_images(out):       # izvornici se ne mijenjaju; slika se nikad ne povećava. JPEG je pričuva, WebP dolazi u širinama 480, 720 i punoj
    for name, (path, crop) in SRC.items():
        im = Image.open(path).convert('RGB')
        if crop: im = im.crop(crop)
        if im.width > 1280: im = im.resize((1280, round(im.height * 1280 / im.width)), Image.LANCZOS)
        im.save(out / name, 'JPEG', quality=78, progressive=True, optimize=True); SIZE[name] = im.size
        if (out / name).stat().st_size > 235_000: im.save(out / name, 'JPEG', quality=70, progressive=True, optimize=True)
        for w in widths(name):
            v = im if w == im.width else im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
            v.save(out / f'{name[:-4]}-{w}.webp', 'WEBP', quality=78, method=6)
def widths(fn): return [w for w in (480, 720) if w < SIZE[fn][0] - 80] + [SIZE[fn][0]]
def webp(fn, sizes, media=''): return f'<source type="image/webp"{media} srcset="{", ".join(f"img/{fn[:-4]}-{w}.webp {w}w" for w in widths(fn))}" sizes="{sizes}" width="{SIZE[fn][0]}" height="{SIZE[fn][1]}" />'
def pic(fn, alt='', extra='loading="lazy"', sizes='(max-width: 620px) 92vw, (max-width: 1000px) 46vw, 32vw', mob=None):
    w, h = SIZE[fn]; m = ' media="(max-width: 900px)"'
    ms = webp(mob, '92vw', m) + f'<source{m} srcset="img/{mob}" width="{SIZE[mob][0]}" height="{SIZE[mob][1]}" />' if mob else ''
    return f'<picture>{ms}{webp(fn, sizes)}<img src="img/{fn}" alt="{e(alt)}" width="{w}" height="{h}" decoding="async" {extra} /></picture>'
def main_alt(s): return ALT.get(s['slug']) or (s.get('slika') or {}).get('alt')
def caption(x): return e(x.get('potpis')) + (f' · {e(x["autor"])}' if x.get('autor') else '')

def gallery(s):
    if not s['_gal']: return ''
    lis = ''.join(f'<li><figure>{pic(fn, x.get("alt"), sizes="(max-width: 700px) 92vw, 46vw")}<figcaption>{e(x.get("potpis"))}</figcaption></figure></li>' for fn, x in s['_gal'])
    v = s.get('video'); aut = next((x['autor'] for _, x in s['_gal'] if x.get('autor')), '')
    foot = (f'<a href="{e(v["url"])}" rel="noopener">Pogledajte snimku iz zraka na YouTubeu ({e(v["trajanje"])}) <span aria-hidden="true">↗</span></a><span>Kadrovi iz videa REA Sjever, 2024.</span>' if v else f'<span>Fotografije: {e(aut)}</span>' if aut else '')
    return f'''  <section class="s" style="padding-top:0" aria-label="Fotografije">
    <div class="wrap"><ul class="gal gal--{len(s["_gal"])}" data-reveal>{lis}</ul>{f'<p class="gal-src">{foot}</p>' if foot else ''}</div>
  </section>'''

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
  picture { display: contents; }
  .case-hero .did, .stories-grid p, .feature p { text-wrap: pretty; }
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
  .case-hero__fig { margin: 0; } .case-hero__fig figcaption { margin-top: 0.8rem; color: var(--on-dark-2); font-size: 0.92rem; }
  .case-hero__fig .pp { display: grid; grid-template-columns: 1fr 1fr; color: #fff; margin-bottom: 0.3rem; } .case-hero__fig .pp b { font-weight: 600; } .case-hero__fig .pp b + b { padding-left: 0.3rem; }
  @media (max-width: 900px) { .case-hero__grid { grid-template-columns: 1fr; } .case-hero__fig { order: -1; } .case-hero__img { aspect-ratio: 16 / 10; } .case-hero__img.is-wide { aspect-ratio: 16 / 9; } }
  .gal { list-style: none; margin: 0; padding: 0; display: grid; grid-template-columns: 1fr 1fr; gap: 1.6rem 1rem; } .gal--3 { grid-template-columns: repeat(3, 1fr); }
  .gal figure { margin: 0; } .gal img { display: block; width: 100%; height: auto; aspect-ratio: 4 / 3; object-fit: cover; border-radius: 24px; } .gal figcaption { margin-top: 0.7rem; color: var(--muted); font-size: 0.95rem; }
  .gal-src { display: flex; flex-wrap: wrap; gap: 0.4rem 2rem; margin: 1.6rem 0 0; color: var(--muted); font-size: 0.95rem; } .gal-src a { color: var(--blue); font-weight: 600; text-underline-offset: 4px; }
  @media (max-width: 700px) { .gal { grid-template-columns: 1fr; } }
  .quote--foto { display: grid; grid-template-columns: minmax(0, 1.25fr) minmax(0, 1fr); gap: clamp(1.5rem, 4vw, 4rem); align-items: center; background: var(--paper-2); border-radius: 28px; padding: clamp(1rem, 2vw, 1.4rem); } .quote--foto .quote { background: none; padding: clamp(1rem, 2.5vw, 2.4rem); }
  .quote--foto .foto { margin: 0; } .quote--foto .foto img { display: block; width: 100%; height: auto; aspect-ratio: 4 / 3; object-fit: cover; border-radius: 20px; } .quote--foto .foto figcaption { margin: 0.7rem 0.3rem 0.2rem; color: var(--muted); font-size: 0.9rem; }
  @media (max-width: 860px) { .quote--foto { grid-template-columns: 1fr; } .quote--foto .foto { order: -1; } }
  /* istaknuta priča na naslovnici Hrvatska: slika se prikazuje najviše u izvornoj širini (1136 px), ostatak je tinta */
  .bigf { position: relative; display: flex; align-items: center; height: 493px; border-radius: 28px; overflow: hidden; background: var(--ink); color: #fff; text-decoration: none; margin-bottom: clamp(2rem, 4vw, 3rem); }
  .bigf .im img { position: absolute; right: 0; top: 0; width: min(100%, 1136px); height: 100%; object-fit: cover; object-position: 60% 60%; }
  .bigf .im::after { --x: max(0px, calc(100% - 1136px)); content: ''; position: absolute; inset: 0; background: linear-gradient(90deg, rgb(4 26 44) 0, rgb(4 26 44) var(--x), rgb(4 26 44 / 0.88) calc(var(--x) + 8rem), rgb(4 26 44 / 0.66) 48%, rgb(4 26 44 / 0) 74%); }
  .bigf .tx { position: relative; padding: 2rem clamp(1.6rem, 4vw, 3.4rem); max-width: 40rem; } .bigf .eyebrow { color: var(--green); }
  .bigf h3 { font-size: clamp(1.7rem, 2.9vw, 2.6rem); line-height: 1.05; letter-spacing: -0.035em; text-wrap: balance; } .bigf p { margin: 0.9rem 0 0; color: #dbe5ec; max-width: 30rem; }
  .bigf .mini-figs { display: flex; gap: 2.4rem; margin-top: 1.4rem; } .bigf .mini-figs b { display: block; font-size: clamp(2.6rem, 4vw, 3.6rem); line-height: 0.95; letter-spacing: -0.05em; color: var(--green); } .bigf .mini-figs span { display: block; margin-top: 0.3rem; font-size: 0.92rem; color: #dbe5ec; max-width: 12rem; }
  .bigf .go { display: inline-block; margin-top: 1.4rem; font-weight: 600; } .bigf:hover .go, .bigf:focus-visible .go { text-decoration: underline; text-underline-offset: 5px; }
  .bigf .cap { position: absolute; right: 1.2rem; bottom: 0.9rem; font-size: 0.82rem; color: #fff; background: rgb(4 26 44 / 0.78); border-radius: 8px; padding: 0.25rem 0.6rem; }
  @media (max-width: 900px) { .bigf { display: block; height: auto; } .bigf .im { display: block; position: relative; } .bigf .im img { position: static; width: 100%; height: auto; aspect-ratio: 4 / 3; } .bigf .im::after { display: none; } .bigf .cap { right: auto; left: 1.2rem; bottom: 0.7rem; } .bigf .tx { padding: 1.5rem 1.4rem 1.7rem; } .bigf .mini-figs { display: grid; grid-template-columns: 1fr 1fr; gap: 1rem; } }
  .case-sec { display: grid; grid-template-columns: minmax(0, 0.42fr) minmax(0, 1fr); gap: clamp(1.5rem, 5vw, 5rem); align-items: start; }
  .case-sec h2 { font-size: clamp(2rem, 3.4vw, 3rem); line-height: 1; }
  .case-sec .prose p.sub { margin: 0 0 1.2rem; line-height: 1.5; font-family: var(--mono); font-size: 0.74rem; letter-spacing: 0.14em; text-transform: uppercase; color: var(--blue); }
  .case-sec .prose p { max-width: 44rem; }
  .case-sec .prose p.sub + p { color: var(--text); font-size: clamp(1.15rem, 1.5vw, 1.35rem); line-height: 1.45; letter-spacing: -0.012em; }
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
  .quote blockquote p { text-indent: -0.45em; }
  .quote blockquote p::before { content: '„'; color: var(--green-ink); }
  .quote blockquote p::after { content: '”'; color: var(--green-ink); }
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
  .stories-grid .fig, .story-teaser .fig { display: flex; gap: 0.6rem; align-items: baseline; }
  .stories-grid .fig b, .story-teaser .fig b { white-space: nowrap; color: var(--green-ink); font-size: clamp(2.4rem, 3.4vw, 3.2rem); line-height: 0.95; letter-spacing: -0.05em; }
  .stories-grid .fig span, .story-teaser .fig > span { color: var(--muted); font-size: 0.95rem; line-height: 1.35; }
  img[src*="mapa-solarnog-potencijala"]:not([src*="potencijala-2"]) { filter: saturate(0.6); }
  .stories-grid li, .feature { scroll-margin-top: 6rem; }
  .rm .stories-grid img, .rm .feature img { transform: none !important; transition: none; }
  /* popis bez fotografija */
  .story-rows { list-style: none; margin: 0; padding: 0; border-top: 1px solid var(--text); }
  .story-rows li { border-bottom: 1px solid var(--line); }
  .story-rows a { display: grid; grid-template-columns: minmax(8rem, 0.32fr) minmax(0, 1fr) auto; gap: clamp(1rem, 3vw, 3rem); align-items: center; padding: 1.5rem 0; text-decoration: none; }
  .story-rows b { font-size: clamp(2.6rem, 4.6vw, 4rem); line-height: 0.9; letter-spacing: -0.05em; color: var(--green-ink); white-space: nowrap; }
  .story-rows strong { display: block; font-size: clamp(1.2rem, 1.9vw, 1.6rem); line-height: 1.15; letter-spacing: -0.025em; color: var(--blue); text-wrap: balance; }
  .story-rows .tx span { display: block; margin-top: 0.35rem; color: var(--muted); font-size: 0.95rem; }
  .story-rows .go { color: var(--blue); font-weight: 600; font-size: 1.4rem; transition: transform 0.25s var(--ease); }
  .story-rows a:hover .go { transform: translateX(6px); } .rm .story-rows a:hover .go { transform: none; }
  .story-rows a:hover strong, .story-rows a:focus-visible strong { text-decoration: underline; text-underline-offset: 4px; }
  @media (max-width: 620px) { .story-rows a { grid-template-columns: 5.6rem minmax(0, 1fr); gap: 1rem; align-items: start; padding: 1.2rem 0; } .story-rows b { font-size: 2.3rem; } .story-rows b.dug { font-size: 1.4rem; line-height: 1.15; letter-spacing: -0.03em; } .story-rows .go { display: none; } }
  /* popis priča: karta */
  .sub-hero:has(.where) { padding-bottom: clamp(2.5rem, 4vw, 4rem); }
  .where { display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 0.85fr); gap: clamp(2rem, 5vw, 5rem); align-items: center; }
  .where__fig { margin: 0; } .where__fig figcaption { margin-top: 0.8rem; color: var(--on-dark-2); font-size: 0.82rem; }
  .where__map { display: block; width: 100%; max-height: 68svh; }
  .where__map .hr { fill: rgb(255 255 255 / 0.04); stroke: rgb(238 242 245 / 0.5); stroke-width: 1.2; vector-effect: non-scaling-stroke; }
  .where__map [data-g] { fill: var(--green); transition: opacity 0.2s; } .rm .where__map [data-g] { transition: none; }
  .where__map.is-hi [data-g]:not(.hi) { opacity: 0.25; }
  .where__list { list-style: none; margin: 2rem 0 0; padding: 0; display: grid; grid-template-columns: 1fr 1fr; column-gap: 2rem; max-width: 38rem; }
  .where__list a { display: block; height: 100%; padding: 0.7rem 0; border-top: 1px solid var(--line-dark); text-decoration: none; }
  .where__list b { display: block; color: #fff; font-weight: 600; line-height: 1.25; } .where__list a:hover b, .where__list a:focus-visible b { text-decoration: underline; text-underline-offset: 4px; }
  .where__list span { color: var(--on-dark-2); font-size: 0.9rem; }
  @media (max-width: 860px) { .where { grid-template-columns: 1fr; gap: 1.6rem; } .where__map { max-height: 34svh; } .where__list { display: none; } }
  .teasers { display: grid; gap: 1rem; } .story-teaser .eyebrow { color: var(--green-ink); } .story-teaser .fig { margin-top: 0.2rem; }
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
  @media (max-width: 620px) { .feature .mini-figs { display: grid; grid-template-columns: 1fr 1fr; gap: 1rem; } }
  .story-teaser { transition: background 0.25s; } .story-teaser:hover, .story-teaser:focus-visible { background: #dcd7ca; } .story-teaser:hover h3, .story-teaser:focus-visible h3 { text-decoration: underline; text-underline-offset: 4px; text-decoration-thickness: 2px; }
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

# do 880 px crtež miruje na kadru koji objašnjava: p = položaj u sceni, vb = izrez, note/alt = opis onoga što se tada vidi (bez unosa: završni kadar)
MOB = {'varazdin-50-energetskih-pregleda-kucanstava': {'p': 0.64, 'vb': '0 0 640 400', 'note': 'Shematski prikaz doma · zeleno = dijelovi paketa', 'alt': 'Presjek jednog doma s označenim dijelovima paketa: tuš ručka, perlator, brtve, termostatski ventil, LED žarulja i razdjelnik.'},
       'bolnica-koprivnica-nova-kotlovnica': {'p': 1, 'vb': '14 112 616 420'},
       'varazdin-mapa-solarnog-potencijala': {'p': 0.64, 'vb': '0 0 640 470', 'note': 'Krovovi su ilustracija, ne podaci s mape', 'alt': 'Ilustracija krovova: jedan je odabran, a uz njega je popis podataka iz izračuna: preporučena snaga, trošak ulaganja, ušteda energije i CO₂ te isplativost.'},
       'zajednicki-secap-sedam-opcina': {'p': 0.33, 'alt': 'Karta sedam općina, svaka s oznakom zasebnog dokumenta, a pokraj njih jedan zajednički SECAP.'}}
def story_scene(s):
    h = P.scene_html(f'prica-{s["slug"]}').replace('class="scene"', 'class="scene price"', 1)
    m = MOB.get(s['slug'])
    if m:
        h = h.replace('<section ', f'<section data-m="{e(json.dumps({k: v for k, v in m.items() if k != "note"}, ensure_ascii=False))}" ', 1)
        if m.get('note'): h = re.sub(r'<p class="scene__note">(.*?)</p>', lambda x: f'<p class="scene__note note-d">{x[1]}</p><p class="scene__note note-m">{e(m["note"])}</p>', h, count=1)
    return h

def still_scene(page):      # do 880 px scena miruje na zadanom kadru (MOB), i uz smanjeni pokret; pri promjeni širine ponovno se iscrta
    a = "if (reduced) { set(1); lis.forEach((li) => li.classList.add('on')); return; }\n    set(0); drive(sec, set);"
    assert a in page, 'predložak scene u 08 se promijenio'
    return page.replace(a, """const still = matchMedia('(max-width: 880px)'), M = sec.dataset.m ? JSON.parse(sec.dataset.m) : {}, VB = svg.getAttribute('viewBox'), AL = svg.getAttribute('aria-label');
    const go = (p) => { const m = still.matches; svg.toggleAttribute('data-mob', m); svg.setAttribute('viewBox', (m && M.vb) || VB); svg.setAttribute('aria-label', (m && M.alt) || AL); set(m ? (M.p ?? 1) : p); };
    if (reduced) { const f = () => { go(1); lis.forEach((li) => li.classList.add('on')); }; f(); still.addEventListener('change', f); return; }
    go(0); const d = drive(sec, go); still.addEventListener('change', () => { go(0); d.force(); });""", 1)

def sources(s):             # samo javni http(s) URL-ovi; interne putanje iz istog polja ne ispisuju se
    out = []
    for x in s.get('izvori') or []:
        u = x.split()[0]
        if not re.match(r'https?://', u): continue
        out.append((u, IZVORI.get(u) or re.sub(r'^https?://(www\.)?', '', u).rstrip('/')))
    return list(dict.fromkeys((u, re.sub(r'(?<=\d\.) (?=\d)|(?<=vijest,) ', '\u00a0', n)) for u, n in out))

def related(s, n=3):        # najprije polje „povezane”, zatim ostale po redoslijedu
    pick = [x for x in (s.get('povezane') or []) if x in BY and x != s['slug']]
    k = next(i for i, x in enumerate(stories) if x['slug'] == s['slug'])      # krećemo od sljedeće priče, da se posvuda ne nude iste
    pick += [x['slug'] for x in stories[k + 1:] + stories[:k] if x['slug'] not in pick]
    return [BY[x] for x in pick[:n]]

def grid(items):            # uredna mreža za svaki broj kartica: redovi po tri, ostatak u redovima po dvije
    n = len(items); half = {0: 0, 1: 4, 2: 2}[n % 3] if n > 1 else 0
    return '<ul class="stories-grid">' + ''.join(story_card(x, i, i >= n - half) for i, x in enumerate(items)) + '</ul>'

# gdje slab broj ne smije voditi (A6): na kartici i naslovnici punionice vode brojem punionica u radu, 49 punjenja ide drugo
LEAD = {'punionice-cetiri-ruralne-opcine': {'v': '4', 't': 'javne punionice u radu', 't_kartica': 'javne punionice u radu'}}
def figs_of(s):
    b = s.get('brojke') or []
    x = LEAD.get(s['slug'])
    return ([x] + b if x and b and b[0]['v'] != x['v'] else b)

def lab(p, s, d='o'): return f'aria-labelledby="{p}-{s["slug"]}" aria-describedby="{p}{d}-{s["slug"]}"'      # ime poveznice je samo naslov, ostalo je opis
def story_rows(items):      # popis bez fotografija: naslovnica i „Još priča”
    return '<ul class="story-rows">' + ''.join(f'<li data-reveal><a href="prica-{s["slug"]}.html" {lab("r", s)}><b{" class=" + chr(34) + "dug" + chr(34) if len(b["v"]) > 6 else ""}>{e(b["v"])}</b><span class="tx"><strong id="r-{s["slug"]}">{e(s["naslov"])}</strong><span id="ro-{s["slug"]}">{e(b.get("t_kartica") or b["t"])}</span></span><span class="go" aria-hidden="true">→</span></a></li>' for s in items for b in [figs_of(s)[0]]) + '</ul>'

def story_card(s, i=0, half=False):
    sl = s['slug']; b = (figs_of(s) or [{}])[0]
    fig = f'<span class="fig"><b>{e(b.get("v"))}</b><span>{e(b.get("t_kartica") or b.get("t"))}</span></span>' if b.get('v') else ''
    img = f'<span class="im">{pic(s["_img"], **({"sizes": "(max-width: 620px) 92vw, 47vw"} if half else {}))}</span>' if s.get('_img') else ''
    return f'<li id="{sl}"{" class=" + chr(34) + "half" + chr(34) if half else ""} data-reveal style="--i:{i % 3}"><a href="prica-{sl}.html" {lab("k", s)}>{img}{fig}<h3 id="k-{sl}">{e(s["naslov"])}</h3><p id="ko-{sl}">{e(s.get("kratko"))}</p><span class="go">Pročitajte priču</span></a></li>'

def story_page(s):
    slug = s['slug']
    others = related(s)
    sli = s.get('slika') or {}
    cap = POTPIS.get(slug) or caption(sli)
    if 'prije-poslije' in sli.get('url', ''): cap = f'<span class="pp"><b>Lijevo: prije obnove</b><b>Desno: nakon obnove</b></span><span>{e(sli.get("autor"))}</span>'
    hero_img = f'<figure class="case-hero__fig"><div class="case-hero__img{" is-wide" if "prije-poslije" in sli.get("url", "") else ""}">{pic(s["_img"], main_alt(s), HIGH, HALF, s["_mob"])}</div>{f"<figcaption>{cap}</figcaption>" if cap else ""}</figure>' if s.get('_img') else ''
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
    if s['_gal']: parts.append(gallery(s))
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
        fig = f'''<figure class="quote" style="margin:0"><blockquote><p style="margin:0">{e(q["tekst"])}</p></blockquote><figcaption><b>{e(q.get("ime"))}</b>{e(q.get("funkcija"))}{f' · <a href="{e(q["izvor_url"])}" rel="noopener">izvor izjave</a>' if q.get('izvor_url') else ''}</figcaption></figure>'''
        if s.get('_ljudi'):
            fn, kap = s['_ljudi']
            fig = f'<div class="quote--foto" data-reveal>{fig}<figure class="foto">{pic(fn, sizes="(max-width: 860px) 88vw, 38vw")}<figcaption>{e(kap)}</figcaption></figure></div>'
        else: fig = fig.replace('<figure class="quote"', '<figure class="quote" data-reveal', 1)
        parts.append(f'  <section class="s" style="padding-top:0" aria-label="Izjava naručitelja"><div class="wrap">{fig}</div></section>')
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
      {story_rows(others)}
    </div>
  </section>''')
    parts.append(P.contact(f'Upit: {short(s)}', 'Želite slično i <span class="g">kod vas</span>?', 'Javite nam se. Upit prosljeđujemo osobi koja vodi uslugu.'))
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "Article", "headline": s['naslov'], "description": s.get('kratko'), **({"image": f'https://rea-sjever.hr/price-iz-prakse/img/{s["_img"]}'} if s.get('_img') else {}), "author": P.org(), "publisher": P.org(), "inLanguage": "hr", "url": f'https://rea-sjever.hr/price-iz-prakse/{slug}/'},
        P.ld_crumbs([("Naslovnica", ""), ("Priče iz prakse", 'price-iz-prakse/'), (s['naslov'], f'price-iz-prakse/{slug}/')], slug)]}
    page = P.page(f'price-iz-prakse/{slug}', f'{short(s)} · Priče iz prakse · REA Sjever', P.desc_of(s.get('kratko')), '\n'.join(parts), 'price', ld)
    return (still_scene(page) if scene else page).replace('</head>', STORY_CSS + '\n</head>', 1)

def list_page():
    if not stories: return ''
    f, rest = stories[0], stories[1:]
    wl, wm = where_html()
    body = f'''  <section class="sub-hero">
    <div class="wrap where"><div>
      {P.crumbs([("Naslovnica", "index.html"), ("Priče iz prakse", None)])}
      <p class="eyebrow">Priče iz prakse</p>
      <h1>Stvarni rezultati sa stvarnim partnerima.</h1>
      <p class="lead">Kako smo s gradovima, općinama i ustanovama riješili konkretne izazove: od nabave energije do punionica u selima.</p>
      {wl}</div>
      {wm}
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
    return P.page('price-iz-prakse', 'Priče iz prakse · REA Sjever', 'Stvarni rezultati REA Sjever s gradovima, općinama i ustanovama: izazov, rješenje, brojke i rezultati.', body, 'price', ld, JS_WHERE).replace('</head>', CASE_CSS + '\n</head>', 1)

def feature_html(s, first=False):    # first: slika je na prvom ekranu (popis priča), pa se učitava odmah
    sl = s['slug']; figs = ''.join(f'<div><b>{e(b["v"])}</b><span>{e(b["t"])}</span></div>' for b in figs_of(s)[:2])
    img = f'<div class="im">{pic(s["_feat"] or s["_img"], "", HIGH if first else LAZY, HALF, s["_mob"])}</div>' if s.get('_img') else ''
    return f'<a class="feature" id="{sl}" href="prica-{sl}.html" {lab("f", s)} data-reveal>{img}<div><span class="eyebrow" style="color:var(--green-ink)">Istaknuto · {e(s.get("sektor"))}</span><h3 id="f-{sl}">{e(s["naslov"])}</h3><p id="fo-{sl}">{e(s.get("kratko"))}</p><div class="mini-figs">{figs}</div><span class="go">Pročitajte priču →</span></div></a>'

def feature_big(s):         # naslovnica Hrvatska: jedna velika slika iz zraka, tekst na tamnoj strani
    sl = s['slug']; figs = ''.join(f'<div><b>{e(b["v"])}</b><span>{e(b["t"])}</span></div>' for b in figs_of(s)[:2])
    return f'<a class="bigf" id="{sl}" href="prica-{sl}.html" {lab("f", s)} data-reveal><div class="im">{pic(VELIKA["img"], "", LAZY, "(max-width: 1200px) 92vw, 1136px", VELIKA["m"])}<span class="cap">{e(VELIKA["potpis"])}</span></div><div class="tx"><span class="eyebrow">Istaknuto · {e(s.get("sektor"))}</span><h3 id="f-{sl}">{e(s["naslov"])}</h3><p id="fo-{sl}">{e(s.get("kratko"))}</p><div class="mini-figs">{figs}</div><span class="go">Pročitajte priču →</span></div></a>'

def home_section(name):
    if not stories: return ''
    f, *rest = [BY[x] for x in HOME[name]]
    return f'''  <!-- Priče iz prakse (po uzoru na case studies) -->
  <section class="s" id="price" aria-labelledby="price-h" style="padding-top:0">
    <div class="wrap">
      <div class="s-head"><div data-reveal><p class="eyebrow">Priče iz prakse</p><h2 id="price-h">Stvarni rezultati sa stvarnim partnerima.</h2></div><a class="pill pill--line" href="price-iz-prakse.html" data-reveal style="--i:1">Sve priče ({len(stories)}) <span class="arr" aria-hidden="true">→</span></a></div>
      {feature_big(f) if name == 'index.html' else feature_html(f)}
      {story_rows(rest)}
    </div>
  </section>
'''

TEASER = {'javne-ustanove': ['objedinjena-nabava-36-suncanih-elektrana', 'bolnica-koprivnica-nova-kotlovnica'],   # škole, vrtići, dvorane; bolnica
          'gradovi-i-opcine': ['objedinjena-nabava-36-suncanih-elektrana'],     # uz SECAP u pojasu „Iz prakse”: priča izvan KKŽ
          'gradani': ['varazdin-50-energetskih-pregleda-kucanstava', 'varazdin-mapa-solarnog-potencijala'],
          'projekt-our-cee': ['virovitica-putovnice-za-obnovu'], 'projekt-baunow': ['varazdin-mapa-solarnog-potencijala']}
def teaser_for(svc, tight=True):    # tight: odjeljak iznad je na papiru, pa razmak ne treba dvaput
    sl = [BY[x] for x in TEASER.get(svc, []) if x in BY] or [x for x in stories if x.get('usluga') == svc][:1]
    if not sl: return ''
    def one(s):
        b = figs_of(s)[0]
        sl = s['slug']; im = f'<div class="im">{pic(s["_img"], sizes=HALF)}</div>' if s.get('_img') else ''
        return f'<a class="story-teaser" href="prica-{sl}.html" {lab("t", s)} data-reveal>{im}<div><span class="eyebrow">{"Slična mapa: Varaždin" if svc == "projekt-baunow" else "Priča iz prakse"}</span><span class="fig" id="to-{sl}"><b>{e(b["v"])}</b><span>{e(b.get("t_kartica") or b["t"])}</span></span><h3 id="t-{sl}">{e(s["naslov"])}</h3><span class="go">Pročitajte priču →</span></div></a>'
    return f'''  <section class="s" aria-label="{'Priče' if len(sl) > 1 else 'Priča'} iz prakse"{' style="padding-top:0"' if tight else ''}><div class="wrap teasers">{"".join(one(s) for s in sl)}</div></section>
'''

def put_teaser(name, t):     # na projektu odmah iza scene; drugdje ispred čestih pitanja, a gdje ih nema ispred kontakta
    k = t.find('  <section class="s" aria-labelledby="cilj-h"') if name.startswith('projekt-') else -1
    if k > 0:
        tz = teaser_for(name, tight=False).replace('<section class="s"', '<section class="s" style="padding-bottom:0"', 1)
        return t[:k] + tz + t[k:] if tz else t
    k = t.find('  <section class="s" id="pitanja"')
    if k < 0: k = t.find('  <section class="contact dark" id="kontakt"')
    if k < 0: return t
    prev = t[:k].rfind('<section ')
    tag = t[prev:t.index('>', prev)]
    tz = teaser_for(name, tight=not re.search(r'band|steps-sec|scene|stage', tag))
    return t[:k] + tz + t[k:] if tz else t

# ---------- popis: gdje su priče nastale (imena mjesta su iz priča; granice iz 08/podaci/karta_hr.json) ----------
WHERE = [('Virovitica', 'Dvije priče', 'virovitica-sedam-suncanih-elektrana', ['Virovitica']),
         ('Varaždin', 'Dvije priče', 'varazdin-mapa-solarnog-potencijala', ['Varaždin']),
         ('Koprivnica', 'Dvije priče', 'vrtic-loptica-nabava-inovacija', ['Koprivnica']),
         ('Koprivnička Podravina', 'Zajednički SECAP', 'zajednicki-secap-sedam-opcina', ['Legrad', 'Đelekovec', 'Hlebine', 'Gola', 'Novigrad Podravski', 'Peteranec', 'Koprivnički Ivanec']),
         ('Kalnik, Gola, Ferdinandovac i Gornja Rijeka', 'Punionice', 'punionice-cetiri-ruralne-opcine', ['Kalnik', 'Gola', 'Ferdinandovac', 'Gornja Rijeka']),
         ('Od Belog Manastira do Hvara', '36 sunčanih elektrana', 'objedinjena-nabava-36-suncanih-elektrana', ['Đakovo', 'Beli Manastir', 'Hvar', 'Varaždin', 'Koprivnica', 'Križevci', 'Ludbreg', 'Vrbovec', 'Virovitica',
           'Vidovec', 'Legrad', 'Ferdinandovac', 'Đelekovec', 'Novigrad Podravski', 'Virje', 'Majur'])]   # drugi red: male općine iz rezultata priče; Ljubešćice nema u izvoru granica, što piše u potpisu karte
def where_html():
    k = json.loads((K / 'podaci' / 'karta_hr.json').read_text(encoding='utf-8')); at = {}
    for i, w in enumerate(WHERE):
        for n in w[3]: at.setdefault(n, []).append(i)
    d = {re.sub('^(Grad|Općina) ', '', m['n']): m['d'] for m in k['m'] if m.get('d')}
    assert all(n in d for n in at), 'mjesto nije na karti'
    ps = ''.join(f'<path d="{d[n]}" data-g="{" ".join(map(str, g))}" />' for n, g in at.items())
    li = ''.join(f'<li><a href="#{s}" data-w="{i}"><b>{e(a)}</b><span>{e(b)}</span></a></li>' for i, (a, b, s, _) in enumerate(WHERE))
    return (f'<ul class="where__list" aria-label="Gdje su priče nastale">{li}</ul>',
            f'<figure class="where__fig"><svg class="where__map" viewBox="0 0 {k["W"]:g} {k["H"]:g}" aria-hidden="true"><path class="hr" d="{k["hr"]}" />{ps}</svg><figcaption>Označeni su gradovi i općine koje priče imenuju, osim Ljubešćice, čija granica nije u izvoru karte. Granice: geoBoundaries / © OpenStreetMap</figcaption></figure>')
JS_WHERE = r"""
  /* popis: prelazak ili fokus na mjesto ističe njegove gradove i općine na karti */
  const wmap = document.querySelector('.where__map');
  document.querySelectorAll('.where__list a').forEach((a) => {
    const on = () => { wmap.classList.add('is-hi'); wmap.querySelectorAll('[data-g]').forEach((p) => p.classList.toggle('hi', p.dataset.g.split(' ').includes(a.dataset.w))); }, off = () => wmap.classList.remove('is-hi');
    a.addEventListener('pointerenter', on); a.addEventListener('focus', on); a.addEventListener('pointerleave', off); a.addEventListener('blur', off);
  });
"""

# ---------- sastavljanje ----------
if DIST.exists(): shutil.rmtree(DIST)
(DIST / 'img').mkdir(parents=True)
prep_images(DIST / 'img')
for f in P.OUT.glob('*.html'): shutil.copy(f, DIST / f.name)
for s in stories:
    (DIST / f'prica-{s["slug"]}.html').write_text(story_page(s), encoding='utf-8')
if stories: (DIST / 'price-iz-prakse.html').write_text(list_page(), encoding='utf-8')

# ---------- naslovnica KKŽ: što radimo u vašoj općini (samo popisi objavljeni na stranicama usluga i u pričama) ----------
KKZ = json.loads((K.parent / '03_dizajn' / 'predlosci' / '_izvor' / 'karta_kkz.json').read_text(encoding='utf-8'))
def opcine():
    gradovi = {'Koprivnica', 'Križevci', 'Đurđevac'}
    def grupe(s): return [(g['k'], set(g['stavke'])) for g in P.pages[s]['reference']['skupine']]
    O, SE, RA, IS = P.OJN, 'akcijski-plan-energetski-i-klimatski-odrzivog-razvitka-secap', 'plan-rasvjete-akcijski-plan-gradnje-rekonstrukcije-vanjske-rasvjete', 'upravljanje-i-odrzavanje-informacijskog-sustava-za-gospodarenje-energijom-isge'
    out = []
    for m in KKZ['m']:
        n = m['n']; pun = ('Grad ' if n in gradovi else 'Općina ') + n; it = []
        en = [k for k, g in grupe(O) if pun in g]
        if en: it.append(('Objedinjena nabava ' + ('struje i plina' if len(en) == 2 else 'struje' if 'struja' in en[0].lower() or 'električna' in en[0].lower() else 'plina'), O))
        for k, g in grupe(SE):
            if pun in g: it.append(('Zajednički SECAP sedam općina' if 'ajednički' in k else 'SECAP', SE))
        if any(pun in g for _, g in grupe(RA)): it.append(('Plan rasvjete', RA))
        if any(pun in g for _, g in grupe(IS)): it.append(('ISGE: praćenje potrošnje', IS))
        if n == 'Koprivnica': it += [('Obnova vrtića Loptica', 'prica-vrtic-loptica-nabava-inovacija'), ('Nova kotlovnica Opće bolnice', 'prica-bolnica-koprivnica-nova-kotlovnica'), ('Klimatsko potvrđivanje projekata', 'klimatsko-potvrdivanje'), ('Mapa solarnog potencijala krovova', 'https://www.solarnamapa.hr/')]
        if n in ('Koprivnica', 'Križevci', 'Legrad', 'Ferdinandovac', 'Đelekovec', 'Novigrad Podravski', 'Virje'): it.append(('Sunčana elektrana na javnoj zgradi', 'prica-objedinjena-nabava-36-suncanih-elektrana'))
        if n in ('Kalnik', 'Gola', 'Ferdinandovac', 'Gornja Rijeka'): it.append(('Javna punionica za električna vozila', 'prica-punionice-cetiri-ruralne-opcine'))
        if n == 'Legrad': it.append(('Mapa solarnog potencijala i PITAI', 'projekt-baunow'))
        assert bool(it) == (m['c'] > 0), n        # mora se slagati s kartom suradnje (20 od 25)
        out.append((n, pun, it))
    abc = 'aăbcčćdđefghijklmnopqrsštuvwxyzž'
    return sorted(out, key=lambda x: (not x[1].startswith('Grad'), [abc.find(c) for c in x[0].lower()]))
def opcine_html():
    L = opcine(); opt = lambda p: ''.join(f'<option value="{e(n)}">{e(n)}</option>' for n, pun, _ in L if pun.startswith(p))
    lis = ''.join(f'<li data-o="{e(n)}"><b>{e(pun)}</b>' + ('<ul>' + ''.join((f'<li><a href="{h}" rel="noopener">{e(x)} <span aria-hidden="true">↗</span></a></li>' if h.startswith('http') else f'<li><a href="{h}.html">{e(x)} <span aria-hidden="true">→</span></a></li>') for x, h in it) + '</ul>' if it else '<p>Nije na popisu suradnje (prosinac 2026.). Možemo početi, na primjer, ovime:</p><ul><li><a href="objedinjena-javna-nabava-elektricne-energije-i-prirodnog-plina.html">Objedinjena nabava struje i plina <span aria-hidden="true">→</span></a></li><li><a href="plan-rasvjete-akcijski-plan-gradnje-rekonstrukcije-vanjske-rasvjete.html">Plan rasvjete <span aria-hidden="true">→</span></a></li><li><a href="#kontakt">Javite nam se <span aria-hidden="true">→</span></a></li></ul>') + '</li>' for n, pun, it in L)
    return f'''  <!-- Što radimo u vašoj općini -->
  <section class="s opc" id="vasa-opcina" aria-labelledby="opc-h">
    <div class="wrap opc__grid">
      <div class="opc__tx">
        <p class="eyebrow">Koprivničko-križevačka županija</p>
        <h2 id="opc-h">Što radimo u vašoj općini?</h2>
        <label class="opc__l" for="opc-s">Odaberite grad ili općinu</label>
        <select class="opc__s" id="opc-s"><option value="">Odaberite…</option><optgroup label="Gradovi">{opt('Grad')}</optgroup><optgroup label="Općine">{opt('Općina')}</optgroup></select>
        <div class="opc__r" aria-live="polite"><p class="opc__p">Surađujemo s 20 od 25 gradova i općina županije. Možete odabrati i klikom na karti.</p><ul class="opc__all">{lis}</ul></div>
      </div>
      <svg class="opc__map" aria-hidden="true" data-opc-map data-reveal style="--i:1"></svg>
    </div>
    <p class="wrap opc__n"><span class="opc__lg"><i></i>surađujemo</span><span class="opc__lg"><i class="ne"></i>nije na popisu suradnje</span><br />Prema popisima objavljenima na stranicama usluga i u pričama iz prakse. Granice: geoBoundaries / © OpenStreetMap</p>
  </section>

'''
OPCINE_JS = """<script>
(() => {   /* izbornik općina: odabir ispisuje usluge i ističe jedinicu na karti */
  const s = document.getElementById('opc-s'), svg = document.querySelector('[data-opc-map]'), lis = [...document.querySelectorAll('.opc__all > li')], hint = document.querySelector('.opc__p');
  const D = JSON.parse(document.getElementById('map-data').textContent), NS = 'http://www.w3.org/2000/svg', P = {};
  D.m.forEach((m) => { const p = document.createElementNS(NS, 'path'); p.setAttribute('d', m.d); if (m.c > 0) p.setAttribute('class', 'on'); p.addEventListener('click', () => { s.value = m.n; go(); }); svg.append(p); P[m.n] = p; });
  const t = document.createElementNS(NS, 'text'); t.setAttribute('text-anchor', 'middle'); svg.append(t);
  const b = svg.getBBox(); svg.setAttribute('viewBox', `${b.x - 6} ${b.y - 6} ${b.width + 12} ${b.height + 12}`);
  function go() {
    const v = s.value; hint.hidden = !!v; lis.forEach((l) => { l.hidden = l.dataset.o !== v; });
    Object.values(P).forEach((p) => p.classList.remove('sel')); t.textContent = '';
    if (P[v]) { P[v].classList.add('sel'); svg.append(P[v], t); const r = P[v].getBBox(), w = svg.viewBox.baseVal; t.textContent = v; const h = t.getBBox().width / 2 + 8; t.setAttribute('x', Math.min(w.x + w.width - h, Math.max(w.x + h, r.x + r.width / 2))); t.setAttribute('y', r.y > w.y + 50 ? r.y - 10 : r.y + r.height + 30); }
  }
  s.addEventListener('change', go); go();
})();
</script>"""

# vrijedi za sve stranice: fokus ostaje u otvorenom izborniku; bez JS-a gumb „Izbornik” vodi na popis poveznica pri dnu
LINKS = [('usluge', 'Usluge'), ('price-iz-prakse', 'Priče iz prakse'), ('projekti', 'Projekti'), ('novosti', 'Novosti'), ('gradovi-i-opcine', 'Gradovi i općine'), ('javne-ustanove', 'Javne ustanove'), ('gradani', 'Građani'), ('poduzeca', 'Poduzeća'), ('o-nama', 'O nama'), ('kontakt', 'Kontakt')]
SITE_CSS = """<style>
  html { scroll-padding-block: 6rem 7rem; }
  @media (max-height: 800px) { .cue { display: none !important; } }
  .band + .s { padding-top: clamp(5rem, 9.5vw, 8.5rem) !important; }
  .contact h2 .g { white-space: nowrap; }
  footer { padding-bottom: 4rem; } @media (max-width: 860px) { footer { padding-bottom: 5.5rem; } }
  @media (max-width: 620px) { aside .dug { display: none; } .cue { display: none; } }
  .row-story { display: table; margin-top: 0.45rem; font-size: 0.95rem; font-weight: 600; color: var(--blue); } .ptable td:first-child a.row-story, .plist a.row-story { text-decoration: underline; text-underline-offset: 4px; text-decoration-thickness: 1px; }
  /* fokus: plavi obrub na papiru (7,1:1), zeleni na tamnom i plavom */
  :focus-visible { outline-color: var(--blue); }
  :is(.menu, .nav-links, .mreza, .ojn, .scene, .sub-hero, .case-hero, .contact, .band, .tline, .njs, .bigf, footer, aside, .chat) :focus-visible, .bigf:focus-visible { outline-color: var(--green); }
  .nav :is(.pill, .menu-btn, .brand, .njs-btn):focus-visible { outline: 3px solid #fff; outline-offset: 2px; box-shadow: 0 0 0 8px var(--ink); }
  /* scene usluga i projekata na mobitelu: u sredini zaslona, čitljive oznake */
  .scene svg .mob { display: none; }
  @media (max-width: 880px) {
    .js:not(.rm) .scene:not(.price) .scene__pin { align-items: center; padding-top: 4rem; } .scene:not(.price) .scene__art svg { max-height: 48svh; }
    .scene:not(.price) svg .sc-k { font-size: 20px; letter-spacing: 0.04em; } .scene:not(.price) svg .sc-s { font-size: 21px; }
    [data-scene="projekt-cross-ev"] svg .sc-k { font-size: 25px !important; letter-spacing: 0 !important; } [data-scene="projekt-cross-ev"] svg .sc-s { font-size: 26px !important; } [data-scene="projekt-cross-ev"] svg [data-pins-label] { transform: translateY(48px); }
    [data-scene="projekt-cross-ev"] svg text[y="186"].sc-k { transform: translateY(14px); }
    [data-scene="projekt-ruralmed-mobility"] svg .rm-lbl { font-size: 27px; } [data-scene="projekt-ruralmed-mobility"] svg [data-kw] .sc-k { font-size: 19px; letter-spacing: 0.02em; } [data-scene="projekt-ruralmed-mobility"] svg [data-kw] .sc-t { font-size: 24px; }
  }
  .s-head p.eyebrow { font-size: 0.72rem; margin: 0 0 1.2rem; color: var(--green-ink); }
  .contact--kratko { padding-bottom: clamp(3rem, 6vw, 5rem); }
  @media (min-width: 861px) { .rel:has(> :nth-child(2):last-child) { grid-template-columns: 1fr 1fr; } }
  .group .more.proof { display: flex; align-items: center; min-height: 44px; padding-top: 0.6rem; font-family: var(--font); font-size: 0.98rem; font-weight: 600; letter-spacing: -0.01em; text-transform: none; }
  .group .more + .more.proof { margin-top: 0; }
  /* izbornik općina (naslovnica KKŽ) */
  .opc { padding-bottom: 0 !important; }
  .opc__grid { display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1fr); gap: clamp(2rem, 6vw, 6rem); align-items: start; }
  .opc h2 { font-size: clamp(2rem, 3.6vw, 3.3rem); line-height: 1.02; text-wrap: balance; }
  .opc__l { display: block; margin: 1.8rem 0 0.5rem; font-weight: 600; }
  .opc__s { width: 100%; max-width: 26rem; min-height: 3.2rem; padding: 0.7rem 1rem; font: 500 1.1rem var(--font); color: var(--text); background: #fff; border: 1.5px solid var(--text); border-radius: 12px; }
  .opc__r { margin-top: 1.4rem; min-height: 15rem; } .opc__p { margin: 0; color: var(--muted); max-width: 26rem; }
  .opc__all { list-style: none; margin: 0; padding: 0; } .opc__all [hidden] { display: none; }
  .opc__all b { font-size: 1.35rem; letter-spacing: -0.025em; } .opc__all p { color: var(--muted); margin: 0.4rem 0 0; } .opc__all p a { color: var(--blue); }
  .opc__all ul { list-style: none; margin: 0.5rem 0 0; padding: 0; max-width: 32rem; } .opc__all ul li { border-top: 1px solid var(--line); } .opc__all ul a { display: flex; justify-content: space-between; gap: 1rem; padding: 0.65rem 0; color: var(--blue); font-weight: 600; text-decoration: none; } .opc__all ul a:hover { text-decoration: underline; text-underline-offset: 4px; }
  .opc__map { width: 100%; height: auto; } .opc__map path { fill: #fff; fill-opacity: 0.55; stroke: var(--paper); stroke-width: 2; cursor: pointer; } .opc__map path.on { fill: #a9cf83; fill-opacity: 1; } .opc__map path:hover { fill: #8cc354; fill-opacity: 1; } .opc__map path.sel { fill: var(--blue); fill-opacity: 1; stroke: var(--paper); }
  .opc__map text { font: 700 24px var(--font); fill: var(--text); paint-order: stroke; stroke: var(--paper); stroke-width: 7px; stroke-linejoin: round; pointer-events: none; }
  .opc__lg { display: inline-flex; align-items: center; gap: 0.45rem; margin: 0 1.2rem 0.5rem 0; } .opc__lg i { width: 14px; height: 14px; border-radius: 4px; background: #a9cf83; } .opc__lg i.ne { background: #fbfaf7; box-shadow: inset 0 0 0 1px rgb(11 30 45 / 0.25); }
  .opc__n { margin-top: 1.2rem; color: var(--muted); font-size: 0.85rem; }
  html:not(.js) :is(.opc__s, .opc__l, .opc__p, .opc__map) { display: none; } html:not(.js) .opc__grid { grid-template-columns: 1fr; } html:not(.js) .opc__all { columns: 3 16rem; column-gap: 3rem; } html:not(.js) .opc__all > li { break-inside: avoid; margin-bottom: 1.4rem; } html:not(.js) .opc__all ul a { padding: 0.3rem 0; }
  @media (max-width: 860px) { .opc__grid { grid-template-columns: 1fr; gap: 0; } .opc__tx { display: contents; } .opc__map { order: 1; max-height: 40svh; margin-top: 1rem; } .opc__l { order: 2; } .opc__s { order: 3; } .opc__r { order: 4; } .opc__s { max-width: none; } .opc__r { min-height: 0; } }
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
    for u, loc in P.LOCAL.items():       # i stranice priča: lokalne stranice umjesto stare (npr. „Naš tim” u podnožju)
        if (DIST / loc).exists(): t = re.sub(r'(<a\b[^>]*?\shref=")' + re.escape(u) + '"', lambda m: m.group(1) + loc + '"', t)
    if not name.startswith('index') and name != 'kontakt.html':     # golemi natpis ostaje na naslovnicama i Kontaktu
        t = re.sub(r'\s*<div class="wordbox".*?</div>', '', t, flags=re.S)
        a = 'fit(); document.fonts?.ready.then(fit); new ResizeObserver(fit).observe(wm.parentElement);'; assert t.count(a) == 1, name
        t = t.replace(a, 'if (wm) { ' + a + ' }').replace('<section class="contact dark"', '<section class="contact dark contact--kratko"')
    t = t.replace('>Koncept · naslovnica: ', '><span>Koncept<span class="dug"> · naslovnica</span>:</span> ')
    t = re.sub(r'>(A|B) · (Hrvatska|KKŽ)</a>', r'>\1<span class="dug"> · \2</span></a>', t)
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
PROOF = [('objedinjena-nabava-36-suncanih-elektrana', '36 elektrana, jedan postupak'), ('zajednicki-secap-sedam-opcina', 'sedam općina, jedan SECAP'), ('virovitica-putovnice-za-obnovu', 'plan obnove u Virovitici'), ('varazdin-50-energetskih-pregleda-kucanstava', '50 pregleda kućanstava')]
for f in DIST.glob('*.html'):
    t = f.read_text(encoding='utf-8'); t0 = t
    if not stories: break
    # izbornik: „Priče iz prakse” umjesto „Nabava energije” (nabava ostaje u Uslugama)
    t = re.sub(r'<li><a href="(#ojn|objedinjena-javna-nabava-elektricne-energije-i-prirodnog-plina\.html)"( aria-current="page")?>Nabava energije</a></li>',
               lambda m: '<li><a href="price-iz-prakse.html"' + (' aria-current="page"' if f.name.startswith(('price-', 'prica-')) else '') + '>Priče iz prakse</a></li>', t, count=1)
    t = t.replace('<span class="grp">Što nudimo</span>', '<span class="grp">Što nudimo</span>\n  <a href="price-iz-prakse.html">Priče iz prakse</a>', 1)
    if f.name in ('index.html', 'index-kkz.html'):
        i = t.find('  <!-- Iz prakse -->'); j = t.find('  <!-- Alati -->')
        assert 0 < i < j; t = t[:i] + t[j:]                 # odjeljak „Iz prakse” zamjenjuju priče, i to prije usluga
        i = t.index('  <!-- Usluge -->'); t = t[:i] + home_section(f.name) + t[i:]
        for (sl, txt), gn in zip(PROOF, ('01', '02', '03', '04')):       # uz svaku skupinu usluga jedan dokaz
            a = t.index(f'<span class="gn">{gn}</span>'); z = t.index('</article>', a)
            t = t[:z].rstrip() + f'\n          <a class="more proof" href="prica-{sl}.html">Iz prakse: {e(txt)} →</a>\n        ' + t[z:]
        t = t.replace("const mini = document.querySelector('[data-mini]');", "const mini = document.querySelector('[data-mini]'); if (mini) {")
        t = re.sub(r"(const mb = mini\.getBBox\(\); mini\.setAttribute\('viewBox', `[^`]*`\);)", r"\1 }", t)
        t = t.replace('</head>', CASE_CSS + '\n</head>', 1)
    else:
        t1 = put_teaser(f.stem, t) if not f.name.startswith(('prica-', 'price-')) else t
        if t1 != t:
            t = t1
            t = t.replace('</head>', CASE_CSS + '\n</head>', 1)
    if f.name == 'gradovi-i-opcine.html':     # „Iz prakse” vodi na priču, ne na uslugu
        t, k = re.subn(r'(<p class="band-p">Zajednički SECAP.*?</p><a class="pill pill--green" href=")[^"]+(">)O usluzi SECAP ', r'\1prica-zajednicki-secap-sedam-opcina.html\2Pročitajte priču ', t, count=1, flags=re.S); assert k == 1
    if f.stem == 'objedinjena-javna-nabava-elektricne-energije-i-prirodnog-plina':   # na stranici usluge gumb vodi na kontakt, ne na istu stranicu
        t, k = re.subn(r'(<a class="pill pill--green" href=")[^"]+(">Uključite se u objedinjenu nabavu)', r'\1#kontakt\2', t); assert k == 1
    if f.name == 'projekti.html':        # projekti koji imaju priču vode na nju, ne na staru stranicu
        for u, sl in (('one-sun-connecting-north-and-south', 'objedinjena-nabava-36-suncanih-elektrana'), ('solar-roofs-for-green-virovitica', 'virovitica-sedam-suncanih-elektrana')):
            t, k = re.subn(rf'href="https://rea-sjever\.hr/projekti/{u}/"( rel="noopener")?', f'href="prica-{sl}.html"', t); assert k == 1, u
        link = lambda sl, tx='Pročitajte priču': f'<a class="row-story" href="prica-{sl}.html">{tx} →</a>'
        for pr, sl in (('baunow', 'varazdin-mapa-solarnog-potencijala'), ('our-cee', 'virovitica-putovnice-za-obnovu'), ('redesign', 'virovitica-putovnice-za-obnovu'), ('i-proder', 'varazdin-50-energetskih-pregleda-kucanstava'), ('ruralmed-mobility', 'punionice-cetiri-ruralne-opcine')):
            t, k = re.subn(rf'(<a href="projekt-{pr}\.html">[^<]*</a></b><span>[^<]*</span>)', lambda m: m.group(1) + (link(sl, 'Slična mapa: Varaždin') if pr == 'baunow' else link(sl)), t); assert k == 1, pr
        for nz, sl in (('Prominent MED', 'vrtic-loptica-nabava-inovacija'), ('Social Green – nastavak', 'varazdin-mapa-solarnog-potencijala'), ('Climate Action Zlatibor', 'zajednicki-secap-sedam-opcina')):
            t, k = re.subn(rf'(<li><b>(?:<a [^>]*>)?{nz}(?:</a>)?</b>.*?)(</li>)', lambda m: m.group(1) + link(sl) + m.group(2), t, count=1); assert k == 1, nz
    if f.name == 'index-kkz.html':
        i = t.index('  <!-- Za koga radimo -->'); t = t[:i] + opcine_html() + t[i:]
        t = t.replace('</body>', OPCINE_JS + '\n</body>', 1)
    if f.stem in ('gradovi-i-opcine', 'javne-ustanove'): t = t.replace('</head>', '<style>' + TASKS_CSS + '</style>\n</head>', 1)
    if f.name.startswith(('prica-', 'price-')) and 'claude:search' not in t:
        t = re.sub(r'(</title>)', r'\1\n<meta name="claude:search" content="' + e(P.SEARCH) + '" />\n<meta name="robots" content="noindex, nofollow" />', t, count=1)
        t = t.replace('</body>', P.BADGE + '\n</body>', 1)
    t = everywhere(f.name, t)
    if t != t0: f.write_text(t, encoding='utf-8')
# ---------- zajedničke datoteke: fontovi, CSS i Lenis jednom, relativnim putanjama (rade i s diska: fontovi su data: URI u CSS-u) ----------
# <link rel=stylesheet> u <head> zadržava prvi prikaz dok se CSS ne učita, pa nema bljeska
fonts = P.B.fonts.replace('font-display:swap', 'font-display:block')
(DIST / 'zajednicko.css').write_text(fonts.strip() + '\n' + P.B.lenis_css + '\n', encoding='utf-8')
(DIST / 'zajednicko.js').write_text(P.B.lenis_js.replace('<\\/', '</') + '\n', encoding='utf-8')
LINK = '<link rel="stylesheet" href="zajednicko.css" />'
main_css = None
for f in DIST.glob('*.html'):
    t = f.read_text(encoding='utf-8')
    assert t.count(fonts) == 1 and t.count(f'<script>{P.B.lenis_js}</script>') == 1, f.name
    t = t.replace(fonts, '').replace(P.B.lenis_css, '', 1).replace(f'<script>{P.B.lenis_js}</script>', '<script src="zajednicko.js"></script>')
    i = t.index('<style>'); j = t.index('</style>', i) + 8; blk = t[i:j]
    if f.name.startswith('index'): t = t[:i] + LINK + '\n' + t[i:]          # naslovnice imaju svoj CSS
    else:
        if main_css is None: main_css = blk; (DIST / 'stranice.css').write_text(blk[7:-8], encoding='utf-8')
        assert blk == main_css, f.name
        t = t[:i] + LINK + '\n<link rel="stylesheet" href="stranice.css" />' + t[j:]
    f.write_text(t, encoding='utf-8')
html_all = ''.join(f.read_text(encoding='utf-8') for f in DIST.glob('*.html'))
for f in (DIST / 'img').iterdir():
    if f'img/{f.name}' not in html_all: f.unlink()
print(DIST, ':', len(list(DIST.glob('*.html'))), 'stranica ·', len(stories), 'priča ·', len(list((DIST / 'img').glob('*.jpg'))), 'slika')
