---
agent: A2
zadatak: strateška analiza postojeće stranice rea-sjever.hr (sadržaj, struktura, putanje, CTA, jezici; što zadržati; migracijski rizici)
faza: F2 (neovisni dio)
status: gotovo
datum: 2026-12-17
model: opus
ulazi: [ulazi/postojeca-stranica/{SAZETAK.md,struktura.md,inventar.csv,dokumenti.csv}, rea-sjever.hr REST API /wp-json/wp/v2/{pages,posts,categories} i HTML 7 ključnih stranica (17. 12. 2026.), objedinjenanabava.hr, GI2025]
izlazi: [02_strategija/neovisno/analiza-postojece-stranice.md]
---

# Analiza postojeće stranice rea-sjever.hr

Ovo nije tehnički audit (to radi A5). Gledam stranicu kao alat za korisnike i za poslovanje: što obećava, kamo vodi i koliko je točna. Oznake: [Č] činjenica · [P] pretpostavka · [R] preporuka · [S] subjektivna procjena. Svi dohvati: 17. 12. 2026.

## 1. Što stranica danas jest

[Č] WordPress 7.2, Elementor (Pro), Polylang HR/EN, Yoast SEO (generira i `llms.txt`), Complianz, Chatbase widget (VIREAS `[PROVJERITI]`), Cloudflare Turnstile (00_projekt/PLAN.md § 7; HTML naslovnice).
[Č] Opseg: 49 HR i 5 EN stranica, 260 HR i 93 EN objave, 263 jedinstvena PDF-a (ulazi/postojeca-stranica/SAZETAK.md).

### 1.1 Što je na naslovnici (redoslijed u HTML-u)
1. Tri kartice ciljnih skupina, **Građani / Javni sektor / Privatni sektor**, s popisom usluga (WEB naslovnica).
2. Slogan „UPORNI · DOSLJEDNI · POUZDANI” (ponavlja se na većini stranica).
3. „Istaknuti projekti”: Solar Roofs for Green Virovitica, One Sun (s procijenjenim MWh i t CO₂).
4. Living Lab Koprivnica (vanjska poveznica).
5. OJN: „Više od 150 naručitelja u Hrvatskoj” → objedinjenanabava.hr.
6. Tri najnovije vijesti.
7. „Projekti na kojima trenutno radimo”: 10 projekata s dugim sažecima.

[S] Podjela po ciljnim skupinama je **dobra ideja koju treba zadržati**. Problem je izvedba: nakon nje dolazi pet sekcija o projektima i vijestima, bez ijedne rečenice koja kaže tko je agencija, za koga radi i što posjetitelj može odmah napraviti.

### 1.2 Struktura izbornika
O nama (5) · Usluge (7) · Projekti · Dokumentacija (`#`, 3) · Novosti · nZEB Ready · Kontakt; EN: 4 stavke (ulazi/postojeca-stranica/struktura.md).
[S] nZEB Ready, projekt završen 2024., ima mjesto u glavnom izborniku ravnopravno s „Usluge”. Izbornik tako odražava povijest projekata, a ne potrebe korisnika.

## 2. Što radi

| Element | Zašto vrijedi | Izvor |
|---|---|---|
| Stranice usluga za javni sektor (ISGE, AP EnU, SECAP, rasvjeta, klimatsko, OJN, ZUO) | dosljedna struktura: problem → zakonska osnova → što uključuje → prednosti → reference → kontakt za ponudu; ažurirane 2025.–2026. | WEB stranice usluga |
| Popisi referenci po uslugama | konkretni nazivi JLS-ova (npr. 95 JLS za struju); jak dokaz za načelnike | WEB/objedinjena-javna-nabava…; WEB/klimatsko-potvrdivanje |
| Imenovani kontakt za ponudu po usluzi | brz izravan kontakt s nositeljem | stranice usluga |
| Nekoliko evergreen članaka vezanih uz usluge (2026.) | „ISGE obveza za gradove i općine…”, „Od biciklističkih staza do hotela…”, „OJN: ključne prednosti…”; pravi model sadržaja koji povezuje informativno i komercijalno | inventar.csv; WEB stranice usluga |
| Projektne stranice sa strukturiranim poljima | dobra osnova za predložak projekta | 27 projektnih objava |
| Transparentnost (UV, financijski planovi, godišnja izvješća, planovi nabave, ZPPI) | ispunjava obveze javne ustanove i gradi povjerenje | WEB/sluzbeni-dokumenti; WEB/javna-nabava; WEB/zastita-podataka |
| Redovito objavljivanje | 56–80 objava godišnje od 2022. | struktura.md |
| Postojeći `llms.txt`, Yoast schema (WebPage, Organization) | početna osnova za strojnu čitljivost | https://rea-sjever.hr/llms.txt; HTML |

## 3. Što ne radi

### 3.1 Strateški problemi

| # | Problem | Dokaz | Posljedica |
|---|---|---|---|
| S1 | **Nema vrijednosne ponude.** Nijedna rečenica na naslovnici ne kaže tko je agencija i što nudi. | tekst naslovnice nema uvodni odlomak; „O nama” nije izmijenjen od 2022. | posjetitelj, novinar i AI sustav moraju sami zaključivati |
| S2 | **Novosti su izvještaji s EU projekata.** U 2025.–2026. oko 70 % HR objava (61/87) odnosi se na projektne sastanke, konferencije i treninge. | heuristička klasifikacija naslova, inventar.csv | ciljne skupine koje plaćaju (JLS) rijetko nađu nešto za sebe |
| S3 | **Nema vidljive razlike između besplatnog i plaćenog.** Ne piše tko ima pravo na besplatno savjetovanje (samo dvije stranice spominju osnivače) ni što čeka ostale. | WEB/gradani-…; WEB/solarna-elektrana-… | građanin izvan osnivača ne zna smije li se javiti |
| S4 | **Rezultati projekata su ciljevi, ne rezultati.** Uloga REA Sjever nije opisana ni na jednoj od 27 projektnih stranica. | projektne objave | međunarodni partner ne može procijeniti kompetencije |
| S5 | **Nedosljedne ključne brojke** (OJN 110+/150+/230+; SECAP 14/16+1/20+) | vidi analiza-agencije.md § 3.1 | gubitak vjerodostojnosti; AI sustavi mogu citirati pogrešan broj |
| S6 | **Privatni sektor je obećanje bez sadržaja.** „Priprema prijave za energetsku obnovu poslovnih objekata” nije poveznica; „FNE na poslovnom objektu” vodi na stranicu za kućanstva; „Stručni dokumenti – privatni sektor: trenutno nema”; podnožje „Privatni sektor” ima stavke bez poveznica. Stvarne privatne reference postoje samo kod klimatskog potvrđivanja (hoteli). | WEB naslovnica; WEB/strucni-dokumenti; HTML podnožja | poduzeće ne nalazi ništa konkretno |
| S7 | **Vlastiti digitalni alati nisu predstavljeni.** VIREAS, solarnamapa.hr i OJN Platforma nisu sekcija ni usluga. | HTML naslovnice; GI2025 | propušten najuvjerljiviji dokaz „agencije u eri AI-ja” |
| S8 | **EN verzija ne služi partnerima.** 4 stavke izbornika; nema usluga, projekata ni referenci na EN; EN naslovnica prikazuje **hrvatske** vijesti; EN „Our Team” ima tekst na hrvatskom; EN objave: 12 u 2026. prema 59 HR. | HTML /en/home/, /en/our-team/; inventar.csv | međunarodni partner ne vidi portfelj |
| S9 | **Nema sadržaja za novinare** (kontakt za medije, osnovni podaci, logo, fotografije). | izbornik, podnožje | novinar zove opći broj ili odustaje |

### 3.2 Putanje i CTA-ovi

| # | Problem | Dokaz |
|---|---|---|
| P1 | CTA „Kontaktirajte nas za ponudu” na svim stranicama usluga za javni sektor vodi na /kontakt/. Obrazac tamo nudi samo teme za građane (obiteljske kuće, višestambene, solarna elektrana, ostalo), bez OJN-a, ISGE-a, SECAP-a i drugih javnih usluga. | WEB/kontakt; stranice usluga |
| P2 | Uz isti CTA stoje osobni e-mail i mobitel. Korisnik ne zna je li bolje pisati osobi ili ispuniti obrazac, a upit ne nosi kontekst usluge. | stranice usluga |
| P3 | OJN ima dvije ulazne točke (rea-sjever.hr i objedinjenanabava.hr) s različitim brojkama i dva obrasca. | WEB/objedinjena-…; OJNWEB |
| P4 | Stranice za građane su kampanjske i zastarjele: „poziv… jednom godišnje već 7 godina”, „nadolazeći poziv… u drugoj polovici sljedeće godine”, letak iz 2021., „zadnji poziv za višestambene… travanj 2022.”. Istodobno vijest od 1. 12. 2026. poziva suvlasnike na radionicu o financiranju obnove višestambenih zgrada. | WEB/gradani-… (izmjena 1/2024); WEB/energetska-obnova-visestambenih-zgrada (1/2024); WEB/poziv-na-informativnu-radionicu |
| P5 | Nema pretraživanja vidljivog u navigaciji `[PROVJERITI]`. Nema filtriranja vijesti po temi ni ciljnoj skupini. | HTML; WEB/novosti |
| P6 | Nema prijave na obavijesti ili newsletter, iako su javni pozivi glavni okidač potražnje građana. | HTML naslovnice |
| P7 | Kartice ciljnih skupina na naslovnici ponavljaju se dvaput (kao kartice i kao popis), a na stranici /usluge/ su samo naslovi bez opisa. | WEB naslovnica; WEB/usluge |

### 3.3 Točnost i održavanje (uočeno usput, ne sustavno)

- [Č] Poveznica na vijest o nagradi **Procura+** (O nama) → **404**.
- [Č] Na stranici SECAP stoji rečenica s klimatskog potvrđivanja: „Trebate li stručnu pomoć oko pripreme dokumenta klimatskog potvrđivanja…”.
- [Č] Na stranicama ISGE i OJN slika vodi na članak o klimatskom potvrđivanju (pogrešna poveznica).
- [Č] Tipfeler u tekstu poveznice „objedinjenanajava.hr” (stranica OJN).
- [Č] Pravo na pristup informacijama: e-mail prikazan kao info@rea-sjever.hr, a poveznica je `mailto:info@menea.hr`.
- [Č] Upravno vijeće: Grad Virovitica povezan je na varazdin.hr.
- [Č] Kontakt: adresa ureda omotana je poveznicom `tel:`.
- [Č] **Tim**: ime, funkcija, e-mail i telefon nalaze se **u slici** (provjereno na kartici Zoran Begić; dio slika nema `alt`). Kontakt podaci zato nisu pretraživi, ne mogu se kopirati, nisu dostupni čitačima zaslona i nisu strojno čitljivi.
- [Č] Dvije stranice o SECAP-u (/secap/ iz 2025. i /akcijski-plan-…-secap/); ostatci i testne stranice (ulazi/…/struktura.md).
- [Č] Bez `<h1>` i bez `meta description` na 7 provjerenih ključnih stranica; `og:description` naslovnice je izrezani popis kartica.
- [Č] Godina u podnožju: © 2024.
- [Č] Stranica „Rad u REA Sjever” nije mijenjana od 2022. (izmjena 2022-04-13).

## 4. Što zadržati (sadržaj i obrasci, ne izgled)

1. **Podjelu po ciljnim skupinama** kao jedan od ulaza u usluge (uz ulaz po temi i po obvezi).
2. **Strukturu stranice usluge** (problem → obveza → što dobivate → reference → kontakt) te je dopuniti s „za koga”, „kako izgleda proces”, „koliko traje”, „što trebate pripremiti”, „cijena/model plaćanja” i FAQ.
3. **Popise referenci**, nadograđene na filtrabilnu bazu (JLS × usluga × godina), s jednim izvorom za brojke.
4. **Evergreen članke o obvezama** (ISGE, klimatsko, OJN) kao model za stručni sadržaj.
5. **Transparentnost** (UV, planovi, izvješća, ZPPI, javna nabava): obvezan sadržaj, izvan glavne navigacije, ali potpun.
6. **Projektne stranice** kao osnova predloška, uz nova obvezna polja: uloga REA Sjever, ostvareni rezultati, ishodi (dokumenti, alati) i veza na uslugu.
7. Arhivu vijesti (353 objave) i sve URL-ove koji imaju vanjske poveznice.

## 5. Migracijski rizici

| Rizik | Opis | Mjera [R] |
|---|---|---|
| R1 Promjena URL-ova | Aktualni projekti su na `/projekti/aktualni-projekti/[slug]/`, provedeni na `/projekti/[slug]/`. URL ovisi o statusu, pa se mijenja kad projekt završi. Vijesti su na `/vijesti/`, EN na `/en/news/`. | trajni URL neovisan o statusu; potpuna mapa 301 preusmjeravanja iz inventar.csv |
| R2 Obvezan javni sadržaj | ZPPI i proaktivna objava (planovi nabave, financijski planovi, izvješća, odluke UV-a, službenik za informiranje) moraju ostati dostupni bez prekida; https://www.zakon.hr/c/nn/12099/nn-25-13-od-28.02.2013.-zakon-o-pravu-na-pristup-informacijama | popis obveznih stavki potvrđuje A5 ili pravnik; sekcija „Transparentnost” |
| R3 PDF-ovi | 263 jedinstvena PDF-a, 72 duplikata, 54 nepovezana; vanjski sustavi (EOJN, partneri) vjerojatno upućuju na izravne putanje `/wp-content/uploads/…` [P] | zadržati putanje ili preusmjeriti; prije migracije očistiti duplikate |
| R4 Nedosljedne brojke se prenose | migracija „kopiraj-zalijepi” prenosi pogreške iz § 3.3 | popis za provjeru točnosti za svaku stranicu usluge; potvrda nositelja usluge prije objave (kontrolna točka K2) |
| R5 Gubitak SEO signala | vijesti i stranice usluga s organskim prometom | prije migracije izvesti podatke iz Search Consolea (agencija ima Site Kit) `[PROVJERITI]` pristup |
| R6 Dvojezični parovi | Polylang parovi nisu provjereni; EN objave su prijevodi samo dijela HR objava | ne prevoditi sve; EN definirati kao zaseban, sažet sadržaj za partnere |
| R7 Ugrađeni alati | VIREAS (Chatbase), Turnstile, Complianz, ugrađeni videi i mape | popis integracija; odluka o VIREAS-u kao komponenti nove stranice |
| R8 Dva weba za OJN | razlike u porukama i brojkama između rea-sjever.hr i objedinjenanabava.hr | strateška odluka: spojiti, preusmjeriti ili jasno podijeliti uloge (vidi hipoteze-pozicioniranja.md) |
| R9 Vremenski raskorak s prodajom OJN-a | rok za prodajne aktivnosti (struja) je 15. 4. 2027. Nova stranica teško će do tada biti objavljena. | brzi popravci na postojećoj stranici i na objedinjenanabava.hr (brojke, obrazac s izborom usluge), uz odobrenje naručitelja |
| R10 Kontakti u slikama | prenošenjem slika tima prenosi se i problem pristupačnosti | tim kao strukturirani podaci (ime, uloga, područje, kontakt) |

## 6. Mjerenje (što danas ne znamo)

`[PROVJERITI]` Postoje li i jesu li dostupni podaci iz Google Analyticsa i Search Consolea (Site Kit je instaliran): najposjećenije stranice, upiti s tražilica, ulazne stranice, broj poslanih obrazaca. Bez tih podataka sve procjene „što korisnici traže” ostaju hipoteze.
[R] Nova stranica treba od prvog dana mjeriti **upite po usluzi** (obrazac s poljem usluge i izvora), a ne samo posjete.
