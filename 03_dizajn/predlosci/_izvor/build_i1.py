"""Iteracija 1, zadatak I1-A3a: novi predlošci i struktura (17. 12. 2026.).
Pokretanje (iz bilo kojeg direktorija):  python3 -I -B build_i1.py   (poziva ga build_sve.py nakon build_2b.py)
Koristi zajedničke dijelove iz build.py (zaglavlje, podnožje, ikone, poveznice {{U:…}} i {{L:…}})
i podatke iz build_2a.py (projekti, novosti) te EN zaglavlje/podnožje iz build_2b.py.

Novi predlošci (sadržaj je privremen i označen [u pripremi]; A3b ga zamjenjuje sadržajem iz 02_strategija/sadrzaj/):
  usluge.html                      T3a  Katalog usluga: 4 grupe + građani i poduzeća, filtar publike
  publika-poduzeca.html            T2   Publika: Poduzeća (ADR-026)
  dogadaj-radionica-visestambene.html  T18  Događaj s prijavom
  javni-poziv-enu-5-26.html        T13a Javni poziv (detalj)
  tim.html                         T19  Tim i stručnost
  za-medije.html                   T20  Za medije
  o-agenciji.html                  T21  O agenciji (roditelj izbornika; brojke s definicijama)
  en-o-nama.html                   T16a EN About (expertise, team, tools, contact)
  en-projekt.html                  T16b EN projekt (REDESIGN)
  usluga-<slug>.html               T3   svaka datoteka usluga-<slug>.tpl.html osim OJN-a (za A3b: SECAP, klimatsko potvrđivanje)
"""
import glob, os, re, sys

D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, D)
import build as B      # noqa: E402
import build_2a as A   # noqa: E402  (podaci: PROJ, NEWS, news_items)
import build_2b as E   # noqa: E402  (EN zaglavlje i podnožje)

OUT, I = B.OUT, B.I
P, DS = '', '../design-system/'
PH = lambda t='u pripremi': f'<span class="ph">[{t}]</span>'

# ---------------------------------------------------------------- katalog usluga
KONTAKT_TEMA = {'ojn': 'objedinjena-javna-nabava', 'isge': 'isge', 'plan-rasvjete': 'planski-dokumenti',
                'akcijski-plan-energetske-ucinkovitosti': 'planski-dokumenti', 'secap': 'planski-dokumenti',
                'klimatsko-potvrdivanje': 'klimatsko-potvrdivanje', 'strategija-zelene-urbane-obnove': 'priprema-projekata',
                'priprema-energetskih-projekata': 'priprema-projekata', 'programi-obnove-kuca': 'podrska-mjestanima',
                'savjetovanje-mjestana': 'podrska-mjestanima', 'pitai': 'pitai', 'savjetovanje-gradana': 'savjetovanje',
                'obnova-poslovnih-prostora': 'poduzeca', 'suncane-elektrane-poslovni-krovovi': 'poduzeca'}


def aud_tags(auds):
    return '<span class="aud">' + ''.join(f'<span class="tag">{B.AUD[a]}</span>' for a in auds.split()) + '</span>'


def cat_rows(items, other=False):
    out = ''
    for it in items:
        sl, t, desc, auds = it[:4]
        href = B.svc_href(sl)
        own = B.svc_has_page(sl) or other
        note = ''
        if sl in ('obnova-poslovnih-prostora', 'suncane-elektrane-poslovni-krovovi'):
            note = f' {PH("PROVJERITI — čeka potvrdu nositelja usluge")}'
        ai = ' <span class="tag tag--ai">AI</span>' if t.startswith('PITAI') else ''
        name = f'<a href="{href}">{t}</a>{ai}' if own else f'<b>{t}</b>{ai}'
        upit = f'kontakt.html?usluga={KONTAKT_TEMA[sl]}#upit'
        if own:
            cta = f'<a class="tlink" href="{upit}">Pošaljite upit<span class="vh">: {t}</span></a>'
            more = ''
        else:
            # N5: usluga bez vlastite stranice: kratak opis i gumb upita s unaprijed odabranom temom
            cta = f'<a class="btn btn--s" href="{upit}">Pošaljite upit<span class="vh">: {t}</span></a>'
            more = '<p>Za ovu uslugu zasad nema posebne stranice. Upit prosljeđujemo osobi koja je vodi, a ona vam odgovara.</p>'
        out += (f'<tr id="{sl}" data-aud="{auds}"><th scope="row" class="svc-cat__name" data-l="Usluga">{name}{note}<p>{desc}</p>{more}</th>'
                f'<td data-l="Za koga">{aud_tags(auds)}</td>'
                f'<td data-l="Upit">{cta}</td></tr>')
    return out


def catalogue():
    out = ''
    head = '<thead><tr><th scope="col">Usluga</th><th scope="col">Za koga</th><th scope="col">Upit</th></tr></thead>'
    for n, name, icn, items in B.SVC_GROUPS:
        out += (f'<section class="svc-cat" data-aud-group aria-labelledby="sc{n}"><h2 id="sc{n}"><span class="ic-circle">{I[icn]}</span>'
                f'<span><span class="svc__n">{n}</span>{name}</span></h2>'
                f'<table class="table table--stack"><caption class="vh">{name}</caption>{head}<tbody>{cat_rows(items)}</tbody></table></section>')
    out += (f'<section class="svc-cat" data-aud-group aria-labelledby="sc05"><h2 id="sc05"><span class="ic-circle">{I["HOUSE"]}</span>'
            f'<span><span class="svc__n">05</span>Za građane i poduzeća</span></h2>'
            f'<table class="table table--stack"><caption class="vh">Usluge za građane i poduzeća</caption>{head}<tbody>{cat_rows(B.SVC_OTHER, True)}</tbody></table></section>')
    n = sum(len(g[3]) for g in B.SVC_GROUPS) + len(B.SVC_OTHER)
    return out, n


# ---------------------------------------------------------------- tim (02_strategija/sadrzaj/tim.md i en-team.md; imena i uloge uz potvrdu naručitelja 17. 12. 2026.)
# (ime, funkcija HR, funkcija EN, e-pošta, telefon, područja HR, područja EN, skupina). Područje None = [PROVJERITI].
TEAM = [
    ('Ivan Šimić', 'Ravnatelj agencije', 'Managing Director', 'ivan.simic@rea-sjever.hr', '048 289 242', 'vodstvo agencije', 'management', 1),
    ('Zvonimir Perko', 'Stariji voditelj projekata', 'Senior Project Manager', 'zvonimir.perko@rea-sjever.hr', '099 503 3677', 'SECAP, plan rasvjete, akcijski plan energetske učinkovitosti, ISGE', 'SECAP; energy management (ISGE); public lighting plans', 2),
    ('Damir Mandić', 'Voditelj razvoja poslovanja', 'Business Development Manager', 'damir.mandic@rea-sjever.hr', '099 524 9816', 'klimatsko potvrđivanje, strategija zelene urbane obnove', 'climate proofing; green urban renewal', 2),
    ('Matej Viljevac', 'Mlađi voditelj projekata', 'Junior Project Manager', 'matej.viljevac@rea-sjever.hr', '099 671 6973', 'klimatsko potvrđivanje, strategija zelene urbane obnove, projekt REDESIGN', 'climate proofing; building renovation (REDESIGN)', 2),
    ('Denis Premec', 'Voditelj ključnih projekata', 'Key Projects Manager', 'denis.premec@rea-sjever.hr', '048 289 241', 'PITAI, virtualni asistent općine', None, 2),
    ('Zoran Begić', 'Voditelj projekata', 'Project Manager', 'zoran.begic@rea-sjever.hr', '048 289 241', None, None, 3),
    ('Ilija Beljan', 'Mlađi voditelj projekata', 'Junior Project Manager', 'ilija.beljan@rea-sjever.hr', '099 411 9778', None, None, 3),
    ('Ilija Stipić', 'Energetski savjetnik', 'Energy Advisor', 'ilija.stipic@rea-sjever.hr', '048 289 240', None, None, 4),
    ('Nikola Terzić', 'Stručni suradnik za komunikaciju', 'Communications Expert (media contact)', 'nikola.terzic@rea-sjever.hr', '048 289 245', 'komunikacija; kontakt za medije', 'communication', 5),
    ('Maja Mandić', 'Voditelj financija i općih poslova', 'Head of Finance and General Affairs', 'maja.mandic@rea-sjever.hr', '048 289 242', 'financije i opći poslovi', 'finance', 5),
    ('Maja Knežević', 'Viši stručni suradnik za financije i opće poslove', 'Senior Finance and General Affairs Expert', 'maja.knezevic@rea-sjever.hr', '048 289 242', 'financije i opći poslovi', 'finance', 5),
]
GROUPS = {1: 'Vodstvo', 2: 'Usluge za gradove, općine i ustanove', 3: 'Projekti i ostala područja', 4: 'Građani', 5: 'Komunikacija, financije i opći poslovi'}
GROUPS_EN = {1: 'Management', 2: 'Services', 3: 'Projects and other areas', 4: 'Citizens', 5: 'Communication, finance and general affairs'}
tel_href = lambda t: 'tel:+385' + t.replace(' ', '')[1:]


def person_li(t, en=False):
    name, rhr, ren, mail, tel, ahr, aen, _ = t
    area = aen if en else ahr
    if area is None:
        area = PH('area to be confirmed') if en else PH('područje: provjeriti')
    tel_en = '+385 ' + tel[1:] if en else tel
    return (f'<li class="person"><h3>{name}</h3><p class="person__role">{ren if en else rhr}</p><p class="person__area">{"Areas" if en else "Područja"}: {area}</p>'
            f'<p class="person__contact"><a href="mailto:{mail}">{mail}</a><a href="{tel_href(tel)}">{tel_en}</a></p></li>')


def people(en=False):
    out = ''
    names = GROUPS_EN if en else GROUPS
    for g in (1, 2, 3, 4, 5):
        items = ''.join(person_li(t, en) for t in TEAM if t[7] == g)
        if g == 2:
            items += (f'<li class="person"><h3>{PH("name of the procurement lead: to be confirmed" if en else "ime nositelja objedinjene nabave: provjeriti")}</h3>'
                      f'<p class="person__role">{"Joint procurement of electricity and gas" if en else "Objedinjena javna nabava struje i plina"}</p></li>')
        note = ''
        if g == 3:
            note = f'<p class="meta mt-2">{PH("who leads which project: to be confirmed" if en else "tko vodi koje projekte: provjeriti")}</p>'
        if g == 4:
            note = f'<p class="meta mt-2">{PH("is the energy advisor the named contact for citizens: to be confirmed" if en else "je li energetski savjetnik imenovani kontakt za građane: provjeriti")}</p>'
        out += f'<h3 class="mt-6 eyebrow">{names[g]}</h3>{note}<ul class="people mt-2">{items}</ul>'
    return out


def _c(*ids):
    t = [x for x in TEAM if x[0] in ids]
    return '<br>'.join(f'{x[0]}: <a href="mailto:{x[3]}">{x[3]}</a> · <a href="{tel_href(x[4])}">{x[4]}</a>' for x in t)


LINES = [('Objedinjena javna nabava struje i plina', 'ojn', PH('ime nositelja: provjeriti'), '<a href="tel:+38548289245">048 289 245</a> · <a href="mailto:info@rea-sjever.hr">info@rea-sjever.hr</a>'),
         ('SECAP, plan rasvjete, akcijski plan EnU, ISGE', 'secap', 'Zvonimir Perko', _c('Zvonimir Perko')),
         ('Klimatsko potvrđivanje, strategija zelene urbane obnove', 'klimatsko-potvrdivanje', 'Damir Mandić, Matej Viljevac', _c('Damir Mandić', 'Matej Viljevac')),
         ('PITAI, virtualni asistent općine', 'pitai', 'Denis Premec', _c('Denis Premec')),
         ('Savjetovanje građana', 'savjetovanje-gradana', PH('imenovana osoba: provjeriti'), '<a href="tel:+38548289245">048 289 245</a> · <a href="mailto:info@rea-sjever.hr">info@rea-sjever.hr</a>'),
         ('Za medije', 'za-medije', 'Nikola Terzić', _c('Nikola Terzić')),
         ('Europski projekti i partnerstva', None, PH('ime i uloga: provjeriti'), '<a href="tel:+38548289245">048 289 245</a> · <a href="mailto:info@rea-sjever.hr">info@rea-sjever.hr</a>')]


def lines_rows():
    out = ''
    for t, sl, who, contact in LINES:
        if sl == 'za-medije':
            link = f'<a href="za-medije.html">{t}</a>'
        elif sl == 'savjetovanje-gradana':
            link = f'<a href="savjetovanje.html">{t}</a>'
        elif sl:
            link = f'<a href="{B.svc_href(sl)}">{t}</a>'
        else:
            link = f'<a href="projekti.html">{t}</a>'
        out += f'<tr><th scope="row" data-l="Područje">{link}</th><td data-l="Osoba">{who}</td><td data-l="Kontakt">{contact}</td></tr>'
    return out


# ---------------------------------------------------------------- EN projekti iz istog izvora kao HR (A6 S6)
PROG_EN = {'Interreg Hrvatska – Mađarska': 'Interreg Hungary–Croatia', 'Interreg Mađarska – Hrvatska': 'Interreg Hungary–Croatia',
           'Interreg Slovenija – Hrvatska': 'Interreg Slovenia–Croatia', 'EUKI': 'European Climate Initiative (EUKI)',
           'EGP (EEA Grants)': 'EEA Grants'}
MON = {'siječanj': 'Jan', 'veljača': 'Feb', 'ožujak': 'Mar', 'travanj': 'Apr', 'svibanj': 'May', 'lipanj': 'Jun', 'srpanj': 'Jul',
       'kolovoz': 'Aug', 'rujan': 'Sep', 'listopad': 'Oct', 'studeni': 'Nov', 'prosinac': 'Dec'}
ROLE_EN = {'lead': 'Lead partner', 'partner': 'Partner', None: PH('to be confirmed')}
ST_EN = {'run': 'Ongoing', 'end-soon': 'Ongoing (ends Dec 2026)', 'done': 'Completed', 'check': PH('to be confirmed')}
LATEST_EN = {'REDESIGN': ('2026-12-11', 'Final conference, Zagreb'), 'OUR-CEE': ('2026-11-11', 'Final conference in Bucharest'),
             'CROSS-EV': ('2026-11-17', 'Second partner meeting in Koprivnica'), 'BauNOW': ('2026-06-08', 'Results presented at Energy Day in Rijeka'),
             'E-WATER': ('2026-05-29', 'Kick-off partner meeting in Mohács')}


def dur_en(d):
    if not d:
        return PH('to be confirmed')
    for k, v in MON.items():
        d = d.replace(k, v)
    return d.replace('.', '').replace(' – ', ' – ')


def en_date(iso):
    y, m, dd = iso.split('-')
    return f'{int(dd)} {list(MON.values())[int(m) - 1]} {y}'


def en_proj_rows():
    out = ''
    for a, full, prog, dur, st, role, last in A.PROJ:
        if a not in LATEST_EN:
            continue
        href = 'en-projekt.html' if a == 'REDESIGN' else '#'
        d, t = LATEST_EN[a]
        out += (f'<tr><td data-l="Project"><a href="{href}">{a}</a></td><td data-l="Programme">{PROG_EN.get(prog, prog)}</td>'
                f'<td data-l="Role">{ROLE_EN[role]}</td><td data-l="Duration">{dur_en(dur)}</td>'
                f'<td data-l="Latest">{t}, <time datetime="{d}">{en_date(d)}</time></td></tr>')
    return out


# ---------------------------------------------------------------- sastavljanje
def build(tpl, out, cur='', util_cur='', lang='hr', extra=None, body_class=None):
    s = B.rd(os.path.join(D, tpl))
    if lang == 'en':
        s = re.sub(r'\{\{HEAD\|(.*?)\|(.*?)\}\}', lambda m: E.en_head(m.group(1), m.group(2)), s)
        rep = {'{{HEADER}}': E.en_header(), '{{FOOTER}}': E.en_footer()}
    else:
        s = re.sub(r'\{\{HEAD\|(.*?)\|(.*?)\}\}', lambda m: B.head(m.group(1), m.group(2), DS), s)
        rep = {'{{HEADER}}': B.header(cur, P, DS, util_cur), '{{FOOTER}}': B.footer(DS, P)}
    rep.update({'{{DS}}': DS, '{{P}}': P, '{{JS}}': f'<script src="{DS}komponente.js" defer></script>', '{{EU}}': B.EU_STARS})
    rep.update(extra or {})
    for k, v in rep.items():
        s = s.replace(k, v)
    s = re.sub(r'\{\{SVC:(\w+)\}\}', lambda m: B.svc_groups(P, aud=m.group(1)), s)
    s = re.sub(r'\{\{I:(\w+)\}\}', lambda m: I[m.group(1)], s)
    s = re.sub(r'\{\{PH(?::([^}]*))?\}\}', lambda m: PH(m.group(1) or 'u pripremi'), s)
    s = B.links(s, P)
    s = B.finish(s)
    left = re.findall(r'\{\{[^}]+\}\}', s)
    assert not left, (tpl, left)
    open(os.path.join(OUT, out), 'w', encoding='utf-8').write(s)
    print(out, round(len(s.encode()) / 1024, 1), 'KB')


if __name__ == '__main__':
    cat, n = catalogue()
    build('usluge.tpl.html', 'usluge.html', 'usl', extra={'{{CATALOGUE}}': cat, '{{SVC_N}}': str(n)})
    build('publika-poduzeca.tpl.html', 'publika-poduzeca.html', 'pod')
    # Događaj: dva stanja iz istog predloška (marker <!--O-->…<!--/O--> = održan, <!--N-->…<!--/N--> = primjer „prijave otvorene”)
    for out, keep, drop in (('dogadaj-radionica-visestambene.html', 'O', 'N'), ('dogadaj-primjer-prijave-otvorene.html', 'N', 'O')):
        raw = B.rd(os.path.join(D, 'dogadaj.tpl.html'))
        raw = re.sub(rf'<!--{drop}-->.*?<!--/{drop}-->', '', raw, flags=re.S).replace(f'<!--{keep}-->', '').replace(f'<!--/{keep}-->', '')
        if keep == 'N':
            raw = re.sub(r'\{\{HEAD\|.*?\}\}', '{{HEAD|Primjer: događaj s prijavom (prijave otvorene) · REA Sjever|Primjer stanja događaja „prijave otvorene” s obrascem prijave. Nije stvarni događaj.}}', raw, count=1, flags=re.S)
        open(os.path.join(D, '_dogadaj_stanje.tpl.html'), 'w', encoding='utf-8').write(raw)
        build('_dogadaj_stanje.tpl.html', out, 'zna+')
    os.remove(os.path.join(D, '_dogadaj_stanje.tpl.html'))
    build('savjetovanje.tpl.html', 'savjetovanje.html', 'gra+')
    build('vodic-visestambene.tpl.html', 'vodic-visestambene.html', 'gra+')
    build('javni-poziv.tpl.html', 'javni-poziv-enu-5-26.html', 'gra+')
    build('tim.tpl.html', 'tim.html', 'oag+', extra={'{{PEOPLE}}': people(), '{{LINES}}': lines_rows()})
    press = [x for x in A.NEWS if x[2] == 'Vijest agencije' or x[2] == 'Najava'][:3]
    build('za-medije.tpl.html', 'za-medije.html', 'oag+', extra={'{{PRESS}}': A.news_items(press)})
    build('o-agenciji.tpl.html', 'o-agenciji.html', 'oag')
    build('en-o-nama.tpl.html', 'en-o-nama.html', lang='en', extra={'{{PEOPLE_EN}}': people(en=True)})
    build('en-projekt.tpl.html', 'en-projekt.html', lang='en')
    # EN naslovnica: tablica projekata iz istog izvora kao HR (build_2a.PROJ) — gradi se ponovo ovdje
    build('en-naslovnica.tpl.html', 'en-naslovnica.html', lang='en', extra={'{{EN_PROJ_ROWS}}': en_proj_rows()})
    # Usluge koje A3b doda kao usluga-<slug>.tpl.html grade se automatski (OJN gradi build.py)
    for f in sorted(glob.glob(os.path.join(D, 'usluga-*.tpl.html'))):
        name = os.path.basename(f)
        if name != 'usluga-ojn.tpl.html':
            build(name, name.replace('.tpl.html', '.html'), 'usl+')
