# Brief A3 · F3 · tri vizualna smjera · 17. 12. 2026.

K2 je odobren (DECISION_LOG ADR-017): pozicioniranje iz `02_strategija/USPOREDBA_A1_A2.md` § 4, regionalni identitet + usluge za cijelu Hrvatsku.

## Ulazi (obvezno)

1. `02_strategija/PROJEKTNI_ZADATAK_UX_UI.md` — glavni dokument
2. `02_strategija/informacijska-arhitektura.md` (izbornik, sadržajni model) i `02_strategija/sadrzajni-koncept.md` (blokovi naslovnice, predložak usluge)
3. `ulazi/interni-materijali/POTVRDENO_iz_materijala.md` + snimke `brosura-str-1.png`, `brosura-str-2.png`, `pitai-list-1.png` — **potvrđene brojke, struktura usluga u 4 grupe i postojeći vizualni jezik agencije**. Te brojke i ta struktura imaju prednost pred onim što piše u strategiji.
4. `ulazi/brand/` (logo SVG: `logo-color.svg`, `logo-white.svg`), `02_strategija/USPOREDBA_A1_A2.md` § 5 i § 7

## Tvoj smjer

Radiš **samo jedan** smjer (naveden u pozivu). Smjerovi rade paralelno i neovisno; ne čitaj tuđe mape u `03_dizajn/smjerovi/`.

- **S1 Institucionalni i autoritativni** — razvija postojeći jezik brošure (plave trake, zelene brojke, kartice usluga, karta suradnje) u web sustav. Povjerenje, ozbiljnost, javni status.
- **S2 Moderan, tehnološki i inovativan** — podaci i alati u prvom planu (karta suradnje kao interaktivni element, brojke kao živi podaci, alati VIREAS/PITAI/solarna mapa kao proizvodi). Pokret samo gdje objašnjava; smiješ procijeniti ideju sekcije „Rezultati” iz scroll prototipa (`03_dizajn/prototipi/scroll-koncept-v1`), ali ne kao hero.
- **S3 Korisnički orijentiran, pristupačan i edukativan** — zadatak na prvom mjestu, jednostavan jezik, vodiči u koracima, status poziva, velika čitljivost; uzor po duhu, ne po izgledu: GOV.UK, France Rénov'.

## Isporuka (u `03_dizajn/smjerovi/<S1|S2|S3>/`)

1. `naslovnica.html` — samostalan HTML (CSS/JS u datoteci; font Hanken Grotesk s Google Fontsa uz fallback; logo ugrađen kao inline SVG iz `ulazi/brand/`). Responzivno: mora raditi na 390 px i 1440 px.
2. `usluga-ojn.html` — predložak stranice usluge na primjeru Objedinjene javne nabave (struktura iz `sadrzajni-koncept.md`).
3. `snimke/` — Playwright/Chrome snimke obiju stranica na 1440 i 390 px (cijela stranica i prvi ekran). Pogledaj ih i popravi očite greške prije predaje.
4. `OBRAZLOZENJE.md` — ideja smjera u 5 rečenica, ključne odluke (tipografija, boje, mreža, komponente, ikonografija, pokret), prednosti, nedostaci i rizici, samoprocjena prema kriterijima usporedbe iz projektnog zadatka (s obrazloženjem), kontrasti korištenih parova boja (izračunati).

## Pravila

- Stvarni sadržaj: tekstovi iz strategije i brošure; brojke **samo** iz `POTVRDENO_iz_materijala.md` (sa „stanje: prosinac 2026.”). Nema lorem ipsuma, izmišljenih citata, imena ni brojki. Gdje fali sadržaj: vidljiva oznaka `[sadržaj u pripremi]`.
- Zelena #7FBE41 nikad za tekst na bijelom (2,25:1); na plavoj #02528A samo za velike brojke/naslove (3,63:1, ≥ 24 px ili ≥ 18,66 px podebljano). Plava na bijelom 8,15:1.
- WCAG 2.2 AA: kontrast, vidljiv fokus, preskočna poveznica, ciljevi dodira ≥ 24 px, `prefers-reduced-motion`, semantički HTML (jedan h1, orijentiri).
- Bez generičkih fotografija (nema fotografija s pravima; koristi tipografiju, kartu, ikone, ilustracije iz podataka). Bez dekorativnih gradijenata i animacija bez funkcije.
- Naslovnica ≤ 1 MB, bez teških biblioteka.
- Ne programiraj CMS i ne radi backend; obrasci su samo izgled.
- Vrati orkestratoru: status, sažetak ≤ 300 riječi, popis datoteka. Ne pokreći git.
