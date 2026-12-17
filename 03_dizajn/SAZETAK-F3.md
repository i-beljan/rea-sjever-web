---
agent: A3
zadatak: F3 sinteza, dio 1 — design system, ključni predlošci, specifikacija
faza: F3
status: gotovo
datum: 2026-12-17
model: opus
ulazi: [00_projekt/PLAN.md § 4, 00_projekt/HANDOFF_PREDLOZAK.md, 03_dizajn/BRIEF_F3_sinteza.md, 03_dizajn/BRIEF_F3_smjerovi.md, 03_dizajn/smjerovi/S1|S2|S3 (HTML, OBRAZLOZENJE.md, S2 _izvor), 02_strategija/{PROJEKTNI_ZADATAK_UX_UI.md, informacijska-arhitektura.md, sadrzajni-koncept.md, korisnicke-putanje.md, pozicioniranje-i-poruke.md}, ulazi/interni-materijali/{POTVRDENO_iz_materijala.md, navodi-narucitelja.md}, ulazi/brand/*.svg, 00_projekt/DECISION_LOG.md]
izlazi: [03_dizajn/design-system/{tokens.css, komponente.css, komponente.js, komponente.html, README.md, assets/logo-color.svg, assets/logo-white.svg}, 03_dizajn/predlosci/{naslovnica, usluga-ojn, publika-gradovi-i-opcine, publika-gradani, vodic}.html, 03_dizajn/predlosci/_izvor/*, 03_dizajn/predlosci/snimke/*, 03_dizajn/SPECIFIKACIJA.md, 03_dizajn/SAZETAK-F3.md]
---

## Sažetak (≤ 300 riječi)

Sinteza ima jednu vodeću ideju: **„Provjerljivo”**. Svaka tvrdnja ima brojku s datumom i izvorom, korak s oznakom tko ga radi ili rok sa statusom. S2 daje osnovu (mirne plohe, mono metapodaci, karta suradnje, alati s tehničkim listom, „Ukratko”, dijagram „Vi / REA Sjever”, filtar naručitelja). S1 daje plave trake s brojkama, „Agencija ukratko”, 4 grupe usluga i izbornik ZA KOGA / ŠTO NUDIMO s panelom Usluge. S3 daje korake s „Radite vi / Radi agencija / Zajedno”, statuse, retke rokova, obrazac s greškama i veći tekst za građane (`body.plain`).

Design system ima tokene s 41 izračunatim kontrastnim parom, 43 komponente sa stanjima i pristupačnošću, JS od 8 KB (sve radi i bez njega) i živu stranicu komponenti. Fokus je dvobojni prsten (tamni ili bijeli + zeleni), vidljiv na svim podlogama.

Gotovo je pet predložaka: naslovnica, OJN, Gradovi i općine, Građani i vodič za obnovu kuće. Interni rokovi OJN-a nisu prikazani; umjesto njih stoji `[službeni kalendar postupka — u pripremi]`. „Poduzeća” nisu u izborniku.

Provjere: axe 0 kršenja (6 stranica × 1440 i 390 px), jedan H1, nema ciljeva < 24 px, nema bočnog pomicanja na 320 px, nema JS grešaka. Naslovnica teži 257 KB i ima 9 resursa. Pregledane su 33 snimke.

## Činjenice

- Brojke 230+, 121, 50+, 23, 20/25, +101; 4 grupe; „7 općina, jedan SECAP”; PITAI: `ulazi/interni-materijali/POTVRDENO_iz_materijala.md` (prosinac 2026.).
- OJN „plaća naručitelj”: `02_strategija/pozicioniranje-i-poruke.md` (tablica publika).
- Mjerenja: `predlosci/snimke/provjere.json`, `predlosci/snimke/axe.json` (17. 12. 2026.).

## Pretpostavke

- Koraci OJN-a i vodiča su radni prikaz (označeno). Statusi u „Aktualno” i pozivima su primjeri.

## Preporuke

- Bez analitičkih kolačića (tada nema ni obavijesti). Fontovi lokalno.

## Neprovjereno

- Lighthouse na mreži, čitači zaslona, Safari/Firefox, zum 400 %.

## Otvorena pitanja i blokade

- `SPECIFIKACIJA.md` § 10 (10 pitanja; najvažnija: model plaćanja i kalendar OJN-a, razine suradnje na karti, opseg savjetovanja građana).

## Za sljedećeg agenta

- Dio 2: 12 predložaka iz `SPECIFIKACIJA.md` § 4, isključivo iz `design-system/`, kroz `predlosci/_izvor/build.py`; `snimke.js` i `axe.js` moraju proći bez nalaza.

## Integracija (17. 12. 2026.)

- Dodaci 2a i 2b spojeni su u `design-system/komponente.css` (odjeljci 44–58) i `komponente.js`; dodaci obrisani, poveznice u predlošcima ažurirane. Nove komponente su u `komponente.html#dio2`, `README.md` § 8 i `SPECIFIKACIJA.md` § 4a.
- Popravci: strelice paginacije bez `aria-label`; poveznice zaglavlja i podnožja stvarne (u `build.py`); filtri sklopljeni ispod 760 px (`details/summary`, bez JS-a otvoreno); „Oznaka financiranja” je izbor (EU program / EUKI / EGP i Norveški fondovi / drugo).
- Jedna skripta: `predlosci/_izvor/build_sve.py` gradi svih 22 predložaka, `komponente.html` i `predlosci/index.html` (pregled za naručitelja).
- Provjere svih predložaka na 1440 i 390 px (`snimke/provjere-sve.json`, `snimke/axe-sve.json`): axe 0 kršenja, jedan H1, bez ciljeva < 24 px, bez bočnog pomicanja na 320 px, bez JS grešaka. Neprovjereno: čitači zaslona, Safari/Firefox, zum 400 %.


## Iteracija 1b (17. 12. 2026.): ciljani popravci predložaka (N1, N3, N4, N5, N6)

Ulaz: `06_evaluacija/iteracija-1/IZVJESCE.md`, `snimke/vnu-greske.txt`. Mijenja se izvor (`predlosci/_izvor/`), ne gotov HTML; sve gradi `build_sve.py`.

| Nalaz | Rješenje |
|---|---|
| N1 ikone | Pravilo `:where(svg[viewBox="0 0 24 24"]) { 1.25em }` na vrhu `komponente.css` (specifičnija pravila komponenti ga nadjačavaju) + atributi `width="24" height="24"` na svim inline ikonama u izvoru (`ic()` i predlošci). Izmjereno: nijedna ikona 24 × 24 nije šira od 32 px ni na jednom od 41 predloška + `komponente.html`, na 1440 i 390 px. Za medije: pregled logotipa (nova komponenta `.logo-prev`, odjeljak 66) na bijeloj i plavoj podlozi, ispred tablice preuzimanja. |
| N4 W3C | Nu: 0 pogrešaka na 41 predlošku i `komponente.html`. `<p>` u `<span>`: obrada ćelija (`build.py`) koristi `div.cell` ako ćelija sadrži blokovske elemente. Naslovi: `usluga-ojn` koraci dijagrama h4 → h3; `publika-gradani` rezultat „Gdje živite?” h3 → h2 (`.h3` veličina). `autocomplete="street-address"` na `input` zamijenjen s `off` (adresa zgrade nije adresa osobe). |
| N6 obrazac | „Gdje živite?” obvezno: `fieldset[data-req-group][data-err]`, poruka uz polje, stavka u sažetku (poveznica fokusira prvi radio), sažetak poredan kao obrazac. Ispitano: prazno slanje → 4 stavke, fokus na sažetku, ispunjeno slanje → potvrda, 0 JS grešaka. |
| N3 jedan izvor | Novi `predlosci/_izvor/podaci_obveze.py` (ISGE, plan rasvjete, AP EnU, SECAP: tko, propis, rok, izvor, što se provjerava). Čitaju ga `gen_usluge.py` (rok u „Ukratko”, propis i izvor u odjeljku o osnovi) i `build.py` (tablica obveza na Gradovi i općine, `{{OBVEZE}}`). Tablica sada pokazuje ZEU NN 155/25 za ISGE i NN 14/19 za plan rasvjete; AP EnU i rok plana rasvjete ostaju `[PROVJERITI]`. |
| N5 usluge bez stranice | Tri usluge (priprema energetskih projekata, lokalni programi obnove kuća, savjetovanje mještana): oznaka „u pripremi” uklonjena; kratak opis + rečenica o prosljeđivanju + gumb „Pošaljite upit” s unaprijed odabranom temom (`kontakt.html?usluga=…#upit`). |

Provjere (`snimke/provjere-sve.json`, `snimke/i1b-*.png`): axe 0 kršenja; točno jedan H1; nema ciljeva dodira < 24 px; nema bočnog pomicanja na 320 px; 0 JS grešaka; 0 mrtvih poveznica na datoteke; vnu 0 pogrešaka (ostaje jedno informativno upozorenje: `pretraga-prazno` bez naslova u odjeljku). Neprovjereno: čitači zaslona, Safari/Firefox. Google Fonts, JSON-LD, canonical, og: i hreflang ostaju za gradnju (A4).
