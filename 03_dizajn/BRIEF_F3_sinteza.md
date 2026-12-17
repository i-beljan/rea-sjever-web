# Brief A3 · F3 sinteza · 17. 12. 2026.

K3 odobren (ADR-021): **S2 kao osnova + S1 + S3.**

- **Iz S2:** prvi ekran (poruka, „Za koga radimo” sa zadacima, „Što trebate riješiti?”, traka potvrđenih brojki s „stanje: prosinac 2026.”), interaktivna karta suradnje KKŽ s tablicom kao zamjenom bez JS-a, alati kao proizvodi s tehničkim listom i AI oznakom (VIREAS na klik), OJN: blok „Ukratko”, dijagram „Vi / REA Sjever”, filtar naručitelja.
- **Iz S1:** plave trake preko cijele širine (kontinuitet s brošurom), okvir „Agencija ukratko”, svijetle boje za mali tekst na plavoj (#B9DD94 i sl. iz S1 OBRAZLOZENJE), grupe usluge u 4 kategorije iz brošure, izbornik s vidljivim grupama ZA KOGA / ŠTO NUDIMO.
- **Iz S3:** numerirani koraci s oznakom tko radi korak („Radite vi / Radi agencija / Zajedno”), statusi (Otvoreno / Najavljeno / Zatvoreno, uvijek ikona + tekst), redovi s rokovima, obrazac s greškama uz polje i u sažetku, jednostavan jezik i veća čitljivost na stranicama za građane, mobilna traka „Nazovite · Pretraga · Izbornik”.
- Rokovi 15. 4. i 1. 6. 2027. su interni prodajni rokovi: **ne prikazivati** kao javne rokove; koristiti `[službeni kalendar postupka — u pripremi]`.
- „Poduzeća” nisu u glavnom izborniku (K2 nije potvrdio dvije usluge); 7 stavki.

Ulazi: `03_dizajn/smjerovi/S1|S2|S3/` (HTML, OBRAZLOZENJE.md, S2 `_izvor/`), `02_strategija/PROJEKTNI_ZADATAK_UX_UI.md`, `informacijska-arhitektura.md`, `sadrzajni-koncept.md`, `ulazi/interni-materijali/POTVRDENO_iz_materijala.md`, `ulazi/brand/`.

## Dio 1 (ovaj agent): design system + ključni predlošci + specifikacija

Izlazi:
1. `03_dizajn/design-system/`: `tokens.css` (boje s izračunatim kontrastnim parovima, tipografija — Hanken Grotesk lokalno ili Google Fonts uz fallback, razmaci, radijusi, sjene, z-indeksi, prijelomne točke, pokret i `prefers-reduced-motion`), `komponente.css`, `komponente.html` (žive komponente sa svim stanjima: gumbi, poveznice, polja, greške, oznake statusa, koraci, kartice/redci usluga, brojke, „Ukratko”, „Agencija ukratko”, tablice, filtri, karta, zaglavlje/izbornik desktop i mobitel, podnožje, krušne mrvice, preskočna poveznica, obavijest o kolačićima s jednakim „Odbij”), `README.md` (pravila upotrebe, što se ne smije).
2. `03_dizajn/predlosci/` (dijele CSS iz design-systema preko relativne putanje): `naslovnica.html`, `usluga-ojn.html`, `publika-gradovi-i-opcine.html`, `publika-gradani.html` (S3 jezik), `vodic.html` (vodič za građane: sufinanciranje obnove obiteljske kuće — struktura i koraci, sadržaj `[u pripremi]` gdje nije potvrđen).
3. `03_dizajn/SPECIFIKACIJA.md` za developera: mreža i prijelomne točke, komponente → blokovi CMS-a (popis), ponašanje (izbornik, karta, filtri, obrasci, VIREAS na klik), pristupačnost po komponenti, proračun performansi, popis predložaka i stanje (gotov / u dijelu 2), otvorena pitanja.
4. Snimke `03_dizajn/predlosci/snimke/` na 1440 i 390 px, pregledane i popravljene.
5. `03_dizajn/SAZETAK-F3.md` (≤ 400 riječi, zaglavlje HANDOFF).

Dio 2 (ostali predlošci: projekt, referenca/studija slučaja, vijest, popis novosti, popis projekata, znanje i alati, stranica alata PITAI, o agenciji, kontakt, 404, EN naslovnica, pretraga) radit će drugi agenti nakon tebe, isključivo iz tvog design systema — zato ga napravi potpunim i dokumentiranim.

Pravila: `00_projekt/PLAN.md` § 4 i pravila iz `BRIEF_F3_smjerovi.md` (brojke samo iz POTVRDENO, bez fotografija, WCAG 2.2 AA, zelena nikad tekst na bijelom). Ne pokreći git. Vrati status, sažetak ≤ 300 riječi, popis datoteka.
