"""Priprema karte suradnje za cijelu Hrvatsku (naslovnica, prva scena).

Ulazi:
  - granice gradova/općina (ADM2) i županija (ADM1): geoBoundaries gbOpen HRV, simplified (CC BY 4.0, izvor OSM)
    preuzeto u podaci/geo/ (vidi README u istoj mapi)
  - suradnja: reference objavljene na stranicama usluga (podstranice/sadrzaj/*.json)
    + razine suradnje za Koprivničko-križevačku županiju iz brošure (03_dizajn/predlosci/_izvor/karta_kkz.json)
Izlaz: podaci/karta_hr.json  { W, H, m:[{n,d,c,f,x,y,z}], zup:[{n,d,on}], hr, src }
  c = razina suradnje (0 = nema, 1, 2, 3 = tri ili više usluga/projekata)
  f = 1 za grad osnivač; x,y = središte; z = indeks županije
"""
import json, re, unicodedata, math, pathlib, collections
from shapely.geometry import shape, mapping
from shapely.ops import unary_union, transform

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
G = HERE / 'podaci' / 'geo'
# granice: geoBoundaries gbOpen HRV ADM2 u punoj rezoluciji; otoci pripojeni svojoj općini, zatim mapshaper
# (pojednostavljenje 1,5 % uz zajedničke granice susjeda, -filter-slivers -clean); županije i Hrvatska
# dobivene spajanjem istih granica, pa se crte točno poklapaju (vidi podaci/geo/README.txt)
adm2 = json.loads((G / 'jls_s.json').read_text(encoding='utf-8'))
adm1 = json.loads((G / 'zup_s.json').read_text(encoding='utf-8'))
hr1 = json.loads((G / 'hr_s.json').read_text(encoding='utf-8'))

# --- suradnja: popis naručitelja (podaci/reference_po_JLS.csv, REA Sjever, 10. 12. 2026.) ---
import csv
def norm(s):
    s = unicodedata.normalize('NFC', s).lower()
    s = re.sub(r'^(grad|općina|opicina)\s+', '', s.strip())
    s = s.split(' - ')[0]
    return re.sub(r'[\s-]+', ' ', s).strip()
ALIAS = {'hvratska dubica': 'hrvatska dubica', 'kaštelir': 'kaštelir labinci', 'veliki pisanica': 'velika pisanica'}
rows = list(csv.reader((HERE / 'podaci' / 'reference_po_JLS.csv').read_text(encoding='utf-8-sig').splitlines(), delimiter=';'))
hdr = rows[0]; jls = {}; jls_name = {}
zup_on = set(); src_line = ''
for r in rows[1:]:
    if not r or not r[0].strip(): continue
    if r[0].startswith('Županije:'):
        for part in r[0].split(':', 1)[1].split(';'):
            zup_on.add(part.strip().split(' (')[0] + ' županija')
        continue
    if r[0].startswith('Izvori:'): src_line = r[0]; continue
    if r[0].startswith(('Grad ', 'Općina ')):
        k = norm(r[0]); jls[k] = int(r[-1] or 0); jls_name[k] = r[0]

# --- projekcija: ekvirektangularna, širina ~ cos(45.3°) ---
K = math.cos(math.radians(45.3))
def proj(x, y, z=None): return (x * K, -y)
geoms = []
for f in adm2['features']:
    n = f['properties']['n'].split('#')[0]
    geoms.append((n, transform(proj, shape(f['geometry'])), f['properties']['z']))
zgeo = [(f['properties']['z'], transform(proj, shape(f['geometry']))) for f in adm1['features']]
allg = transform(proj, shape(hr1['geometries'][0] if 'geometries' in hr1 else hr1['features'][0]['geometry']))
minx, miny, maxx, maxy = allg.bounds
W = 1000.0; S = W / (maxx - minx); H = round((maxy - miny) * S, 1)
def to_svg(x, y, z=None): return ((x - minx) * S, (y - miny) * S)
TOL = 1.25  # u jedinicama karte (≈ px na širini 1000)
def path(g):
    g = transform(to_svg, g)
    polys = [g] if g.geom_type == 'Polygon' else list(getattr(g, 'geoms', []))
    out = []
    for p in polys:
        if p.is_empty or p.area < 0.25: continue
        for ring in [p.exterior] + list(p.interiors):
            c = list(ring.coords)[:-1]
            if len(c) < 3: continue
            out.append('M' + 'L'.join(f'{x:.1f} {y:.1f}' for x, y in c) + 'Z')
    return ''.join(out)

ZUP_HR = {'Osijek-Baranja': 'Osječko-baranjska', 'Vukovar-Syrmia': 'Vukovarsko-srijemska', 'Brod-Posavina': 'Brodsko-posavska', 'Virovitica-Podravina': 'Virovitičko-podravska',
          'Požega-Slavonia': 'Požeško-slavonska', 'Sisak-Moslavina': 'Sisačko-moslavačka', 'Bjelovar-Bilogora': 'Bjelovarsko-bilogorska', 'Međimurje': 'Međimurska',
          'Koprivnica-Križevci': 'Koprivničko-križevačka', 'Varaždin': 'Varaždinska', 'Krapina-Zagorje': 'Krapinsko-zagorska', 'City of Zagreb': 'Grad Zagreb',
          'Zagreb': 'Zagrebačka', 'Karlovac': 'Karlovačka', 'Primorje-Gorski Kotar': 'Primorsko-goranska', 'Lika-Senj': 'Ličko-senjska', 'Istria': 'Istarska',
          'Zadar': 'Zadarska', 'Šibenik-Knin': 'Šibensko-kninska', 'Split-Dalmatia': 'Splitsko-dalmatinska', 'Dubrovnik-Neretva': 'Dubrovačko-neretvanska'}
zup = []
for n, g in zgeo:
    hr = ZUP_HR.get(n, n)
    full = hr if hr == 'Grad Zagreb' else f'{hr} županija'
    zup.append({'n': full, 'd': path(g), 'on': 1 if full in zup_on else 0, 'g': g, 'en': n})

FOUNDERS = {'koprivnica', 'varaždin', 'virovitica'}
m = []; matched = set()
full_names = {unicodedata.normalize('NFC', v).lower(): k for k, v in jls_name.items()}
zidx = {z['en']: i for i, z in enumerate(zup)}
for n, g, zen in geoms:
    key = ALIAS.get(norm(n), norm(n))
    fk = full_names.get(unicodedata.normalize('NFC', n).lower().split(' - ')[0])
    if fk: key = fk                                     # puno ime (Grad/Općina) ima prednost: Grad Otok ≠ Općina Otok
    elif n.startswith('Grad ') and ('općina ' + key) in full_names: key = None
    elif n.startswith('Općina ') and ('grad ' + key) in full_names: key = None
    nm = jls_name.get(key, n) if key else n
    lvl = min(3, jls.get(key, 0)) if key else 0
    if key in jls and lvl: matched.add(key)
    c = g.representative_point(); cx, cy = to_svg(c.x, c.y)
    zi = zidx[zen]
    d = path(g)
    if not d: continue
    m.append({'n': nm, 'd': d, 'c': lvl, 'f': 1 if (nm and key in FOUNDERS and nm.startswith('Grad ')) else 0, 'x': round(cx, 1), 'y': round(cy, 1), 'z': zi})
# jedinice s popisa bez vlastite granice u skupu podataka: točka uz susjednu jedinicu (broje se, ne crtaju)
NEAR = {'ljubešćica': 'novi marof'}
for k in jls:
    if k not in matched:
        ref = next((x for x in m if x['n'] and norm(x['n']) == NEAR.get(k, '')), None)
        if ref: m.append({'n': jls_name[k], 'd': '', 'c': min(3, jls[k]), 'f': 0, 'x': ref['x'] + 6, 'y': ref['y'] - 4, 'z': ref['z']}); matched.add(k)
missing = [x for x in jls if x not in matched]
hr = path(allg)
for z in zup: z.pop('g'); z.pop('en')
out = {'W': W, 'H': H, 'm': m, 'zup': zup, 'hr': hr,
       'src': 'Granice: geoBoundaries (CC BY 4.0) / © OpenStreetMap. Suradnja: popis REA Sjever, 10. 12. 2026.'}
(HERE / 'podaci').mkdir(exist_ok=True)
(HERE / 'podaci' / 'karta_hr.json').write_text(json.dumps(out, ensure_ascii=False, separators=(',', ':')), encoding='utf-8')
cnt = collections.Counter(x['c'] for x in m if x['n'])
print('JLS na karti', sum(1 for x in m if x['n']), '· surađujemo', sum(1 for x in m if x['n'] and x['c'] > 0), '· razine', dict(cnt),
      '· osnivači', [x['n'] for x in m if x['f']], '· županije', [z['n'] for z in zup if z['on']], '· nepovezano', missing,
      '· kB', round(len(json.dumps(out)) / 1024))
