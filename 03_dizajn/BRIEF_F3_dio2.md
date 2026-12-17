# Brief A3 · F3 sinteza dio 2 · ostali predlošci · 17. 12. 2026.

Design system i dio 1 su gotovi: `03_dizajn/design-system/` (tokens.css, komponente.css, komponente.js, komponente.html, README.md), `03_dizajn/SPECIFIKACIJA.md` (§ 4 popis predložaka i uzorci komponenti), gotovi predlošci u `03_dizajn/predlosci/` i njihov izvor u `predlosci/_izvor/` (build.py, *.tpl.html).

## Pravila za dio 2

- Predloške gradiš **isključivo iz postojećeg design systema**. NE mijenjaj `design-system/*`, `_izvor/build.py`, postojeće `*.tpl.html` ni gotove predloške.
- Ako komponenta stvarno nedostaje: dodaj je u `design-system/dodatak-<2a|2b>.css` (i po potrebi `.js`), uz kratak opis u `03_dizajn/predlosci/NAPOMENE-<2a|2b>.md` (zašto, kako se koristi, kontrast). A0 će je kasnije spojiti u sustav.
- Vlastiti izvor: `_izvor/<naziv>.tpl.html` i vlastita skripta `_izvor/build_<2a|2b>.py` (možeš kopirati logiku build.py, ali ga ne mijenjaj). Izlaz: `predlosci/<naziv>.html`.
- Sadržaj: stvarni naslovi novosti i projekata s rea-sjever.hr (`ulazi/postojeca-stranica/inventar.csv`, javni REST API — curl radi), brojke samo iz `ulazi/interni-materijali/POTVRDENO_iz_materijala.md`, ostalo `[u pripremi]`/`[PROVJERITI]`. Uloga REA i rezultati projekata: `[u pripremi]` dok ih agencija ne potvrdi.
- Snimke svakog predloška na 1440 i 390 px u `predlosci/snimke/`; axe (axe-core u /tmp/a5/node_modules) 0 kršenja; jedan H1; bez bočnog pomicanja na 320 px; ciljevi dodira ≥ 24 px.
- Ne pokreći git. Vrati status, sažetak ≤ 300 riječi, popis datoteka.

## 2a — sadržaj i dokazi

T2 Javne ustanove (`publika-javne-ustanove.html`), T4 Reference popis (`reference.html`), T5 Studija slučaja „7 općina, jedan SECAP” (`referenca-secap-sredisnja-podravina.html`), T6 Projekti popis (`projekti.html`), T7 Projekt (`projekt.html`, primjer: jedan projekt s rea-sjever.hr, npr. REDESIGN; ostvareno i planirano odvojeno, EU oznaka), T8 Novosti popis i vijest (`novosti.html`, `vijest.html`).

## 2b — servis i okvir

T10 Popis dokumenata s filtrima (`dokumenti.html`, primjer: javna nabava i službeni dokumenti), T11 Kontakt i obrazac (`kontakt.html`; upiti idu na info@rea-sjever.hr), T12 Alati popis + stranica alata PITAI (`alati.html`, `alat-pitai.html`, iz letka PITAI v3; kontakt Denis Premec), T13 Status javnih poziva (`javni-pozivi.html`), T14 Rezultati pretrage (`pretraga.html`, s praznim rezultatom), T15 404 (`404.html`), T16 EN naslovnica (`en-naslovnica.html`, za partnere), T17 Stranica teksta (`izjava-o-pristupacnosti.html` — struktura prema ZPM NN 17/19 iz `01_istrazivanje/metodologija/pristupacnost.md`, sadržaj koji agencija mora potvrditi označen `[PROVJERITI]`).
