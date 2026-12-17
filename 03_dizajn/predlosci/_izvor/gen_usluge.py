"""Iteracija 1, I1-A3b: generira usluga-<slug>.tpl.html za šest usluga iz 02_strategija/sadrzaj/usluga-*.md.
Pokretanje:  python3 -I -B gen_usluge.py   (poziva ga build_sve.py prije build_i1.py)

Izvor sadržaja je ovaj skript (podaci niže); izlaz su predlošci u istom obliku kao usluga-ojn.tpl.html
(zaglavlje, Ukratko, brojka, Na ovoj stranici, numerirani blokovi, rokovi/obveze, reference, česta pitanja,
povezano, zadnja provjera, CTA traka, obrazac upita). build_i1.py ih gradi i povezuje ({{U:slug}}).
Pravila (INDEX.md, A0): brojke samo iz brojke-registar.md; „Kako teče” nije izmišljen (struktura s [u pripremi]);
[PROVJERITI] ostaje vidljiv kao .ph; prazni blokovi (dokumenti, česte pogreške) se ne prikazuju."""
import os

D = os.path.dirname(os.path.abspath(__file__))
ph = lambda t: f'<span class="ph">[{t}]</span>'
DATUM = '17. 12. 2026.'

OPTIONS = [('secap', 'SECAP'), ('plan-rasvjete', 'Plan rasvjete i akcijski plan vanjske rasvjete'),
           ('ap-enu', 'Akcijski plan energetske učinkovitosti i godišnja izvješća'), ('isge', 'Upravljanje i održavanje ISGE-a'),
           ('klimatsko-potvrdivanje', 'Klimatsko potvrđivanje'), ('strategija-zuo', 'Strategija zelene urbane obnove'), ('drugo', 'Drugo')]


def checks(items):
    return '<ul class="checks">' + ''.join(f'<li>{{{{I:CHK}}}}<span>{x}</span></li>' for x in items) + '</ul>'


def faq(items, open_first=False):
    return '<div class="faq">' + ''.join(f'<details><summary>{q}</summary><div class="faq__a">{a}</div></details>' for q, a in items) + '</div>'


def refs(rows, caption):
    body = ''.join(f'<tr><th scope="row" data-l="Naručitelji">{k}</th><td data-l="Popis">{v}</td></tr>' for k, v in rows)
    return (f'<table class="table table--stack"><caption class="meta">{caption}</caption>'
            f'<thead><tr><th scope="col">Vrsta</th><th scope="col">Naručitelji</th></tr></thead><tbody>{body}</tbody></table>')


def how_flows(note=None):
    """Kako teče i što pripremiti: izvor nije objavljen → struktura bez izmišljenih koraka."""
    steps = ''.join(f'<li class="step"><h3>{ph("korak " + str(i) + ": naziv u pripremi")}</h3><p>{ph("opis i tko radi: potvrđuje nositelj usluge")}</p></li>' for i in (1, 2, 3))
    return (f'<p>{note or "Koraci, trajanje i podaci koje naručitelj dostavlja još nisu objavljeni."} {ph("PROVJERITI — čeka potvrdu nositelja usluge")}</p>'
            f'<ol class="steps mt-4" aria-label="Koraci (u pripremi)">{steps}</ol>'
            f'<p class="meta mt-4">Trajanje: {ph("u pripremi")} · Što pripremate vi: {ph("u pripremi")}</p>')


def related(items):
    return '<ul class="checks related">' + ''.join(f'<li>{{{{I:ARR}}}}<span>{x}</span></li>' for x in items) + '</ul>'


# ------------------------------------------------------------------------------------------------ podaci
S = []

# ---------------------------------------------------------------- SECAP
S.append(dict(
    slug='secap', short='SECAP', group='02 Planski dokumenti', title='SECAP: akcijski plan energetski i klimatski održivog razvitka',
    desc='Izrađujemo SECAP, dvogodišnja izvješća i reviziju za gradove i općine potpisnike Sporazuma gradonačelnika. SECAP-om je obuhvaćeno 23 grada i općine.',
    lead='Izrađujemo SECAP, dvogodišnja izvješća o provedbi i reviziju za gradove i općine koji su pristupili Sporazumu gradonačelnika ili to namjeravaju.',
    za='Gradovi i općine koji su pristupili Sporazumu gradonačelnika ili to namjeravaju',
    rok=f'Izrada SECAP-a: u roku od dvije godine od odluke o pristupanju Sporazumu',
    cijena=f'{ph("raspon cijene: objavljuje li se, provjeriti")}',
    stat=('23', 'gradova i općina obuhvaćenih SECAP-om'),
    sections=[
        ('sto', 'Što je SECAP', '''<p>SECAP je strateški dokument. Grad ili općina u njemu planira mjere za energetsku učinkovitost, smanjenje emisija stakleničkih plinova i prilagodbu klimatskim promjenama.</p>
<p class="mt-3">Grad ili općina izrađuje SECAP kad pristupi Sporazumu gradonačelnika za klimu i energiju (<span lang="en">Covenant of Mayors</span>). Sporazum je dobrovoljna europska inicijativa. Potpisnik se obvezuje smanjiti emisije stakleničkih plinova za najmanje 55 % do 2030., povećati udio obnovljivih izvora energije i jačati otpornost na klimatske promjene. <a class="ext" href="https://eu-mayors.ec.europa.eu/en/home">Sporazum gradonačelnika{{I:EXTL}}</a></p>'''),
        ('rokovi', 'Zakonska osnova i rokovi', f'''<table class="table table--stack">
<caption class="meta">Rokovi su obveza prema Sporazumu gradonačelnika, koju je potpisnik preuzeo dobrovoljno. Nisu zakonska obveza svih gradova i općina. Izvor: rea-sjever.hr, stranica SECAP-a. Zadnja provjera: {DATUM}</caption>
<thead><tr><th scope="col">Obveza</th><th scope="col">Rok</th></tr></thead>
<tbody>
<tr><th scope="row" data-l="Obveza">Izrada SECAP-a</th><td data-l="Rok">u roku od <b>dvije godine</b> od odluke o pristupanju Sporazumu gradonačelnika</td></tr>
<tr><th scope="row" data-l="Obveza">Izvješće o napretku provedbe mjera i ažuriranje planiranih aktivnosti</th><td data-l="Rok"><b>svake dvije godine</b></td></tr>
<tr><th scope="row" data-l="Obveza">Četverogodišnje izvješće o provedbi (revizija SECAP-a) s kontrolnim inventarom emisija CO₂</th><td data-l="Rok">nakon četiri godine provedbe</td></tr>
</tbody></table>
<p class="mt-4">Okvir: Europski zakon o klimi postavlja cilj neto nulte stope emisija do 2050. i smanjenja emisija za najmanje 55 % do 2030. U Hrvatskoj je provedba SECAP-a usklađena sa Zakonom o energetskoj učinkovitosti, Strategijom energetskog razvoja Republike Hrvatske te dokumentima prostornog i klimatskog planiranja.</p>
<p class="mt-3">{ph("PROVJERITI — nositelj usluge: broj Narodnih novina za Zakon o energetskoj učinkovitosti. Od 1. 1. 2026. na snazi je NN 155/25 prema vijesti agencije od 6. 8. 2026.")}</p>'''),
        ('dobivate', 'Što dobivate', checks(['Izradu SECAP-a.', 'Dvogodišnja izvješća o provedbi.', 'Četverogodišnje izvješće, odnosno reviziju SECAP-a s kontrolnim inventarom emisija CO₂.', 'Stručnu i tehničku podršku u provedbi.']) +
         '<p class="meta mt-4">Izrađeno je 17 SECAP-a: 16 pojedinačnih i 1 zajednički. Stanje stranice agencije: 16. 1. 2026.</p>'),
        ('zasto', 'Zašto se isplati', checks(['<b>Pristup financiranju.</b> SECAP je sve češće preduvjet za prijavu na nacionalne i EU programe, na primjer EUCF i pozive Fonda za zaštitu okoliša i energetsku učinkovitost.',
                                              '<b>Niži troškovi energije.</b> Sustavno praćenje potrošnje omogućuje planiranje mjera ušteda.', '<b>Otpornost.</b> Procjena rizika priprema zajednicu na klimatske izazove.',
                                              '<b>Manje emisija.</b> Mjere doprinose nacionalnim i europskim klimatskim ciljevima.'])),
        ('koraci', 'Kako teče i što pripremiti', how_flows('Jedini objavljeni opis metode: SECAP se razvija uz iscrpnu analizu podataka za određeno područje.')),
        ('reference', 'Gradovi i općine s SECAP-om', refs([
            ('Gradovi', 'Varaždin, Koprivnica, Virovitica, Kastav, Đakovo, Križevci, Ludbreg, Slatina, Beli Manastir, Vodnjan, Ivanec'),
            ('Općine', 'Matulji, Ferdinandovac, Jelenje, Suhopolje, Špišić Bukovica'),
            ('Zajednički SECAP', 'općine Legrad, Đelekovec, Hlebine, Gola, Novigrad Podravski, Peteranec, Koprivnički Ivanec')],
            'Imenovani naručitelji prema stranici agencije (stanje 17. 12. 2026.). Popis nije potpun.') +
         f'<p class="mt-3">Godina, opseg i poveznica na objavljeni dokument: {ph("u pripremi")}</p>'
         '<p class="mt-3"><a class="tlink" href="referenca-secap-sredisnja-podravina.html">Iz prakse: sedam općina, jedan SECAP {{I:ARR}}</a></p>'),
        ('pitanja', 'Česta pitanja', faq([
            ('Je li SECAP obvezan?', 'Za potpisnike Sporazuma gradonačelnika jest. SECAP se izrađuje u roku od dvije godine od odluke o pristupanju, a o provedbi se izvještava svake dvije godine.'),
            ('Što je revizija SECAP-a?', 'To je četverogodišnje izvješće o provedbi. Uz izvještaj o provedenim mjerama sadrži i kontrolni inventar emisija CO₂.'),
            ('Koja je razlika između SEAP-a i SECAP-a?', 'SEAP je stariji dokument. Nije imao dio o klimatskim promjenama.'),
            ('Može li više općina izraditi jedan SECAP?', 'Može. Sedam općina središnje Podravine ima zajednički SECAP.')])),
    ],
    povezano=['<a href="{{U:klimatsko-potvrdivanje}}">Klimatsko potvrđivanje</a> · projekti iz plana koji idu na EU fondove mogu trebati procjenu otpornosti',
              '<a href="publika-gradovi-i-opcine.html#obveze">Što grad ili općina mora po zakonu</a> · tablica obveza',
              '<a href="projekti.html">Projekti: C-Track 50, COMPOSE</a> · uloga agencije: partner'],
    brojke_def=True,
))

# ---------------------------------------------------------------- Plan rasvjete
S.append(dict(
    slug='plan-rasvjete', short='Plan rasvjete', group='02 Planski dokumenti', title='Plan rasvjete i akcijski plan gradnje i/ili rekonstrukcije vanjske rasvjete',
    desc='Svaki grad i općina mora donijeti plan rasvjete i akcijski plan vanjske rasvjete. Izrađujemo oba dokumenta, s kartama zona i planom za pet godina.',
    lead='Svaki grad i općina mora donijeti plan rasvjete i akcijski plan vanjske rasvjete. Izrađujemo oba dokumenta, s kartama zona i planom za pet godina.',
    za='Svi gradovi i općine. Zakon ih obvezuje da izrade i usvoje oba dokumenta.',
    rok=f'Rok za donošenje: {ph("PROVJERITI — nositelj usluge; rok se ne navodi dok se ne potvrdi")}',
    cijena='',
    stat=None,
    sections=[
        ('osnova', 'Zakonska osnova', f'''<p>Prema Zakonu o zaštiti od svjetlosnog onečišćenja (NN 14/19) sve jedinice lokalne samouprave obvezne su izraditi i usvojiti:</p>
<ol class="mt-3"><li><b>Plan rasvjete.</b> Planski dokument koji određuje zone ugradnje i tehničke parametre rasvjete.</li>
<li><b>Akcijski plan gradnje i/ili rekonstrukcije vanjske rasvjete.</b> Planira gradnju nove vanjske rasvjete i usklađivanje postojeće javne rasvjete sa Zakonom.</li></ol>
<p class="mt-3">{ph("PROVJERITI — nositelj usluge: rok za donošenje i važeća izmjena Zakona i provedbenih propisa nisu navedeni na stranici agencije")}</p>'''),
        ('dobivate', 'Što dobivate', '''<h3>Plan rasvjete</h3>''' + checks(['Kartografski dio sa zonama rasvijetljenosti, usklađenima s prostornim planom.',
         'Tekstualni dio: zakonodavni okvir, metodologija, zone rasvijetljenosti, mjere zaštite posebno osjetljivih područja i smjernice razvoja javne rasvjete.']) +
         '''<h3 class="mt-5">Akcijski plan gradnje i/ili rekonstrukcije vanjske rasvjete</h3>''' + checks([
             'Opis područja s kartografskim prikazom.', 'Dopuštene vrijednosti rasvjetljavanja i načini upravljanja rasvjetom.', 'Analiza usklađenosti i ocjena postojećeg stanja prema propisima.',
             'Plan rekonstrukcije za razdoblje od <b>5 godina</b>, s tehničkom analizom.', 'Mjere za očuvanje područja i plan održavanja javne rasvjete.'])),
        ('zasto', 'Zašto se isplati', '<p>Uz ispunjenu zakonsku obvezu, grad ili općina dobiva:</p>' + checks(['veću energetsku učinkovitost javne rasvjete', 'veću prometnu sigurnost', 'bolje planiranje ulaganja u vanjsku rasvjetu'])),
        ('koraci', 'Kako teče i što pripremiti', how_flows('Koraci, trajanje i podaci koje grad dostavlja (na primjer katastar rasvjete) nisu objavljeni.')),
        ('reference', 'Tko ima naš plan rasvjete', refs([
            ('Gradovi', 'Varaždin, Virovitica, Crikvenica, Koprivnica, Osijek, Ludbreg, Omiš, Knin, Mursko Središće, Vrbovec, Novalja'),
            ('Općine', 'Novigrad Podravski, Martijanec, Strizivojna, Končanica, Tkon, Hlebine, Pašman, Đelekovec')],
            'Izradili smo ili izrađujemo planske dokumente javne rasvjete za ove naručitelje (stanje stranice agencije, 17. 12. 2026.). Popis nije potpun.') +
         f'<p class="mt-3">Status (završeno ili u izradi) i godina po naručitelju: {ph("u pripremi")}</p>'),
        ('pitanja', 'Česta pitanja', faq([
            ('Mora li općina imati plan rasvjete?', 'Da. Prema Zakonu o zaštiti od svjetlosnog onečišćenja (NN 14/19) sve jedinice lokalne samouprave moraju izraditi i usvojiti plan rasvjete i akcijski plan gradnje i/ili rekonstrukcije vanjske rasvjete.'),
            ('Na koje razdoblje se odnosi akcijski plan?', 'Plan rekonstrukcije obuhvaća razdoblje od pet godina.')])),
    ],
    povezano=['<a href="{{U:isge}}">Upravljanje i održavanje ISGE-a</a> · javna rasvjeta kao potrošač u javnom sektoru',
              f'Living Lab Koprivnica i tehnička pomoć kod obnove javne rasvjete po modelu ugovora o energetskom učinku (EPC): stanje 2022. {ph("PROVJERITI aktualnost")}'],
))

# ---------------------------------------------------------------- AP EnU
S.append(dict(
    slug='akcijski-plan-energetske-ucinkovitosti', short='Akcijski plan EnU', group='02 Planski dokumenti', title='Akcijski plan energetske učinkovitosti i godišnja izvješća',
    desc='Izrađujemo trogodišnji akcijski plan energetske učinkovitosti i godišnja izvješća o provedbi za županije i velike gradove.',
    lead='Izrađujemo trogodišnji akcijski plan energetske učinkovitosti i godišnja izvješća o provedbi za županije i velike gradove.',
    za=f'Županije i veliki gradovi (više od 35.000 stanovnika) {ph("propis se provjerava")}',
    rok=f'Plan za 3 godine, izvješće svake godine {ph("propis se provjerava")}',
    cijena='',
    stat=None,
    notice=f'''<div class="notice notice--warn">{{{{I:WARN}}}}<div><p><b>Zakonska osnova se provjerava.</b> Stranica agencije navodi Zakon o energetskoj učinkovitosti iz 2014. Prema vijesti agencije od 6. 8. 2026. od 1. 1. 2026. na snazi je Zakon o energetskoj učinkovitosti (NN 155/25). Je li obveza akcijskog plana ostala ista, potvrđuje nositelj usluge. {ph("PROVJERITI — nositelj usluge")} Do potvrde stari zakon ne navodimo kao važeći.</p></div></div>''',
    sections=[
        ('osnova', 'Zakonska osnova', f'''<p>Prema postojećoj stranici agencije županije i veliki gradovi dužni su donijeti akcijski plan energetske učinkovitosti za <b>trogodišnje razdoblje</b> i <b>svake godine</b> izraditi godišnje izvješće o njegovoj provedbi. {ph("propis se provjerava prema NN 155/25")}</p>'''),
        ('dobivate', 'Što dobivate', '<ol class="mt-1"><li><b>Akcijski plan energetske učinkovitosti.</b> Donosi se za trogodišnje razdoblje. Sadrži analizu potrošnje energije u zgradarstvu, prometu i javnoj rasvjeti te planirane mjere energetske učinkovitosti.</li>'
         '<li class="mt-2"><b>Godišnje izvješće o provedbi.</b> Izrađuje se svake godine nakon što predstavničko tijelo usvoji plan. Sadrži podatke o provedenim projektima, poduzetim mjerama i ostvarenim uštedama.</li></ol>'),
        ('zasto', 'Zašto se isplati', '<p>Uz ispunjenu obvezu, plan pomaže u planiranju ulaganja u energetske projekte. Godišnja izvješća uspostavljaju praćenje provedbe projekata i troškova energije, a time i smanjenje troškova.</p>'),
        ('koraci', 'Kako teče i što pripremiti', how_flows('Koraci, trajanje i podaci koje grad ili županija dostavlja nisu objavljeni.')),
        ('reference', 'Za koga smo izradili plan i izvješća', refs([
            ('Županije', 'Koprivničko-križevačka, Brodsko-posavska, Dubrovačko-neretvanska, Ličko-senjska, Varaždinska'),
            ('Gradovi', 'Osijek, Split, Šibenik, Varaždin')],
            'Akcijski planovi i godišnja izvješća prema stranici agencije (stanje 17. 12. 2026.). Popis nije potpun.')),
        ('pitanja', 'Česta pitanja', faq([('Na koliko se godina donosi akcijski plan?', f'Na tri godine. O provedbi se svake godine izrađuje godišnje izvješće. {ph("PROVJERITI prema NN 155/25")}')])),
    ],
    povezano=['<a href="{{U:isge}}">Upravljanje i održavanje ISGE-a</a> · podaci o potrošnji koriste se u godišnjem izvješću',
              '<a href="{{U:secap}}">SECAP</a> · gradovi koji imaju oba dokumenta',
              f'<a href="publika-gradovi-i-opcine.html#obveze">Što grad ili općina mora po zakonu</a> · red „Akcijski plan EnU” ima oznaku {ph("propis se provjerava")}'],
    check_days='90 dana (do razjašnjenja propisa)',
))

# ---------------------------------------------------------------- ISGE
S.append(dict(
    slug='isge', short='ISGE', group='01 Nabava i potrošnja energije', title='Upravljanje i održavanje Informacijskog sustava za gospodarenje energijom (ISGE)',
    desc='Vodimo ISGE umjesto vas: unos i provjeru podataka, mjerna mjesta i godišnje izvješće. Zakon traži unos potrošnje najmanje jednom mjesečno.',
    lead='Vodimo ISGE umjesto vas: unos i provjeru podataka, mjerna mjesta i godišnje izvješće. Zakon traži unos potrošnje najmanje jednom mjesečno.',
    za='Gradovi, općine i županije te njihovi proračunski i izvanproračunski korisnici: škole, vrtići, domovi, ustanove u kulturi i sportu',
    rok='Unos potrošnje: najmanje jednom mjesečno (NN 155/25)',
    cijena='',
    stat=None,
    sections=[
        ('sto', 'Što je ISGE', '<p>ISGE je nacionalni informacijski sustav za praćenje potrošnje energije i vode u javnim zgradama. Daje pregled potrošnje i troškova po objektima, u grafikonima i tablicama.</p>'),
        ('obveze', 'Zakonska osnova i obveze', f'''<p>Izvor obveza je Zakon o energetskoj učinkovitosti (NN 155/25), na snazi od 1. 1. 2026. Zamijenio je zakon iz 2014.</p>
<table class="table table--stack mt-4">
<caption class="meta">Izvor: vijest agencije „ISGE obveza za gradove i općine”, 6. 8. 2026. Zadnja provjera: {DATUM}</caption>
<thead><tr><th scope="col">Obveza</th><th scope="col">Učestalost ili prag</th></tr></thead>
<tbody>
<tr><th scope="row" data-l="Obveza">Unos potrošnje energije i vode u zgradama i građevinama</th><td data-l="Učestalost">najmanje <b>jednom mjesečno</b></td></tr>
<tr><th scope="row" data-l="Obveza">Unos potrošnje energije u vozilima i ažuriranje podataka o zgradama</th><td data-l="Učestalost">najmanje <b>jednom godišnje</b></td></tr>
<tr><th scope="row" data-l="Obveza">Analiza potrošnje kroz ISGE</th><td data-l="Učestalost">jednom godišnje</td></tr>
<tr><th scope="row" data-l="Obveza">Odluka o imenovanju osobe odgovorne za sustavno gospodarenje energijom</th><td data-l="Učestalost">jednom, uz ažuriranje</td></tr>
<tr><th scope="row" data-l="Obveza">Zahtjev distributerima, operatorima i isporučiteljima vodnih usluga za izravnu dostavu podataka u ISGE (oni to rade besplatno, do 15. u mjesecu za prethodni mjesec)</th><td data-l="Učestalost">za sve umrežene energente</td></tr>
<tr><th scope="row" data-l="Obveza">Daljinsko očitanje i povezivanje s ISGE-om</th><td data-l="Učestalost">mjerna mjesta s godišnjim troškom energije i vode od <b>100.000 eura</b> ili više</td></tr>
<tr><th scope="row" data-l="Obveza">Smanjenje krajnje potrošnje energije</th><td data-l="Učestalost">najmanje <b>1,9 % godišnje</b> u odnosu na osnovnu vrijednost za 2021.; trajektoriju za svako javno tijelo utvrđuje APN i objavljuje je kroz ISGE</td></tr>
</tbody></table>
<ul class="checks mt-4">
<li>{{{{I:INFO}}}}<span>Za točnost podataka odgovara javno tijelo.</span></li>
<li>{{{{I:INFO}}}}<span>Ako posao dobije postojeći zaposlenik uz redovne poslove, poslodavac mu mora osigurati naknadu plaće za najmanje četiri sata tjedno. Posao se može ugovoriti i s vanjskim stručnjakom.</span></li>
<li>{{{{I:INFO}}}}<span>ISGE je izvor podataka za registar zgrada javnih tijela većih od 250 m² i za planiranje godišnje obnove 3 % površine zgrada.</span></li></ul>
<p class="mt-4">{ph("PROVJERITI — nositelj usluge: stranica agencije navodi i Pravilnik o sustavnom gospodarenju energijom u javnom sektoru; vrijedi li uz NN 155/25 ili je donesen novi")}</p>'''),
        ('dobivate', 'Što dobivate', checks(['Provjeru i reviziju obračunskih mjernih mjesta svih objekata, kako bi opskrbljivači račune unosili automatski.',
                                             'Mapiranje mjernih mjesta i usklađivanje s računima za energente i vodu.', 'Unos novih i ispravak postojećih mjernih mjesta u ISGE-u.',
                                             'Provjeru potpunosti i točnosti mjesečnih podataka o potrošnji te općih i tehničkih podataka o zgradama.',
                                             'Godišnje izvješće o potrošnji energenata i vode i njegovu dostavu Agenciji za pravni promet i posredovanje nekretninama (APN).',
                                             'Obavijest o mjernim mjestima s većom potrošnjom, za ugradnju daljinskog očitanja i povezivanje s ISGE-om.']) +
         '<p class="mt-4"><b>Usputna korist.</b> Kad se ISGE vodi uredno i na vrijeme, više nisu potrebne kartice potrošnje od operatora distribucijskog sustava. Priprema dokumentacije za javnu nabavu energenata je brža i jeftinija.</p>'),
        ('koraci', 'Kako teče i što pripremiti', how_flows('Iz popisa usluge proizlazi da prvo ide revizija i mapiranje mjernih mjesta, a zatim redovito vođenje i godišnje izvješće. Trajanje i podaci koje grad dostavlja nisu objavljeni.')),
        ('reference', 'Za koga vodimo ISGE', refs([
            ('Gradovi', 'Koprivnica, Varaždin, Virovitica, Split, Osijek, Beli Manastir, Novalja, Bakar'),
            ('Županije', 'Varaždinska, Dubrovačko-neretvanska, Ličko-senjska'),
            ('Općine', 'Koprivnički Ivanec, Končanica, Veliko Trgovišće, Koprivnički Bregi')],
            'Vodimo ISGE za ove naručitelje (stanje stranice agencije, 17. 12. 2026.). Popis nije potpun: agencija navodi i nekoliko drugih općina.')),
        ('pitanja', 'Česta pitanja', faq([
            ('Je li ISGE obvezan i koliko često treba unositi podatke?', 'Da. Zakon o energetskoj učinkovitosti (NN 155/25) to propisuje za sva javna tijela. Potrošnja u zgradama unosi se najmanje jednom mjesečno. Podaci o vozilima i zgradama unose se najmanje jednom godišnje.'),
            ('Tko u gradu unosi podatke?', 'Osoba odgovorna za sustavno gospodarenje energijom, koju javno tijelo imenuje odlukom. Za točnost podataka odgovara javno tijelo. Posao se može ugovoriti i s vanjskim stručnjakom.'),
            ('Što grad mora ostvariti osim unosa podataka?', 'Dvije stvari. Na mjernim mjestima s godišnjim troškom od 100.000 eura ili više mora ugraditi daljinsko očitanje i povezati ga s ISGE-om. Krajnju potrošnju energije mora smanjivati za najmanje 1,9 % godišnje u odnosu na 2021.')])),
    ],
    povezano=['<a href="usluga-ojn.html">Objedinjena javna nabava struje i plina</a> · uredan ISGE ubrzava pripremu dokumentacije za nabavu',
              '<a href="{{U:akcijski-plan-energetske-ucinkovitosti}}">Akcijski plan energetske učinkovitosti</a> · godišnja izvješća koriste podatke iz ISGE-a',
              f'Vodič „ISGE obveza za gradove i općine” {ph("vodič: u pripremi")}'],
))

# ---------------------------------------------------------------- Klimatsko potvrđivanje
KP_GRUPE = [
    ('Zgradarstvo', ['Kompleks Gradski bazeni Varaždin', 'Energetska obnova zgrade HNK Varaždin', 'Energetska obnova zgrade udruga, Graberje 33, Varaždin', 'Bazeni, sportsko-turistički centar Virovitica',
                     'Rekonstrukcija zgrade bazena i izgradnja vanjskih bazena i ulazne zgrade, Grad Koprivnica', 'Rekonstrukcija poslovne građevine, centar kreativnih i kulturnih industrija, Grad Varaždin',
                     'Izgradnja zgrade DVD-a Okrugljača, Općina Špišić Bukovica', 'Glazbena škola Jan Vlašimsky, Virovitica (izgradnja)', 'Interpretacijski centar klapskog pjevanja, Općina Sveti Filip i Jakov (rekonstrukcija)',
                     'Kazalište Virovitica (rekonstrukcija)', 'Gradska knjižnica i čitaonica Virovitica (rekonstrukcija)', 'Kuća Malančec, Koprivnica (rekonstrukcija)', 'Dvorana za tenis s pratećim sadržajima, Grad Varaždin',
                     'Turističko informativni centar, prezentacijski centar, Grad Varaždin (rekonstrukcija)', 'Znanstveno inovacijski park Koprivnica (ITU mehanizam urbanog područja Grada Koprivnice)', 'Posjetiteljski centar, Općina Martijanec',
                     'Poduzetnički inkubator Glina (Sisačko-moslavačka županija)', 'Poduzetnički inkubatori Sisak 1, 2 i 3 (Sisačko-moslavačka županija), tri projekta', 'Sportsko-rekreacijska zona, Grad Opuzen',
                     'III. i VII. osnovna škola Varaždin (rekonstrukcija i dogradnja), dva projekta']),
    ('Prometna infrastruktura', ['Biciklistička staza Đakovo – jezero Jošava', 'Javni prijevoz na urbanom području Grada Koprivnice', 'Kamp Cerine, Grad Koprivnica', 'Parkiralište i punionice za električne autobuse, Grad Varaždin', 'Punionice na području Grada Virovitice']),
    ('Zelena infrastruktura', ['Revitalizacija Strossmayerovog perivoja u Đakovu']),
    ('Privatni sektor', ['Hotel 4*, rekonstrukcija (AMALIA UGOSTITELJSTVO d.o.o.)', 'Poslovno-stambena i društvena građevina, rekonstrukcija (BEN d.o.o.)', 'Eko biljna farma i hotel (MARA1 d.o.o.)',
                         'Hotel Jezerčica, rekonstrukcija i dogradnja (Međunarodna agencija za razvoj d.o.o.)', 'Hotelski kompleks Minerva, zeleno-digitalna transformacija (Specijalna bolnica za medicinsku rehabilitaciju Varaždinske Toplice)']),
]


def kp_refs():
    out = ''
    for name, items in KP_GRUPE:
        extra = f'<p class="mt-3">{ph("PROVJERITI: dopuštenje naručitelja za navođenje imena tvrtki")}</p>' if name == 'Privatni sektor' else ''
        out += f'<details><summary>{name} <span class="meta">{len(items)}</span></summary><div class="faq__a"><ul>' + ''.join(f'<li>{x}</li>' for x in items) + f'</ul>{extra}</div></details>'
    return ('<p>Na stranici agencije imenovan je dio projekata („neki od njih”). Popis nije potpun, a ukupan broj dokumenata je u traci brojke gore.</p>'
            f'<div class="faq mt-4">{out}</div>'
            f'<p class="mt-4">Godina, status projekta (prijavljen, financiran) i dopuštenje naručitelja za navođenje: {ph("PROVJERITI — u pripremi")}</p>'
            '<p class="mt-3"><a class="tlink" href="reference.html?usluga=klimatsko-potvrdivanje">Reference klimatskog potvrđivanja po županijama {{I:ARR}}</a></p>')


S.append(dict(
    slug='klimatsko-potvrdivanje', short='Klimatsko potvrđivanje', group='03 Priprema projekata', title='Klimatsko potvrđivanje: procjena otpornosti na klimatske promjene',
    desc='Izrađujemo procjenu otpornosti na klimatske promjene za projekte financirane iz EU fondova. Izradili smo više od 50 takvih dokumenata.',
    lead='Procjena otpornosti na klimatske promjene za projekte financirane iz EU fondova 2021. – 2027. Radimo je za javne i privatne investitore.',
    za='Svaki javni ili privatni investitor koji infrastrukturni projekt prijavljuje na EU fondove 2021. – 2027.: gradovi i općine, županije, javne ustanove i poduzeća',
    rok='Nema jednog roka: dokument se prilaže prijavi. Krenite što ranije, u fazi projektiranja',
    cijena='',
    stat=('50+', 'dokumenata klimatskog potvrđivanja'),
    sections=[
        ('sto', 'Što je klimatsko potvrđivanje', '''<p>Klimatsko potvrđivanje je strukturirani postupak. Utvrđuje koliko je projekt izložen klimatskim rizicima, poput toplinskih valova, poplava, suša, požara i porasta razine mora, i predlaže mjere za njihovo ublažavanje.</p>
<p class="mt-3">Procjena odgovara na dva pitanja:</p>''' + checks(['<b>Ublažavanje.</b> Koliko projekt opterećuje klimu? Gledaju se emisije stakleničkih plinova tijekom gradnje i korištenja.',
                                                                         '<b>Prilagodba.</b> Koliko je projekt otporan na klimu? Gleda se kako podnosi poplave, suše, vrućine i požare.'])),
        ('osnova', 'Zakonska i proceduralna osnova', checks(['Obveza je za <b>većinu infrastrukturnih projekata</b> financiranih iz EU fondova u razdoblju 2021. – 2027.', 'Izrađuje se prema <b>Tehničkim smjernicama Europske komisije (2021/C 373/01)</b>.',
                                                              'Dokazuje usklađenost s načelom <b>„ne nanosi bitnu štetu” (DNSH)</b>, Pariškim sporazumom i klimatskim ciljevima EU. Bez nje nema bespovratnih sredstava.',
                                                              'Vrijedi kad se projekt financira iz EFRR-a, Kohezijskog fonda, CEF-a, InvestEU-a ili Fonda za pravednu tranziciju.']) +
         '<p class="mt-4">Primjeri projekata: obnova škole, biciklistička staza, gradski bazen, hotel. Stručnjak prvo provjeri spada li vaš projekt pod obvezu.</p>'),
        ('dobivate', 'Što dobivate', checks(['Procjenu za <b>ublažavanje</b> klimatskih promjena: smanjenje utjecaja infrastrukture na klimu kroz manje emisije tijekom izgradnje i korištenja.',
                                             'Procjenu za <b>prilagodbu</b> klimatskim promjenama: identifikaciju rizika i mjere za veću otpornost infrastrukture na ekstremne vremenske uvjete.',
                                             'Dokument izrađen pojedinačno, prilagođen projektu i natječajnoj dokumentaciji te usklađen sa strategijama i planovima na međunarodnoj, nacionalnoj i lokalnoj razini.']) +
         '<p class="mt-4">Ako projekt ima više namjena, svaka komponenta se procjenjuje zasebno. Radi multidisciplinarni tim stručnjaka za zaštitu okoliša, građevinu, elektrotehniku i strojarstvo, s iskustvom u EU fondovima.</p>'),
        ('zasto', 'Zašto je važno', checks(['Zakonska i proceduralna obveza za većinu infrastrukturnih projekata s EU sredstvima.', 'Dokaz usklađenosti s DNSH.', 'Manji rizik od klimatskih šteta i troškova.',
                                            'Kvalitetnija prijava i bolja ocjena kod tijela koja dodjeljuju sredstva.']) + '<p class="mt-4"><b>Što ako procjenu ne priložite?</b> Prijava riskira negativnu ocjenu ili odbijanje, jer bez nje ne možete dokazati usklađenost s načelom DNSH.</p>'),
        ('koraci', 'Kako teče i što pripremiti', how_flows('Stručnjak prvo provjeri spada li projekt pod obvezu. Koraci, trajanje i dokumentacija koju investitor dostavlja (na primjer projekt, lokacija, troškovnik) nisu objavljeni.')),
        ('reference', 'Za koje projekte smo izradili procjenu', kp_refs()),
        ('pitanja', 'Česta pitanja', faq([
            ('Je li procjena obvezna za svaki projekt?', 'Nije za baš svaki, ali jest za veliku većinu projekata financiranih iz EU fondova 2021. – 2027. Ako niste sigurni, stručnjak to prvo provjeri.'),
            ('Što ako procjenu ne priložim?', 'Prijava riskira negativnu ocjenu ili odbijanje, jer bez nje ne možete dokazati usklađenost s načelom DNSH.'),
            ('Kada krenuti?', 'Što ranije, idealno u fazi projektiranja.'),
            ('Koja je razlika između ublažavanja i prilagodbe?', 'Ublažavanje gleda kako projekt utječe na klimu (emisije). Prilagodba gleda kako klima utječe na projekt (otpornost).')])),
    ],
    povezano=['<a href="publika-poduzeca.html">Za poduzeća</a> · klimatsko potvrđivanje za privatne investitore',
              '<a href="{{U:secap}}">SECAP</a> · plan iz kojeg proizlaze projekti za EU fondove',
              '<a href="{{U:strategija-zelene-urbane-obnove}}">Strategija zelene urbane obnove</a> · projekti iz strategije koji idu na EU fondove'],
    tko_opts=True,
))

# ---------------------------------------------------------------- Strategija ZUO
S.append(dict(
    slug='strategija-zelene-urbane-obnove', short='Zelena urbana obnova', group='03 Priprema projekata', title='Strategija zelene urbane obnove',
    desc='Izrađujemo strategiju zelene urbane obnove: plan za 5 do 10 godina za zelenu infrastrukturu, otpornost na klimu i bolje korištenje prostora.',
    lead='Izrađujemo strategiju zelene urbane obnove: plan za 5 do 10 godina za zelenu infrastrukturu, otpornost na klimu i bolje korištenje prostora.',
    za='Gradovi i općine koji žele planski uređivati javni prostor, smanjiti klimatske rizike i pripremiti projekte za nacionalne i EU fondove',
    rok=f'{ph("PROVJERITI — nositelj usluge: je li strategija obveza ili preduvjet za poziv")}',
    cijena='',
    stat=None,
    sections=[
        ('sto', 'Što je strategija', '''<p>Strateški dokument srednjoročne vizije, za <b>5 do 10 godina</b>. Pokazuje prostorne potencijale, razvojne potrebe i klimatske rizike. Određuje smjer razvoja zelene infrastrukture i daje konkretne mjere za održivo uređenje prostora.</p>
<p class="mt-3">Služi za planiranje projekata koji:</p>''' + checks(['unapređuju javne površine', 'smanjuju urbane toplinske otoke', 'potiču održivu mobilnost', 'razvijaju kružno gospodarenje prostorom i zgradama'])),
        ('osnova', 'Zakonska osnova i rokovi', f'<p>Stranica agencije ne navodi propis, program ni poziv koji traži strategiju. {ph("PROVJERITI — nositelj usluge: je li strategija obveza ili preduvjet za određeni poziv; do potvrde se ne upisuje")}</p>'),
        ('dobivate', 'Što dobivate', f'''<p>Izradu strategije zelene urbane obnove. {ph("PROVJERITI: sadržaj dokumenta i isporuke (analiza stanja, karte, mjere, uključivanje dionika)")}</p>
<p class="mt-3">Strategija obuhvaća klimatske rizike (toplinski otoci, poplave, ekstremni vremenski uvjeti), zapuštene prostore i neiskorištene zgrade te mjere za zelene površine i mobilnost.</p>'''),
        ('zasto', 'Zašto se isplati', '<ol><li><b>Plan umjesto pojedinačnih zahvata.</b> Prostor se razvija usklađeno i prema potrebama zajednice.</li>'
         '<li class="mt-2"><b>Otpornost.</b> Prepoznaje toplinske otoke i rizik od poplava i određuje mjere zaštite.</li>'
         '<li class="mt-2"><b>Kvaliteta života.</b> Više zelenih površina, uređeniji javni prostor i održiva mobilnost.</li>'
         '<li class="mt-2"><b>Resursi.</b> Zapušteni prostori i neiskorištene zgrade postaju javni resursi.</li>'
         '<li class="mt-2"><b>Fondovi.</b> Jasni prioriteti i spremna dokumentacija povećavaju šansu za financiranje.</li>'
         '<li class="mt-2"><b>Dionici.</b> Povezuje službe, stručnjake i građane.</li>'
         '<li class="mt-2"><b>Temelj za 5 do 10 godina</b> urbanističkih, infrastrukturnih i klimatskih projekata.</li></ol>'),
        ('koraci', 'Kako teče i što pripremiti', how_flows('Koraci, trajanje i podaci koje naručitelj dostavlja nisu objavljeni.')),
    ],
    povezano=['<a href="{{U:klimatsko-potvrdivanje}}">Klimatsko potvrđivanje</a> · projekti iz strategije koji idu na EU fondove', '<a href="{{U:secap}}">SECAP</a> · plan za gradove i općine potpisnike Sporazuma gradonačelnika'],
    nema_ref='Reference: stranica agencije nema popis. Blok „Reference” se ne prikazuje dok nositelj usluge ne potvrdi izrađene strategije i smiju li se naručitelji navesti.',
))


# ------------------------------------------------------------------------------------------------ render
def render(s):
    sl = s['slug']
    key = 'ap-enu' if sl == 'akcijski-plan-energetske-ucinkovitosti' else ('strategija-zuo' if sl == 'strategija-zelene-urbane-obnove' else sl)
    secs = list(s['sections'])
    secs.append(('povezano', 'Povezano', related(s['povezano'])))
    toc = ''.join(f'<li><a href="#{i}">{t}</a></li>' for i, t, _ in secs) + '<li><a href="#iskaz">Zatražite ponudu</a></li>'
    body = ''
    for n, (i, t, h) in enumerate(secs, 1):
        body += f'\n      <section class="block" id="{i}" aria-labelledby="{i}-h">\n        <h2 id="{i}-h"><span class="n">{n:02d}</span>{t}</h2>\n        {h}\n      </section>\n'
    stat = ''
    if s.get('stat'):
        v, l = s['stat']
        extra = ''
        if sl == 'secap':
            extra = ''
        stat = (f'''    <div class="layout-aside__main stat page-stat">
      <span class="stat__v num">{v}</span>
      <span class="stat__l">{l}</span>
      <span class="stat__src meta">Stanje: prosinac 2026. · <a href="o-agenciji.html#brojke">što brojimo i izvor</a></span>
    </div>
''')
    cijena = f'<br>{s["cijena"]}' if s.get('cijena') else ''
    opts = ''.join(f'<option value="{v}"{" selected" if v == key else ""}>{t}</option>' for v, t in OPTIONS)
    tko = ('<label class="choice"><input type="radio" name="tko" value="jls" checked><span>Grad ili općina</span></label>'
           '<label class="choice"><input type="radio" name="tko" value="zup"><span>Županija</span></label>'
           '<label class="choice"><input type="radio" name="tko" value="ust"><span>Javna ustanova</span></label>')
    if sl == 'klimatsko-potvrdivanje':
        tko += '<label class="choice"><input type="radio" name="tko" value="pod"><span>Poduzeće</span></label>'
    tko += '<label class="choice"><input type="radio" name="tko" value="dr"><span>Drugo</span></label>'
    notice = s.get('notice', '')
    if notice:
        notice = f'\n      <div>{notice}</div>\n'
    nema = f'\n      <p class="meta">{s["nema_ref"]}</p>' if s.get('nema_ref') else ''
    html = f'''<!DOCTYPE html>
<html lang="hr">
<head>
{{{{HEAD|{s["title"]} · REA Sjever|{s["desc"]}}}}}
</head>
<body>
{{{{HEADER}}}}
<main id="sadrzaj">
  <nav class="crumbs wrap" aria-label="Putanja">
    <ol>
      <li><a href="naslovnica.html">Naslovnica</a></li>
      <li class="crumbs__parent"><a href="usluge.html">Usluge</a></li>
      <li><span aria-current="page">{s["short"]}</span></li>
    </ol>
  </nav>

  <!-- T3 · Usluga: {s["short"]} (I1-A3b). Generirano iz gen_usluge.py; izvor teksta: 02_strategija/sadrzaj/usluga-*.md. -->
  <div class="wrap layout-aside">
    <header class="page-head layout-aside__main">
      <p class="eyebrow">Usluga · {s["group"]}</p>
      <h1>{s["title"]}</h1>
      <p class="lead">{s["lead"]}</p>
    </header>

    <aside class="layout-aside__side keybox keybox--sticky" aria-labelledby="key-h">
      <h2 id="key-h">Ukratko</h2>
      <dl>
        <div><dt>Za koga</dt><dd>{s["za"]}</dd></div>
        <div><dt>Model plaćanja</dt><dd><span class="pay pay--paid">{{{{I:EUR}}}}Po ponudi</span>{cijena}</dd></div>
        <div><dt>Rok ili obveza</dt><dd>{s["rok"]}</dd></div>
        <div><dt>Trajanje</dt><dd>{ph("u pripremi")}</dd></div>
      </dl>
      <a class="btn" href="#iskaz">Zatražite ponudu {{{{I:ARR}}}}</a>
      <p class="keybox__alt">ili nazovite <a href="tel:+38548289245">048 289 245</a></p>
    </aside>

{stat}    <div class="layout-aside__main">{notice}
      <nav class="toc" aria-labelledby="toc-h">
        <h2 id="toc-h">Na ovoj stranici</h2>
        <ol>{toc}</ol>
      </nav>
{body}{nema}
      <p class="checked meta">Zadnja provjera sadržaja: {DATUM} · Izvor: stranica agencije rea-sjever.hr i brošura REA Sjever · Sljedeća provjera: za {s.get("check_days", "180 dana")} · Sadržaj potvrđuje nositelj usluge. <a href="kontakt.html?usluga=drugo#upit">Prijavite grešku na stranici</a></p>
    </div>
  </div>

  <section class="band cta-band" aria-labelledby="cta-h">
    <div class="wrap cta-band__grid">
      <div>
        <h2 id="cta-h">Recite nam što <em>vaš grad ili općina planira.</em></h2>
        <p>Pošaljite upit za ponudu. Upit usmjeravamo osobi koja vodi ovu uslugu.</p>
      </div>
      <div>
        <a class="btn btn--on-dark" href="#iskaz">Zatražite ponudu {{{{I:ARR}}}}</a>
        <p class="channels"><a href="tel:+38548289245">048 289 245</a></p>
      </div>
    </div>
  </section>

  <section class="section" id="iskaz" aria-labelledby="form-h">
    <div class="wrap form-grid">
      <div>
        <h2 id="form-h">Zatražite ponudu: {s["short"]}</h2>
        <p class="mt-3 lead">Javit ćemo vam se s prijedlogom koraka i ponudom. Sva polja su obvezna osim ako piše drugačije.</p>
        <form class="mt-6" action="#" method="post" novalidate data-validate>
          <div class="error-summary" tabindex="-1" role="alert" aria-labelledby="es-h" hidden>
            <h3 id="es-h">Provjerite označena polja</h3>
            <ul></ul>
          </div>
          <div class="field"><label for="i-usluga">Usluga</label>
            <select class="select" id="i-usluga" name="usluga">{opts}</select></div>
          <fieldset class="field"><legend>Za koga šaljete upit?</legend>
            <div class="choices">{tko}</div></fieldset>
          <div class="field"><label for="i-naziv">Naziv grada, općine, ustanove ili poduzeća</label>
            <p class="error-msg" id="i-naziv-e" hidden>{{{{I:ERR}}}}Upišite naziv grada, općine, ustanove ili poduzeća</p>
            <input class="input" id="i-naziv" name="naziv" type="text" autocomplete="organization" aria-describedby="i-naziv-e" data-err="Upišite naziv grada, općine, ustanove ili poduzeća"></div>
          <div class="field"><label for="i-opis">Što planirate? <span class="field__opt">(neobavezno)</span></label>
            <textarea class="textarea" id="i-opis" name="opis" rows="3"></textarea></div>
          <div class="field"><label for="i-ime">Ime i prezime</label>
            <p class="error-msg" id="i-ime-e" hidden>{{{{I:ERR}}}}Upišite ime i prezime</p>
            <input class="input" id="i-ime" name="ime" type="text" autocomplete="name" aria-describedby="i-ime-e" data-err="Upišite ime i prezime"></div>
          <div class="field"><label for="i-mail">E-pošta</label>
            <p class="error-msg" id="i-mail-e" hidden>{{{{I:ERR}}}}Upišite e-poštu u obliku ime@primjer.hr</p>
            <input class="input" id="i-mail" name="email" type="email" autocomplete="email" aria-describedby="i-mail-e" data-err="Upišite e-poštu u obliku ime@primjer.hr"></div>
          <div class="field"><label for="i-tel">Telefon <span class="field__opt">(neobavezno)</span></label>
            <input class="input input--s" id="i-tel" name="tel" type="tel" autocomplete="tel"></div>
          <p class="form-privacy">Podatke koristimo samo za odgovor na ovaj upit. <a href="{{{{L:gdpr}}}}">Kako obrađujemo osobne podatke</a></p>
          <button class="btn" type="submit">Pošaljite upit za ponudu</button>
        </form>
        <div class="confirm" tabindex="-1" hidden>
          <h3>{{{{I:OK}}}}Upit je poslan</h3>
          <p>Hvala. Upit smo proslijedili osobi koja vodi uslugu. Javit ćemo vam se e-poštom {ph("rok odgovora u pripremi")}.</p>
        </div>
      </div>
      <aside class="form-aside" aria-labelledby="alt-h">
        <h3 id="alt-h">Radije telefonom ili e-poštom?</h3>
        <dl>
          <dt>Telefon</dt><dd><a href="tel:+38548289245">048 289 245</a></dd>
          <dt>E-pošta</dt><dd><a href="mailto:info@rea-sjever.hr">info@rea-sjever.hr</a></dd>
          <dt>Radno vrijeme</dt><dd>{ph("u pripremi")}</dd>
        </dl>
        <p class="mt-4 small muted">Upit prosljeđujemo osobi koja vodi uslugu. <a href="tim.html">Tko vodi koju uslugu</a></p>
      </aside>
    </div>
  </section>
</main>
{{{{FOOTER}}}}
<script src="{{{{DS}}}}komponente.js" defer></script>
</body>
</html>
'''
    return html


if __name__ == '__main__':
    for s in S:
        fn = os.path.join(D, f'usluga-{s["slug"]}.tpl.html')
        open(fn, 'w', encoding='utf-8').write(render(s))
        print(os.path.basename(fn))
