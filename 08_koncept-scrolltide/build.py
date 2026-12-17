"""Gradi samostalni index.html: ugrađuje logo (SVG simbol) i podatke karte."""
import json, pathlib, re
HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
src = (HERE / 'izvor.html').read_text(encoding='utf-8')
logo = (ROOT / 'ulazi' / 'brand' / 'logo-white.svg').read_text(encoding='utf-8')
vb = re.search(r'viewBox="([^"]+)"', logo).group(1)
inner = re.sub(r'^\s*<svg[^>]*>', '', logo.strip()); inner = re.sub(r'</svg>\s*$', '', inner)
inner = inner.replace('id="', 'id="lg-').replace('url(#', 'url(#lg-').replace('xlink:href="#', 'xlink:href="#lg-')
symbol = f'<svg width="0" height="0" style="position:absolute" aria-hidden="true"><symbol id="rea-logo" viewBox="{vb}">{inner}</symbol></svg>'
data = json.loads((ROOT / '03_dizajn' / 'predlosci' / '_izvor' / 'karta_kkz.json').read_text(encoding='utf-8'))
out = src.replace('{{LOGO_SYMBOL}}', symbol).replace('{{MAP_JSON}}', json.dumps(data, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/'))
(HERE / 'index.html').write_text(out, encoding='utf-8')
print('index.html', round(len(out.encode()) / 1024), 'kB')
