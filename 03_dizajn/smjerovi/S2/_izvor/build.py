"""Sastavlja samostalne HTML prototipe S2 iz predložaka.
Pokretanje: python3 -I build.py  (iz bilo kojeg direktorija)"""
import json, re, os, html
D = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.dirname(D)
BRAND = os.path.join(OUT, '..', '..', '..', 'ulazi', 'brand')
rd = lambda p: open(p, encoding='utf-8').read()

def logo(fn, label):
    s = rd(os.path.join(BRAND, fn))
    s = re.sub(r'<\?xml[^>]*\?>', '', s).strip()
    s = re.sub(r'(\d+\.\d{2})\d+', r'\1', s)              # kraći zapis koordinata
    s = s.replace('rgb(0%, 32.15%, 53.72%)', '#02528A').replace('rgb(100%, 100%, 100%)', '#fff') \
         .replace('rgb(49.80%, 73.72%, 25.88%)', '#7FBE41')
    s = re.sub(r' fill-opacity="1"| fill-rule="nonzero"', '', s)
    return s.replace('<svg ', f'<svg role="img" aria-label="{label}" focusable="false" ', 1)

ARR = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
EXT = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M14 4h6v6M20 4l-9 9M18 14v5a1 1 0 0 1-1 1H5a1 1 0 0 1-1-1V7a1 1 0 0 1 1-1h5"/></svg><span class="vh"> (vanjska stranica)</span>'
CHK = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" aria-hidden="true"><path d="m5 12 4.5 4.5L19 7"/></svg>'
IC = lambda d: f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{d}</svg>'
I_BOLT = IC('<path d="M13 2 4 14h7l-1 8 9-12h-7l1-8z"/>')
I_DOC = IC('<rect x="5" y="4" width="14" height="17" rx="2"/><path d="M9 4V3h6v1M9 12.5l2 2 4-4"/>')
I_EUR = IC('<circle cx="12" cy="12" r="9"/><path d="M15.5 8.6a4 4 0 1 0 0 6.8M7.5 11h6M7.5 13.5h6"/>')
I_PPL = IC('<circle cx="9" cy="8" r="3"/><path d="M3.5 20c0-3 2.5-5.5 5.5-5.5s5.5 2.5 5.5 5.5"/><circle cx="17" cy="9" r="2.3"/><path d="M16.5 14.2c2.4.3 4 2.3 4 4.8"/>')

JS_COMMON = """(function(){var b=document.getElementById('mnav-btn'),n=document.getElementById('mnav');if(!b)return;
b.addEventListener('click',function(){var o=b.getAttribute('aria-expanded')==='true';b.setAttribute('aria-expanded',String(!o));n.setAttribute('data-open',String(!o));});
document.addEventListener('keydown',function(e){if(e.key==='Escape'&&b.getAttribute('aria-expanded')==='true'){b.click();b.focus();}});})();"""

CAT = {3: '3 ili više usluga i projekata', 2: '2 usluge ili projekta', 1: '1 usluga ili projekt', 0: 'još ne surađujemo'}

def map_parts():
    m = json.load(open(os.path.join(D, 'karta_kkz.json'), encoding='utf-8'))
    ps, ts = [], []
    for x in m['m']:
        ps.append(f'<path class="m c{x["c"]}" data-n="{x["n"]}" data-t="{x["t"]}" data-c="{x["c"]}" d="{x["d"]}"><title>{x["n"]}: {CAT[x["c"]]}</title></path>')
        big = x['t'] == 'grad'
        cls = ('big ' if big else 'o ') + ('on3' if x['c'] == 3 else '')
        # dvorečni nazivi
        words = x['n'].split(' ')
        if len(x['n']) > 11 and len(words) > 1:
            k = len(words) // 2 if len(words) > 2 else 1
            l1, l2 = ' '.join(words[:k]), ' '.join(words[k:])
            ts.append(f'<text data-n="{x["n"]}" data-c="{x["c"]}" class="{cls}" x="{x["x"]}" y="{x["y"]-3}">{l1}<tspan x="{x["x"]}" dy="13">{l2}</tspan></text>')
        else:
            ts.append(f'<text data-n="{x["n"]}" data-c="{x["c"]}" class="{cls}" x="{x["x"]}" y="{x["y"]+4}">{x["n"]}</text>')
    svg = (f'<svg id="kkz" viewBox="-4 -4 {m["W"]+8} {m["H"]+8}" role="img" aria-labelledby="kkz-t">'
           '<defs><pattern id="hatch1" width="7" height="7" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="7" height="7" fill="#D3E8BC"/><path d="M0 0V7" stroke="#7FBE41" stroke-width="2.2"/></pattern></defs>'
           f'<title id="kkz-t">Karta gradova i općina Koprivničko-križevačke županije prema broju usluga i projekata s REA Sjever, stanje prosinac 2026. Isti podaci su u tablici ispod karte.</title>'
           + ''.join(ps) + f'<path class="ol" d="{m["outline"]}"/><g aria-hidden="true">' + ''.join(ts) + '</g></svg>')
    hr = (f'<svg viewBox="0 0 {m["hrW"]} {m["hrH"]}" role="img" aria-label="Hrvatska, istaknuta Koprivničko-križevačka županija">'
          f'<path d="{m["hr"]}" fill="#C9D5DF"/><path d="{m["hrk"]}" fill="#02528A"/></svg>')
    srt = sorted(m['m'], key=lambda x: x['n'])
    opts = ''.join(f'<option value="{x["n"]}">{x["n"]}</option>' for x in srt)
    rows = ''.join(f'<tr><th scope="row">{x["n"]}</th><td>{x["t"]}</td><td>{CAT[x["c"]]}</td></tr>' for x in sorted(m['m'], key=lambda x: (-x['c'], x['n'])))
    return svg, hr, opts, rows

def build(tpl, out, cur_usluge=False):
    s = rd(os.path.join(D, tpl))
    head = rd(os.path.join(D, 'zaglavlje.html')).replace('{{LOGO}}', logo('logo-color.svg', 'Regionalna energetska agencija Sjever'))
    head = head.replace('{{CUR_USLUGE}}', ' aria-current="true"' if cur_usluge else '')
    foot = rd(os.path.join(D, 'podnozje.html')).replace('{{LOGO_W}}', logo('logo-white.svg', 'Regionalna energetska agencija Sjever'))
    svg, hr, opts, rows = map_parts()
    rep = {'{{CSS}}': rd(os.path.join(D, 'stil.css')), '{{HEADER}}': head, '{{FOOTER}}': foot,
           '{{MAP_SVG}}': svg, '{{HR_SVG}}': hr, '{{OPTIONS}}': opts, '{{ROWS}}': rows,
           '{{ARR}}': ARR, '{{EXT}}': EXT, '{{CHK}}': CHK, '{{I_BOLT}}': I_BOLT, '{{I_DOC}}': I_DOC,
           '{{I_EUR}}': I_EUR, '{{I_PPL}}': I_PPL, '{{JS_COMMON}}': JS_COMMON}
    for k, v in rep.items():
        s = s.replace(k, v)
    assert '{{' not in s, re.findall(r'\{\{\w+\}\}', s)
    open(os.path.join(OUT, out), 'w', encoding='utf-8').write(s)
    print(out, len(s.encode()) // 1024, 'KB')

build('naslovnica.tpl.html', 'naslovnica.html')
build('usluga-ojn.tpl.html', 'usluga-ojn.html', cur_usluge=True)
