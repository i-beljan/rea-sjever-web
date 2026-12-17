---
agent: A6 (neovisni evaluator)
iteracija: 1 (ponovna procjena statičnih predložaka, prije programiranja)
datum: 2026-12-17
ulazi: [06_evaluacija/iteracija-1/BRIEF.md, 06_evaluacija/iteracija-0/BRIEF.md, 06_evaluacija/iteracija-0/IZVJESCE.md, 00_projekt/MASTER_PROMPT_v1.md, 00_projekt/EVALUACIJA_RUBRIKA.md, 02_strategija/neovisno/ciljne-skupine.md, 03_dizajn/predlosci/*.html (u pregledniku), https://rea-sjever.hr/]
izlazi: [IZVJESCE.md, ocjene.json, snimke/]
---

# Neovisna procjena dizajna, iteracija 1

## Preporuka

**Nova iteracija, kratka i ciljana. Ne treba ponovno otvarati arhitekturu ni sustav oblikovanja.**

Rezultat je **60,5 / 100** (iteracija 0: 49,5); prag je 90. Na statičnom prototipu može se provjeriti najviše 90 bodova (Performanse i Održavanje čekaju gradnju), a ostvareno je 60,5 od 90 (67 %). Potvrđenih kritičnih pogrešaka nema.

Sva tri kritična nalaza iz iteracije 0 su riješena (K1–K3). Od šest visokih, četiri su riješena, a dva djelomično (V1, V2). V5 (Google Fonts) je svjesno ostavljen za gradnju. Nisam našao funkcionalnu regresiju. Sedam od osam scenarija sada strukturno prolazi u najviše 3 klika. Prototip je u svim scenarijima bolji od postojeće stranice ili jednak njoj.

Prag ne može pasti zbog izgleda. Pada zbog tri stvari:

1. **Sadržaj koji samo agencija može dati**: 369 oznaka u uglatim zagradama u 41 predlošku. Blokovi „Kako teče” prazni su na 6 od 7 novih predložaka usluga. Rok i naknada za OJN još nisu upisani.
2. **Novi vizualni kvarovi u novim predlošcima**: ikona preko cijelog ekrana na stranicama događaja i ikone od 97 i 155 px na stranici „Za medije”. Dodaju se 17 pogrešaka u W3C validatoru.
3. **Stavke koje se mogu provjeriti tek u gradnji**: Schema, canonical, lokalni fontovi, Lighthouse i CMS.

Prva dva treba riješiti prije gradnje. Za drugu točku dovoljan je jedan dan rada A3. Za prvu treba jedan krug potvrda s nositeljima usluga.

## Kako je testirano

- Playwright + Google Chrome. Svih 41 predložak učitan je na 1440×900 i 390×844 (mobilni način s dodirom), uz pune snimke. Bočno pomicanje provjereno je i na 320, 360 i 430 px te na 720 px (zamjena za zoom 200 %).
- Scenarije sam prošao skriptom koja klikće po vidljivom tekstu, kao korisnik. Zapisi: `snimke/scen.log` i `snimke/scen2.log`. U `scen.log` nekoliko koraka za 1440 px (EN, „Our team”, „Tim i stručnost”) i jedan za 390 px (Građani) nije uspjelo. Uzrok je bio moj selektor, a ne stranica; ti su koraci ponovljeni u `scen2.log`.
- axe-core (WCAG 2.0/2.1/2.2 A i AA + best-practice) na 82 učitavanja. pa11y (WCAG2AA) na 6 predložaka. Tipkovnica: mega izbornik (Tab, Enter, Esc, povrat fokusa), mobilni izbornik (Esc) te Tab kroz 5 predložaka uz provjeru vidljivosti fokusa.
- **W3C Nu validator (vnu.jar)** na svih 41 predložak. U iteraciji 0 ovo nije bilo moguće, sada je provjereno: `snimke/vnu-greske.txt`.
- Obrasci: prazno slanje i slanje s testnim podacima (test@example.test) na savjetovanju; prazno slanje na OJN-u.
- Konzola: 0 pogrešaka na 41 predlošku, provjereno bez axea. Pogreške CORS-a koje se vide uz axe dolaze od samog axea na `file://` i nisu greške stranice.
- Lighthouse mobilno, 3 pokretanja na lokalnom poslužitelju, samo **indikativno** (`snimke/lighthouse-indikativno.json`). Ne boduje se.
- Postojeća stranica: curl naslovnice, „O nama”, „Naš tim”, višestambenih zgrada i dviju vijesti (1. 12. i 8. 12. 2026.). S njima sam usporedio činjenice u prototipu.
- **Vremena su stručna procjena, a ne mjerenje s korisnicima**: oko 5 s po kliku i 6–10 s po pregledanom ekranu. Test s korisnicima (U11) nije proveden.

## Status nalaza iteracije 0

| # | Nalaz iteracije 0 | Status | Dokaz u iteraciji 1 |
|---|---|---|---|
| K1 | Nema predloška za višestambene zgrade ni za događaj | **Riješeno** (struktura) | `vodic-visestambene.html` (status financiranja, 5 koraka, „Kako pomažemo”, izvori) i `dogadaj-radionica-visestambene.html`; S4 u 2 klika. Sadržaj koraka 2 i 3 je `[PROVJERITI]` (vidi N2). |
| K2 | Konverzija „Zakažite besplatno savjetovanje” vodi na #; otvoreni poziv nema stranicu | **Riješeno** | `savjetovanje.html?tema=…#zakazi`: tema unaprijed odabrana, izbor grada, validacija, potvrda „Upit je poslan”. `javni-poziv-enu-5-26.html`: činjenice se podudaraju s vijesti agencije od 8. 12. 2026. (600 €/kW, najviše 50 %, od 17. 12. 2026. u 9:00, NIAS). |
| K3 | Mobilni izbornik nema usluga; „Sve usluge” ne postoji | **Riješeno** | Akordeon „Usluge” s 11 usluga i „Sve usluge” (`S7-390-3-izbornik-usluge-390.png`); `usluge.html` postoji. |
| V1 | Postojeći sadržaj (SECAP, propisi) nije prenesen | **Djelomično** | SECAP: rok od dvije godine i izvješćivanje svake dvije godine preneseni su s izvorom; ISGE: ZEU NN 155/25 s izvorom. **Tablica obveza na `publika-gradovi-i-opcine.html#obveze` i dalje ima `[propis u pripremi]` u 3 od 4 retka, i to za ISGE, iako `usluga-isge.html` navodi propis.** Isti podatak nije jedan izvor. |
| V2 | Samo 1 od 11 usluga ima predložak | **Većinom riješeno** | 7 predložaka usluga + PITAI. Tri usluge („Priprema energetskih projekata”, „Lokalni programi obnove kuća”, „Energetsko savjetovanje mještana”) vode na sidro u popisu s `[stranica usluge u pripremi]`. T3 je dokazan na planskim dokumentima. |
| V3 | Nema tima, kontakta za medije, EN dubine | **Riješeno** (struktura) | `tim.html` (tko vodi koju uslugu), `za-medije.html` (Nikola Terzić, e-pošta, činjenice s datumom, logotipi), `en-o-nama.html` (stručnost s dokazom, tim), `en-projekt.html`. Otvoreno: kontakt za projektnu suradnju, PIC, mobitel za novinare `[PROVJERITI]`. |
| V4 | Neusklađene brojke | **Riješeno** | `o-agenciji.html#brojke` definira 230+, 121 (20 + 101), 50+ i 23. „72 reference” i „8 županija” su svjesno uklonjeni. Ista definicija je u HR i EN. |
| V5 | Fontovi s Googlea (GDPR) | **Nije** (odgođeno za gradnju) | Svih 41 predložak i dalje šalje zahtjeve na fonts.googleapis.com i fonts.gstatic.com. Prihvatljivo za prototip, kritično u produkciji. |
| V6 | Nema ulaza za poduzeća | **Riješeno** | „Poduzeća” u izborniku i na naslovnici. `publika-poduzeca.html` je pošten: klimatsko potvrđivanje s primjerima, a ostale dvije stavke su označene kao nepotvrđene, bez obećanja. |
| S1 | Pretraga s naslovnice ne vodi na rezultate | **Riješeno** | `pretraga.html?q=…` (rezultati su statični primjer). |
| S2 | „Za medije” i „Novinar ste” vode na različita mjesta | **Riješeno** | Obje vode na `za-medije.html`. |
| S3 | Mobilna naslovnica 15 ekrana; karta „mišem” | **Riješeno** | 10,0 ekrana. Na mobitelu karta je zamijenjena izborom grada i gumbom „Prikaži kartu”; „mišem” više ne piše. |
| S4 | Nema JSON-LD, canonical, hreflang ni og: | **Nije** (odgođeno za gradnju) | 0 JSON-LD, 0 canonical, 0 og: na 41 predlošku; hreflang samo na 3 EN predloška, ne i na HR paru. |
| S5 | „Studija slučaja” vodi na # | **Riješeno** | Vodi na `referenca-secap-sredisnja-podravina.html`. |
| S6 | EN tablica bez uloga | **Riješeno** | EN tablica ima program, ulogu, trajanje i zadnju aktivnost, isto kao HR. |
| Nisko | axe „region” (poveznica za preskakanje izvan orijentira) | **Nije** | 1 moderate na svim predlošcima osim indexa. |
| Nisko | Motiv kompasa nije iskorišten | **Nije** | Nije uvjet. |

**Regresije:** funkcionalnih nema. Prednosti iz iteracije 0 i dalje rade: OJN (okvir „Ukratko”, rokovi, obrazac s unaprijed odabranom uslugom), status poziva s datumom provjere, odvojeno ostvareno i planirano te sustav fokusa. Nove greške nisu u starim predlošcima, nego u novima (N1, N4).

## Scenariji

Legenda: klikovi se broje od naslovnice. Na mobitelu je otvaranje izbornika jedan dodir.

| Scenarij | 1440 px | 390 px | Procjena vremena | Ishod | Snimke |
|---|---|---|---|---|---|
| S1 Načelnik, OJN | Naslovnica → „Nabava struje i plina” → „Iskažite interes”: **2** | isto: **2** | 20–30 s / 25–35 s | **Prolazi navigacijski; glavno pitanje bez odgovora.** Rok, razdoblje, trajanje i naknada su `[u pripremi]`, tablica rokova je „primjer”. Prvi redak „Aktualno” na naslovnici također je primjer s oznakom. Obrazac: prazno slanje označi 3 polja. | `S1-1-usluga-vrh-*`, `S1-2-rokovi-*`, `S1-4-validacija-*` |
| S2 Pročelnik, dokumenti | Naslovnica → „Što općina mora po zakonu?” → SECAP: **2**; ili mega izbornik → SECAP: **2** | izbornik → Usluge → SECAP: **3** | 25–35 s / 30–45 s | **Prolazi.** SECAP ima okvir „Ukratko” (za koga, model plaćanja, rok), zakonsku osnovu s izvorom i datumom provjere, studiju slučaja i obrazac. Nedostaje „Kako teče” (`[korak 1: naziv u pripremi]`) i raspon cijene. Tablica obveza i dalje je većinom `[propis u pripremi]`. | `S2-1-obveze-*`, `S2-2-secap-*`, `S2-3-mega-1440`, `S2-3-izbornik-usluge-390` |
| S3 Građanin, sufinanciranje | Naslovnica → „Obnova kuće” → „Zakažite besplatno savjetovanje” → obrazac: **2**; ili naslovnica → EnU-5/26: **1** | isto: **2** / **1** | 30–45 s / 40–55 s | **Prolazi.** Stranica poziva odgovara na pitanje u „Kratkom odgovoru” (iznos, razdoblje ugradnje, početak prijava). Obrazac ima unaprijed odabranu temu, sažetak grešaka i potvrdu. Zapinjanje: na mobitelu je CTA u vodiču tek na 4,8 ekrana. „Gdje živite?” nije validiran, iako o njemu ovisi besplatnost (N6). | `S3-1-vodic-*`, `S3-3-enu-*`, `S3-5-obrazac-greske-*`, `S3-6-obrazac-poslano-*`, `S3-7-drugo-mjesto-*` |
| S4 Suvlasnik, višestambena | Naslovnica → redak „Obnova višestambene zgrade…” → vodič → savjetovanje: **2**; ili Građani → Obnova višestambene → savjetovanje: **3** | **2**; preko izbornika **4** | 30–45 s / 45–60 s | **Prolazi strukturno, sadržajno djelomično.** Status (MPGI zatvoreno od 2022., HBOR najavljeno za 2027.) je točan i s izvorom; podudara se s vijesti agencije od 1. 12. 2026. Glavna pitanja suvlasnika (potrebna većina za odluku, popis dokumentacije) su `[PROVJERITI]`; materijala za sastanak suvlasnika nema. **Stranica događaja ima ikonu preko cijelog ekrana (N1).** | `S4-1-vodic-visestambene-*`, `S4-2-dogadaj-*`, `S4-3-savjetovanje-*`, `N1-dogadaj-ikona-*` |
| S5 Međunarodni partner | EN → „Our team”: **2** (imena, uloge, područja, kontakti); EN → REDESIGN: **2** | izbornik → English → „Our team”: **3** | 30–45 s / 40–55 s | **Prolazi.** „Areas of expertise with evidence” i tablica projekata s ulogom su ono što partner traži. Ostala 4 EN projekta vode na # (primjerci istog predloška, prihvatljivo u prototipu). Otvoreno: kontakt za projektnu suradnju, PIC, jezici i životopisi. | `S5-1-en-*`, `S5-2-en-team-*`, `S5-3-en-projects-*`, `S5-4-en-projekt-*`, `S5-5-tim-*` |
| S6 Novinar | Kontakt → „Novinar ste” → Za medije: **2**; podnožje: **1** (na 8,1 ekrana) | izbornik → Za medije: **2** | 20–30 s / 20–30 s | **Prolazi.** Imenovana osoba s e-poštom iznad pregiba, činjenice s datumom, logotipi, najnovije vijesti, tema → stručnjak. Zapinjanje: na desktopu „Za medije” nije u gornjoj traci. Ikone za preuzimanje imaju 97 i 155 px i nema pregleda loga (N1). Mobitel za novinare je `[PROVJERITI]`. | `S6-1-za-medije-*`, `S6-2-kontakt-novinar-*`, `S6-3-logotipi-*` |
| S7 Samo mobitel | — | **Prolazi** | — | Nema bočnog pomicanja na 320–430 px ni na 720 px. Izbornik ima sve usluge u akordeonu, Esc ga zatvara, `aria-expanded` je ispravan. Naslovnica ima 10 ekrana. Tri cilja dodira su ispod 24 px (oznaka na `projekt`, dvije poveznice), što je zanemarivo. | `S7-390-*`, `390-*-full.png` |
| S8 Urednik u CMS-u | — | — | — | **Neprovjereno (0).** Model je i dalje razumljiv: tipizirana polja, zadnja i sljedeća provjera, odgovorna osoba. Dobro je što blokovi bez sadržaja nisu prikazani prazni („Dotad ih ne prikazujemo praznima”) i što su brojke jedan izvor (`o-agenciji#brojke`). Rizik ostaje: mnogo vremenski osjetljivih polja za jednog urednika. | — |

**Usporedba s rea-sjever.hr:** prototip je sada bolji i za suvlasnike (stara stranica: poziv iz 2022., bez radionice, bez koraka) i za tim (stara stranica: kontakti u slikama, `perko.jpg`, `mandic.jpg`; prototip: tablica „tko vodi koju uslugu” kao tekst). Postojeća stranica nema predloška ni za medije ni za poduzeća s primjerima. Ostaje lošiji samo po jednom: postojeća „O nama” ima bogatiji popis područja i referenci (Living Lab, EPC rasvjeta, Procura+), a prototip dio toga drži pod `[to be confirmed]`.

## Novi i preostali nalazi

### Visoko

| # | Nalaz | Dokaz | Odgovoran |
|---|---|---|---|
| N1 | **Nedimenzionirane SVG ikone u novim predlošcima.** Ikona vanjske poveznice „Prikaži na karti” ima 760 px na 1440 i 354 px na 390, odnosno cijeli ekran, na `dogadaj-radionica-visestambene.html` i `dogadaj-primjer-prijave-otvorene.html`, a to je odredište S4. Ikone za preuzimanje loga na `za-medije.html` imaju 97 i 155 px, a pregleda loga nema. Ruši dojam pouzdanosti baš na stranicama za suvlasnike i novinare. | `N1-dogadaj-ikona-1440.png`, `N1-dogadaj-ikona-390.png`, `S6-3-logotipi-1440.png`; skripta: SVG `viewBox 0 0 24 24` širi od 40 px samo na ta 3 predloška | A3 |
| N2 | **„Kako teče” je prazan na 6 od 7 novih predložaka usluga** (`[korak 1: naziv u pripremi]` … `[korak 3]` na ISGE, SECAP, planu rasvjete, AP EnU, klimatskom potvrđivanju i ZUO). Uz to OJN nema rok ni naknadu, a prvi redak „Aktualno” na naslovnici je primjer. Rubrika za sadržaj traži „kako teče” i „rok/trošak” za svaku uslugu. To je glavni razlog zašto S1 ne odgovara na pitanje načelnika. | `pregled-predlozaka.json` (oznake po predlošku); `S1-2-rokovi-*` | A2 (prikupljanje od nositelja usluga), naručitelj (potvrda) |

### Srednje

| # | Nalaz | Dokaz | Odgovoran |
|---|---|---|---|
| N3 | Isti podatak nije jedan izvor: tablica obveza za ISGE kaže `[propis u pripremi]`, a `usluga-isge.html` navodi ZEU NN 155/25 i „najmanje jednom mjesečno”. Isto vrijedi za plan rasvjete i AP EnU. | S2; `S2-1-obveze-*` | A2 (sadržaj), A4 (u CMS-u: obveza kao zaseban zapis koji čitaju i tablica i usluga) |
| N4 | W3C Nu: 17 pogrešaka u 4 predloška. `usluge.html` 14× `<p>` unutar `<span>`; preskočene razine naslova (`usluga-ojn` h2→h4, `publika-gradani` h1→h3); `autocomplete="street-address"` na `input` u `dogadaj-primjer-prijave-otvorene`. | `vnu-greske.txt` | A3 (A4 u gradnji) |
| N5 | 3 od 11 usluga nemaju stranicu i vode na sidro u popisu s `[stranica usluge u pripremi]`. Načelnik koji iz izbornika klikne „Energetsko savjetovanje mještana” ne dobije ni CTA ni opis. | link graf, `usluge.html` | A2 (odluka: stranica ili spajanje s drugom uslugom), A3 |
| N6 | Obrazac savjetovanja kaže „Sva polja su obvezna osim ako piše drugačije”, ali „Gdje živite?” nije validiran (prazno slanje označi samo ime i e-poštu). Upravo to polje odlučuje je li savjet besplatan. | `S3-5-obrazac-greske-390.png` | A3 |
| N7 | V5 i S4 iz iteracije 0 ostaju otvoreni (Google Fonts, Schema, canonical, hreflang na HR, og:). Ne blokiraju dizajn, ali bez njih SEO ne može preko 5/10. | `pregled-predlozaka.json` | A4 uz nadzor A5 |

### Nisko

- Na desktopu „Za medije” nije u gornjoj traci (Novosti, Kontakt, Pretraga, EN); u podnožju je na 8,1 ekrana. Odgovoran A3.
- U mobilnom vodiču za obnovu kuće prvi CTA je na 4,8 ekrana. Kratak CTA ispod „Kratkog odgovora” skratio bi put. Odgovoran A3.
- U `vodic.html` „Službena najava” i „Službeni tekst poziva” vode na #. Odgovoran A2.
- axe „region” (moderate) i dalje na svim predlošcima. Odgovoran A3/A4.
- Brojevi mobitela djelatnika su kao tekst na `tim.html`, `en-o-nama.html` i `publika-poduzeca.html`. Na postojećoj stranici kontakti su u slikama, a sadržaj slika nisam čitao. Treba potvrditi da su to isti, već objavljeni brojevi i da djelatnici pristaju na objavu u tekstu koji tražilice indeksiraju. Inače bi to bilo curenje osobnih podataka. Odgovoran A2 uz naručitelja.

## Procjena prema pitanjima iz MASTER PROMPTA

| Pitanje | Procjena |
|---|---|
| Brzina pronalaska | 1–3 klika za svih 7 provjerljivih scenarija na obje širine. Nijedna glavna putanja ne završava na #. |
| Razumljivost | I dalje najjači dio: „Kratki odgovor”, „Radite vi / Zajedno”, statusi s datumom. Novi predlošci održavaju isti ton. |
| Povjerenje | Pristup je uzoran (izvor, zadnja i sljedeća provjera, definicije brojki, poštena stranica za poduzeća). Stvarno stanje ga potkopava: 369 oznaka u zagradama, dvije ikone preko ekrana i prazni koraci usluga. |
| Jasnoća usluga | Struktura 4 × 11 je dosljedna u izborniku, na naslovnici i na `usluge.html`. Detalj postoji za 7 + PITAI, a „kako teče” samo za OJN. |
| Suvišni koraci | Malo ih je. Mobilni put suvlasnika preko izbornika ima 4 dodira (izravno s naslovnice 2). |
| Korisno ili dekorativno | Karta KKŽ na mobitelu je sada iza gumba, i to je ispravno. Dekorativno i štetno: N1. |
| Prepoznatljiv identitet | Bez promjene: dosljedno brendu, prepoznatljivo po paru boja i tipografiji, ne po obliku. |
| Korisna bez vizualnih efekata | Da. Sve funkcije su tekst, tablice, obrasci i poveznice. |
| Bolja od postojeće? | Da, u svim scenarijima. Izuzetak je širina popisa referenci na „O nama”, koja još čeka potvrdu. |

## Ocjene po rubrici

| Kriterij | Max | Bodovi | Status | Glavni dokaz |
|---|---:|---:|---|---|
| Korisnost za ciljne skupine | 20 | 14 | djelomično | 7 od 8 scenarija prolazi navigacijski bez slijepih ulica (S8 neprovjeren). Ipak, S1 i S4 ne daju odgovor na glavno pitanje (rok i naknada za OJN; većina za odluku i dokumentacija) |
| Korisničko iskustvo i navigacija | 15 | 12 | provjereno | Svaka usluga je u izborniku na obje širine i na naslovnici; pretraga vodi na rezultate; CTA na svakoj stranici usluge. Prepreke: 3 usluge bez stranice, „Za medije” samo u podnožju desktopa |
| Kvaliteta i struktura sadržaja | 15 | 8 | provjereno | Za koga, model plaćanja i kontakt postoje na svim uslugama. „Kako teče” postoji samo na OJN-u; rok i trošak većinom `[u pripremi]`; 369 oznaka; N3 nedosljednost. Prenesene činjenice (SECAP, ZEU, EnU-5/26, radionica) su točne |
| Vizualni identitet i originalnost | 10 | 7 | provjereno | Dosljedno brendu na 41 predlošku; N1 je vidljiv kvar u novim predlošcima; identitet bez loga samo po boji |
| Tehnička kvaliteta i funkcionalnost | 10 | 6 | djelomično | 0 pogrešaka u konzoli; 3 obrasca s validacijom i potvrdom; Nu: 17 pogrešaka u 4 predloška; N6; gradnje nema |
| SEO, GEO i AEO | 10 | 4,5 | djelomično | 41 jedinstveni naslov i opis, jedan H1 po predlošku, „Kratki odgovor” i FAQ; hreflang samo na EN; 0 Schema, canonical i og: |
| Mobilno iskustvo | 5 | 4,5 | provjereno | Nema bočnog pomicanja na 320–430 px; izbornik s uslugama; sve putanje rade; sitnice: CTA vodiča na 4,8 ekrana, N1 na mobitelu |
| Pristupačnost | 5 | 4,5 | provjereno | axe: 0 critical i 0 serious (82 učitavanja); pa11y WCAG2AA bez nalaza (6 predložaka); tipkovnica i Esc u izbornicima; fokus vidljiv; zoom 200 % bez bočnog pomicanja; izjava postoji. Ostaje 1 moderate (region) |
| Performanse | 5 | 0 | neprovjereno | Indikativno (ne boduje se): Lighthouse mobilno na statičnoj naslovnici, 3 pokretanja: rezultat 97, LCP 2,1 s, CLS 0,02, TBT 0 ms, 295 KiB |
| Održavanje i skalabilnost | 5 | 0 | neprovjereno | Nema CMS-a |
| **Ukupno** | **100** | **60,5** | | Prag 90; kriteriji ispod 80 %: korisnost, sadržaj, identitet, tehnička, SEO |

**Što treba da se Performanse i Održavanje mogu provjeriti:** izgrađena WordPress tema na testnom poslužitelju sa stvarnim sadržajem i lokalnim fontovima, Lighthouse mobilno (medijan 3) na naslovnici, usluzi, vodiču i novosti; te test s urednikom agencije (objava vijesti, novi projekt, izmjena usluge i ažuriranje statusa poziva, najviše 10 min po zadatku) uz pisane upute.

## Konkretne korekcije (iteracija 1b, prije programiranja)

| Prioritet | Korekcija | Odgovoran | Kriterij prihvaćanja (provjerava A6) |
|---|---|---|---|
| 1 | Popraviti N1: ograničiti veličinu SVG ikona unutar poveznica (globalno pravilo za `a > svg`); na `za-medije` dodati pregled loga na odgovarajućoj podlozi | A3 | nijedna ikona `viewBox 0 0 24 24` nije šira od 32 px ni na jednom predlošku |
| 2 | Krug potvrda s nositeljima usluga: koraci „Kako teče” (3–5 koraka po usluzi), rok i naknada za OJN, raspon cijene ili „po ponudi” s objašnjenjem, većina za odluku suvlasnika (s izvorom propisa) i popis dokumentacije | A2 + naručitelj | S1 i S4 daju odgovor na glavno pitanje; 0 oznaka u „Ukratko” i „Kako teče” na OJN, SECAP i vodiču za suvlasnike |
| 3 | Tablica obveza čita iste podatke kao stranice usluga (ZEU NN 155/25 za ISGE, plan rasvjete, AP EnU) | A2 (A4 u modelu sadržaja) | nema proturječja između `#obveze` i stranica usluga |
| 4 | Ispraviti 17 pogrešaka validatora | A3 | vnu: 0 pogrešaka |
| 5 | Odluka o 3 usluge bez stranice: kratka stranica T3 ili spajanje s postojećom (npr. savjetovanje mještana uz PITAI ili programe obnove) | A2 + A3 | svaka stavka izbornika vodi na stranicu s CTA-om |
| 6 | „Gdje živite?” obvezno, ili jasno označeno kao neobavezno s objašnjenjem; „Za medije” u gornju traku desktopa; CTA ispod „Kratkog odgovora” u vodičima | A3 | S3 i S6 bez zapinjanja |
| 7 | Potvrda objave mobitela djelatnika | A2 + naručitelj | zapisana odluka |
| 8 | Gradnja (ne blokira 1b): lokalni fontovi, JSON-LD (GovernmentOrganization, Service, FAQPage, Article, Event), canonical, hreflang HR↔EN, og:, sitemap; Lighthouse; test s urednikom | A4 uz nadzor A5 | SEO ≥ 8; Performanse i Održavanje izmjereni |

Ne mijenjati: informacijsku arhitekturu, ulaz po zadatku, predložak usluge T3 s okvirom „Ukratko”, predložak vodiča s „Kratkim odgovorom”, statuse poziva s datumom provjere, `o-agenciji#brojke`, stranicu za poduzeća koja ne obećava ono što nije potvrđeno, mobilni izbornik s akordeonom te sustav fokusa i obrazaca.

## Snimke i zapisi (`snimke/`)

- Puni predlošci: `1440-<predložak>-full.png` i `390-<predložak>-full.png` (82 datoteke).
- Scenariji: `S1-*` … `S7-*` po koracima i širini; `N1-dogadaj-ikona-1440.png` i `-390.png`; `S6-3-logotipi-*`.
- Tipkovnica: `kb-mega-fokus-1440.png`, `kb-naslovnica-fokus-aktualno-1440.png`.
- Zapisi: `scen.log`, `scen2.log` (koraci, href, položaj u ekranima); `pregled-predlozaka.json` (axe, visine, oznake, mrtve poveznice, vanjski hostovi i SEO oznake po predlošku i širini); `vnu-greske.txt`; `lighthouse-indikativno.json`.
