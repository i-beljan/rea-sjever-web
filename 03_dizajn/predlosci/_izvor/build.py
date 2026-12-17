"""Sastavlja HTML predloške F3 sinteze iz zajedničkih dijelova.
Pokretanje (iz bilo kojeg direktorija):  python3 -I build.py
Izlaz: ../*.html (predlošci) i ../../design-system/komponente.html.
Predlošci dijele CSS/JS iz ../design-system/ (relativna putanja), logo je <img>.
Mijenja se izvor (*.tpl.html, ovaj skript), ne gotov HTML."""
import json, os, re

D = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.dirname(D)                                   # 03_dizajn/predlosci
DSDIR = os.path.join(os.path.dirname(OUT), 'design-system')
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import podaci_obveze
rd = lambda p: open(p, encoding='utf-8').read()

# ---------------------------------------------------------------- ikone
def ic(body, sw='2'):
    return (f'<svg viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="currentColor" stroke-width="{sw}" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">{body}</svg>')
I = {
    'ARR': ic('<path d="M5 12h14M13 6l6 6-6 6"/>'),
    'CHK': ic('<path d="m5 12 4.5 4.5L19 7"/>', '2.2'),
    'EXT': ic('<path d="M14 4h6v6M20 4l-9 9M18 14v5a1 1 0 0 1-1 1H5a1 1 0 0 1-1-1V7a1 1 0 0 1 1-1h5"/>'),
    'SEARCH': ic('<circle cx="11" cy="11" r="7"/><path d="m20 20-4-4"/>'),
    'PHONE': ic('<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/>'),
    'MENU': ic('<path d="M4 7h16M4 12h16M4 17h16"/>'),
    'CHEV': ic('<path d="m6 9 6 6 6-6"/>'),
    'INFO': ic('<circle cx="12" cy="12" r="9"/><path d="M12 11v6M12 7.5v.5"/>'),
    'WARN': ic('<path d="M12 3 2 20h20L12 3z"/><path d="M12 10v4M12 17v.5"/>'),
    'ERR': ic('<circle cx="12" cy="12" r="9"/><path d="M12 7v6M12 16.5v.5"/>'),
    'OK': ic('<circle cx="12" cy="12" r="9"/><path d="m8 12 3 3 5-6"/>'),
    'YOU': ic('<circle cx="12" cy="8" r="3.5"/><path d="M5 20c0-3.6 3.1-6 7-6s7 2.4 7 6"/>'),
    'US': ic('<path d="M4 20V9l8-5 8 5v11M9 20v-6h6v6"/>'),
    'BOTH': ic('<circle cx="8.5" cy="8.5" r="3"/><circle cx="16" cy="9.5" r="2.5"/><path d="M3 19c0-3 2.5-5 5.5-5s5.5 2 5.5 5M14.5 14.3c2.8 0 5 1.8 5 4.7"/>'),
    'DL': ic('<path d="M12 4v11M7 10l5 5 5-5M5 20h14"/>'),
    'AI': ic('<path d="M12 3v3M12 18v3M3 12h3M18 12h3M6.5 6.5l2 2M15.5 15.5l2 2M17.5 6.5l-2 2M8.5 15.5l-2 2"/><circle cx="12" cy="12" r="2.5"/>', '1.8'),
    'EUR': ic('<circle cx="12" cy="12" r="9"/><path d="M15.5 8.6a4 4 0 1 0 0 6.8M7.5 11h6M7.5 13.5h6"/>', '1.8'),
    'BOLT': ic('<path d="M13 2 4 14h7l-1 8 9-12h-7l1-8z"/>', '1.8'),
    'DOC': ic('<rect x="5" y="4" width="14" height="17" rx="2"/><path d="M9 4V3h6v1M9 12.5l2 2 4-4"/>', '1.8'),
    'PPL': ic('<circle cx="9" cy="8" r="3"/><path d="M3.5 20c0-3 2.5-5.5 5.5-5.5s5.5 2.5 5.5 5.5"/><circle cx="17" cy="9" r="2.3"/><path d="M16.5 14.2c2.4.3 4 2.3 4 4.8"/>', '1.8'),
    'HOUSE': ic('<path d="M3 11 12 4l9 7M5 10v10h14V10M10 20v-5h4v5"/>', '1.8'),
    'SUN': ic('<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M2 12h2M20 12h2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/>', '1.8'),
    'FLATS': ic('<rect x="5" y="3" width="14" height="18" rx="1"/><path d="M9 7h1M14 7h1M9 11h1M14 11h1M9 15h1M14 15h1M11 21v-3h2v3"/>', '1.8'),
    'CAL': ic('<rect x="4" y="5" width="16" height="16" rx="2"/><path d="M4 10h16M9 3v4M15 3v4"/>', '1.8'),
}
I['PLAN'] = ic('<circle cx="12" cy="12" r="8" stroke-dasharray="3 3"/>', '1.8')
I['EXTL'] = I['EXT'] + '<span class="vh"> (vanjska stranica)</span>'
EU_STARS = ('<svg viewBox="0 0 30 30" aria-hidden="true">' + ''.join(
    f'<circle cx="{15 + 10 * __import__("math").cos(k * 0.5236):.2f}" cy="{15 + 10 * __import__("math").sin(k * 0.5236):.2f}" r="1.5" fill="#FFCC00"/>'
    for k in range(12)) + '</svg>')

# ---------------------------------------------------------------- zajednički dijelovi
# Usluge: (slug, naziv, opis, publike). Publike: jls = gradovi, općine i županije · ust = javne ustanove ·
# gra = građani · pod = poduzeća. Poveznica se računa (svc_href): ako postoji predložak usluge, vodi na njega,
# inače na redak usluge u katalogu usluge.html#<slug> (I1-A3a; A3b dodaje usluga-<slug>.tpl.html i poveznica se sama mijenja).
SVC_GROUPS = [
    ('01', 'Nabava i potrošnja energije', 'BOLT', [
        ('ojn', 'Objedinjena javna nabava električne energije i prirodnog plina', 'Jedan postupak za više naručitelja – od dokumentacije do okvirnog sporazuma.', 'jls ust'),
        ('isge', 'Upravljanje i održavanje ISGE-a', 'Praćenje i analiza potrošnje energije i vode u javnim zgradama.', 'jls ust')]),
    ('02', 'Planski dokumenti', 'DOC', [
        ('plan-rasvjete', 'Plan rasvjete i akcijski plan vanjske rasvjete', 'Usklađivanje s propisima i plan modernizacije.', 'jls'),
        ('akcijski-plan-energetske-ucinkovitosti', 'Akcijski plan energetske učinkovitosti i godišnja izvješća', 'Planiranje mjera i praćenje provedbe.', 'jls'),
        ('secap', 'SECAP', 'Akcijski plan energetski i klimatski održivog razvitka: izrada, izvješća o provedbi i revizije.', 'jls')]),
    ('03', 'Priprema projekata', 'EUR', [
        ('klimatsko-potvrdivanje', 'Klimatsko potvrđivanje', 'Procjena otpornosti infrastrukturnih projekata na klimatske promjene.', 'jls ust pod'),
        ('strategija-zelene-urbane-obnove', 'Strategija zelene urbane obnove', 'Zelena infrastruktura, otpornost i kružno gospodarenje prostorom.', 'jls'),
        ('priprema-energetskih-projekata', 'Priprema energetskih projekata', 'Stručne podloge za energetska ulaganja općine.', 'jls')]),
    ('04', 'Podrška mještanima', 'PPL', [
        ('programi-obnove-kuca', 'Lokalni programi energetske obnove kuća', 'Financijski instrumenti općine za obnovu obiteljskih kuća.', 'jls'),
        ('savjetovanje-mjestana', 'Energetsko savjetovanje mještana', 'Organizacija savjetovanja u vašoj općini.', 'jls'),
        ('pitai', 'PITAI – virtualni asistent općine', 'Odgovori mještanima 24/7/365.', 'jls')]),
]
# Usluge izvan 4 grupe (katalog usluge.html, skupina „Za građane i poduzeća”); izvor: postojeća stranica (ITERACIJA-1_PLAN, ADR-026)
SVC_OTHER = [
    ('savjetovanje-gradana', 'Besplatno energetsko savjetovanje građana', 'Savjet o obnovi kuće, zgrade i sunčanoj elektrani; besplatno za građane Koprivnice, Varaždina i Virovitice.', 'gra', 'savjetovanje.html'),
    ('obnova-poslovnih-prostora', 'Priprema prijave za energetsku obnovu poslovnih objekata', 'Naziv usluge s postojeće stranice agencije; opis nije objavljen.', 'pod', 'publika-poduzeca.html#obnova'),
    ('suncane-elektrane-poslovni-krovovi', 'Sunčana elektrana na poslovnom objektu', 'Naziv usluge s postojeće stranice agencije; opis nije objavljen.', 'pod', 'publika-poduzeca.html#elektrane'),
]
AUD = {'jls': 'Gradovi i općine', 'ust': 'Javne ustanove', 'gra': 'Građani', 'pod': 'Poduzeća'}
SVC_FIXED = {'ojn': 'usluga-ojn.html', 'pitai': 'alat-pitai.html'}

def svc_href(slug, p=''):
    if slug in SVC_FIXED:
        return p + SVC_FIXED[slug]
    for x in SVC_OTHER:
        if x[0] == slug:
            return p + x[4]
    if os.path.exists(os.path.join(D, f'usluga-{slug}.tpl.html')):
        return f'{p}usluga-{slug}.html'
    return f'{p}usluge.html#{slug}'

def svc_has_page(slug):
    return slug in SVC_FIXED or os.path.exists(os.path.join(D, f'usluga-{slug}.tpl.html'))

# Adrese ureda na karti (OpenStreetMap pretraga, bez kolačića trećih strana na našoj stranici)
MAP_KC = 'https://www.openstreetmap.org/search?query=Trg%20dr.%20%C5%BDarka%20Dolinara%201%2C%20Koprivnica'
MAP_VZ = 'https://www.openstreetmap.org/search?query=Trg%20bana%20Josipa%20Jela%C4%8Di%C4%87a%2017%2C%20Vara%C5%BEdin'
# Postojeće stranice koje ostaju (isti URL, IA § 3.1) i nisu predložak prototipa: vode na rea-sjever.hr
LIVE = {'gdpr': 'https://rea-sjever.hr/zastita-podataka-gdpr/', 'rad': 'https://rea-sjever.hr/rad-u-rea-sjever/',
        'kolacici': 'https://rea-sjever.hr/politika-kolacica-eu/', 'fb': 'https://www.facebook.com/reanorth',
        'li': 'https://www.linkedin.com/company/reanorth', 'yt': 'https://www.youtube.com/channel/UCjxBieOAkEScp7pe3uPkD_w',
        'ojn-platforma': 'https://www.objedinjenanabava.hr/', 'upravno-vijece': 'https://rea-sjever.hr/upravno-vijece-i-osnivaci/', 'solarna-mapa': 'https://solarnamapa.hr/'}

def mega(p):
    cols = ''
    for n, name, _, items in SVC_GROUPS:
        li = ''.join(f'<li><a href="{svc_href(sl, p)}">{t}</a></li>' for sl, t, _, _ in items)
        cols += f'<section><h3><span class="meta">{n}</span>{name}</h3><ul>{li}</ul></section>'
    return (f'<div class="mega" id="mega-usluge" hidden><div class="mega__grid">{cols}</div>'
            f'<p class="mega__foot"><a class="tlink" href="{p}usluge.html">Sve usluge, i za građane i poduzeća {I["ARR"]}</a>'
            f'<a class="tlink" href="{p}reference.html">Reference po županijama {I["ARR"]}</a>'
            f'<a class="tlink" href="{p}kontakt.html#upit">Ne znate koja vam usluga treba? Pošaljite upit {I["ARR"]}</a></p></div>')

def mnav_services(p):
    """Mobilni izbornik: Usluge kao <details> (radi bez JS-a); 4 grupe vidljive odmah nakon otvaranja,
    svaka usluga je drugi dodir (A6 K3: usluga u ≤ 2 dodira)."""
    groups = ''
    for n, name, _, items in SVC_GROUPS:
        li = ''.join(f'<li><a href="{svc_href(sl, p)}">{t}</a></li>' for sl, t, _, _ in items)
        groups += f'<section class="mnav__grp" aria-labelledby="mg{n}"><h3 id="mg{n}"><span class="meta">{n}</span> {name}</h3><ul>{li}</ul></section>'
    return groups

def header(cur, p, ds, util_cur=''):
    """cur: ključ aktivne stavke ('k' = stranica, 'k+' = podstranica); p: prefiks do predložaka; ds: prefiks do design-systema.
    I1-A3a: 8 stavki u dvije skupine (Poduzeća vraćena, ADR-026); nijedan roditelj ne vodi na #."""
    ac = lambda k: ' aria-current="page"' if cur == k else (' aria-current="true"' if cur == k + '+' else '')
    A = [('gio', f'{p}publika-gradovi-i-opcine.html', 'Gradovi i općine'), ('ust', f'{p}publika-javne-ustanove.html', 'Javne ustanove'),
         ('gra', f'{p}publika-gradani.html', 'Građani'), ('pod', f'{p}publika-poduzeca.html', 'Poduzeća')]
    B = [('usl', f'{p}usluge.html', 'Usluge'), ('pro', f'{p}projekti.html', 'Projekti'), ('zna', f'{p}alati.html', 'Znanje i alati'), ('oag', f'{p}o-agenciji.html', 'O agenciji')]
    uc = lambda k: ' aria-current="page"' if util_cur == k else ''
    ga = ''.join(f'<li class="nav__item"><a class="nav__link" href="{h}"{ac(k)}>{t}</a></li>' for k, h, t in A)
    gb = ''
    for k, h, t in B:
        if k == 'usl':
            gb += (f'<li class="nav__item nav__item--mega"><a class="nav__link" href="{h}"{ac(k)}>{t}</a>'
                   f'<button class="nav__toggle" type="button" aria-expanded="false" aria-controls="mega-usluge">'
                   f'{I["CHEV"]}<span class="vh">Prikaži usluge</span></button>{mega(p)}</li>')
        else:
            gb += f'<li class="nav__item"><a class="nav__link" href="{h}"{ac(k)}>{t}</a></li>'
    ma = ''.join(f'<li><a href="{h}"{ac(k)}>{t} {I["ARR"]}</a></li>' for k, h, t in A)
    mb = ''
    for k, h, t in B:
        if k == 'usl':
            cls = ' class="is-current"' if cur in ('usl', 'usl+') else ''
            mb += (f'<li class="mnav__sub"><details><summary{cls}><span>Usluge</span>{I["CHEV"]}</summary>'
                   f'<div class="mnav__panel"><p><a class="mnav__all" href="{h}"{ac(k)}>Sve usluge: pregled i filtar po publici {I["ARR"]}</a></p>'
                   f'{mnav_services(p)}</div></details></li>')
        else:
            mb += f'<li><a href="{h}"{ac(k)}>{t} {I["ARR"]}</a></li>'
    return f'''<div class="cookie" id="cookie" role="region" aria-labelledby="cookie-h" hidden>
  <div class="wrap cookie__grid">
    <div><h2 id="cookie-h">Kolačići na ovoj stranici</h2>
      <p>Nužni kolačići omogućuju rad stranice. Analitičke kolačiće koristimo samo ako ih prihvatite. <a href="{LIVE['kolacici']}">Politika kolačića</a></p></div>
    <div class="cookie__act">
      <button class="btn btn--secondary" type="button" data-cookie="prihvati">Prihvati analitičke</button>
      <button class="btn btn--secondary" type="button" data-cookie="odbij">Odbij analitičke</button>
    </div>
  </div>
</div>
<a class="skip" href="#sadrzaj">Preskoči na sadržaj</a>
<div class="util">
  <div class="wrap">
    <p>Javna, neprofitna ustanova gradova Koprivnice, Varaždina i Virovitice</p>
    <nav aria-label="Pomoćni izbornik">
      <ul>
        <li><a href="{p}novosti.html">Novosti</a></li>
        <li><a href="{p}kontakt.html"{uc('kontakt')}>Kontakt</a></li>
        <li><a href="{p}pretraga.html"{uc('pretraga')}>Pretraga</a></li>
        <li><a class="lang" href="{p}en-naslovnica.html" lang="en" hreflang="en"><span aria-hidden="true">EN</span><span class="vh">English</span></a></li>
      </ul>
    </nav>
  </div>
</div>
<header class="site-head">
  <div class="wrap head-row">
    <a class="logo" href="{p}naslovnica.html"><img src="{ds}assets/logo-color.svg" width="196" height="70" alt="Regionalna energetska agencija Sjever, naslovnica"></a>
    <nav class="nav" aria-label="Glavni izbornik">
      <div class="nav__group"><span class="nav__label" id="nl-a">Za koga</span><ul aria-labelledby="nl-a">{ga}</ul></div>
      <div class="nav__group"><span class="nav__label" id="nl-b">Što nudimo</span><ul aria-labelledby="nl-b">{gb}</ul></div>
    </nav>
    <div class="m-actions">
      <a class="icon-btn" href="tel:+38548289245">{I["PHONE"]}Nazovite</a>
      <a class="icon-btn" href="{p}pretraga.html">{I["SEARCH"]}Pretraga</a>
      <button class="icon-btn" type="button" id="mnav-btn" aria-expanded="false" aria-controls="mnav">{I["MENU"]}Izbornik</button>
    </div>
  </div>
  <nav class="mnav" id="mnav" aria-label="Glavni izbornik (mobitel)" data-open="false">
    <div class="wrap">
      <h2 id="mn-a">Za koga</h2><ul aria-labelledby="mn-a">{ma}</ul>
      <h2 id="mn-b">Što nudimo</h2><ul aria-labelledby="mn-b">{mb}</ul>
      <p class="mnav__util"><a href="{p}novosti.html">Novosti</a><a href="{p}kontakt.html"{uc('kontakt')}>Kontakt</a><a href="{p}za-medije.html">Za medije</a><a href="{p}en-naslovnica.html" lang="en" hreflang="en">English</a></p>
    </div>
  </nav>
</header>'''

def footer(ds, p=''):
    return f'''<footer class="foot">
  <div class="wrap">
    <div class="foot__grid">
      <div>
        <img class="foot__logo" src="{ds}assets/logo-white.svg" width="210" height="75" alt="Regionalna energetska agencija Sjever">
        <p>Javna, neprofitna ustanova. Osnivači: Grad Koprivnica, Grad Varaždin i Grad Virovitica.</p>
        <p class="meta" style="margin-top:12px;color:var(--c-blue-100t)">Članstva: <span class="ph">[sadržaj u pripremi]</span></p>
      </div>
      <div>
        <h2>Kontakt</h2>
        <ul>
          <li><a href="tel:+38548289245">048 289 245</a></li>
          <li><a href="mailto:info@rea-sjever.hr">info@rea-sjever.hr</a></li>
          <li>Trg dr. Žarka Dolinara 1, Koprivnica</li>
          <li>Trg bana Josipa Jelačića 17, Varaždin</li>
        </ul>
      </div>
      <div>
        <h2>Transparentnost</h2>
        <ul>
          <li><a href="{p}dokumenti.html?sekcija=zppi">Pravo na pristup informacijama</a></li>
          <li><a href="{p}dokumenti.html">Službeni dokumenti</a></li>
          <li><a href="{p}dokumenti.html?sekcija=javna-nabava">Javna nabava</a></li>
          <li><a href="{LIVE['gdpr']}">Zaštita osobnih podataka</a></li>
        </ul>
      </div>
      <div>
        <h2>Stranica</h2>
        <ul>
          <li><a href="{p}izjava-o-pristupacnosti.html">Izjava o pristupačnosti</a></li>
          <li><a href="{LIVE['kolacici']}">Politika kolačića</a></li>
          <li><button class="foot__linkbtn" type="button" data-cookie-open>Postavke kolačića</button></li>
          <li><a href="{p}za-medije.html">Za medije</a></li>
          <li><a href="{p}tim.html">Tim i stručnost</a></li>
          <li><a href="{LIVE['rad']}">Rad u REA Sjever</a></li>
        </ul>
      </div>
    </div>
    <div class="foot__bottom">
      <p>© 2026. Regionalna energetska agencija Sjever</p>
      <p><a href="{LIVE['fb']}">Facebook</a> · <a href="{LIVE['li']}">LinkedIn</a> · <a href="{LIVE['yt']}">YouTube</a></p>
    </div>
  </div>
</footer>'''

def links(s, p=''):
    """Zajedničke poveznice u izvoru: {{U:slug}} = stranica usluge (ili redak u katalogu), {{L:ključ}} = postojeća stranica / karta."""
    if '{{OBVEZE}}' in s:
        s = s.replace('{{OBVEZE}}', podaci_obveze.tablica_redovi())
    s = re.sub(r'\{\{U:([a-z0-9-]+)\}\}', lambda m: svc_href(m.group(1), p), s)
    L = dict(LIVE, **{'karta-kc': MAP_KC, 'karta-vz': MAP_VZ})
    return re.sub(r'\{\{L:([a-z0-9-]+)\}\}', lambda m: L[m.group(1)], s)

def finish(s):
    """Zajednička obrada svih predložaka (jedno mjesto, ne po predlošku):
    1) sadržaj ćelije s data-l ide u span.cell (druga linija ostaje u stupcu vrijednosti na mobitelu);
    2) polja filtra idu u details.filter__fold (sklopljeno < 760 px; bez JS-a je otvoreno);
    0) zajedničke poveznice {{U:…}} i {{L:…}} (ako ih builder nije već razriješio)."""
    s = links(s)
    s = re.sub(r'(<t[hd][^>]*\sdata-l="[^"]*"[^>]*>)(.*?)(</t[hd]>)',
               lambda m: m.group(0) if m.group(2).startswith(('<span class="cell">', '<div class="cell">')) else (f'{m.group(1)}<div class="cell">{m.group(2)}</div>{m.group(3)}' if re.search(r'<(p|ul|ol|div|table|dl)[\s>]', m.group(2)) else f'{m.group(1)}<span class="cell">{m.group(2)}</span>{m.group(3)}'), s, flags=re.S)
    s = re.sub(r'(<form class="filter[^"]*"[^>]*>)(.*?)(</form>)',
               lambda m: (f'{m.group(1)}<details class="filter__fold" open><summary class="filter__sum"><span>Filtriraj</span><span class="filter__count"></span></summary>'
                          f'<div class="filter__grid">{m.group(2)}</div></details>{m.group(3)}'), s, flags=re.S)
    return s

def head(title, desc, ds, extra=''):
    return f'''<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<script>document.documentElement.classList.add('js')</script>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Hanken+Grotesk:wght@400..700&amp;display=swap" rel="stylesheet">
<link rel="stylesheet" href="{ds}tokens.css">
<link rel="stylesheet" href="{ds}komponente.css">{extra}'''

def svc_groups(p, fact=True, aud=None):
    """4 grupe usluga (naslovnica, stranice publike). aud: prikaži samo usluge te publike (npr. 'pod')."""
    out = ''
    for n, name, icn, items in SVC_GROUPS:
        li = ''
        for sl, t, desc, auds in items:
            if aud and aud not in auds.split():
                continue
            extra = ''
            if fact and sl == 'ojn':
                extra = '<p class="svc__fact"><b class="num">230+</b> javnih naručitelja · stanje: prosinac 2026.</p>'
            ai = ' <span class="tag tag--ai">AI</span>' if t.startswith('PITAI') else ''
            li += f'<li><a href="{svc_href(sl, p)}">{t}</a>{ai}<p>{desc}</p>{extra}</li>'
        if li:
            out += (f'<section aria-labelledby="g{n}"><h3 id="g{n}"><span class="ic-circle">{I[icn]}</span>'
                    f'<span><span class="svc__n">{n}</span>{name}</span></h3><ul>{li}</ul></section>')
    return f'<div class="svc">{out}</div>'

# ---------------------------------------------------------------- karta
CAT = {3: '3 ili više usluga i projekata', 2: '2 usluge ili projekta', 1: '1 usluga ili projekt', 0: 'još ne surađujemo'}
def map_parts():
    m = json.load(open(os.path.join(D, 'karta_kkz.json'), encoding='utf-8'))
    ps, ts = [], []
    for x in m['m']:
        ps.append(f'<path class="m c{x["c"]}" data-n="{x["n"]}" data-t="{x["t"]}" data-c="{x["c"]}" d="{x["d"]}"><title>{x["n"]}: {CAT[x["c"]]}</title></path>')
        cls = ('big ' if x['t'] == 'grad' else 'o ') + ('on3' if x['c'] == 3 else '')
        w = x['n'].split(' ')
        if len(x['n']) > 11 and len(w) > 1:
            k = len(w) // 2 if len(w) > 2 else 1
            ts.append(f'<text data-n="{x["n"]}" data-c="{x["c"]}" class="{cls}" x="{x["x"]}" y="{x["y"]-3}">{" ".join(w[:k])}<tspan x="{x["x"]}" dy="13">{" ".join(w[k:])}</tspan></text>')
        else:
            ts.append(f'<text data-n="{x["n"]}" data-c="{x["c"]}" class="{cls}" x="{x["x"]}" y="{x["y"]+4}">{x["n"]}</text>')
    svg = (f'<svg id="kkz" viewBox="-4 -4 {m["W"]+8} {m["H"]+8}" role="img" aria-labelledby="kkz-t">'
           '<defs><pattern id="hatch1" width="7" height="7" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="7" height="7" fill="#D3E8BC"/><path d="M0 0V7" stroke="#7FBE41" stroke-width="2.2"/></pattern></defs>'
           '<title id="kkz-t">Karta gradova i općina Koprivničko-križevačke županije prema broju usluga i projekata s REA Sjever, stanje prosinac 2026. Isti podaci su u tablici ispod karte.</title>'
           + ''.join(ps) + f'<path class="ol" d="{m["outline"]}"/><g aria-hidden="true">' + ''.join(ts) + '</g></svg>')
    hr = (f'<svg viewBox="0 0 {m["hrW"]} {m["hrH"]}" role="img" aria-label="Hrvatska, istaknuta Koprivničko-križevačka županija">'
          f'<path d="{m["hr"]}" fill="#C9D5DF"/><path d="{m["hrk"]}" fill="#02528A"/></svg>')
    opts = ''.join(f'<option value="{x["n"]}">{x["n"]}</option>' for x in sorted(m['m'], key=lambda x: x['n']))
    rows = ''.join(f'<tr><th scope="row" data-l="Grad ili općina">{x["n"]}</th><td data-l="Vrsta">{x["t"]}</td><td data-l="Suradnja">{CAT[x["c"]]}</td></tr>'
                   for x in sorted(m['m'], key=lambda x: (-x['c'], x['n'])))
    return svg, hr, opts, rows

# ---------------------------------------------------------------- sastavljanje
def build(tpl, out_path, cur, p, ds):
    s = rd(os.path.join(D, tpl))
    svg, hr, opts, rows = map_parts()
    rep = {'{{HEADER}}': header(cur, p, ds), '{{FOOTER}}': footer(ds, p), '{{SVC}}': svc_groups(p), '{{SVC_HOME}}': svc_groups(p).replace('class="svc"', 'class="svc svc--home"', 1), '{{JS}}': f'<script src="{ds}komponente.js" defer></script>',
           '{{MAP_SVG}}': svg, '{{HR_SVG}}': hr, '{{OPTIONS}}': opts, '{{ROWS}}': rows, '{{EU}}': EU_STARS,
           '{{DS}}': ds, '{{P}}': p}
    s = re.sub(r'\{\{HEAD\|(.*?)\|(.*?)\}\}', lambda m: head(m.group(1), m.group(2), ds), s)
    for k, v in rep.items():
        s = s.replace(k, v)
    s = re.sub(r'\{\{I:(\w+)\}\}', lambda m: I[m.group(1)], s)
    s = re.sub(r'\{\{PH(?::([^}]*))?\}\}', lambda m: f'<span class="ph">[{m.group(1) or "u pripremi"}]</span>', s)
    s = links(s, p)
    s = finish(s)
    left = re.findall(r'\{\{[^}]+\}\}', s)
    assert not left, left
    open(out_path, 'w', encoding='utf-8').write(s)
    print(os.path.relpath(out_path, os.path.dirname(OUT)), round(len(s.encode()) / 1024, 1), 'KB')

if __name__ == '__main__':
    P, DS = '', '../design-system/'
    build('naslovnica.tpl.html', os.path.join(OUT, 'naslovnica.html'), '', P, DS)
    build('usluga-ojn.tpl.html', os.path.join(OUT, 'usluga-ojn.html'), 'usl+', P, DS)
    build('publika-gradovi-i-opcine.tpl.html', os.path.join(OUT, 'publika-gradovi-i-opcine.html'), 'gio', P, DS)
    build('publika-gradani.tpl.html', os.path.join(OUT, 'publika-gradani.html'), 'gra', P, DS)
    build('vodic.tpl.html', os.path.join(OUT, 'vodic.html'), 'gra+', P, DS)
    build('komponente.tpl.html', os.path.join(DSDIR, 'komponente.html'), '', '../predlosci/', '')
