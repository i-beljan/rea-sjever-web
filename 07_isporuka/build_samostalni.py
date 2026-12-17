"""Gradi samostalne verzije predložaka: CSS, JS i logo ugrađeni u svaku HTML datoteku.
Izlaz: 07_isporuka/prototip/*.html (poveznice među stranicama rade unutar mape) + ZIP."""
import base64, re, pathlib, shutil, zipfile
ROOT = pathlib.Path(__file__).resolve().parents[1]
SRC = ROOT / '03_dizajn' / 'predlosci'
DS = ROOT / '03_dizajn' / 'design-system'
OUT = ROOT / '07_isporuka' / 'prototip'
if OUT.exists(): shutil.rmtree(OUT)
OUT.mkdir(parents=True)

def data_uri(p):
    return 'data:image/svg+xml;base64,' + base64.b64encode(p.read_bytes()).decode()

def bundle(html, base):
    def css(m):
        p = (base / m.group(1)).resolve()
        return '<style>\n' + p.read_text(encoding='utf-8') + '\n</style>'
    html = re.sub(r'<link[^>]*rel="stylesheet"[^>]*href="(\.\./design-system/[^"]+\.css)"[^>]*>', css, html)
    html = re.sub(r'<link[^>]*href="(\.\./design-system/[^"]+\.css)"[^>]*rel="stylesheet"[^>]*>', css, html)
    def js(m):
        p = (base / m.group(1)).resolve()
        code = p.read_text(encoding='utf-8').replace('</script', '<\\/script')
        return '<script>' + code + '</script>'
    html = re.sub(r'<script[^>]*src="(\.\./design-system/[^"]+\.js)"[^>]*>\s*</script>', js, html)
    html = re.sub(r'(src|href)="(\.\./design-system/assets/[^"]+\.svg)"',
                  lambda m: f'{m.group(1)}="{data_uri((base / m.group(2)).resolve())}"', html)
    html = html.replace('href="../design-system/komponente.html"', 'href="komponente.html"')
    html = html.replace('href="../predlosci/', 'href="')
    return html

for f in sorted(SRC.glob('*.html')):
    (OUT / f.name).write_text(bundle(f.read_text(encoding='utf-8'), SRC), encoding='utf-8')
k = DS / 'komponente.html'
(OUT / 'komponente.html').write_text(bundle(k.read_text(encoding='utf-8'), DS), encoding='utf-8')

left = [f.name for f in OUT.glob('*.html') if '../design-system' in f.read_text(encoding='utf-8')]
print('datoteka:', len(list(OUT.glob('*.html'))), '| preostale vanjske reference:', left)
z = ROOT / '07_isporuka' / 'REA_Sjever_prototip.zip'
with zipfile.ZipFile(z, 'w', zipfile.ZIP_DEFLATED) as zf:
    for f in sorted(OUT.glob('*.html')):
        zf.write(f, 'REA_Sjever_prototip/' + f.name)
print('zip:', z, round(z.stat().st_size / 1024), 'kB')
