"""F3 sinteza, dio 2a: predlošci sadržaja i dokaza.
Pokretanje:  python3 -I build_2a.py   (iz bilo kojeg direktorija)
Koristi zajedničke dijelove iz build.py (zaglavlje, podnožje, ikone, karta) bez mijenjanja build.py.
Izlaz: ../publika-javne-ustanove.html, ../reference.html, ../referenca-secap-sredisnja-podravina.html,
       ../projekti.html, ../projekt.html, ../novosti.html, ../vijest.html

Podaci (sve s rea-sjever.hr, dohvaćeno 17. 12. 2026. kroz javni REST API):
- reference: popisi „Reference” na stranicama usluga (AP EnU, SECAP, plan rasvjete, ISGE, klimatsko potvrđivanje);
  županiju je dodao A3 prema sjedištu naručitelja; godina na postojećoj stranici ne postoji -> [u pripremi]
- projekti: polja „Program sufinanciranja”, „Trajanje projekta”, „Vodeći partner” sa stranica projekata
- novosti: naslovi i datumi iz inventar.csv / REST; vrsta je prijedlog A3 (taksonomija IA § 6.4)
"""
import os, re, sys
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, D)
import build as B   # noqa: E402  (samo čitanje funkcija; build.py se ne mijenja)

OUT = os.path.dirname(D)
P, DS = '', '../design-system/'
I = B.I
I['PLAN'] = B.ic('<circle cx="12" cy="12" r="8" stroke-dasharray="3 3"/>', '1.8')
PH = lambda t='u pripremi': f'<span class="ph">[{t}]</span>'

# ---------------------------------------------------------------- zaglavlje: poveznice dijela 2a
def header(cur):
    h = B.header(cur, P, DS)
    h = h.replace('<a class="nav__link" href="#" aria-current="page">Javne ustanove', '<a class="nav__link" href="publika-javne-ustanove.html" aria-current="page">Javne ustanove')
    h = h.replace('<a class="nav__link" href="#">Javne ustanove', '<a class="nav__link" href="publika-javne-ustanove.html">Javne ustanove')
    h = re.sub(r'<a class="nav__link" href="#"( aria-current="[a-z]+")?>Projekti', lambda m: f'<a class="nav__link" href="projekti.html"{m.group(1) or ""}>Projekti', h)
    h = re.sub(r'<li><a href="#"( aria-current="[a-z]+")?>Javne ustanove', lambda m: f'<li><a href="publika-javne-ustanove.html"{m.group(1) or ""}>Javne ustanove', h)
    h = re.sub(r'<li><a href="#"( aria-current="[a-z]+")?>Projekti', lambda m: f'<li><a href="projekti.html"{m.group(1) or ""}>Projekti', h)
    h = h.replace('<li><a href="#">Novosti</a></li>', '<li><a href="novosti.html">Novosti</a></li>')
    h = h.replace('<a href="#">Novosti</a><a href="#kontakt">', '<a href="novosti.html">Novosti</a><a href="#kontakt">')
    h = h.replace('href="#">Reference po županijama', 'href="reference.html">Reference po županijama')
    return h

# ---------------------------------------------------------------- reference (rea-sjever.hr, stranice usluga)
KKZ, VZ, VPZ, OBZ, PGZ, SDZ = 'Koprivničko-križevačka', 'Varaždinska', 'Virovitičko-podravska', 'Osječko-baranjska', 'Primorsko-goranska', 'Splitsko-dalmatinska'
LSZ, DNZ, BBZ, ZDZ, SKZ = 'Ličko-senjska', 'Dubrovačko-neretvanska', 'Bjelovarsko-bilogorska', 'Zadarska', 'Šibensko-kninska'
SECAP, RASV, APEU, ISGE, KLIM = 'SECAP', 'Plan rasvjete', 'Akcijski plan EnU i godišnja izvješća', 'Upravljanje i održavanje ISGE-a', 'Klimatsko potvrđivanje'
REFS = [
    # (naručitelj, županija, usluga, napomena/projekt)
    ('Koprivničko-križevačka županija', KKZ, APEU, ''), ('Brodsko-posavska županija', 'Brodsko-posavska', APEU, ''),
    ('Dubrovačko-neretvanska županija', DNZ, APEU, ''), ('Ličko-senjska županija', LSZ, APEU, ''), ('Varaždinska županija', VZ, APEU, ''),
    ('Grad Osijek', OBZ, APEU, ''), ('Grad Split', SDZ, APEU, ''), ('Grad Šibenik', SKZ, APEU, ''), ('Grad Varaždin', VZ, APEU, ''),
    ('Grad Varaždin', VZ, SECAP, ''), ('Grad Koprivnica', KKZ, SECAP, ''), ('Grad Virovitica', VPZ, SECAP, ''), ('Grad Kastav', PGZ, SECAP, ''),
    ('Grad Đakovo', OBZ, SECAP, ''), ('Grad Križevci', KKZ, SECAP, ''), ('Grad Ludbreg', VZ, SECAP, ''), ('Grad Slatina', VPZ, SECAP, ''),
    ('Grad Beli Manastir', OBZ, SECAP, ''), ('Grad Vodnjan', 'Istarska', SECAP, ''), ('Grad Ivanec', VZ, SECAP, ''), ('Općina Matulji', PGZ, SECAP, ''),
    ('Općina Ferdinandovac', KKZ, SECAP, ''), ('Općina Jelenje', PGZ, SECAP, ''), ('Općina Suhopolje', VPZ, SECAP, ''), ('Općina Špišić Bukovica', VPZ, SECAP, ''),
    ('Sedam općina središnje Podravine', KKZ, SECAP, 'zajednički SECAP: Legrad, Đelekovec, Hlebine, Gola, Novigrad Podravski, Peteranec, Koprivnički Ivanec'),
    ('Grad Varaždin', VZ, RASV, ''), ('Grad Virovitica', VPZ, RASV, ''), ('Grad Crikvenica', PGZ, RASV, ''), ('Grad Koprivnica', KKZ, RASV, ''),
    ('Grad Osijek', OBZ, RASV, ''), ('Grad Ludbreg', VZ, RASV, ''), ('Grad Omiš', SDZ, RASV, ''), ('Grad Knin', SKZ, RASV, ''),
    ('Grad Mursko Središće', 'Međimurska', RASV, ''), ('Općina Novigrad Podravski', KKZ, RASV, ''), ('Općina Martijanec', VZ, RASV, ''),
    ('Općina Strizivojna', OBZ, RASV, ''), ('Općina Končanica', BBZ, RASV, ''), ('Općina Tkon', ZDZ, RASV, ''), ('Općina Hlebine', KKZ, RASV, ''),
    ('Općina Pašman', ZDZ, RASV, ''), ('Grad Vrbovec', 'Zagrebačka', RASV, ''), ('Općina Đelekovec', KKZ, RASV, ''), ('Grad Novalja', LSZ, RASV, ''),
    ('Grad Koprivnica', KKZ, ISGE, ''), ('Grad Varaždin', VZ, ISGE, ''), ('Grad Virovitica', VPZ, ISGE, ''), ('Grad Split', SDZ, ISGE, ''),
    ('Grad Osijek', OBZ, ISGE, ''), ('Varaždinska županija', VZ, ISGE, ''), ('Dubrovačko-neretvanska županija', DNZ, ISGE, ''),
    ('Ličko-senjska županija', LSZ, ISGE, ''), ('Općina Koprivnički Ivanec', KKZ, ISGE, ''), ('Općina Končanica', BBZ, ISGE, ''),
    ('Grad Beli Manastir', OBZ, ISGE, ''), ('Općina Veliko Trgovišće', 'Krapinsko-zagorska', ISGE, ''), ('Grad Novalja', LSZ, ISGE, ''),
    ('Grad Bakar', PGZ, ISGE, ''), ('Općina Koprivnički Bregi', KKZ, ISGE, ''),
    ('Grad Koprivnica', KKZ, KLIM, 'Unaprjeđenje sustava javnog prijevoza na urbanom području Grada Koprivnice'),
    ('Grad Koprivnica', KKZ, KLIM, 'Kamp Cerine'), ('Grad Koprivnica', KKZ, KLIM, 'Rekonstrukcija zgrade bazena i izgradnja vanjskih bazena'),
    ('Grad Varaždin', VZ, KLIM, 'Izgradnja parkirališta i punionica za električne autobuse'),
    ('Grad Varaždin', VZ, KLIM, 'Centar kreativnih i kulturnih industrija (rekonstrukcija)'),
    ('Grad Virovitica', VPZ, KLIM, 'Izgradnja punionica na području Grada Virovitice'),
    ('Općina Špišić Bukovica', VPZ, KLIM, 'Izgradnja zgrade DVD-a Okrugljača'), ('Općina Martijanec', VZ, KLIM, 'Posjetiteljski centar'),
    ('Općina Sveti Filip i Jakov', ZDZ, KLIM, 'Interpretacijski centar klapskog pjevanja'), ('Grad Opuzen', DNZ, KLIM, 'Sportsko-rekreacijska zona'),
    ('Sisačko-moslavačka županija', 'Sisačko-moslavačka', KLIM, 'Poduzetnički inkubatori Glina i Sisak (4 projekta)'),
    ('Specijalna bolnica za medicinsku rehabilitaciju Varaždinske Toplice', VZ, KLIM, 'Rekonstrukcija hotelskog kompleksa Minerva'),
]
SRC_SVC = {SECAP: 'akcijski-plan-energetski-i-klimatski-odrzivog-razvitka-secap', RASV: 'plan-rasvjete-akcijski-plan-gradnje-rekonstrukcije-vanjske-rasvjete',
           APEU: 'akcijski-plan-energetske-ucinkovitosti', ISGE: 'upravljanje-i-odrzavanje-informacijskog-sustava-za-gospodarenje-energijom-isge', KLIM: 'klimatsko-potvrdivanje'}

def strip(n):
    return re.sub(r'^(Grad|Općina) ', '', n)

def ref_rows(rows):
    out = ''
    for n, z, s, note in rows:
        name = n
        sub = ''
        if n.startswith('Sedam općina'):
            name = f'<a href="referenca-secap-sredisnja-podravina.html">{n}</a>'
            sub = f'<span class="sub">{note} · studija slučaja</span>'
        elif note:
            sub = f'<span class="sub">{note}</span>'
        out += (f'<tr><th scope="row" data-l="Naručitelj">{name}{sub}</th><td data-l="Županija">{z}</td>'
                f'<td data-l="Usluga">{s}</td><td data-l="Godina">{PH()}</td></tr>')
    return out

def ref_page1():
    rows = sorted(REFS, key=lambda r: (r[1], strip(r[0]), r[2]))
    counts = {}
    for r in REFS: counts[r[1]] = counts.get(r[1], 0) + 1
    chips = ''.join(f'<a class="chip" href="?zupanija={z}">{z}<span class="num">{c}</span></a>'
                    for z, c in sorted(counts.items(), key=lambda x: (-x[1], x[0])))
    return ref_rows(rows[:20]), len(rows), chips, len(counts)

# ---------------------------------------------------------------- projekti (rea-sjever.hr, stranice projekata)
# (akronim, puni naziv ili '', program (taksonomija), trajanje, status, uloga, zadnja vijest (datum, naslov) ili None, slug)
PROJ = [
    ('CROSS-EV', 'Development of CROSS-border EV charging infrastructure for rural/remote areas outside of commercial interest', 'Interreg Hrvatska – Mađarska', 'svibanj 2026. – travanj 2028.', 'run', 'lead', ('2026-11-17', 'Drugi sastanak partnera u Koprivnici')),
    ('E-WATER', '', 'Interreg Hrvatska – Mađarska', 'svibanj 2026. – travanj 2028.', 'run', 'partner', ('2026-05-29', 'Početni sastanak partnera u Mohaču')),
    ('INDIGENUM', 'Inovativna digitalna rješenja za povećanje energetske učinkovitosti na prekograničnom području', 'Interreg Slovenija – Hrvatska', 'ožujak 2026. – veljača 2028.', 'run', 'partner', ('2026-10-08', '2. sastanak partnera u Čakovcu')),
    ('GeoBuilding', 'Fostering ground source geothermal energy based energy refurbishments in the border area', 'Interreg Mađarska – Hrvatska', 'rujan 2025. – kolovoz 2029.', 'run', 'partner', ('2026-11-10', 'Radionica za učenike srednjih škola')),
    ('REDESIGN', 'Harmonized renovation methodology for the worst-performing public buildings in CEE region', 'EUKI', 'ožujak 2025. – prosinac 2026.', 'end-soon', 'lead', ('2026-12-11', 'Završna konferencija u Zagrebu')),
    ('FACTORENO', '', 'LIFE', None, 'check', None, ('2026-10-30', 'Početni sastanak partnera u Bruxellesu')),
    ('SKILLSBOOST SEE', 'Empowering Southeast Europe’s Construction Sector Workforce for Clean Energy Transition', 'LIFE', None, 'check', None, ('2026-10-23', 'Početni sastanak partnera u Sofiji')),
    ('BauNOW', '', 'Interreg Euro-MED', 'siječanj 2024. – rujan 2026.', 'done', 'partner', ('2026-06-08', 'Rezultati predstavljeni na Energetskom danu u Rijeci')),
    ('RuralMED Mobility', '', 'Interreg Euro-MED', 'siječanj 2024. – rujan 2026.', 'done', 'partner', ('2026-06-19', 'Završni događaj u Španjolskoj i Portugalu')),
    ('OUR-CEE', 'Overcoming Underperforming Renovations in Central and Eastern Europe', 'EUKI', 'prosinac 2023. – ožujak 2026.', 'done', 'partner', ('2026-11-11', 'Završna konferencija u Bukureštu')),
    ('I-PRODER', '', 'Interreg Slovenija – Hrvatska', 'travanj 2024. – ožujak 2026.', 'done', 'partner', ('2026-07-01', 'Dva dokumenta o suradnji dionika (energetsko siromaštvo)')),
    ('ProcuraMED', '', 'Interreg Euro-MED', 'siječanj 2024. – ožujak 2026.', 'done', 'partner', None),
    ('European City Calculator', 'Prospective modelling tool supporting public authorities in reaching climate neutrality', 'Horizon 2020', 'rujan 2021. – kolovoz 2024.', 'done', 'partner', None),
    ('nZEB Ready', 'Enhancing Market Readiness for nZEB Implementation', 'Horizon 2020', 'rujan 2021. – kolovoz 2024.', 'done', 'partner', None),
    ('CRO skills RELOAD', 'Ponovno pokretanje Nacionalne kvalifikacijske platforme i Nacionalnih smjernica na području zgradarstva', 'LIFE', 'studeni 2022. – travanj 2024.', 'done', 'partner', None),
    # stranica 2 (ne prikazuje se u prototipu, ali ulazi u ukupan broj)
    ('One Sun Connecting North and South', '', 'EGP (EEA Grants)', 'lipanj 2022. – travanj 2024.', 'done', 'lead', None),
    ('Solar Roofs for Green Virovitica', '', 'EGP (EEA Grants)', 'lipanj 2022. – travanj 2024.', 'done', 'partner', None),
    ('Climate Action Zlatibor', '', 'EUKI', 'listopad 2020. – siječanj 2023.', 'done', 'lead', None),
    ('Social Green – nastavak', '', 'Interreg Europe', 'listopad 2021. – rujan 2022.', 'done', 'partner', None),
    ('Green AURA', '', 'Interreg Mađarska – Hrvatska', 'siječanj 2021. – kolovoz 2022.', 'done', 'partner', None),
    ('COMPOSE Plus', '', 'Interreg MED', 'ožujak 2021. – lipanj 2022.', 'done', 'partner', None),
    ('EduFootprint Plus', '', 'Interreg MED', 'ožujak 2021. – lipanj 2022.', 'done', 'partner', None),
    ('Prominent PLUS', '', 'Interreg MED', 'lipanj 2021. – lipanj 2022.', 'done', 'partner', None),
    ('REACT', '', 'Erasmus+', 'rujan 2019. – prosinac 2021.', 'done', 'partner', None),
    ('BOOSTEE-CE', '', 'Horizon 2020', 'ožujak 2018. – kolovoz 2021.', 'done', 'partner', None),
    ('C-Track 50', '', 'Horizon 2020', 'ožujak 2018. – kolovoz 2021.', 'done', 'partner', None),
    ('Social Green', '', 'Interreg Europe', 'travanj 2016. – ožujak 2021.', 'done', 'partner', None),
    ('Prominent MED', '', 'Interreg MED', 'studeni 2016. – srpanj 2020.', 'done', 'partner', None),
    ('COMPOSE', '', 'Interreg MED', 'studeni 2016. – listopad 2019.', 'done', 'partner', None),
]
ST = {'run': '<span class="status status--open">U tijeku</span>',
      'end-soon': '<span class="status status--open">U tijeku</span><span class="sub">završava u prosincu 2026.</span>',
      'done': '<span class="status status--closed">Završen</span>',
      'check': '<span class="status status--check">U provjeri</span><span class="sub">trajanje nije objavljeno</span>'}
ROLE = {'lead': 'Vodeći partner', 'partner': 'Partner', None: PH()}

def hrdate(iso):
    y, m, d = iso.split('-'); return f'{int(d)}. {int(m)}. {y}.'

def proj_rows(n=15):
    out = ''
    for a, full, prog, dur, st, role, last in PROJ[:n]:
        href = 'projekt.html' if a == 'REDESIGN' else '#'
        sub = '' if not full else (f'<span class="sub">{full}</span>' if re.search('[čćžšđ]', full) else f'<span class="sub" lang="en">{full}</span>')
        lv = f'<time datetime="{last[0]}" class="num">{hrdate(last[0])}</time><span class="sub">{last[1]}</span>' if last else '<span class="muted">—</span>'
        out += (f'<tr><th scope="row" data-l="Projekt"><a href="{href}">{a}</a>{sub}</th><td data-l="Program">{prog}</td>'
                f'<td data-l="Trajanje">{dur or PH()}</td><td data-l="Status">{ST[st]}</td><td data-l="Uloga">{ROLE[role]}</td><td data-l="Zadnja vijest">{lv}</td></tr>')
    return out

# ---------------------------------------------------------------- novosti (rea-sjever.hr, inventar.csv + REST)
# (datum, naslov, vrsta, projekt ili '', sažetak (skraćen uvod vijesti, preneseno s rea-sjever.hr))
NEWS = [
    ('2026-12-11', 'Održana završna konferencija projekta REDESIGN', 'Projektna vijest', 'REDESIGN', 'Završna konferencija 9. prosinca 2026. u Zagrebu bila je posvećena ubrzavanju obnove zgrada javne namjene s najlošijim energetskim svojstvima i minimalnim standardima (MEPS).'),
    ('2026-12-08', 'Ostvarite do 600 €/kW sufinanciranja za ugrađenu fotonaponsku elektranu', 'Vijest agencije', '', 'Fond za zaštitu okoliša i energetsku učinkovitost objavio je javni poziv EnU-5/26 za građane koji su sunčanu elektranu na kući već ugradili.'),
    ('2026-12-01', 'Poziv na informativnu radionicu: financiranje energetske obnove višestambenih zgrada', 'Najava', '', 'REA Sjever u suradnji s Gradom Varaždinom poziva predstavnike suvlasnika i upravitelje višestambenih zgrada.'),
    ('2026-11-17', 'U Koprivnici održan drugi sastanak partnera projekta CROSS-EV', 'Projektna vijest', 'CROSS-EV', 'Sastanak 10. studenoga 2026. okupio je predstavnike svih šest partnera iz Hrvatske i Mađarske.'),
    ('2026-11-12', 'Gradovi i općine, iskoristite bespovratna sredstva od 60.000 eura iz instrumenta EUCF', 'Vijest agencije', '', 'Prijave na 8. poziv Europskog instrumenta za gradove (EUCF) za investicijske koncepte energetskih projekata otvorene su do 21. prosinca 2026. u 17 sati.'),
    ('2026-11-11', 'REA Sjever na završnoj konferenciji projekta OUR-CEE u Bukureštu', 'Projektna vijest', 'OUR-CEE', 'Konferencija 6. studenoga 2026. bavila se razlikom između projektirane i stvarne energetske učinkovitosti obnovljenih zgrada.'),
    ('2026-11-10', 'GeoBuilding: učenici srednjih škola iz Mađarske i Hrvatske na radionici o energetskoj obnovi zgrada geotermalnom energijom', 'Projektna vijest', 'GeoBuilding', 'Radionica je održana 4. studenoga 2026. u Inkubatoru kreativnih industrija ENTER u Koprivnici.'),
    ('2026-11-10', 'U sklopu projekta REDESIGN održan online webinar Bioklimatski dizajn i osiguranje kvalitete izvedbe', 'Projektna vijest', 'REDESIGN', 'Webinar 3. studenoga 2026. bio je namijenjen projektantima, inženjerima i predstavnicima lokalne samouprave.'),
    ('2026-10-30', 'U Bruxellesu održan početni sastanak partnera projekta FACTORENO', 'Projektna vijest', 'FACTORENO', 'Dvodnevni početni sastanak projekta iz programa LIFE održan je 20. i 21. listopada 2026.'),
    ('2026-10-28', 'U sklopu projekta REDESIGN u Sisku održan drugi trening o energetskoj obnovi zgrada javne namjene', 'Projektna vijest', 'REDESIGN', 'Trening „Energetska obnova zgrada: od identifikacije prioriteta do uspješne provedbe” održan je 26. listopada 2026.'),
    ('2026-08-06', 'ISGE obveza za gradove i općine: što propisuje Zakon o energetskoj učinkovitosti', 'Stručni članak', '', 'Gradovi i općine dužni su potrošnju energije i vode u zgradama koje koriste unositi u ISGE najmanje jednom mjesečno.'),
    ('2026-07-24', 'Objedinjena javna nabava energenata: ključne prednosti za gradove, općine, županije i javne ustanove', 'Stručni članak', '', 'Kako osigurati pouzdanu opskrbu energijom uz što manje administrativnog opterećenja.'),
]

def news_items(items, h='h3'):
    out = ''
    for d, t, k, pr, s in items:
        kind = f'<span class="tag">{k}</span>'
        if pr:
            kind += f'<span class="meta">Projekt {pr}</span>'
        href = 'vijest.html' if t.startswith('Održana završna konferencija projekta REDESIGN') else '#'
        out += (f'<li class="news-item"><p class="news-item__date meta"><time datetime="{d}">{hrdate(d)}</time></p>'
                f'<p class="news-item__kind">{kind}</p><{h}><a href="{href}">{t}</a></{h}><p class="news-item__sum">{s}</p>{I["ARR"]}</li>')
    return out

# ---------------------------------------------------------------- karta primjera (7 općina)
SEVEN = ['Legrad', 'Đelekovec', 'Hlebine', 'Gola', 'Novigrad Podravski', 'Peteranec', 'Koprivnički Ivanec']
def case_map():
    svg = B.map_parts()[0]
    svg = svg.replace('id="kkz"', 'id="kkz-primjer"').replace('aria-labelledby="kkz-t"', 'aria-labelledby="kkz7-t"')
    svg = re.sub(r'<title id="kkz-t">.*?</title>',
                 '<title id="kkz7-t">Karta gradova i općina Koprivničko-križevačke županije; istaknuto je sedam općina obuhvaćenih zajedničkim SECAP-om. Popis općina nalazi se ispod karte.</title>', svg)
    svg = re.sub(r'<path class="m c\d"', '<path class="m"', svg)
    svg = re.sub(r'<title>([^<:]+): [^<]*</title>', r'<title>\1</title>', svg)
    for n in SEVEN:
        svg = svg.replace(f'<path class="m" data-n="{n}"', f'<path class="m hl" data-n="{n}"')
        svg = re.sub(rf'<text data-n="{re.escape(n)}" data-c="(\d)" class="([^"]*)"', rf'<text data-n="{n}" data-c="\1" class="\2 hl"', svg)
    svg = svg.replace(' on3', '')
    return svg

# ---------------------------------------------------------------- sastavljanje
def build(tpl, out, cur, extra=None):
    s = B.rd(os.path.join(D, tpl))
    css = f'\n<link rel="stylesheet" href="{DS}dodatak-2a.css">'
    rep = {'{{HEADER}}': header(cur), '{{FOOTER}}': B.footer(DS), '{{SVC}}': B.svc_groups(P), '{{EU}}': B.EU_STARS, '{{DS}}': DS, '{{P}}': P}
    rep.update(extra or {})
    s = re.sub(r'\{\{HEAD\|(.*?)\|(.*?)\}\}', lambda m: B.head(m.group(1), m.group(2), DS, css), s)
    for k, v in rep.items():
        s = s.replace(k, v)
    s = re.sub(r'\{\{I:(\w+)\}\}', lambda m: I[m.group(1)], s)
    s = re.sub(r'\{\{PH(?::([^}]*))?\}\}', lambda m: PH(m.group(1) or 'u pripremi'), s)
    # složene tablice (< 760 px): sadržaj ćelije u jednom omotaču, da druga linija i oznake ne padnu u stupac oznake
    s = re.sub(r'(<t[hd][^>]*\sdata-l="[^"]*"[^>]*>)(.*?)(</t[hd]>)', lambda m: m.group(0) if m.group(2).startswith('<span class="cell">') else f'{m.group(1)}<span class="cell">{m.group(2)}</span>{m.group(3)}', s, flags=re.S)
    left = re.findall(r'\{\{[^}]+\}\}', s)
    assert not left, left
    open(os.path.join(OUT, out), 'w', encoding='utf-8').write(s)
    print(out, round(len(s.encode()) / 1024, 1), 'KB')

if __name__ == '__main__':
    rr, rn, chips, zn = ref_page1()
    build('publika-javne-ustanove.tpl.html', 'publika-javne-ustanove.html', 'ust')
    build('reference.tpl.html', 'reference.html', 'usl+', {'{{REF_ROWS}}': rr, '{{REF_N}}': str(rn), '{{REF_CHIPS}}': chips, '{{REF_ZN}}': str(zn)})
    kkz = [r for r in REFS if r[1] == KKZ and r[2] == SECAP and not r[0].startswith('Sedam')]
    build('referenca-secap-sredisnja-podravina.tpl.html', 'referenca-secap-sredisnja-podravina.html', 'usl+',
          {'{{CASE_MAP}}': case_map(), '{{REL_ROWS}}': ref_rows(kkz)})
    build('projekti.tpl.html', 'projekti.html', 'pro', {'{{PROJ_ROWS}}': proj_rows(15), '{{PROJ_N}}': str(len(PROJ))})
    build('projekt.tpl.html', 'projekt.html', 'pro+', {'{{PROJ_NEWS}}': news_items([n for n in NEWS if n[3] == 'REDESIGN'][:3])})
    build('novosti.tpl.html', 'novosti.html', '', {'{{NEWS_ITEMS}}': news_items(NEWS)})
    build('vijest.tpl.html', 'vijest.html', '', {'{{MORE_NEWS}}': news_items([n for n in NEWS if n[3] == 'REDESIGN'][1:3])})
