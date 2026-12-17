"""Jedan izvor za zakonsku osnovu i rokove (N3, iteracija 1b).
Čitaju ga: gen_usluge.py (stranice usluga: Ukratko -> rok, odjeljak o osnovi) i build.py (tablica obveza na stranici
Gradovi i općine, {{OBVEZE}}). Mijenja se samo ovdje. Što nije potvrđeno, ostaje PROVJERITI (None = ne navodi se)."""
ph = lambda t: f'<span class="ph">[{t}]</span>'
DATUM = '17. 12. 2026.'

OBVEZE = {
    'isge': dict(
        naziv='Unos potrošnje u ISGE', usluga='Upravljanje i održavanje ISGE-a',
        tko='Gradovi, općine i županije te njihovi proračunski i izvanproračunski korisnici',
        propis='Zakon o energetskoj učinkovitosti (NN 155/25), na snazi od 1. 1. 2026.',
        izvor='vijest agencije „ISGE obveza za gradove i općine”, 6. 8. 2026.',
        rok='najmanje jednom mjesečno (potrošnja energije i vode u zgradama); najmanje jednom godišnje (vozila i podaci o zgradama)',
        rok_kratko='Unos potrošnje: najmanje jednom mjesečno (NN 155/25)'),
    'plan-rasvjete': dict(
        naziv='Plan rasvjete i akcijski plan vanjske rasvjete', usluga='Plan rasvjete',
        tko='Sve jedinice lokalne samouprave',
        propis='Zakon o zaštiti od svjetlosnog onečišćenja (NN 14/19)',
        izvor='stranica agencije o planu rasvjete',
        rok=None, rok_kratko=None,
        provjeriti='rok za donošenje i važeća izmjena Zakona i provedbenih propisa nisu navedeni na stranici agencije'),
    'akcijski-plan-energetske-ucinkovitosti': dict(
        naziv='Akcijski plan energetske učinkovitosti i godišnje izvješće', usluga='Akcijski plan i godišnja izvješća',
        tko='Županije i veliki gradovi (više od 35.000 stanovnika)',
        propis=None, izvor='stranica agencije o akcijskom planu',
        rok='plan za trogodišnje razdoblje, izvješće svake godine', rok_kratko='Plan za 3 godine, izvješće svake godine',
        provjeriti='propis se provjerava prema NN 155/25; stari zakon se ne navodi kao važeći'),
    'secap': dict(
        naziv='SECAP', usluga='SECAP',
        tko='Potpisnici Sporazuma gradonačelnika (dobrovoljna obveza, ne zakonska za sve); sve češće preduvjet za prijavu projekata',
        propis='Sporazum gradonačelnika za klimu i energiju',
        izvor='stranica agencije o SECAP-u',
        rok='izrada u roku od dvije godine od odluke o pristupanju; izvješće o napretku svake dvije godine',
        rok_kratko='Izrada SECAP-a: u roku od dvije godine od odluke o pristupanju Sporazumu'),
}


def rok_ili_ph(k):
    r = OBVEZE[k]['rok']
    return r if r else ph('u pripremi')


def propis_html(k):
    o = OBVEZE[k]
    return o['propis'] if o['propis'] else ph('propis u pripremi: ' + o.get('provjeriti', 'potvrđuje nositelj usluge'))


def tablica_redovi():
    """Retci tablice obveza (HR). Poveznica na uslugu ide kroz {{U:slug}}."""
    out = ''
    for k, o in OBVEZE.items():
        tko = f'{o["tko"]}<span class="sub">Osnova: {propis_html(k)}</span>'
        out += (f'<tr><th scope="row" data-l="Obveza">{o["naziv"]}</th><td data-l="Tko mora">{tko}</td>'
                f'<td data-l="Rok">{rok_ili_ph(k)}</td>'
                f'<td data-l="Usluga"><a href="{{{{U:{k}}}}}">{o["usluga"]}</a></td></tr>')
    return out
