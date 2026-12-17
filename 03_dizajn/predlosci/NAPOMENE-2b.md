---
agent: A3
zadatak: F3 sinteza, dio 2b — servisni i okvirni predlošci (T10–T17)
faza: F3
status: gotovo
datum: 2026-12-17
ulazi: [03_dizajn/BRIEF_F3_dio2.md, 03_dizajn/SPECIFIKACIJA.md, 03_dizajn/design-system/README.md, ulazi/interni-materijali/POTVRDENO_iz_materijala.md, ulazi/interni-materijali/pitai-list-1.png, ulazi/postojeca-stranica/dokumenti.csv, ulazi/postojeca-stranica/inventar.csv, 01_istrazivanje/metodologija/pristupacnost.md, 02_strategija/informacijska-arhitektura.md]
---

# Napomene uz dio 2b

Oznake: [Č] činjenica · [R] preporuka · `[PROVJERITI]` nepotvrđeno.

## 1. Predlošci

| # | Datoteka | Izvor | Sastav (postojeće komponente) |
|---|---|---|---|
| T10 | `dokumenti.html` | `_izvor/dokumenti.tpl.html` | `.page-head` + „Najčešće traženo” (`.dl-link`) · `.filter` (naziv, skupina, vrsta, godina) · `.results-meta` · `.table--stack` · `.pager` · `.two-col` (pristup informacijama, starija dokumentacija) |
| T11 | `kontakt.html` | `_izvor/kontakt.tpl.html` | `.channels` + `.offices` gore · `.task-list` „Možda vam brže pomaže” (savjet građanima, OJN, ZPPI, mediji) · obrazac (`data-validate`, `.error-summary`, `.confirm`) + `.form-aside` |
| T12 | `alati.html` | `_izvor/alati.tpl.html` | `.tool--light` grupirano po korisniku (općine / građani / naručitelji) · `.checks` „Kako koristimo AI” |
| T12 | `alat-pitai.html` | `_izvor/alat-pitai.tpl.html` | `.layout-aside` + `.keybox--sticky` · `.toc` · `.block` × 6 · `.checks` / `.checks--not` · `.chat` (statični primjer iz letka) · `.steps` + `.who` · `.case` (Legrad) · `.faq` · `.checked` · `.cta-band` |
| T13 | `javni-pozivi.html` | `_izvor/javni-pozivi.tpl.html` | `body.plain` · tablica značenja statusa · `.filter` (publika, status) · `.rgroup` po statusu · `.call-list` · `.notice--warn` (zastario podatak) |
| T14 | `pretraga.html`, `pretraga-prazno.html` | `_izvor/pretraga.tpl.html` (varijante `<!--V:…-->`) | `.finder` · `.results-meta` (+ sinonim) · `.toc` „Vrste rezultata” · `.rgroup` + `.task-list--1` · prazno: savjeti, `.chip`, kontakt, `.audiences` |
| T15 | `404.html` | `_izvor/404.tpl.html` | poruka + `.finder` + `.audiences` + kontakt; `noindex` |
| T16 | `en-naslovnica.html` | `_izvor/en-naslovnica.tpl.html` | `lang="en"`, vlastito EN zaglavlje i podnožje · `.hero` + `.idcard` · `.notice` (EN je za partnere) · `.stat-band` · `.checks` (4 područja) · `.table.proj` · `.news` · kontakt |
| T17 | `izjava-o-pristupacnosti.html` | `_izvor/izjava-o-pristupacnosti.tpl.html` | `body.plain` · `.layout-toc` + `.toc--side` · `.guide-sec` + `.prose` · `.table--stack` (nepristupačan sadržaj) · `.form-aside` (kontakt, 15 dana) · `.checked` |

Gradnja: `python3 -I -B _izvor/build_2b.py` (uvozi `build.py`, ne mijenja ga). Provjere: `NODE_PATH=/opt/npm-tools/node_modules node _izvor/snimke_2b.js` i `NODE_PATH=/tmp/a5/node_modules:/opt/npm-tools/node_modules node _izvor/axe_2b.js`.

## 2. Dodatak design systemu (`design-system/dodatak-2b.css`, `dodatak-2b.js`)

Za A0: prenijeti na kraj `komponente.css` kao odjeljke 44–47 i u katalog README § 8.

| # | Klasa | Zašto | Kako se koristi | Kontrast / pristupačnost |
|---|---|---|---|---|
| 44 | `.task-list--1`, `.task__type`, `.task__path` | rezultat pretrage treba redak „vrsta · putanja” iznad naslova i jedan stupac; `.task` je bio samo u dva stupca | `ul.task-list.task-list--1 > li.task` s `p.task__type.meta` (`.tag` + putanja), H3 s poveznicom, sažetak; putanja se skriva < 760 px | isti cilj i prsten retka kao `.task`; tinta-2 7,21 : 1 |
| 45 | `mark` | isticanje traženog pojma u sažetku | `<mark>` oko pogođenih riječi (poslužitelj) | #10212F na #FFF3D6 **14,87 : 1**; uz boju i podebljanje |
| 46 | `.rgroup` | skupine rezultata (pretraga po vrsti, pozivi po statusu) s brojem | `section.rgroup` > `h2` (naziv + `span.meta` broj, po želji `.status`) | `aria-labelledby` na H2; bez ploha |
| 47 | `.doc`, `td/th.doc-cell` | naziv dokumenta s ikonom preuzimanja, formatom i veličinom u istoj ćeliji | `th.doc-cell > div.doc` (ikona DL, poveznica s `.vh` „(PDF, 226 KB)”, `span.meta`) | čitač čuje format i veličinu u nazivu poveznice |
| — | `.checks--not` | „Što ne radi” bez zelene kvačice (sugerirala bi prednost) | `ul.checks.checks--not` s ikonom INFO | ikona `aria-hidden`, tinta-2 |
| JS | `dodatak-2b.js` | prepopunjen obrazac `kontakt.html?usluga=pitai` u prototipu | čita `?usluga=` i bira `<option value>`; prikazuje `#usluga-note` | u produkciji to radi poslužitelj; bez JS-a ručni odabir |

## 3. Odluke i otvorena pitanja

- [R] **Poveznice u zaglavlju i podnožju:** `build.py` ima Kontakt/Pretraga/EN/Izjava/dokumente kao `#`. `build_2b.py` ih na izlazu zamjenjuje stvarnim predlošcima i dodaje `aria-current` na Kontakt/Pretraga. A0 neka isto prenese u `build.py`.
- [R] **EN zaglavlje** je zasebno (jedna skupina izbornika prema IA § 3.2: About, Expertise, Projects, Tools, Team, News); HR i EN se ne miješaju, a prijelaz jezika je `lang`/`hreflang` poveznica.
- **Dokumenti:** naslovi su urednički očišćeni (npr. `Pravilnik o jednostavnoj nabavi_REA Sjever_20260813` → „Pravilnik o jednostavnoj nabavi (13. 8. 2026.)”). Veličine datoteka izmjerene HTTP HEAD zahtjevom na rea-sjever.hr 17. 12. 2026. [Č]. Oznaka „zamijenjen” na pravilniku iz 2025. je zaključak iz datuma `[PROVJERITI]`. Ukupan broj dokumenata nakon uklanjanja duplikata `[u pripremi]` (CSV ima 50 + 138 + 47 zapisa, s duplikatima).
- **Kontakt:** upiti idu na info@rea-sjever.hr (navedeno u obrascu i potvrdi). Poštanski broj Varaždina i radno vrijeme `[PROVJERITI]`. Zaštita od neželjenih poruka [R]: na poslužitelju (skriveno polje, ograničenje), bez CAPTCHA-e koja otežava pristupačnost.
- **PITAI:** sav sadržaj iz letka PITAI v3 [Č]; „Što ne radi” treća stavka, model plaćanja „Po ponudi”, okvirni broj dokumenata (navod naručitelja 300–500) i javna dostupnost pitai.opcinalegrad.hr `[PROVJERITI]`. PITAI je jasno odvojen od VIREAS-a. Na stranici nema pokretanja asistenta (alat živi na adresi općine).
- **Javni pozivi:** svi pozivi su primjer prikaza; pravilo „zatvoreni ostaju 6 mjeseci” `[PROVJERITI]`.
- **Pretraga:** primjer sinonima („nabava struje” → objedinjena javna nabava) pokazuje zahtjev iz SPECIFIKACIJA § 5; skupina Dokumenti nosi napomenu da je to vlastita nabava agencije, ne usluga OJN. Pretraživanje sadržaja PDF-ova `[PROVJERITI]` prema platformi.
- **404:** poslužitelj mora vratiti HTTP 404 (ne 200) i `noindex`.
- **Izjava o pristupačnosti:** struktura prema ZPM čl. 9 i Provedbenoj odluci (EU) 2018/1523; status usklađenosti, popis nepristupačnog sadržaja, datum, metoda, odgovorna osoba i adresa Povjerenika `[PROVJERITI]`. Rok odgovora 15 dana i nadzor Povjerenika za informiranje su iz `pristupacnost.md` [Č].

## 4. Provjereno (17. 12. 2026.)

- axe-core (WCAG 2.0/2.1/2.2 A i AA), 10 stranica × 1440 i 390 px: **0 kršenja** (`snimke/axe-2b.json`). „Nepotpuno: color-contrast” je tekst na oznaci `[u pripremi]` i plohama; parovi su iz README § 3.
- `snimke_2b.js` (`snimke/provjere-2b.json`): jedan H1 na svakoj stranici; nema ciljeva manjih od 24 px; nema bočnog pomicanja na 320, 390 i 1440 px; nema JS grešaka; najviše jedan primarni gumb na prvom ekranu; obrazac s greškama fokusira sažetak (4 greške); `?usluga=pitai` prepopunjava odabir.
- Snimke: prvi ekran i cijela stranica na 1440 i 390 za svih 10; stanja: obrazac s greškama, potvrda, prepopunjen obrazac, VIREAS na klik, ljepljivo „Ukratko” (PITAI), fokus retka u tablici i rezultatu, EN kolačići, javni pozivi bez JS-a.
- **Neprovjereno:** čitači zaslona, Safari/Firefox, zum 400 %.
