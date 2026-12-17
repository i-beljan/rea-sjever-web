"""Gradi samostalni index.html: ugrađuje logo (SVG simbol) i podatke karte."""
import json, pathlib, re
HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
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
# Lenis 1.3.31 (MIT), preuzet iz npm registra (npm pack) u vendor/lenis/ i ugrađen: nema vanjskih zahtjeva
V = HERE / 'vendor' / 'lenis'
lenis_js = re.sub(r'//# sourceMappingURL=\S+\s*$', '', (V / 'lenis.min.js').read_text(encoding='utf-8')).replace('</', '<\\/')
lenis_css = (V / 'lenis.css').read_text(encoding='utf-8').strip()
# favicon: samo znak (kompas) iz logotipa u boji, kao SVG data URI
import urllib.parse
lc = (ROOT / 'ulazi' / 'brand' / 'logo-color.svg').read_text(encoding='utf-8')
def max_x(d):
    nums = [float(n) for n in re.findall(r'-?\d+(?:\.\d+)?', d)]
    return max(nums[0::2]) if nums else 0
mark = [m for m in re.findall(r'<path[^>]*/>', lc) if max_x(re.search(r' d="([^"]+)"', m).group(1)) < 365]
fav_svg = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="218 225 146 146">' + ''.join(mark) + '</svg>'
fav_svg = re.sub(r'\s+', ' ', fav_svg).replace(' fill-opacity="1"', '').replace(' fill-rule="nonzero"', '')
favicon = 'data:image/svg+xml,' + urllib.parse.quote(fav_svg, safe='=:/(),.-')
for src_name, out_name in (('izvor.html', 'index.html'), ('izvor-kkz.html', 'index-kkz.html')):   # A: osnivači i cijela Hrvatska · B: fokus KKŽ
    src = (HERE / src_name).read_text(encoding='utf-8')
    out = src.replace('{{LENIS_JS}}', lenis_js).replace('{{LENIS_CSS}}', lenis_css).replace('{{FAVICON}}', favicon).replace('{{FONTS}}', fonts).replace('{{LOGO_SYMBOL}}', symbol).replace('{{MAP_JSON}}', json.dumps(data, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')).replace('{{MAP_HR_JSON}}', (HERE / 'podaci' / 'karta_hr.json').read_text(encoding='utf-8').replace('</', '<\\/'))
    out = out.replace('{{MAP_HR_JSON}}', (HERE / 'podaci' / 'karta_hr.json').read_text(encoding='utf-8').replace('</', '<\\/'))
    (HERE / out_name).write_text(out, encoding='utf-8')
    print(out_name, round(len(out.encode()) / 1024), 'kB')
