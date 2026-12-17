# REA Sjever · design system v1.0

Sinteza F3, 17. 12. 2026. (ADR-021: S2 kao osnova + S1 + S3). Autor: A3. Ovaj dokument je **ugovor** za dio 2 sinteze (ostali predlošci) i za A4 (razvoj). Ako nešto ovdje nije opisano, ne izmišljaj novu komponentu: složi postojeće ili dopiši komponentu ovdje, sa stanjima i pristupačnošću.

## 1. Vodeća ideja: „Provjerljivo”

Svaka tvrdnja na stranici ima **brojku s datumom stanja i izvorom**, **korak s oznakom tko ga radi** ili **rok sa statusom**. Identitet ne nose fotografije ni ilustracije, nego ti elementi, plava traka iz brošure i karta suradnje.

| Iz smjera | Što je preuzeto | Komponente |
|---|---|---|
| **S2** (osnova) | mirne bijele plohe, tanke crte, monospace za metapodatke, indeks odjeljka; karta suradnje; brojke kao očitanja; alati kao proizvodi s tehničkim listom; „Ukratko”; dijagram „Vi / REA Sjever”; filtar naručitelja | `.sec-head`, `.map`, `.stat`, `.tool`, `.keybox`, `.lanes`, `.filter` |
| **S1** | plave trake preko cijele širine (brošura), zelene brojke na plavoj, „Agencija ukratko”, 4 grupe usluga, izbornik s vidljivim skupinama ZA KOGA / ŠTO NUDIMO, svijetla zelena #B9DD94 za mali tekst na plavoj | `.band`, `.stat-band`, `.idcard`, `.svc`, `.nav__group`, `.mega` |
| **S3** | numerirani koraci s „Radite vi / Radi agencija / Zajedno”, statusi s oblikom i riječju, redak roka s velikim datumom, obrazac s greškama uz polje i u sažetku, jednostavan jezik i veći tekst za građane, „Nazovite · Pretraga · Izbornik” na mobitelu | `.steps`, `.who`, `.status`, `.deadline`, `.error-summary`, `body.plain`, `.m-actions` |

## 2. Datoteke

| Datoteka | Sadržaj |
|---|---|
| `tokens.css` | sve vrijednosti: boje (brand, neutralne, stanja, karta, semantičke), tipografija, razmaci, mreža, oblik, sjena, dimenzije interakcije, slojevi, pokret, prijelomne točke (komentar) |
| `komponente.css` | 66 numeriranih odjeljaka (1–43 dio 1, 44–58 dio 2, 59–65 iteracija 1, 66 iteracija 1b); svaki ima komentar: namjena · stanja · pristupačnost |
| `komponente.js` | ponašanje (progresivno poboljšanje, ~10 KB, bez biblioteka): mobilni izbornik, panel Usluge, AI na klik, karta, provjera obrasca, „Gdje živite?”, kolačići, „Na ovoj stranici”, prepopunjen obrazac (`?usluga=`), filtar sklopljen na mobitelu |
| `komponente.html` | žive komponente sa svim stanjima (zadano, hover, fokus, aktivno, onemogućeno, greška) |
| `assets/logo-color.svg`, `assets/logo-white.svg` | logo iz `ulazi/brand/` sa skraćenim koordinatama (22 KB); oblik i boje nepromijenjeni |

Redoslijed učitavanja: `tokens.css` → `komponente.css` → (na kraju `<body>`, `defer`) `komponente.js`. U `<head>` ide jedna linija `document.documentElement.classList.add('js')` (bez nje mobilni izbornik bljesne otvoren).

Predlošci su u `../predlosci/`. Izvor je `../predlosci/_izvor/` (`python3 -I -B build_sve.py` gradi svih 40 predložaka (`gen_usluge.py` prije toga generira šest usluga) i `index.html`): zaglavlje, podnožje i ikone su na jednom mjestu. Mijenja se izvor, ne gotov HTML.

## 3. Boje i kontrasti

Pravila koja se ne krše:
1. **Zelena #7FBE41 nikad nije tekst na bijelom** (2,25 : 1). Na bijelom je samo ploha uz tamni sadržaj (broj koraka, fokus, crta).
2. Na plavoj #02528A zelena je **samo** za velike brojke i naslove (≥ 24 px ili ≥ 18,66 px podebljano; 3,63 : 1). Mali tekst na plavoj: bijela, `--c-green-300` #B9DD94 ili `--c-blue-100t` #D7E6F2.
3. Zeleni tekst na svijetlom: `--c-green-700` #3D6B17.
4. Status, greška i odabir **nikad samo bojom**: uvijek oblik ili ikona + riječ.
5. Bez gradijenata. Jedini uzorak je šrafura na karti (razred 1) i iscrtkani rub oznake `[u pripremi]`.
6. Komponente koriste semantičke tokene (`--text`, `--link`, `--rule`…), ne heksadecimalne vrijednosti.

Izračun (WCAG 2.x, `predlosci/_izvor/kontrasti.py`, 17. 12. 2026.):

| Prednji plan | Pozadina | Upotreba | Omjer | Prag | Rezultat |
|---|---|---|---:|---|---|
| `#10212F` | `#FFFFFF` | tinta: osnovni tekst | 16,40 : 1 | ≥ 4,5 | prolazi |
| `#10212F` | `#F4F7FA` | tinta na plohi | 15,25 : 1 | ≥ 4,5 | prolazi |
| `#10212F` | `#EEF4F9` | tinta na plavoj 50 | 14,79 : 1 | ≥ 4,5 | prolazi |
| `#4A5966` | `#FFFFFF` | tinta-2: sekundarni tekst, meta | 7,21 : 1 | ≥ 4,5 | prolazi |
| `#4A5966` | `#F4F7FA` | tinta-2 na plohi | 6,71 : 1 | ≥ 4,5 | prolazi |
| `#4A5966` | `#EEF4F9` | tinta-2 na plavoj 50 | 6,51 : 1 | ≥ 4,5 | prolazi |
| `#02528A` | `#FFFFFF` | plava: naslovi, poveznice, gumb | 8,15 : 1 | ≥ 4,5 | prolazi |
| `#02528A` | `#F4F7FA` | plava na plohi | 7,58 : 1 | ≥ 4,5 | prolazi |
| `#02528A` | `#EEF4F9` | plava na plavoj 50 | 7,35 : 1 | ≥ 4,5 | prolazi |
| `#013A63` | `#FFFFFF` | plava 900: hover poveznice | 11,75 : 1 | ≥ 4,5 | prolazi |
| `#FFFFFF` | `#02528A` | bijela na plavoj traci | 8,15 : 1 | ≥ 4,5 | prolazi |
| `#FFFFFF` | `#013A63` | bijela na plavoj 900 | 11,75 : 1 | ≥ 4,5 | prolazi |
| `#7FBE41` | `#02528A` | zelena na plavoj: SAMO veliki tekst/brojke | 3,63 : 1 | ≥ 3 | prolazi |
| `#7FBE41` | `#013A63` | zelena na plavoj 900: veliki tekst, crte | 5,23 : 1 | ≥ 3 | prolazi |
| `#B9DD94` | `#02528A` | zelena 300: mali tekst na plavoj | 5,37 : 1 | ≥ 4,5 | prolazi |
| `#B9DD94` | `#013A63` | zelena 300 na plavoj 900 | 7,74 : 1 | ≥ 4,5 | prolazi |
| `#D7E6F2` | `#02528A` | plava 100t: sekundarni tekst na plavoj | 6,40 : 1 | ≥ 4,5 | prolazi |
| `#D7E6F2` | `#013A63` | plava 100t na plavoj 900 | 9,23 : 1 | ≥ 4,5 | prolazi |
| `#10212F` | `#7FBE41` | tinta na zelenoj (broj koraka, gumb na tamnom) | 7,30 : 1 | ≥ 4,5 | prolazi |
| `#3D6B17` | `#FFFFFF` | zelena 700: status Otvoreno, kvačice | 6,34 : 1 | ≥ 4,5 | prolazi |
| `#3D6B17` | `#EFF6E7` | zelena 700 na zelenoj 50 (oznaka plaćanja, status) | 5,74 : 1 | ≥ 4,5 | prolazi |
| `#3D6B17` | `#F4F7FA` | zelena 700 na plohi | 5,89 : 1 | ≥ 4,5 | prolazi |
| `#7A4B00` | `#FFF3D6` | jantar: status Najavljeno | 6,72 : 1 | ≥ 4,5 | prolazi |
| `#7A4B00` | `#FFFFFF` | jantar na bijeloj | 7,41 : 1 | ≥ 4,5 | prolazi |
| `#4A5966` | `#EEF1F4` | status Zatvoreno | 6,36 : 1 | ≥ 4,5 | prolazi |
| `#B3261E` | `#FFFFFF` | crvena: greška | 6,54 : 1 | ≥ 4,5 | prolazi |
| `#B3261E` | `#FCEBEA` | crvena na crvenoj 50 | 5,67 : 1 | ≥ 4,5 | prolazi |
| `#5B4300` | `#FFF3D6` | oznaka [u pripremi] | 8,47 : 1 | ≥ 4,5 | prolazi |
| `#71808D` | `#FFFFFF` | rub kontrole (polja, odabir) | 4,06 : 1 | ≥ 3 | prolazi |
| `#71808D` | `#F4F7FA` | rub kontrole na plohi | 3,77 : 1 | ≥ 3 | prolazi |
| `#71808D` | `#EEF4F9` | rub kontrole na plavoj 50 | 3,66 : 1 | ≥ 3 | prolazi |
| `#10212F` | `#FFFFFF` | fokus unutarnji prsten (svijetle podloge) | 16,40 : 1 | ≥ 3 | prolazi |
| `#7FBE41` | `#02528A` | fokus vanjski prsten na plavoj | 3,63 : 1 | ≥ 3 | prolazi |
| `#FFFFFF` | `#02528A` | fokus unutarnji prsten na plavoj | 8,15 : 1 | ≥ 3 | prolazi |
| `#7FBE41` | `#013A63` | fokus vanjski prsten na plavoj 900 | 5,23 : 1 | ≥ 3 | prolazi |
| `#2F5A10` | `#7FBE41` | karta: razred 3+ uz razred 2 | 3,61 : 1 | ≥ 3 | prolazi |
| `#FFFFFF` | `#2F5A10` | karta: natpis na razredu 3+ | 8,11 : 1 | ≥ 4,5 | prolazi |
| `#10212F` | `#D3E8BC` | karta: natpis na razredu 1 | 12,52 : 1 | ≥ 4,5 | prolazi |
| `#10212F` | `#E4E9EE` | karta: natpis na razredu 0 | 13,42 : 1 | ≥ 4,5 | prolazi |
| `#7FBE41` | `#FFFFFF` | zelena na bijeloj: NIKAD tekst | 2,25 : 1 | ne za tekst | — |
| `#D5DEE6` | `#FFFFFF` | ukrasna crta: ne nosi značenje | 1,36 : 1 | ne za tekst | — |

## 4. Tipografija

- **Hanken Grotesk** (OFL), varijabilni 400–700, podskupovi latin + latin-ext (č, ć, đ, š, ž): 2 datoteke woff2, ukupno ~54 KB. U prototipu s Google Fontsa; **u produkciji lokalno** (`font-display: swap`, `preload` samo za latin-ext). Licenca HK Grotesk za web `[PROVJERITI]`; Hanken Grotesk je slobodna zamjena istog crteža.
- **Metapodaci** (stanje, izvor, oznake, indeks odjeljka, zaglavlja tablica): sistemski monospace (`--font-mono`), 13,5 px. Ne preuzima se ništa. Na stranicama za građane (`body.plain`) metapodaci prelaze u Hanken Grotesk 15 px, jer je monospace manje čitljiv.
- Ljestvica (fluidno 390 → 1440): display 36→60 · H1 32→52 · H2 26→40 · H3 20→24 · uvod 18→21 · tijelo 17→18 (građani 18→19) · mali 16 · meta 13,5 · brojke 40→56 (traka), 56→96 (istaknuta).
- Težine: 400 tekst, 550 izbornik, 650 naslovi i gumbi, 700 H1 i brojke. Brojke uvijek `tabular-nums`.
- Mjera retka najviše 68 znakova (`--measure`). Naslovi `text-wrap: balance`.
- Verzal samo u mono oznakama i nadnaslovima (razmak .08 em), nikad u rečenici.

## 5. Razmaci, mreža, prijelomne točke

- Razmaci: 4 · 8 · 12 · 16 · 24 · 32 · 48 · 64 · 96 (`--sp-1`…`--sp-9`). Odjeljci 56 → 96 px (`--section-y`).
- Mreža: 12 stupaca, sadržaj najviše 1280 px, razmak 24 px (18 px ispod 480). Tipični omjeri: uvod 7 : 5; zaglavlje odjeljka 7 : 5; usluga 8 : 4 (sadržaj + „Ukratko”); vodič 260 px + tekst ≤ 760 px.
- Prijelomne točke: **480** (jedan stupac, uži rub) · **760** (tablice se slažu u retke, krušne mrvice → „← roditelj”) · **900** (rasporedi u stupac, „Ukratko” ispod uvoda, dijagram → koraci) · **1100** (puni izbornik ↔ mobilni) · **1280** (najveća širina).
- Ciljevi dodira: najmanje 24 × 24 px za sve samostalne poveznice; 44–48 px za gumbe, izbornik, filtre i polja.

## 6. Fokus, pokret, slojevi

- **Fokus:** dvobojni prsten, unutarnji 3 px (`--focus-inner`: tinta na svijetlom, bijela na plavom) + vanjski zeleni 3 px. Na svakoj podlozi barem jedan prsten ima ≥ 3 : 1. Za klikabilne retke (rok, zadatak, novost) prsten je na cijelom retku (`:has(a:focus-visible)`). `forced-colors`: sistemska boja. Ljepljivo zaglavlje ne prekriva fokus (`scroll-padding-top`).
- **Pokret** samo kao odgovor na radnju: strelica 3–4 px na hover, okret strelice panela, isticanje na karti (160 ms). Nema animacije pri učitavanju, brojača od nule, slidera ni videa. `prefers-reduced-motion` gasi sve (i glatko pomicanje).
- **Slojevi:** sadržaj 0 · ljepljivi „Ukratko” 20 · zaglavlje 50 · panel/izbornik 60 · kolačići 80 · preskočna poveznica 100. Ništa ne pluta preko sadržaja.

## 7. Pravila za sadržajne elemente

**Brojke i datumi** (iz `02_strategija/sadrzajni-koncept.md` § 9): brojka samo iz tipa „Brojka” sa statusom „potvrđeno”; uz nju uvijek opis, „Stanje: mjesec godina.” i izvor jedan klik dalje; „+” samo ako izvor nema točan broj; datum „17. 12. 2026.” (d. m. gggg., uvijek s godinom), bez „uskoro”; iznosi u eurima.

**Statusi:** Otvoreno (puni krug) · Najavljeno (prazan krug) · Zatvoreno (crtica) · U provjeri (iscrtkani krug). Uz status uvijek „Zadnja provjera: datum”. Ako je provjera starija od 14 dana, uz zapis automatski ide `.notice--warn` „Podatak možda nije aktualan”.

**Model plaćanja** (`.pay`) je obvezan na svakoj usluzi: „Besplatno za građane gradova osnivača” (zelena), „Plaća naručitelj”, „Po ponudi” (plava).

**AI:** svaki AI alat ima tekstualnu oznaku „AI asistent” (`.tag--ai`), tehnički list s „Što ne radi” i gumb za pokretanje. Prije klika stranica ne učitava ništa od asistenta. PITAI i VIREAS se nikad ne miješaju.

**Fotografije:** nema stock fotografija. Ako naručitelj dostavi fotografije s pravima (U6): samo stvarni događaji i ljudi agencije, fiksni omjer 3 : 2 ili 16 : 9 (`aspect-ratio`, bez CLS-a), obvezni alt tekst, najviše jedna iznad pregiba, nikad tekst u slici. Bez slike predložak mora izgledati dovršeno (vijest bez slike je normalan slučaj).

**Ikone:** linijske, 24 × 24, potez 1,8–2, `currentColor`, inline SVG s `aria-hidden="true"`. Ikona nikad ne nosi značenje sama (uvijek uz riječ). Ikone u plavom krugu samo za 4 grupe usluga (kao u brošuri). Strelica = idi na stranicu; kvadrat sa strelicom = vanjska stranica (uz skriveni tekst „vanjska stranica”); strelica dolje = preuzimanje (uz format i veličinu).

**Karta:** SVG iz podataka (granice + razred po JLS-u iz CMS-a), nikad raster. Uz kartu uvijek tablica kao tekstualni ekvivalent, izvor, datum stanja i atribucija granica (geoBoundaries / © OpenStreetMap, CC BY-SA).

**`[u pripremi]`** (`.ph`) postoji samo do objave; produkcijski predložak ga ne smije prikazati (A4: validacija sadržaja odbija objavu s praznim obveznim poljem).

## 8. Katalog komponenti

Brojevi su odjeljci u `komponente.css`. „CMS blok” je prijedlog naziva bloka za urednika (detalji u `../SPECIFIKACIJA.md` § 3).

| # | Komponenta | Klasa | Stanja | Pristupačnost |
|---|---|---|---|---|
| 1 | Preskočna poveznica | `.skip` | skriveno, fokus | prva fokusabilna stavka (iza obavijesti o kolačićima ako je vidljiva) |
| 2 | Sadržaj u pripremi | `.ph` | — | samo prototip |
| 3 | Pomoćna traka, zaglavlje, izbornik, panel Usluge, mobilni izbornik | `.util` `.site-head` `.nav` `.nav__toggle` `.mega` `.m-actions` `.mnav` | zatvoreno, otvoreno, hover, aktivna stavka (`aria-current`), fokus | disclosure (`aria-expanded`, `aria-controls`), Esc zatvara i vraća fokus, klik izvan zatvara; skupine s `aria-labelledby`; bez JS-a mobilni izbornik otvoren |
| 4 | Krušne mrvice | `.crumbs` | — | `nav aria-label="Putanja"`, zadnja stavka `aria-current="page"` |
| 5 | Gumbi, tekstualna poveznica, vanjska poveznica, preuzimanje | `.btn` `--secondary` `--on-dark` `--ghost-dark` `--s` `--block`, `.tlink`, `.ext`, `.dl-link` | zadano, hover, fokus, aktivno, onemogućeno | jedan primarni po prikazu; `<a>` za navigaciju, `<button>` za radnju |
| 6 | Status, model plaćanja, tehnička oznaka, AI, tko radi, EU | `.status--open/soon/closed/check` `.pay` `.pay--paid` `.tag` `.tag--ai` `.who--you/us/both` `.eu-label` | — | oblik + riječ; nikad samo boja |
| 7 | Odjeljak, plava traka, tamni odjeljak, zaglavlje odjeljka s indeksom | `.section` `--alt` `--tight` `--dark` `.band` `.sec-head` | — | svaki odjeljak ima `aria-labelledby` na svoj H2 |
| 8 | Brojka; traka brojki | `.stat`; `.stat-band` | — | brojka je tekst, ne slika; izvor kao poveznica |
| 9 | Za koga radimo | `.audiences` | hover (strelica) | `nav` s naslovom |
| 10 | Što trebate riješiti? | `.finder` `.chip` | zadano, hover, fokus | `role="search"`, vidljiva oznaka, GET bez JS-a |
| 11 | Redak roka | `.deadlines` `.deadline` | hover, fokus retka | cijeli redak je cilj (poveznica u H3 + `::after`) |
| 12 | Grupe usluga (4) | `.svc` `.ic-circle` `.svc__fact` | — | svaka grupa `section` s H3 |
| 13 | Popis zadataka | `.task-list` `.task` | hover, fokus retka | kao 11 |
| 14 | Ukratko | `.keybox` `--sticky` | ljepljivo ≥ 900 px | `aside aria-labelledby`, CTA u njemu je jedini primarni na prvom ekranu |
| 15 | Agencija ukratko | `.idcard` | — | `dl` |
| 16 | Iz prakse | `.case` | — | velika brojka `aria-hidden`, ista informacija je u tekstu |
| 17 | Popis s kvačicama | `.checks` | — | `ul`; kvačica `aria-hidden` |
| 18 | Koraci s „tko radi” | `.steps` `.step` `.step__meta` | — | `ol` (broj čita čitač); oznaka „tko” je tekst |
| 19 | Dijagram Vi / REA Sjever | `.lanes` | samo ≥ 900 px | `aria-hidden`; isti sadržaj je u `.steps` |
| 20 | Na ovoj stranici | `.toc`, `.toc--side` | aktivni odjeljak (`aria-current="true"`) | `nav aria-labelledby` |
| 21 | Blok sadržaja s brojem | `.block` | — | broj je ukras uz H2 |
| 22 | Rasklopivo | `.faq` (`details/summary`) | zatvoreno, otvoreno, hover, fokus | izvorni `details`, bez JS-a |
| 23 | Tablica; složena na mobitelu | `.table` `.table--stack` | — | `caption`, `th scope`; `data-l` na ćeliji za oznaku na mobitelu; nema bočnog pomicanja |
| 24 | Filtar, broj rezultata, paginacija | `.filter` `.filter__grid` `.results-meta` `.pager` (strelice: `aria-hidden` + `.vh`, bez `aria-label`) | zadano, onemogućeno polje, trenutna stranica | `form method=get`; broj rezultata `aria-live="polite"`; `aria-current="page"` |
| 25 | Polja obrasca | `.field` `.input` `.select` `.textarea` `.choices` `.choice` `.field--error` `.error-msg` `.error-summary` `.confirm` `.form-aside` | zadano, hover, fokus, greška, onemogućeno, potvrda | oznaka iznad polja, `aria-describedby` na uputu i grešku, `aria-invalid`, sažetak dobiva fokus i ima poveznice na polja, `autocomplete` |
| 26 | Obavijest | `.notice` `--warn` | — | ikona + tekst |
| 27 | Zadnja provjera | `.checked` | — | — |
| 28 | Tehnički list alata; primjer razgovora | `.tool` `--light` `.tool__note`; `.chat` | AI: prije/poslije klika | `data-ai-launch` + `aria-expanded`; statični primjer jasno označen |
| 29 | Karta suradnje | `.map` `.map__fig` `.legend` `.readout` `.map__tbl` | zadano, odabrana JLS, istaknut razred, istaknut primjer | SVG `role="img"` + `title`; legenda kao gumbi `aria-pressed`; ishod u `aria-live`; tablica u `details` |
| 30 | Novosti | `.news` | hover, fokus retka | `article`, `time datetime` |
| 31 | Gdje živite? | `.where` `.where__result` | bez odabira, grad osnivač, drugo mjesto | `fieldset/legend`, rezultat `aria-live`; bez JS-a GET |
| 32 | Javni poziv | `.call-list` `.call` | otvoren, najavljen, zatvoren, zastario (`.notice--warn`) | status je tekst |
| 33 | Kontakt | `.channels` `.offices` | — | `tel:` i `mailto:` |
| 34 | CTA traka | `.cta-band` (+ `.band`) | — | ista radnja kao „Ukratko” |
| 35 | Podnožje | `.foot` | — | „Postavke kolačića” je `button` |
| 36 | Obavijest o kolačićima | `.cookie` | skriveno, prikazano | u toku stranice iznad zaglavlja; „Prihvati” i „Odbij” isti stil |
| 37 | Rasporedi | `.page-head` `.layout-aside` `.layout-toc` `.two-col` | — | — |
| 40–43 | Uvod naslovnice, alati, stranice publike, vodič | `.hero` `.tools` `.citizen-top` `.calls-summary` `.answer` `.guide-sec` | — | jedan H1 |
| 44 | Popis novosti | `.news-list` `.news-item` | zadano, hover, fokus retka | `ol`, `time datetime`; cijeli redak je cilj, u retku nema druge poveznice |
| 45 | Ostvareno / planirano | `.tag--done` `.checks--plan` | — | kvačica + „ostvareno” / iscrtkani krug + „planirano”; zelena 700 na zelenoj 50: 5,74 : 1 |
| 46 | Karta primjera | `.map--case` | — | statična; tekstualni ekvivalent u `figcaption`; bijeli natpis na plavoj 8,15 : 1 |
| 47 | Brzi izbor | `.chip-row` `.chip .num` `.chip[aria-current]` | zadano, hover, fokus, trenutno | `nav aria-label` |
| 48 | Druga linija u ćeliji | `.table .sub` | — | tinta-2 7,21 : 1 |
| 49 | Vijest | `.article` `.article__fig` | — | mjera 760 px; slika 16 : 9 s alt tekstom |
| 50 | Cilj dodira poveznica u ćelijama | `.table th > a` … `.dl-link a` | — | ≥ 24 px (WCAG 2.5.8) |
| 51 | Omotač ćelije | `.table .cell` | — | druga linija ostaje u stupcu vrijednosti na mobitelu |
| 52 | Rezultat u jednom stupcu | `.task-list--1` `.task__type` `.task__path` | kao `.task` | putanja skrivena < 760 px |
| 53 | Isticanje pojma | `mark` | — | #10212F na #FFF3D6: 14,87 : 1; uz podebljanje |
| 54 | Skupina rezultata | `.rgroup` | — | `section aria-labelledby` na H2 |
| 55 | Datoteka u tablici; „Što ne radi” | `.doc` `.doc-cell`; `.checks--not` | — | format i veličina u nazivu poveznice (`.vh`) |
| 56 | Sitnice servisnih predložaka | `.page-head--404`, `.tool h3 a` | — | — |
| 57 | Filtar sklopljen na mobitelu | `.filter__fold` `.filter__sum` `.filter__count` | sklopljeno, otvoreno, fokus, broj odabranih | izvorni `details/summary`; bez JS-a otvoren; sažetak 48 px |
| 58 | Oznaka financiranja kao izbor | `.eu-label--eu/--euki/--egp/--drugo`, `.editor-note` | — | zastava EU samo uz `--eu`; EUKI i EGP bez zastave; tekst izjave `[PROVJERITI]` |

## 8a. Iteracija 1 (I1-A3a, 17. 12. 2026.): odjeljci 59–65

| Odj. | Komponenta | Klasa / JS | Stanja | Pristupačnost |
|---|---|---|---|---|
| 59 | Izbornik s 8 stavki | `.nav` (1100–1279: oznake skupina vizualno skrivene, logo 168 px) | kao izbornik | oznake skupina ostaju u `aria-labelledby` |
| 60 | Usluge u mobilnom izborniku | `.mnav__sub` (`details`), `.mnav__panel`, `.mnav__grp`, `.mnav__all` | zatvoreno, otvoreno, fokus, trenutna sekcija (`.is-current`) | izvorni disclosure; usluga ≥ 44 px; radi bez JS-a; ≤ 2 dodira do usluge |
| 61 | Filtar publike + katalog usluga | `.aud-form`, `.aud-filter`, `.chip--radio`, `.svc-cat`; JS 12 (`form[data-aud-filter]`, `[data-aud]`, `[data-aud-group]`, `[data-aud-count]`) | zadano, hover, odabrano (rub 2 px + točka + podebljano), fokus | `fieldset/legend`, izvorni radio; bez JS-a GET + „Prikaži”; broj u `aria-live`; `tr:target` ističe uslugu iz izbornika |
| 62 | Sklopivo ispod točke | `details[data-fold="899"]`, `.fold__sum`; JS 11 | < 900 sklopljeno, ≥ 900 otvoreno bez sažetka | bez JS-a otvoreno; karta ima tekstualni ekvivalent (izbor s popisa, tablica) |
| 63 | Kraća naslovnica na mobitelu | `body.page-home`, `.home-m-hide`, `.home-m-only`, `.svc--home`, `.tools--home` | — | skriva se samo sažetak koji je cijel na drugoj stranici; nijedan zadatak nije skriven |
| 64 | Osobe | `.people`, `.person`, `.person--lead` | s kontaktom, uloga u pripremi, istaknuta osoba (mediji) | ime je naslov; bez fotografija; kontakti ≥ 24 px |
| 65 | Datum događaja, program | `.event-when`, `.agenda` | stanja događaja: prijave otvorene · popunjeno · zatvorene · održano (riječju + oblik) | datum je tekst |

Pravilo poveznica na usluge: u izvoru se piše `{{U:slug}}` (popis slugova u `build.py`, `SVC_GROUPS` i `SVC_OTHER`). Ako postoji `usluga-<slug>.tpl.html`, poveznica vodi na stranicu usluge, inače na redak kataloga `usluge.html#<slug>` s oznakom `[stranica usluge u pripremi]`. Postojeće stranice koje ostaju (zaštita podataka, kolačići, rad, upravno vijeće) i vanjske adrese su u `LIVE` (`{{L:ključ}}`).

## 9. Što se ne smije

- zelena #7FBE41 kao tekst na bijelom; mali zeleni tekst na plavoj;
- kartice kao zadani raspored (koristi popise s crtama i tablice; ploha samo za jedan zaseban predmet: Ukratko, Agencija ukratko, Iz prakse, primjer razgovora, Gdje živite?);
- gradijenti, sjene osim padajućeg panela, zaobljenja veća od 8 px;
- animacija pri učitavanju, brojač od nule, slider, karusel, video koji se sam pokreće, paralaksa;
- plutajući gumbi, chat widget, banner koji prekriva sadržaj;
- „Saznajte više”, „Kliknite ovdje”, „Kontaktirajte nas” kao tekst gumba;
- brojka bez datuma stanja i izvora; status bez datuma provjere; rok bez godine;
- više od jednog primarnog gumba na prvom ekranu;
- ikona bez riječi; tekst u slici; stock fotografija;
- interni prodajni rokovi kao javni rokovi (ADR-021); „Poduzeća” u glavnom izborniku prije odluke K2;
- miješanje HR i EN na istoj stranici; PITAI predstavljen kao VIREAS.

## 10. Što urednik smije mijenjati

| Element | Urednik mijenja | Urednik ne mijenja |
|---|---|---|
| Tekstovi, naslovi, poveznice | da | razinu naslova (H1 je jedan, dodjeljuje ga predložak) |
| Brojke | ne izravno: bira zapis tipa „Brojka” | vrijednost u tekstu |
| Statusi poziva i rokovi | da, u zapisu „Javni poziv” s datumom provjere | boju i oblik statusa |
| Redoslijed odjeljaka naslovnice | ne (fiksan prema sadržajnom konceptu) | — |
| Blokovi na stranici usluge | može sakriti neobvezne (reference, česta pitanja) | „Ukratko”, model plaćanja, zadnja provjera |
| Boje, razmaci, fontovi | ne | — |
| Karta | razinu suradnje po JLS-u (jednom godišnje) | granice, boje razreda |

## 11. Kako dodati komponentu

1. Provjeri katalog (§ 8); najčešće je dovoljna kombinacija postojećih.
2. Ako treba nova: dodaj odjeljak na kraj `komponente.css` s komentarom (namjena · stanja · pristupačnost), koristi samo tokene.
3. Dodaj živi primjer sa svim stanjima u `komponente.tpl.html` i pokreni `build.py`.
4. Upiši je u § 8 ovog dokumenta i u `../SPECIFIKACIJA.md` § 3.
5. Snimke 1440 i 390, `snimke.js` i `axe.js` moraju proći bez nalaza.
