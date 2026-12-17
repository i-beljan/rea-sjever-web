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
import base64
F = ROOT / '04_razvoj' / 'spike' / 'A-wordpress' / 'tema' / 'rea-sjever' / 'assets' / 'fonts'
def face(fn, rng):
    b = base64.b64encode((F / fn).read_bytes()).decode()
    return "@font-face{font-family:'Hanken Grotesk';font-style:normal;font-weight:100 900;font-display:swap;src:url(data:font/woff2;base64,%s) format('woff2');unicode-range:%s}" % (b, rng)
fonts = '  /* Hanken Grotesk (OFL) — posluženo iz same stranice, bez Googlea */\n  ' + face('hanken-grotesk-latin-wght-normal.woff2', 'U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD') + '\n  ' + face('hanken-grotesk-latin-ext-wght-normal.woff2', 'U+0100-02BA,U+02BD-02C5,U+02C7-02CC,U+02CE-02D7,U+02DD-02FF,U+0304,U+0308,U+0329,U+1D00-1DBF,U+1E00-1E9F,U+1EF2-1EFF,U+2020,U+20A0-20AB,U+20AD-20C0,U+2113,U+2C60-2C7F,U+A720-A7FF')
out = src.replace('{{FONTS}}', fonts).replace('{{LOGO_SYMBOL}}', symbol).replace('{{MAP_JSON}}', json.dumps(data, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/'))
(HERE / 'index.html').write_text(out, encoding='utf-8')
print('index.html', round(len(out.encode()) / 1024), 'kB')
