"""Koncept B (po uzoru na commercialservicesgroup.com): gradi dist/index.html + dist/img/.
Fontovi, logo i favicon ugrađuju se iz koncepta 08 (build.py); fotografije su s rea-sjever.hr (img/)."""
import json, csv, re, sys, shutil, pathlib, html as H
HERE = pathlib.Path(__file__).resolve().parent
K = HERE.parent / '08_koncept-scrolltide'
sys.path.insert(0, str(K)); import build as B   # ugrađeni fontovi, logo, favicon
e = lambda s: H.escape(str(s or ''), quote=True)
src = (HERE / 'izvor.html').read_text(encoding='utf-8')
# s nama rade: gradovi i općine s popisa (CSV naručitelja) + županije
rows = list(csv.reader((K / 'podaci' / 'reference_po_JLS.csv').read_text(encoding='utf-8-sig').splitlines(), delimiter=';'))
jls, zup = [], []
for r in rows[1:]:
    if not r or not r[0].strip(): continue
    if r[0].startswith('Županije:'):
        zup = [p.strip().split(' (')[0] for p in r[0].split(':', 1)[1].split(';')]
    elif r[0].startswith(('Grad ', 'Općina ')): jls.append(r[0].strip())
names = sorted({re.sub(r'^(Grad|Općina) ', '', n) for n in jls}, key=lambda s: s.lower())
half = len(names) // 2
def row(items, zs):
    seq = [f'<span>{e(n)}</span>' for n in items] + [f'<span class="z">{e(z)} županija</span>' for z in zs]
    return '<div class="marquee__row">' + ''.join(seq * 2) + '</div>'   # dvaput za beskonačnu traku
marquee = row(names[:half], zup[:4]) + row(names[half:], zup[4:])
jls_text = f'S nama surađuje {len(jls)} gradova i općina: ' + ', '.join(names) + '. Županije: ' + ', '.join(zup) + '.'
# novosti: 4 najnovije (sadržaj A2) s fotografijama vijesti s rea-sjever.hr
nov = json.loads((K / 'podstranice' / 'sadrzaj' / 'novosti.json').read_text(encoding='utf-8'))['stavke'][:4]
hr = lambda iso: f'{int(iso[8:10])}. {int(iso[5:7])}. {iso[:4]}.'
posts = ''.join(f'<li data-reveal style="--i:{i}"><a class="post" href="{e(n["url"])}"><span class="post__img"><img src="img/vijest-{i+1}.jpg" alt="" loading="lazy" /></span><span class="post__body"><span class="post__meta"><b>{e(n.get("oznaka"))}</b><time datetime="{e(n["datum"])}">{hr(n["datum"])}</time></span><h3>{e(n["naslov"])}</h3><span class="pill pill--small">Pročitajte</span></span></a></li>' for i, n in enumerate(nov))
out = (src.replace('{{FONTS}}', B.fonts).replace('{{LOGO_SYMBOL}}', B.symbol).replace('{{FAVICON}}', B.favicon)
          .replace('{{MARQUEE}}', marquee).replace('{{JLS_TEXT}}', e(jls_text)).replace('{{POSTS}}', posts))
D = HERE / 'dist'; (D / 'img').mkdir(parents=True, exist_ok=True)
(D / 'index.html').write_text(out, encoding='utf-8')
for f in (HERE / 'img').glob('*.jpg'): shutil.copy(f, D / 'img' / f.name)
print('dist/index.html', round(len(out.encode()) / 1024), 'kB ·', len(jls), 'JLS ·', len(zup), 'županija')
