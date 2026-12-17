---
agent: A3
zadatak: F3 sinteza, dio 1 — specifikacija za developera (A4)
faza: F3
status: gotovo (dio 1); predlošci iz dijela 2 dopisuju se u § 4
datum: 2026-12-17
model: opus
ulazi: [03_dizajn/BRIEF_F3_sinteza.md, 02_strategija/PROJEKTNI_ZADATAK_UX_UI.md, 02_strategija/informacijska-arhitektura.md, 02_strategija/sadrzajni-koncept.md, 02_strategija/korisnicke-putanje.md, 03_dizajn/smjerovi/S1|S2|S3, ulazi/interni-materijali/POTVRDENO_iz_materijala.md]
izlazi: [03_dizajn/design-system/*, 03_dizajn/predlosci/*, 03_dizajn/SPECIFIKACIJA.md]
---

# Specifikacija za razvoj · nova web stranica REA Sjever

Čita se uz `design-system/README.md` (pravila, kontrasti, katalog komponenti) i `design-system/komponente.html` (živi primjeri). Ovdje je ono što treba za izgradnju: mreža, blokovi CMS-a, ponašanje, pristupačnost po komponenti, proračun performansi i stanje predložaka.

Oznake: [Č] činjenica (izmjereno ili iz ulaza) · [R] preporuka · `[PROVJERITI]` nepotvrđeno.

## 1. Što je isporučeno u dijelu 1

| Datoteka | Što je | Stanje |
|---|---|---|
| `design-system/tokens.css` | svi tokeni | gotovo, v1.0 |
| `design-system/komponente.css` | 43 odjeljka komponenti | gotovo, v1.0 |
| `design-system/komponente.js` | ponašanje (progresivno poboljšanje) | gotovo, v1.0 |
| `design-system/komponente.html` | žive komponente sa svim stanjima | gotovo |
| `predlosci/naslovnica.html` | T1 | gotovo |
| `predlosci/usluga-ojn.html` | T3 + T11 (obrazac na stranici usluge) | gotovo |
| `predlosci/publika-gradovi-i-opcine.html` | T2 | gotovo |
| `predlosci/publika-gradani.html` | T2 Građani + sažetak T13 | gotovo |
| `predlosci/vodic.html` | T9 (sufinanciranje obnove obiteljske kuće) | gotovo, sadržaj djelomično `[u pripremi]` |
| `predlosci/_izvor/` | izvor predložaka, karta, skripte za snimke, axe i kontraste | — |
| `predlosci/snimke/` | 1440 i 390 px, stanja, `provjere.json`, `axe.json` | — |

Prototip je HTML/CSS bez CMS-a. Kod je referenca za izgled i ponašanje, ne produkcijski kod; A4 ga prenosi u odabranu platformu (WordPress blok-tema ili Astro, odluka K4). Sve komponente rade na obje: nijedna ne traži JS okvir.

## 2. Mreža i prijelomne točke

| Širina | Ponašanje |
|---|---|
| ≥ 1280 | sadržaj 1280 px u sredini; rubovi rastu |
| 1100–1279 | puni izbornik u dvije skupine (ZA KOGA · ŠTO NUDIMO), pomoćna traka vidljiva; zaglavlje ljepljivo (80 px) |
| 900–1099 | **mobilni izbornik** (Nazovite · Pretraga · Izbornik); pomoćna traka skrivena (stavke su u izborniku); zaglavlje nije ljepljivo; rasporedi još u stupcima |
| 760–899 | rasporedi u jedan stupac: „Ukratko” odmah ispod uvoda (puna širina), dijagram traka → koraci, karta: brojka i izbor JLS-a iznad karte, alati: primjer ispod popisa |
| 480–759 | tablice `.table--stack` se slažu u retke „oznaka: vrijednost”; krušne mrvice → „← roditelj”; zadaci u jednom stupcu |
| < 480 | razmak stupaca i rub 18 px; „Gdje živite?” jedan stupac |
| 320 | provjereno: bez bočnog pomicanja na svih 5 predložaka [Č `snimke/provjere.json`] |

Mreža: 12 stupaca, razmak 24 px (`--gutter`). Ne uvoditi druge širine sadržaja. Dugi tekst (vodič, stranica teksta) najviše 760 px.

## 3. Komponente → blokovi CMS-a

Načelo: urednik slaže stranicu od **blokova s poljima**, ne od slobodnog HTML-a. Izgled bloka je fiksan. Blokovi koji prikazuju podatke (brojke, pozive, rokove, reference, projekte, alate) **čitaju zapise sadržajnog modela** (`02_strategija/informacijska-arhitektura.md` § 6), ne tekst koji urednik prepisuje.

| Blok CMS-a | Komponenta (klasa) | Polja | Izvor podataka | Gdje |
|---|---|---|---|---|
| Uvod naslovnice | `.hero` | nadnaslov, H1 (2 dijela), uvod | stranica | T1 |
| Za koga radimo | `.audiences` | 3 publike × (naslov, poveznica, rečenica, 2–3 zadatka) | stranica | T1 |
| Što trebate riješiti? | `.finder` | oznaka, česti upiti (2–5 poveznica) | stranica + pretraga | T1, T14, T15 |
| Traka brojki | `.stat-band` (`.band`) | 4 × referenca na zapis Brojka | tip **Brojka** (samo „potvrđeno”) | T1, O agenciji |
| Brojka | `.stat` | referenca na Brojku | tip Brojka | T2, T3, T16 |
| Aktualno (rokovi) | `.deadlines` | filtar: publika, najviše N (naslovnica 3) | tipovi **Javni poziv**, **Događaj**, rok usluge | T1, T2 |
| Grupe usluga | `.svc` | — (automatski 4 grupe) | tip **Usluga** (polje grupa 01–04) | T1, T2, popis usluga |
| Popis zadataka | `.task-list` | 3–6 × (naslov, rečenica, poveznica) | stranica | T2 |
| Karta suradnje | `.map` | naslov, uvod | tip **Organizacija** (JLS: razred 0–3), geometrija iz datoteke | T1, Reference |
| Iz prakse | `.case` | referenca na studiju slučaja, istaknuta brojka | tip **Referenca** | T1, T2, T3 |
| Alati (tehnički list) | `.tool` | — | tip **Alat** (za koga, što radi, što ne radi, status, AI da/ne, poveznica) | T1, T2 Građani, T12 |
| Projekti (tablica) | `.table.proj` | najviše 3 | tip **Projekt** (uloga, zadnja aktivnost, ostvareni rezultati) | T1, T6 |
| Novosti | `.news` | 3 najnovije, filtar publika | tip **Vijest** | T1, T8 |
| Agencija ukratko | `.idcard` | — | globalne postavke + Brojka | T1, O agenciji, T16 |
| Kontakt | `.channels` `.offices` | naslov, uvod, CTA | globalne postavke (telefon, e-pošta, uredi, radno vrijeme) | svi |
| Uvod stranice | `.page-head` | nadnaslov, H1, uvod | stranica | T2–T17 |
| Ukratko | `.keybox` | — | tip **Usluga** (za koga, model plaćanja, trajanje, sljedeći rok, CTA) | T3; varijanta na T2 Građani i T9 |
| Na ovoj stranici | `.toc` / `.toc--side` | automatski iz H2 | stranica | T3, T9, T17 |
| Blok s brojem | `.block` | H2, tekst | stranica | T3 |
| Popis s kvačicama | `.checks` | stavke | stranica / Usluga | T3, T9 |
| Koraci | `.steps` | stavke: naslov, tekst, tko (vi / agencija / zajedno), trajanje | Usluga / Vodič (ponavljajuće polje) | T3, T9, T2 Građani |
| Dijagram traka | `.lanes` | iz istih koraka (tko → traka) | automatski | T3 (≥ 900 px) |
| Tablica rokova | `.table--stack` | — | Usluga (ponavljajuće: energent, postupak, rok, status, zadnja provjera) | T3 |
| Česta pitanja | `.faq` | pitanje, odgovor | stranica / Usluga | T3, T9 |
| Filtar + rezultati | `.filter` `.results-meta` `.table--stack` `.pager` | koja polja filtra | Referenca, Projekt, Dokument, Događaj, Vodič | T3, T4, T6, T8, T10 |
| Obrazac upita | `.field` … `.error-summary` `.confirm` | vrsta upita (prepopunjena usluga) | — (slanje e-poštom + spremanje) | T3, T11 |
| Gdje živite? | `.where` | — | fiksno (3 grada osnivača + drugo) | T2 Građani, T9 |
| Javni poziv | `.call` | — | tip **Javni poziv** | T2 Građani, T9, T13 |
| Obavijest | `.notice` | vrsta (info / upozorenje), tekst | stranica ili automatski | svi |
| Zadnja provjera | `.checked` | — | polja zapisa (zadnja provjera, vlasnik, sljedeća provjera) | T3, T9, T13 |
| CTA traka | `.cta-band` | naslov, tekst, CTA (ista radnja kao Ukratko) | Usluga | T3 |
| Kratki odgovor | `.answer` | 2–3 rečenice | Vodič | T9 |
| Oznaka EU financiranja | `.eu-label` | program, izjava | tip Projekt | T7 |

Globalno (ne urednik po stranici): zaglavlje, izbornik, panel Usluge (generira se iz tipa Usluga po grupama), podnožje, obavijest o kolačićima.

## 4. Predlošci: popis i stanje

Stanje 17. 12. 2026. (F3 integracija + I1-A3a + I1-A3b): **40 predložaka** (+ `index` i `komponente`); 22 iz F3, 9 iz I1-A3a (struktura, § 4b) i 9 novih iz I1-A3b (šest usluga, savjetovanje, vodič za višestambene zgrade, primjer stanja događaja; § 4c). Sadržaj iz `02_strategija/sadrzaj/` unesen je u predloške I1-A3a; što nije potvrđeno ostaje vidljivo označeno `[PROVJERITI]`. Sve gradi jedna skripta `predlosci/_izvor/build_sve.py` (prije toga `gen_usluge.py`), pregled za naručitelja je `predlosci/index.html`. Provjere (`snimke/provjere-sve.json`, `snimke/axe-sve.json`): axe 0 kršenja, jedan H1, bez ciljeva < 24 px, bez bočnog pomicanja na 320 px, bez JS grešaka, na 1440 i 390 px.

| # | Predložak | Stanje | Datoteka / napomena |
|---|---|---|---|
| T1 | Naslovnica | **gotov** | `predlosci/naslovnica.html` |
| T2 | Publika: Gradovi i općine | **gotov** | `publika-gradovi-i-opcine.html` |
| T2 | Publika: Javne ustanove | **gotov** | `publika-javne-ustanove.html` (model plaćanja i odgovori `[PROVJERITI]`) |
| T2 | Publika: Građani | **gotov** | `publika-gradani.html` (`body.plain`) |
| T3 | Usluga (primjer OJN) | **gotov** | `usluga-ojn.html` |
| T4 | Reference: popis | **gotov** | `reference.html` (godina `[u pripremi]`, filtar po godini onemogućen) |
| T5 | Studija slučaja | **gotov** | `referenca-secap-sredisnja-podravina.html` |
| T6 | Projekti: popis | **gotov** | `projekti.html` (status se računa iz datuma) |
| T7 | Projekt | **gotov** | `projekt.html` (REDESIGN; ostvareno / planirano; oznaka financiranja kao izbor) |
| T8 | Novosti: popis i vijest | **gotov** | `novosti.html`, `vijest.html` |
| T9 | Vodič | **gotov** | `vodic.html` |
| T10 | Službeni dokumenti | **gotov** | `dokumenti.html` |
| T11 | Kontakt i obrazac | **gotov** | `kontakt.html` (upiti idu na info@rea-sjever.hr) |
| T12 | Alati: popis i alat (PITAI) | **gotov** | `alati.html`, `alat-pitai.html` |
| T13 | Status javnih poziva | **gotov** | `javni-pozivi.html` |
| T14 | Rezultati pretrage | **gotov** | `pretraga.html`, `pretraga-prazno.html` |
| T15 | 404 | **gotov** | `404.html` (poslužitelj vraća HTTP 404 i `noindex`) |
| T16 | EN naslovnica | **gotov** | `en-naslovnica.html` |
| T17 | Stranica teksta (izjava o pristupačnosti) | **gotov** | `izjava-o-pristupacnosti.html` |
| T3a | Usluge: katalog s filtrom publike | **struktura (I1)** | `usluge.html` — 4 grupe + „Za građane i poduzeća”, 14 usluga; filtar `?publika=` |
| T2 | Publika: Poduzeća | **sadržaj (I1-A3b)** | `publika-poduzeca.html` (klimatsko potvrđivanje potvrđeno; druge dvije usluge samo naziv + `[PROVJERITI]`) |
| T18 | Događaj: stanje „održano” | **sadržaj (I1-A3b)** | `dogadaj-radionica-visestambene.html` (radionica 16. 12. 2026.; bez prijave, materijali `[PROVJERITI]`) |
| T18 | Događaj: stanje „prijave otvorene” | **primjer (I1-A3b)** | `dogadaj-primjer-prijave-otvorene.html` (obrazac prijave; označen kao primjer, nije stvarni događaj) |
| T13a | Javni poziv: detalj | **sadržaj (I1-A3b)** | `javni-poziv-enu-5-26.html` (otvoreno od 17. 12. 2026.; rok i službena objava `[PROVJERITI na fzoeu.hr]`) |
| T19 | Tim i stručnost | **sadržaj (I1-A3b)** | `tim.html` (11 osoba s ulogom i kontaktom, grupirano po području; bez fotografija) |
| T20 | Za medije | **sadržaj (I1-A3b)** | `za-medije.html` (Nikola Terzić, nikola.terzic@rea-sjever.hr) |
| T21 | O agenciji (roditelj, brojke s definicijom) | **sadržaj (I1-A3b)** | `o-agenciji.html` (brojke iz registra) |
| T16a | EN About (expertise, team, tools, contact) | **sadržaj (I1-A3b)** | `en-o-nama.html` (10 područja, tim, brojke EN iz registra; lektura `[PROVJERITI]`) |
| T16b | EN projekt | **struktura (I1)** | `en-projekt.html` (REDESIGN) |
| T3 | Usluga: SECAP, plan rasvjete, AP EnU, ISGE, klimatsko potvrđivanje, strategija ZUO | **gotov (I1-A3b)** | `usluga-<slug>.html` (generira `gen_usluge.py`); sve poveznice na uslugu (izbornik, katalog, naslovnica) prebacile su se same |
| T3b | Besplatno savjetovanje + tok „Zakažite savjetovanje” | **gotov (I1-A3b)** | `savjetovanje.html` (`?tema=`, `?grad=`) |
| T9b | Vodič: obnova višestambene zgrade | **gotov (I1-A3b)** | `vodic-visestambene.html` |

Poveznice koje su u prototipu još `#`: vidi § 4b (stanje nakon I1-A3a).

Redoslijed blokova u gotovim predlošcima:
- **T1:** uvod + Za koga radimo + Što trebate riješiti? → traka brojki (plava) → 01 Aktualno → 02 Usluge (4 grupe) → 03 Karta suradnje + Iz prakse → 04 Alati (tamno) → 05 Projekti → 06 Novosti → 07 Tko stoji iza agencije (Agencija ukratko) + 08 Kontakt → podnožje.
- **T3:** krušne mrvice → uvod (H1, uvod) | Ukratko (ljepljivo) → brojka → Na ovoj stranici → 01 Zašto → 02 Što dobivate → 03 Kako teče (dijagram / koraci) → 04 Rokovi → 05 Što pripremiti → 06 Za ustanove → 07 Tko je već u nabavi (filtar) → 08 Česta pitanja → 09 Povezano → zadnja provjera → CTA traka → obrazac iskaza interesa.
- **T2 Gradovi i općine:** uvod | brojke → Što trebate riješiti? (6 zadataka) → Aktualno → Što općina mora po zakonu (tablica) → Usluge → Reference (Iz prakse + filtar) → Kontakt.
- **T2 Građani:** uvod → **prvi ekran: Gdje živite? + sažetak poziva** → Što trebate? (5 zadataka) → Status poziva → Kako do besplatnog savjeta (koraci + Ukratko) → Alati za građane.
- **T9:** uvod + kratki odgovor + zadnja provjera → Na ovoj stranici (lijevo, ljepljivo) | Za koga vrijedi → Status poziva → Koraci → Dokumenti → Česte pogreške → Želite pomoć? → Izvori → zadnja provjera.

Put prioriteta 1 [Č, prototip]: naslovnica → OJN (1 klik: Za koga radimo, česti upiti, Aktualno, Usluge, izbornik) → obrazac (2. klik: „Iskažite interes”, sidro na istoj stranici). Na stranici usluge CTA je na prvom ekranu na 1440 i 390 px.

## 4b. Iteracija 1, I1-A3a: struktura i popravci (17. 12. 2026.)

Ulaz: A6 iteracija 0 (K3, S1, S2, S3, S5; potrebe K1, K2, V2, V3, V6). Izvor: `predlosci/_izvor/build_i1.py` (+ izmjene u `build.py`, `build_2a.py`, `build_2b.py`, predlošcima); sve se gradi s `build_sve.py`. Sadržaj novih predložaka je privremen (`[u pripremi]`), A3b ga zamjenjuje iz `02_strategija/sadrzaj/`.

| Nalaz | Rješenje | Provjera [Č `snimke/provjere-sve.json`] |
|---|---|---|
| K3 mobilni izbornik bez usluga | „Usluge” u mobilnom izborniku je `details`: jedan dodir otvara sve 4 grupe, drugi je usluga; „Sve usluge” vodi na katalog | 11 usluga, svaka ≥ 44 px, 2. dodir otvara `usluga-ojn.html`; `snimke/i1-mnav-390-usluge.png` |
| K3 „Usluge”/„Sve usluge” na nepostojeću stranicu | `usluge.html` (T3a) + filtar publike | filtar „Poduzeća” → 3 usluge; `snimke/i1-usluge-390-filtar-poduzeca.png` |
| V6 poduzeća | 8 stavki u dvije skupine (Poduzeća 4. u ZA KOGA); naslovnica: redak „Poduzeće ste?” ispod ulaza po publici | jedan red na 1100, 1280 i 1440 px; `snimke/i1-zaglavlje-*.png` |
| S3 mobilna naslovnica 15 ekrana | karta sklopljena < 900 px (izbor s popisa radi bez karte), uputa bez „mišem”; < 760 px skriveni dodatni sažeci (README § 8, odj. 63) | **8.417 px = 9,97 ekrana** na 390 × 844 (prije 12.680 px = 15) |
| S1 pretraga s naslovnice | `action="pretraga.html"` | — |
| S2 „Za medije” dva odredišta | podnožje, mobilni izbornik, kontakt („Novinar ste”), novosti → `za-medije.html` | — |
| S5 „Studija slučaja” na # | → `referenca-secap-sredisnja-podravina.html` | — |
| K1 radionica, K2 poziv FNE | T18 događaj s prijavom, T13a poziv; povezani s naslovnice (Aktualno, Novosti), Građana, statusa poziva | S4: naslovnica → radionica 1 klik; S3: „Zakažite besplatno savjetovanje” → `kontakt.html?usluga=savjetovanje#upit` (radni obrazac, tema odabrana) |
| V3 tim, mediji, EN | T19, T20, T21, T16a, T16b; EN izbornik i podnožje bez `#`; EN tablica projekata generira se iz istih zapisa kao HR (`build_2a.PROJ`) | — |
| ostale `#` | poveznice izbornika, podnožja, ureda (OpenStreetMap), postojećih stranica (zaštita podataka, kolačići, rad, upravno vijeće, društvene mreže, OJN platforma, solarnamapa.hr) i usluga (`{{U:slug}}`) su stvarne | 0 neispravnih poveznica na datoteke |

Provjere svih 31 predložaka + `index` i `komponente` (1440 i 390 px): axe 0 kršenja, točno jedan H1, nema ciljeva < 24 px, nema bočnog pomicanja na 320 px, 0 JS grešaka.

**Preostale `#` poveznice (49) i razlog** — sve su instance sadržaja koje nisu predložak prototipa ili adrese koje agencija mora dati:

| Predložak | Broj | Razlog |
|---|---:|---|
| projekti, naslovnica, en-naslovnica | 14 + 2 + 4 | stranice projekata osim REDESIGN-a (instance T7 / T16b) |
| novosti, naslovnica, za-medije, vijest, projekt | 9 + 1 + 1 + 2 + 2 | pojedinačne vijesti (instance T8) |
| projekt | 7 | događaji projekta REDESIGN (vijesti, instance T8) i izvorna vijest 30. 9. 2025. (adresa `[PROVJERITI]`) |
| javni-pozivi, publika-gradani, vodic | 2 + 1 + 2 | službene najave poziva koji još nisu objavljeni; službeni tekst poziva (PDF) |
| referenca-secap-sredisnja-podravina | 1 | gdje je zajednički SECAP objavljen `[PROVJERITI]` |
| izjava-o-pristupacnosti | 1 | EN izjava (`/en/accessibility/`) nije predložak |

Novi CSS (odjeljci 59–65) i JS (11 sklopivo ispod točke, 12 filtar publike) opisani su u `design-system/README.md` § 8a; živi primjeri `design-system/komponente.html#iteracija1`.

## 4d. Iteracija 1b (17. 12. 2026.)

Ciljani popravci prema A6 (N1, N3, N4, N5, N6): zadana veličina svim SVG ikonama (globalno `:where()` pravilo + atributi), pregled logotipa na Za medije (komponenta `.logo-prev`, odj. 66), 0 W3C Nu pogrešaka, obvezno „Gdje živite?” (`fieldset[data-req-group]` u `komponente.js` § 5), jedan izvor obveza `predlosci/_izvor/podaci_obveze.py` (u CMS-u: zapis „obveza” koji čitaju i tablica i usluga), usluge bez stranice imaju opis i gumb upita. Pojedinosti: `SAZETAK-F3.md`, „Iteracija 1b”.

## 4c. Iteracija 1, I1-A3b: sadržaj u predlošcima (17. 12. 2026.)

Ulaz: `02_strategija/sadrzaj/*.md` (A2), odluke A0 (a)–(d). Izvor: `predlosci/_izvor/` (`gen_usluge.py` generira šest `usluga-<slug>.tpl.html`; `savjetovanje.tpl.html`, `vodic-visestambene.tpl.html`, stanja događaja u `dogadaj.tpl.html`; izmjene u postojećim `*.tpl.html` i `build_i1.py`).

| Odluka / zahtjev | Provedba |
|---|---|
| Šest usluga prema predlošku `usluga-ojn` | Ukratko (jedan glavni gumb „Zatražite ponudu”), brojka samo ako je u registru (SECAP 23, klimatsko 50+), „Na ovoj stranici”, zakonska osnova i rokovi, što dobivate, reference, česta pitanja, povezano, zadnja provjera, CTA traka, obrazac upita s unaprijed odabranom uslugom. Prazni blokovi se ne prikazuju (ZUO nema Reference; nigdje nema „Dokumenti koje trebate”). |
| „Kako teče” nije izmišljen | Jedan blok „Kako teče i što pripremiti” sa strukturom (tri koraka bez naslova) i oznakom `[PROVJERITI — čeka potvrdu nositelja usluge]`; bez oznake „tko radi”. |
| AP EnU: propis | Vidljiva `.notice--warn`: zakonska osnova se provjerava (NN 155/25); stari zakon se ne navodi kao važeći. ISGE navodi NN 155/25 prema vijesti agencije; Pravilnik `[PROVJERITI]`. |
| A0 (a) radionica 16. 12. 2026. održana | `dogadaj-radionica-visestambene.html` u stanju „održano” (`.status--closed` + riječ), bez obrasca; obavijest s poveznicama na vodič i savjetovanje; naslovnica „Aktualno” pokazuje održano + vodič. Obrazac prijave pokazuje `dogadaj-primjer-prijave-otvorene.html`, vidljivo označen kao primjer (isti predložak, stanje bira `build_i1.py`). Nova komponenta nije potrebna. |
| A0 (b) Poduzeća | Klimatsko potvrđivanje: potvrđena usluga (primjeri imenovani uz `[PROVJERITI dopuštenje]`). Druge dvije usluge: samo naziv + `[PROVJERITI — čeka potvrdu nositelja usluge]`, bez opisa, modela plaćanja i ponude; isto u katalogu usluga. |
| A0 (c) brojke | Samo iz `brojke-registar.md`, s tekstom za prikaz i datumom. Uklonjeno: „72 reference u 17 županija”, „+101 u 8 županija” (naslovnica sad: „101 gradova i općina diljem Hrvatske izvan Koprivničko-križevačke županije”). `reference.html` više ne prikazuje ukupan broj referenci ni broj županija („zapisa u filtru”). `o-agenciji.html#brojke` ima definicije iz registra (121 = 20 + 101; 8 županija se ne prikazuje, `[PROVJERITI]`). |
| A0 (d) tim | `tim.html`: 11 osoba (ime, uloga, e-pošta, telefon), grupirano po području; područja koja nisu objavljena `[PROVJERITI]`. `za-medije.html`: Nikola Terzić, nikola.terzic@rea-sjever.hr, na prvom ekranu. EN: iste osobe iz istog izvora. |
| K2 tok „Zakažite savjetovanje” | `savjetovanje.html`: tko ima pravo, teme, četiri koraka, obrazac (tema + mjesto + ime + e-pošta). Poruka „Savjet je za vas besplatan” za Koprivnicu, Varaždin i Viroviticu (`komponente.js` § 13, `aria-live`); bez JS-a statična uputa. Svi „Zakažite besplatno savjetovanje” vode ovamo s `?tema=`. Termin se dogovara nakon upita (bez kalendara). Rok odgovora, oblik i dokumenti `[PROVJERITI]`. |
| K1 vodič višestambene zgrade | `vodic-visestambene.html`: status financiranja (Ministarstvo: zatvoreno; HBOR: najavljeno 2027.), koraci iz programa radionice, kako pomažemo. |
| Javni pozivi | `javni-poziv-enu-5-26.html` i `javni-pozivi.html` prikazuju samo pozive iz sadržaja (EnU-5/26 otvoreno; HBOR najavljeno; Ministarstvo zatvoreno); izmišljeni primjeri poziva uklonjeni. |

Otvorene stavke za naručitelja ostaju kao `[PROVJERITI]` na stranicama; popis je u `02_strategija/sadrzaj/SAZETAK-I1.md`.

## 4a. Nove komponente dijela 2 (odjeljci 44–58 u `komponente.css`)

Spojene u `design-system/komponente.css` i `komponente.js` (dodaci 2a/2b su obrisani). Živi primjeri: `design-system/komponente.html#dio2`. Kontrasti i obrazloženja: `design-system/README.md` § 8.

| Odjeljak | Komponenta | Klasa | CMS blok / napomena |
|---|---|---|---|
| 44 | Popis novosti | `.news-list` `.news-item` | tip Vijest; u retku nema druge poveznice (projekt je tekst) |
| 45 | Ostvareno / planirano | `.tag--done` `.checks--plan` | polja „Ostvareno” i „Ciljevi” odvojena u tipu Projekt |
| 46 | Karta primjera | `.map--case` | SVG iz podataka; popis općina u `figcaption` |
| 47 | Brzi izbor | `.chip-row` | GET na isti popis |
| 48–51 | Druga linija u ćeliji, cilj dodira, omotač ćelije | `.table .sub`, `.table .cell` | `.cell` dodaje izlaz CMS-a (ili `build.py`) oko sadržaja svake ćelije s `data-l` |
| 49 | Vijest | `.article` | slika samo kad postoji (16 : 9, obvezan alt) |
| 52–54 | Rezultat pretrage, isticanje, skupina | `.task-list--1` `.task__type` `mark` `.rgroup` | pretraga i status poziva |
| 55 | Datoteka u tablici | `.doc` `td.doc-cell`, `.checks--not` | format i veličina u nazivu poveznice |
| 57 | Filtar sklopljen na mobitelu | `form.filter > details.filter__fold` | bez JS-a otvoren; `komponente.js` ga sklapa < 760 px i piše „N odabrano”; generira ga `build.py` (`finish()`), u CMS-u predložak filtra |
| 58 | Oznaka financiranja | `.eu-label--eu/--euki/--egp/--drugo`, `.editor-note` | polje tipa Projekt je **izbor** (EU program · EUKI · EGP i Norveški fondovi · drugo); zastava EU samo uz „EU program”; tekst izjave po programu `[PROVJERITI]` |

Ostali popravci: strelice paginacije su `aria-hidden` + skriveni tekst (bez `aria-label`); poveznice zaglavlja i podnožja su stvarne; prepopunjen obrazac (`?usluga=`) je u `komponente.js`.

## 5. Ponašanje

Sve radi bez JavaScripta; JS dodaje udobnost. Referentna izvedba: `design-system/komponente.js`.

| Komponenta | Bez JS-a | S JS-om |
|---|---|---|
| Mobilni izbornik | prikazan otvoren ispod zaglavlja | gumb „Izbornik” (`aria-expanded`, `aria-controls="mnav"`); Esc zatvara i vraća fokus na gumb; ne zaključava pomicanje stranice; ne prekriva sadržaj (gura ga) |
| Panel Usluge (desktop) | „Usluge” je poveznica na popis usluga | zaseban gumb sa strelicom otvara panel (disclosure, ne `role="menu"`); Esc, klik izvan i izlazak fokusa zatvaraju; ne otvara se na hover |
| „Što trebate riješiti?” | GET `/pretraga/?q=` | isto; [R] u produkciji rječnik sinonima za hrvatski (fleksija: „nabava struje” = OJN) |
| Karta | SVG s razredima + tablica u `details` | izbor JLS-a ističe općinu i ispisuje razred u `aria-live`; legenda (gumbi `aria-pressed`) ističe razred; „Prikaži na karti” ističe 7 općina iz primjera; hover ispisuje naziv; pomicanje do karte bez animacije uz `prefers-reduced-motion` |
| Filtri | `form method="get"`, gumb „Prikaži”, poslužitelj vraća rezultate | [R] smije osvježavati rezultate na promjenu (fetch), uz ažuriranje URL-a i najavu broja rezultata (`aria-live="polite"`); gumb ostaje |
| Obrazac upita | POST, provjera na poslužitelju, ista stranica s greškama | provjera pri slanju (`novalidate`): greška uz polje (`.field--error`, `.error-msg`, `aria-invalid`), sažetak na vrhu s poveznicama na polja, fokus na sažetak; nakon slanja `.confirm` s fokusom. Ne provjeravati dok korisnik tipka |
| Prepopunjen obrazac | `/kontakt/?usluga=objedinjena-javna-nabava` | isto |
| VIREAS / AI | gumb ne radi ništa | klik tek tada učitava skriptu asistenta (dinamički `import`), `aria-expanded`; ništa se ne učitava unaprijed, nema plutajućeg widgeta |
| Gdje živite? | GET `?grad=` | rezultat se prikazuje bez ponovnog učitavanja (`aria-live`); gumb „Prikaži” se skriva |
| Kolačići | ne prikazuje se | [R] **bez analitičkih kolačića** (analitika bez kolačića) → obavijest se ne prikazuje. Ako se ipak koriste: prikaz u toku stranice iznad zaglavlja, „Prihvati” i „Odbij” isti stil, izbor se pamti 6 mjeseci, „Postavke kolačića” u podnožju je otvara ponovno. U prototipu: `?kolacici` |
| Na ovoj stranici (okomito) | obične poveznice | `IntersectionObserver` označava trenutni odjeljak (`aria-current="true"`) |
| Ljepljivo | — | zaglavlje ≥ 1100 px; „Ukratko” ≥ 900 px; ništa drugo nije ljepljivo |
| Status poziva | — | poslužitelj: ako je zadnja provjera starija od 14 dana, dodaje `.notice--warn` i šalje podsjetnik vlasniku |

## 6. Pristupačnost po komponenti (WCAG 2.2 AA)

Opća pravila: jedan H1 po stranici; orijentiri `header`, `nav` (s nazivom), `main#sadrzaj`, `footer`; svaki odjeljak `aria-labelledby`; jezik `lang="hr"` (EN dijelovi `lang="en"`); zum se ne blokira; nema bočnog pomicanja na 320 px.

| Komponenta | Zahtjevi |
|---|---|
| Fokus (sve) | dvobojni prsten (`:focus-visible`), ≥ 3 : 1 na svakoj podlozi; nikad `outline: none` bez zamjene; `scroll-padding-top` ≥ visina zaglavlja + 24 px (2.4.11) |
| Preskočna poveznica | prva fokusabilna; vodi na `#sadrzaj` |
| Izbornik | disclosure; `aria-current="page"` na trenutnoj stranici, `"true"` na roditelju; skupine imaju vidljivu oznaku i `aria-labelledby`; ciljevi ≥ 44 px |
| Mobilne radnje | tekst uz ikonu („Nazovite”, „Pretraga”, „Izbornik”), 52 px visine |
| Gumbi i poveznice | `<a>` za odlazak, `<button>` za radnju; tekst kaže radnju; vanjska poveznica ima skriveni tekst „(vanjska stranica)”; preuzimanje navodi format i veličinu |
| Statusi, plaćanje, tko radi, AI | tekst je nositelj značenja; ikona i boja su dodatak |
| Klikabilni redak (rok, zadatak, novost) | jedna poveznica u H3 proširena `::after`; prsten fokusa na retku; ne gnijezditi druge poveznice u redak |
| Brojka | tekst, ne slika; izvor kao poveznica s jasnim nazivom |
| Tablice | `caption`, `th scope`; na mobitelu `data-l` daje oznaku (vizualno); poredak redaka isti kao na desktopu |
| Filtri | vidljive oznake; broj rezultata `aria-live="polite"`; bez JS-a radi |
| Obrasci | oznaka iznad polja, uputa i greška povezane `aria-describedby`; `aria-invalid`; sažetak grešaka `role="alert"` s fokusom; `autocomplete` (organization, name, email, tel); obvezna polja su zadano, neobvezna označena riječju; radio i checkbox 24 px, cijeli redak 44 px; ne oslanjati se na placeholder |
| Rasklopivo | izvorni `details/summary`; cijeli redak 56 px |
| Karta | SVG `role="img"` s opisnim `title`; natpisi `aria-hidden`; tablica kao ekvivalent; legenda kao gumbi `aria-pressed`; razred 1 ima šrafuru (ne samo boju); rezultat izbora u `aria-live` |
| Dijagram traka | `aria-hidden`; isti sadržaj u popisu koraka |
| AI | oznaka „AI asistent” je tekst; „Što ne radi” vidljivo; pokretanje tek na klik |
| Kolačići | ne prekriva sadržaj; jednaki gumbi; fokus ide na naslov kad se ponovo otvori |
| Pokret | `prefers-reduced-motion` gasi prijelaze i glatko pomicanje |
| Visoki kontrast | `forced-colors`: fokus u `CanvasText`; statusi ostaju razlučivi po obliku i riječi |

Testiranje prije objave [R]: axe (0 kršenja), tipkovnica kroz svaki predložak, NVDA + Firefox i VoiceOver + Safari na T1, T3 (obrazac), T2 Građani, zum 200 % i 400 % (reflow).

## 7. Proračun performansi

| Pokazatelj | Cilj | Prototip [Č, lokalno, 17. 12. 2026.] |
|---|---|---|
| Težina naslovnice | ≤ 1 MB | **257 KB** nesažeto (HTML 81 KB, od toga karta ~38 KB; CSS 72 KB; JS 8 KB; 2 loga 44 KB; font 54 KB); HTML gzip 23 KB |
| Broj resursa naslovnice | — | 9 (HTML, 2 CSS, 1 JS, 2 SVG, CSS fonta + 2 woff2) |
| LCP | ≤ 2,5 s | 0,2 s lokalno (file://, 390 px); Lighthouse na mreži **neprovjereno** |
| CLS | ≤ 0,1 | 0,001 (naslovnica), 0,027 (usluga) lokalno |
| TBT | ≤ 200 ms | JS ~8 KB, bez biblioteka; neprovjereno Lighthouseom |

Pravila za produkciju [R]: fontovi lokalno (2 woff2, `preload` za latin-ext); CSS spojen i sažet (cilj ≤ 20 KB gzip); kritični CSS zaglavlja i uvoda inline po želji; karta kao inline SVG samo na naslovnici, drugdje poveznica; logo inline SVG u zaglavlju (izbjegava zahtjev) ili `<img>` s `width/height`; slike (ako ih bude) AVIF/WebP, `aspect-ratio`, `loading="lazy"` ispod pregiba; nikakve skripte trećih strana prije privole; VIREAS samo na klik.

## 8. Sadržajna pravila koja traže kod

1. **Brojke:** blok prikazuje samo zapis Brojka sa statusom „potvrđeno”; uz vrijednost automatski „Stanje: …” i poveznica na izvor.
2. **Javni pozivi:** polje „zadnja provjera”; starije od 14 dana → upozorenje na stranici + podsjetnik vlasniku.
3. **Rokovi u „Aktualno”:** stavka nestaje kad rok prođe (filtar po datumu, ne ručno).
4. **Interni prodajni rokovi OJN-a** (navodi naručitelja) se ne unose kao javni rokovi; tablica rokova čeka službeni kalendar postupka (ADR-021).
5. **`[u pripremi]`** ne smije doći u produkciju: obvezna polja (model plaćanja, zadnja provjera, vlasnik) blokiraju objavu ako su prazna.
6. **Zadnja provjera i vlasnik** na usluzi, vodiču i pozivu su obvezna polja.
7. **„Poduzeća”** su četvrta stavka skupine ZA KOGA (ADR-026, I1-A3a; naručitelj može promijeniti): stranica `publika-poduzeca.html`, publika `pod` u tipu Usluga.
8. **Poveznica na uslugu** se ne piše ručno: blok čita zapis Usluga (u prototipu `{{U:slug}}` u izvoru). Usluga bez objavljene stranice ne smije biti u izborniku kao `#`.

## 9. Što je provjereno (dio 1)

- **axe-core** (WCAG 2.0/2.1/2.2 A i AA), 6 stranica × 1440 i 390 px: **0 kršenja** [Č `predlosci/snimke/axe.json`]. „Nepotpuno: color-contrast” odnosi se na tekst na šrafuri i plohama koje axe ne može izračunati; parovi su ručno izračunati (README § 3).
- Skripta `snimke.js`: jedan H1 na svakoj stranici; nema ciljeva dodira manjih od 24 px (osim poveznica u rečenici, iznimka 2.5.8); nema bočnog pomicanja na 320, 390 i 1440 px; nema JS grešaka [Č `predlosci/snimke/provjere.json`].
- Pregledane snimke: prvi ekran i cijela stranica za 5 predložaka na 1440 i 390; panel Usluge; mobilni izbornik; fokus (preskočna, izbornik); karta s primjerom 7 općina; kolačići; ljepljivo „Ukratko”; obrazac s greškama (390); „Gdje živite?” (grad osnivač i drugo mjesto); naslovnica bez JavaScripta.
- **Neprovjereno:** Lighthouse na mreži; čitači zaslona; Safari i Firefox; zum 400 %.

## 10. Otvorena pitanja

| # | Pitanje | Tko | Utjecaj |
|---|---|---|---|
| 1 | OJN: iznos i način obračuna, trajanje koraka, službeni kalendar postupka, smije li predložak ovlaštenja biti javan | nositelj OJN | Ukratko, tablica rokova, koraci |
| 2 | Razina suradnje za svaku od 25 JLS KKŽ (preneseno s rasterske karte) | nositelj / A0 | karta |
| 3 | Opseg besplatnog savjetovanja građana; smije li se javno reći da građani izvan gradova osnivača plaćaju | naručitelj (K2) | T2 Građani, T9 |
| 4 | Koraci, dokumenti i česte pogreške za vodič obnove kuće (prema aktualnom pozivu) | savjetnici za građane | T9 |
| 5 | Radno vrijeme ureda; članstva (FEDARENE, Energy Cities?) za podnožje | naručitelj | kontakt, podnožje |
| 6 | VIREAS: „što ne radi”, izvori, odgovorna osoba; Mapa solarnog potencijala: opseg | nositelji alata | tehnički list |
| 7 | Uloga i ostvareni rezultati REDESIGN, OUR-CEE, CROSS-EV | voditelji projekata | T1, T6, T7 |
| 8 | Hoće li stranica koristiti analitičke kolačiće (preporuka: ne) | naručitelj | obavijest o kolačićima |
| 9 | Licenca HK Grotesk za web ili ostanak na Hanken Grotesk | naručitelj | font |
| 10 | Pretraga na hrvatskom (fleksija): platforma i rječnik sinonima | A4 | „Što trebate riješiti?” |

## 11. Za sljedećeg agenta (dio 2)

- Radi isključivo iz `design-system/`; nove stranice dodaj kao `*.tpl.html` u `predlosci/_izvor/` i u `build.py` (`build('x.tpl.html', …)`). Zaglavlje, podnožje, ikone (`{{I:NAZIV}}`) i grupe usluga (`{{SVC}}`) dolaze iz `build.py`.
- Snimke i provjere: dodaj stranicu u `PAGES` u `snimke.js` i u `axe.js`; oba moraju proći bez nalaza.
- Stranice za građane i suvlasnike: `<body class="plain">`.
- Brojke samo iz `ulazi/interni-materijali/POTVRDENO_iz_materijala.md`; ostalo `[u pripremi]` ili `[PROVJERITI]`.
