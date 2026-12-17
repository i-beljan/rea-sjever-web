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
