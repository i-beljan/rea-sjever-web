"""Priprema paketa za artefakt: kopira dist/ u ../d i slikama daje kratka imena prema sadržaju (nepromijenjena slika zadržava ime)."""
import hashlib, json, pathlib, re, shutil
R = pathlib.Path(__file__).resolve().parent; S, D = R / 'dist', R.parent / 'd'
if D.exists(): shutil.rmtree(D)
shutil.copytree(S, D)
m = {}
for f in sorted((D / 'img').rglob('*')):
    if f.is_file():
        n = hashlib.sha1(f.read_bytes()).hexdigest()[:5] + f.suffix; m[f.relative_to(D).as_posix()] = 'img/' + n; f.rename(D / 'img' / n)
rx = re.compile('|'.join(re.escape(k) for k in sorted(m, key=len, reverse=True))); used = set()
def sub(x): used.add(m[x.group()]); return m[x.group()]
for f in [*D.glob('*.html'), *D.glob('*.css'), *D.glob('*.js')]:
    f.write_text(rx.sub(sub, f.read_text(encoding='utf-8')), encoding='utf-8')
for f in (D / 'img').iterdir():
    if 'img/' + f.name not in used: f.unlink()
left = {x for f in D.glob('*.html') for x in re.findall(r'img/[\w./-]+?\.(?:jpg|webp|png)', f.read_text(encoding='utf-8')) if not (D / x).exists()}
print('nedostaje:', left or '-', '| slika', len(list((D / 'img').iterdir())), '| html', len(list(D.glob('*.html'))))
