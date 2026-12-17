"""predlosci/index.html: pregled svih predložaka za naručitelja (poziva ga build_sve.py).
Samostalna stranica prototipa (ne dio stranice): vlastito jednostavno zaglavlje, ista CSS i tokeni."""
import os, re, sys
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, D)
import build as B  # noqa: E402

DS = '../design-system/'
G = [
 ('Naslovnica i stranice po publici', [
  ('T1', 'naslovnica.html', 'Naslovnica', 'Za koga radimo, što trebate riješiti, aktualno, usluge u 4 grupe, karta suradnje, alati, projekti, novosti, kontakt.'),
  ('T2', 'publika-gradovi-i-opcine.html', 'Gradovi i općine', 'Zadaci općine, što općina mora po zakonu, usluge, reference, kontakt.'),
  ('T2', 'publika-javne-ustanove.html', 'Javne ustanove', 'Zadaci ustanove, rokovi, kako se ustanova uključuje u nabavu, česta pitanja.'),
  ('T2', 'publika-gradani.html', 'Građani', 'Jednostavan jezik; „Gdje živite?”, status poziva, kako do besplatnog savjeta.')]),
 ('Usluge, vodiči i dokazi', [
  ('T3', 'usluga-ojn.html', 'Usluga (primjer: objedinjena javna nabava)', 'Ukratko s jednim glavnim gumbom, koraci s „tko radi”, rokovi, reference, česta pitanja, obrazac iskaza interesa.'),
  ('T9', 'vodic.html', 'Vodič', 'Kratki odgovor, za koga vrijedi, koraci, dokumenti, česte pogreške, izvori.'),
  ('T4', 'reference.html', 'Reference: popis', 'Filtar, brzi izbor po županijama, tablica s paginacijom.'),
  ('T5', 'referenca-secap-sredisnja-podravina.html', 'Studija slučaja (primjer: zajednički SECAP, 7 općina)', 'Polazište, napravljeno, rezultat, karta, uloga agencije.')]),
 ('Projekti i novosti', [
  ('T6', 'projekti.html', 'Projekti: popis', 'Filtar (status, uloga, program, tema), tablica sa statusom izračunatim iz datuma.'),
  ('T7', 'projekt.html', 'Projekt (primjer: REDESIGN)', 'Ostvareno i planirano strogo odvojeno; oznaka financiranja ovisi o izboru programa.'),
  ('T8', 'novosti.html', 'Novosti: popis', 'Filtar, kronološki popis, paginacija, za medije.'),
  ('T8', 'vijest.html', 'Vijest', 'Vijest bez slike kao normalan slučaj; povezano (projekt, usluga, publika).')]),
 ('Servisni i okvirni predlošci', [
  ('T10', 'dokumenti.html', 'Službeni dokumenti', 'Filtar, tablica s formatom i veličinom, pristup informacijama.'),
  ('T11', 'kontakt.html', 'Kontakt i obrazac', 'Kanali i uredi, brži putovi, obrazac s porukama o greškama i potvrdom.'),
  ('T12', 'alati.html', 'Alati: popis', 'Alati po korisniku, kako koristimo AI.'),
  ('T12', 'alat-pitai.html', 'Alat (primjer: PITAI)', 'Tehnički list, što radi i što ne radi, statični primjer razgovora, kako se uvodi.'),
  ('T13', 'javni-pozivi.html', 'Status javnih poziva', 'Značenje statusa, filtar publike, pozivi grupirani po statusu.'),
  ('T14', 'pretraga.html', 'Pretraga: rezultati', 'Rezultati po vrsti, isticanje pojma, sinonimi.'),
  ('T14', 'pretraga-prazno.html', 'Pretraga: bez rezultata', 'Savjeti, prečaci prema publici, kontakt.'),
  ('T15', '404.html', 'Stranica nije pronađena', 'Poruka, pretraga, prečaci, kontakt.'),
  ('T16', 'en-naslovnica.html', 'Naslovnica na engleskom', 'Za partnere; vlastito EN zaglavlje i podnožje, bez miješanja jezika.'),
  ('T17', 'izjava-o-pristupacnosti.html', 'Izjava o pristupačnosti', 'Struktura prema zakonu; podaci koje agencija mora potvrditi označeni su.')]),
 ('Usluge i građani: sadržaj iz 02_strategija/sadrzaj/ (I1-A3b)', [
  ('T3', 'usluga-secap.html', 'Usluga: SECAP', 'Drugi primjer usluge: rokovi prema Sporazumu gradonačelnika, što dobivate, reference, brojka 23.'),
  ('T3', 'usluga-plan-rasvjete.html', 'Usluga: plan rasvjete', 'Zakonska osnova (NN 14/19), dva dokumenta, reference; rok označen kao provjera.'),
  ('T3', 'usluga-akcijski-plan-energetske-ucinkovitosti.html', 'Usluga: akcijski plan EnU', 'Upozorenje: zakonska osnova se provjerava (NN 155/25).'),
  ('T3', 'usluga-isge.html', 'Usluga: ISGE', 'Tablica obveza iz NN 155/25, što dobivate, česta pitanja.'),
  ('T3', 'usluga-klimatsko-potvrdivanje.html', 'Usluga: klimatsko potvrđivanje', 'Treći primjer usluge: javni i privatni investitori, reference po sektoru, brojka 50+.'),
  ('T3', 'usluga-strategija-zelene-urbane-obnove.html', 'Usluga: strategija zelene urbane obnove', 'Bez bloka Reference i zakonske osnove dok ih nositelj ne potvrdi.'),
  ('T3b', 'savjetovanje.html', 'Besplatno savjetovanje i tok „Zakažite savjetovanje”', 'Tko ima pravo, teme, četiri koraka, obrazac s temom i mjestom (?tema=, ?grad=).'),
  ('T9', 'vodic-visestambene.html', 'Vodič: obnova višestambene zgrade', 'Status financiranja (zatvoreno, najavljeno), koraci, kako pomažemo, radionica.'),
  ('T18', 'dogadaj-radionica-visestambene.html', 'Događaj u stanju „održano” (radionica 16. 12. 2026.)', 'Bez prijave: materijali, poveznice na vodič i savjetovanje.'),
  ('T18', 'dogadaj-primjer-prijave-otvorene.html', 'Događaj u stanju „prijave otvorene” (primjer, nije stvarni događaj)', 'Obrazac prijave s provjerom; označen kao primjer.')]),
 ('Iteracija 1: novi predlošci (struktura iz I1-A3a, sadržaj iz I1-A3b)', [
  ('T3a', 'usluge.html', 'Usluge: katalog', 'Sve usluge u 4 grupe + građani i poduzeća; filtar publike (radi i bez JS-a); upit uz svaku uslugu.'),
  ('T2', 'publika-poduzeca.html', 'Poduzeća', 'Klimatsko potvrđivanje kao potvrđena usluga; druge dvije usluge samo kao naziv s oznakom provjere (ADR-026).'),
  ('T13a', 'javni-poziv-enu-5-26.html', 'Javni poziv: detalj (primjer: EnU-5/26)', 'Kratki odgovor, status i rok, tko se može prijaviti, koraci s „tko radi”, savjetovanje, izvori.'),
  ('T19', 'tim.html', 'Tim i stručnost', 'Tko vodi koju uslugu, ljudi bez fotografija: imena, uloge i kontakti, grupirani po području rada.'),
  ('T20', 'za-medije.html', 'Za medije', 'Nikola Terzić na prvom ekranu, činjenice s datumom, logotipi za preuzimanje, priopćenja, teme i stručnjaci.'),
  ('T21', 'o-agenciji.html', 'O agenciji', 'Roditelj izbornika; brojke s definicijom, stanjem i izvorom (jedan izvor za cijelu stranicu).'),
  ('T16a', 'en-o-nama.html', 'About (EN)', 'Who we are, expertise, team, tools, contact for project cooperation.'),
  ('T16b', 'en-projekt.html', 'Project (EN, REDESIGN)', 'Isti zapis Projekt kao HR stranica; ostvareno i planirano odvojeno.')]),
]

def page():
    secs = ''
    n = 0
    for i, (title, rows) in enumerate(G):
        tr = ''
        for t, f, name, desc in rows:
            n += 1
            tr += (f'<tr><th scope="row" data-l="Predložak"><a href="{f}">{name}</a></th>'
                   f'<td data-l="Oznaka" class="num">{t}</td><td data-l="Sadržaj">{desc}</td></tr>')
        secs += (f'<section class="rgroup" aria-labelledby="g{i}"><h2 id="g{i}">{title} <span class="meta">{len(rows)}</span></h2>'
                 f'<table class="table table--stack idx"><caption class="vh">{title}</caption>'
                 f'<thead><tr><th scope="col">Predložak</th><th scope="col">Oznaka</th><th scope="col">Što pokazuje</th></tr></thead><tbody>{tr}</tbody></table></section>')
    head = B.head('Pregled predložaka · REA Sjever (prototip)', 'Pregled svih predložaka nove web stranice REA Sjever za naručitelja.', DS)
    head = head.replace('<meta charset="utf-8">', '<meta charset="utf-8">\n<meta name="robots" content="noindex">', 1)
    html = f'''<!DOCTYPE html>
<html lang="hr">
<head>
{head}
<style>@media (min-width: 760px) {{ .idx {{ table-layout: fixed; }} .idx th:nth-child(1) {{ width: 34%; }} .idx th:nth-child(2) {{ width: 8%; }} }}</style>
</head>
<body>
<a class="skip" href="#sadrzaj">Preskoči na sadržaj</a>
<header class="site-head"><div class="wrap head-row"><a class="logo" href="naslovnica.html"><img src="{DS}assets/logo-color.svg" width="196" height="70" alt="Regionalna energetska agencija Sjever, naslovnica prototipa"></a>
<p class="meta">Prototip · pregled predložaka · 17. 12. 2026.</p></div></header>
<main id="sadrzaj">
  <header class="wrap page-head">
    <p class="eyebrow">Nova web stranica REA Sjever · prototip</p>
    <h1>Pregled predložaka</h1>
    <p class="lead">{n} predložaka u jednom sustavu oblikovanja. Svi su statični HTML prototipi s uzorkom sadržaja; u produkcijskoj stranici sadržaj dolazi iz WordPressa.</p>
    <p class="mt-4">Što je dobro znati pri pregledu:</p>
    <ul class="checks mt-2">
      <li>{B.I['INFO']}<span><span class="ph">[u pripremi]</span> i <span class="ph">[PROVJERITI]</span> označavaju sadržaj koji agencija još mora potvrditi. Ništa od toga nije objavljeno.</span></li>
      <li>{B.I['INFO']}<span>Filtri, pretraga i obrazac pokazuju izgled i ponašanje, ali nisu povezani s bazom podataka ni s e-poštom.</span></li>
      <li>{B.I['INFO']}<span>Obavijest o kolačićima pokaže se uz <a href="naslovnica.html?kolacici">?kolacici</a> na adresi stranice.</span></li>
      <li>{B.I['INFO']}<span>Mali zaslon provjerite sužavanjem prozora na 390 px: izbornik, filtri i tablice se slažu za mobitel.</span></li>
    </ul>
    <p class="link-row mt-4"><a class="tlink" href="{DS}komponente.html">Komponente i stanja (design system) {B.I['ARR']}</a></p>
  </header>
  <div class="wrap">
{secs}
  </div>
</main>
<footer class="foot"><div class="wrap"><div class="foot__bottom"><p>© 2026. Regionalna energetska agencija Sjever · prototip, nije objavljen</p></div></div></footer>
</body>
</html>
'''
    open(os.path.join(B.OUT, 'index.html'), 'w', encoding='utf-8').write(B.finish(html))
    print('index.html', round(len(html.encode()) / 1024, 1), 'KB,', n, 'predložaka')

if __name__ == '__main__':
    page()
