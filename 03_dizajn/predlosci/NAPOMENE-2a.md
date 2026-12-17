---
agent: A3
zadatak: F3 sinteza, dio 2a — predlošci sadržaja i dokaza (T2 Javne ustanove, T4, T5, T6, T7, T8)
faza: F3
status: gotovo
datum: 2026-12-17
ulazi: [03_dizajn/BRIEF_F3_dio2.md, 03_dizajn/SPECIFIKACIJA.md, 03_dizajn/design-system/README.md, 02_strategija/sadrzajni-koncept.md § 3, 5, 6, 02_strategija/informacijska-arhitektura.md § 6, ulazi/interni-materijali/POTVRDENO_iz_materijala.md, ulazi/postojeca-stranica/inventar.csv, rea-sjever.hr REST API (17. 12. 2026.)]
izlazi: [predlosci/publika-javne-ustanove.html, reference.html, referenca-secap-sredisnja-podravina.html, projekti.html, projekt.html, novosti.html, vijest.html, design-system/dodatak-2a.css]
---

# Napomene uz dio 2a

Oznake: [Č] činjenica · [R] preporuka · `[PROVJERITI]` nepotvrđeno.

## 1. Predlošci

| # | Datoteka | Izvor | Redoslijed blokova |
|---|---|---|---|
| T2 | `publika-javne-ustanove.html` | `_izvor/publika-javne-ustanove.tpl.html` | uvod + 2 brojke → Što trebate riješiti? (4) → Rokovi → Kako se ustanova uključuje u nabavu (koraci s „tko radi” + Što dobivate + CTA) → Česta pitanja ustanova → Dokaz (klimatsko potvrđivanje za ustanove) → Kontakt |
| T4 | `reference.html` | `reference.tpl.html` | uvod + 2 brojke → istaknuta studija slučaja → filtar (usluga, županija, vrsta naručitelja, godina) → brzi izbor po županijama → tablica (20/72) → paginacija → CTA traka |
| T5 | `referenca-secap-sredisnja-podravina.html` | `referenca-secap-sredisnja-podravina.tpl.html` | uvod | Ključni podaci (CTA) → 01 Ukratko (polazište, napravljeno, rezultat) → 02 karta 7 općina → 03 uloga agencije → 04 rezultat (ostvareno / otvoreno) + brojka 23 → 05 javni dokument, izjava samo uz suglasnost → 06 SECAP u istoj županiji → zadnja provjera → CTA traka |
| T6 | `projekti.html` | `projekti.tpl.html` | uvod → filtar (status, uloga, program, tema) → tablica 15/29 (projekt + puni naziv, program, trajanje, status, uloga, zadnja vijest) → obavijest (punionice nisu usluga) → za partnere |
| T7 | `projekt.html` (REDESIGN) | `projekt.tpl.html` | uvod | Ukratko (uloga, status, trajanje, program, partneri) → Na ovoj stranici → 01 problem i cilj → 02 što radi REA → 03 **ostvareno** (izrađeno + održano, s datumom i izvorom) → 04 **planirano** (ciljevi iz prijave) → 05 vijesti projekta → 06 partneri i financiranje → zadnja provjera |
| T8 | `novosti.html`, `vijest.html` | `novosti.tpl.html`, `vijest.tpl.html` | popis: filtar (vrsta, za koga, projekt, godina) → popis 12 → paginacija → za medije · vijest: vrsta + datum, H1, uvod, tekst **bez slike** | Povezano (projekt, uloga, publika, usluga) → objavljeno / izmjena / EN → još iz projekta |

Gradnja: `python3 -I _izvor/build_2a.py` (uvozi funkcije iz `build.py`, ne mijenja ga; u zaglavlju svojih stranica povezuje Javne ustanove, Projekti, Novosti i Reference). Provjere: `snimke_2a.js` → `snimke/provjere-2a.json`, `axe_2a.js` → `snimke/axe-2a.json`.

## 2. Podaci i odluke o sadržaju

- [Č] **Reference** (72 zapisa, 17 županija) su prepisane s popisa „Reference” na pet stranica usluga na rea-sjever.hr (AP EnU, SECAP, plan rasvjete, ISGE, klimatsko potvrđivanje). Županiju je dodao A3 prema sjedištu naručitelja. **Godina ne postoji ni na jednom popisu**, pa je stupac `[u pripremi]`, a filtar po godini onemogućen s objašnjenjem. Klimatsko potvrđivanje: uzeti samo projekti s imenovanim javnim naručiteljem. Privatni naručitelji nisu u prototipu, a fizička osoba s popisa ne smije se objaviti bez suglasnosti `[PROVJERITI]`.
- [Č] SECAP: na stranici piše „16 pojedinačnih i 1 zajednički” (7 općina) = 23, što se slaže s potvrđenom brojkom 23.
- [Č] **Projekti:** program, trajanje i vodeći partner prepisani su sa stranica projekata. „Vodeći partner” piše samo tamo gdje stranica projekta kao vodećeg partnera navodi REA Sjever (REDESIGN, CROSS-EV, One Sun, Climate Action Zlatibor). Za ostale piše „Partner”, jer projekt stoji na stranici agencije, a vodeći partner je netko drugi. **Opis rada i ostvareni rezultati ostaju `[u pripremi]`** dok ih voditelji ne potvrde (brief).
- [Č] Status se **računa iz datuma**: BauNOW, RuralMED Mobility, I-PRODER, OUR-CEE i ProcuraMED danas stoje pod „Aktualni projekti”, a završili su 2026. Predložak ih prikazuje kao „Završen”.
- [Č] FACTORENO i SKILLSBOOST SEE (LIFE) postoje samo u vijestima i nemaju stranicu projekta → status „U provjeri”, trajanje i uloga `[u pripremi]`.
- [Č] **REDESIGN, ostvareno / planirano:** stranica projekta navodi četiri stavke pod naslovom „Rezultati projekta”, a to su ciljevi iz prijave. U predlošku su pod „Planirano”. Pod „Ostvareno” je samo ono što vijesti imenuju kao izrađeno ili održano, s datumom događaja i poveznicom na vijest. Broj gradova i zgrada ostaje `[u pripremi]`.
- [Č/R] **Oznaka financiranja:** REDESIGN financira **EUKI** (European Climate Initiative). Prema našem razumijevanju, to je program njemačke savezne vlade, a ne EU `[PROVJERITI točan naziv ministarstva, logo i obveznu izjavu]`. Zato stranica projekta **nema zastavu EU**. Koristi se `.eu-label` bez `.eu-label__flag`, uz tekst programa. Pravilo za A4: zastava i „Sufinancira Europska unija” samo za programe EU (Interreg, LIFE, Horizon 2020, Erasmus+). EUKI i EGP (EEA Grants) imaju vlastitu oznaku prema pravilima programa. Polje „Oznaka financiranja” u tipu Projekt treba biti izbor (EU · EUKI · EGP · drugo), ne da/ne.
- [Č] Tijelo vijesti je skraćeni tekst vijesti od 11. 12. 2026. s rea-sjever.hr. Pri migraciji se prenosi cijeli tekst. Vrsta vijesti (vijest agencije, projektna vijest, najava, stručni članak) je prijedlog A3 prema IA § 6.4. Ostaje otvoreno je li „stručni članak” peta vrsta ili tema `[PROVJERITI]`.
- [Č] Javne ustanove: model plaćanja, obveza ISGE za ustanove i odgovori na česta pitanja su `[PROVJERITI]`. Brojke su samo 230+ i 50+ iz brošure.

## 3. Nove komponente (`design-system/dodatak-2a.css`)

| # | Klasa | Zašto | Kako | Kontrast |
|---|---|---|---|---|
| 44 | `.news-list` `.news-item` | `.news` (odjeljak 30) je mreža za 3 vijesti; popis od 10+ vijesti treba kronološki redak s datumom i sažetkom | `<ol class="news-list">` → `li.news-item` (datum `time`, vrsta `.tag` + projekt kao tekst, H3 s poveznicom, sažetak, strelica). Cijeli redak je cilj kao `.task`; **u retku nema druge poveznice** (projekt je tekst) | tinta 16,40; tinta-2 7,21; fokus retka kao `.task` |
| 45 | `.tag--done`, `.checks--plan` | ostvareno i planirano moraju se razlikovati oblikom i riječju, ne samo bojom (S4) | ostvareno: kvačica + `.tag.tag--done` „ostvareno”; planirano: iscrtkani krug (ikona `PLAN` u `build_2a.py`) + `.tag` „planirano” | zelena 700 na zelenoj 50: 5,74; tinta-2 na bijeloj: 7,21 |
| 46 | `.map--case` | karta na studiji slučaja ne smije prikazivati razrede suradnje, nego samo primjer | `figure.map--case` + SVG iz `map_parts()` s drugim `id` (ne pokreće JS karte). Istaknute JLS imaju klasu `hl`; tekstualni ekvivalent je u `figcaption`. Na mobitelu se natpisi neistaknutih općina skrivaju | bijeli natpis na plavoj: 8,15; tinta-2 na #E4E9EE uz bijeli obrub: 6,1; obrub županije ≥ 3 |
| 47 | `.chip-row`, `.chip .num`, `.chip[aria-current]` | brzi izbor „Reference po županijama” s brojem zapisa | `nav aria-label` + `a.chip` (GET na isti popis) | kao `.chip` |
| 48 | `.table .sub` | puni naziv projekta ispod akronima, projekt uz referencu, napomena uz status | `span.sub` u ćeliji | tinta-2 7,21 |
| 48b | poveznice u ćelijama, `dd` i `.dl-link` | poveznica uz `.sub` nije „u rečenici”, pa treba 24 px | `inline-block`, `min-height: 24px` | — |
| 48c | `.table .cell` | u `.table--stack` (< 760 px) druga linija ćelije padala je u stupac oznake | `build_2a.py` automatski omata sadržaj svake ćelije s `data-l` u `span.cell`. [R] A0: isto pravilo u `komponente.css` i u izlazu CMS-a | — |
| 49 | `.article` | tijelo vijesti: manji H2 u tekstu, mjera 760 px, mjesto za sliku 16 : 9 kad postoji | `article.article` + `.prose` | — |

## 4. Provjereno [Č, 17. 12. 2026.]

- axe-core (WCAG 2.0/2.1/2.2 A i AA), 7 stranica × 1440 i 390 px: **0 kršenja** (`snimke/axe-2a.json`). Oznaka „nepotpuno: color-contrast” odnosi se na plohe koje axe ne računa (`.ph`, karta, plava traka). Parovi su u README § 3 i u tablici gore.
- `snimke_2a.js`: jedan H1 na svakoj stranici, nema ciljeva manjih od 24 px, nema bočnog pomicanja na 320, 390 i 1440 px, nema JS grešaka (`snimke/provjere-2a.json`).
- Snimke: prvi ekran i cijela stranica na 1440 i 390 za svih 7 predložaka; fokus na retku novosti; „Ostvareno” uz ljepljivo „Ukratko”; projekti na 390 px bez JS-a.
- **Neprovjereno:** čitači zaslona, Safari i Firefox, zum 400 %.

## 5. Za A0 / A4

1. Spojiti odjeljke 44–49 u `komponente.css` i katalog README § 8. U SPECIFIKACIJA § 4 označiti T2 Javne ustanove, T4, T5, T6, T7 i T8 kao gotove.
2. [R] Na mobitelu filtar s 4 polja zauzima cijeli prvi ekran (Novosti, Projekti). Prijedlog: ispod 760 px filtar sklopljen u `details` („Filtriraj · 0 odabrano”), a na desktopu otvoren. Odluka ostaje A0 jer to mijenja i postojeći uzorak na OJN-u.
3. Gumb „→” u paginaciji: u gotovim predlošcima ima `aria-label`, pa axe javlja „label-content-name-mismatch” (nepotpuno). U 2a je strelica `aria-hidden`, a uz nju je skriveni tekst „Sljedeća stranica”. Isto preporučujem u `komponente.css` i u primjeru.
4. Tip Projekt: polje „Oznaka financiranja” kao izbor (vidi § 2). Polje „Ostvareni rezultati” ostaje odvojeno od „Ciljeva”. Polje „Zadnja vijest” se računa iz relacije Vijest → Projekt.
5. Tip Referenca: godina je obvezna. Bez nje filtar po godini ostaje onemogućen.
