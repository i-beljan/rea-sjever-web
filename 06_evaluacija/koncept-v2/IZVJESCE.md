---
agent: A6 (neovisni evaluator)
predmet: 08_koncept-scrolltide/krug-1/index-v2.html, usporedba s https://rea-sjever.hr/
datum: 2026-12-17
metoda: Playwright + Chrome, 1440x900 i 390x844 (isMobile, touch); dodatno 1280x720, 1366x768, 1920x1080, prefers-reduced-motion, bez JavaScripta. Skrolanje u koracima od pola zaslona, stvarni klikovi mišem i dodiri, provjera elementFromPoint, Tab fokus, HTTP status svih vanjskih poveznica.
pročitano: BRIEF.md, house-style.md, checks.md, 02_strategija/neovisno/ciljne-skupine.md. Izvor stranice (izvor-v2.html) i odluke drugih agenata nisam čitao.
---

# Neovisna kritika koncepta v2 naslovnice

## Sažetak

Koncept je jasno bolji od postojeće naslovnice po identitetu, tipografiji i poruci, ali **nije spreman za pokazivanje kao funkcionalna stranica**. Imam dva blokirajuća nalaza, oba reproducirana:

1. **Na računalu se četiri gumba u heroju ne mogu kliknuti** (Gradovi i općine, Javne ustanove, Građani, Poduzeća). Preko njih leži nevidljivi blok statistike (`[data-stats]`, opacity 0, pointer-events auto). Ponaša se jednako na 1280, 1366, 1440 i 1920 px te uz reduced motion. Stvarni klik mišem ne radi ništa (scrollY ostaje 0). Na mobitelu gumbi rade. Snimka: `snimke/d-00000.png` (gumbi su vidljivi, ali „mrtvi”).
2. **U OJN-u natpis koraka postane bijel na papirnatoj podlozi čim korak postane aktivan ili prođe**, pa nestane. Na kraju sekvence ne vidi se nijedan od 5 natpisa. Snimke: `d-07200.png`, `d-08100.png`, `d-09000.png`, `reduced-d-7650.png`.

Ukupna ocjena: **5,4 / 10** (prosjek točaka 1–5). Preporuka: **nova iteracija**. Najprije popraviti nalaze 1–3 s popisa (trud S), zatim smiriti OJN i uskladiti brojke na karti.

---

## 1. Prvih 5 sekundi: **5 / 10**

Dokaz: `d-00000.png`, `m-00000.png`, `d-0000-first.png`.

Dobro:
- H1 „Stručni partner općina i gradova za energiju i klimu.” u jednoj rečenici kaže tko je agencija i za koga radi. Podnaslov dodaje „javna, neprofitna agencija gradova Koprivnice, Varaždina i Virovitice” i „građanima gradova osnivača savjetujemo besplatno”. Postojeća stranica nema H1.
- Logo, plava i zelena boja te HK/Hanken Grotesk drže identitet prepoznatljivim.
- Na mobitelu (`m-00000.png`) su H1, podnaslov i četiri gumba u prvom zaslonu, a karta je ispod.

Loše:
- **Gumbi na računalu ne rade** (blokirajuće, vidi sažetak). Posjetitelj zna što bi trebao kliknuti, ali klik ne prolazi.
- I kad prorade, sva četiri vode na isto sidro `#za-koga`. Posjetitelj odabere ulogu, a ništa se ne promijeni: na vrhu je opet „Gradovi i općine”.
- Karta u heroju prikazuje **samo Koprivničko-križevačku županiju**, a tekst odmah do nje kaže „Koprivnica, Varaždin i Virovitica”. Varaždin i Virovitica pojave se tek nakon otprilike 2.000 px skrolanja.
- Natpis iznad H1 („ZA OPĆINE, GRADOVE I JAVNE USTANOVE”) ima boju #3E6E14 na #041A2C. To je kontrast od oko 2,9:1 pri 11,5 px, što ne zadovoljava WCAG AA.
- Natpisi „Koprivnica 11:56” i „Skrolajte: gdje već radimo” su ukras. Sat nikome od ciljnih skupina ništa ne govori.

## 2. Putovi ciljnih skupina: **4 / 10**

Vrijeme je procjena: izmjereno sidreno skrolanje (oko 1,4 s, Lenis) plus vrijeme čitanja. Sve vanjske poveznice vraćaju HTTP 200.

| # | Scenarij | Put (1440 / 390) | Klikovi | Vrijeme | Gdje zapne | Snimka |
|---|---|---|---|---|---|---|
| 1 | Načelnik, OJN | izbornik „Nabava energije” → „Uključite se u nabavu” → stara stranica OJN / mob: Izbornik → „Objedinjena nabava energije” → gumb | 2 / 3 | ~10 s / ~15 s | Doskok je u stanje „0 naručitelja” s raspršenim točkama, a natpisi koraka nestaju čim korak postane aktivan. Nema roka sljedećeg postupka ni „što trebam pripremiti”. | `s1-d-ojn-landing.png`, `s-m-menu.png` |
| 2 | Pročelnik, SECAP/planovi | „Usluge” → SECAP → stara stranica / mob: Izbornik → Usluge → skrol → SECAP | 2 / 3 | ~10 s / ~20 s | Stavke usluga nemaju strelicu ni podcrtavanje, pa ne izgledaju kao poveznice (`d-05400.png`). Primjer „Sedam općina, jedan SECAP” nema poziv na radnju, pa je slijepa ulica. | `s2-d-usluge-landing.png`, `s2-m-secap.png`, `d-09450.png` |
| 3 | Građanin, sufinanciranje | Hero „Građani” (na računalu ne radi) → izbornik „Za koga radimo” → skrol preko 2 retka → redak Građani → stara „obnova obiteljskih kuća” / mob: hero → redak | 2 (+1 neuspio) / 2 | ~20 s / ~15 s | Oznaka „Do 600 €/kW (EnU-5/26)” izgleda kao zasebna poveznica, ali je dio retka koji vodi na općenitu stranicu o obnovi kuća, a ne na poziv. Vijest o 600 €/kW nalazi se tek na ~12.300 px. Nema statusa poziva (otvoren / rok). Na mobitelu sidro doskoči ~450 px prerano. | `s3-d-gradani-row.png`, `s3-m-zakoga-landing.png` |
| 4 | Predstavnik suvlasnika, višestambena zgrada | **Nema puta.** Oznaka „Višestambene zgrade” vodi na stranicu o obiteljskim kućama. Stranica `/energetska-obnova-visestambenih-zgrada/` postoji na staroj stranici, ali iz koncepta nije povezana. | ∞ | – | **Nazadovanje:** na postojećoj stranici to je 1 klik iz prvog zaslona. | `d-04050.png`, `staro-d-0000.png` |
| 5 | Međunarodni partner | „EN” → stara EN stranica (izlazi iz koncepta) ili „Projekti” → tablica → projekt | 1–2 | ~15 s | Tablica s ulogom (vodeći partner / partner), programom i trajanjem je dobra. Nema rezultata, profila partnera ni poveznice „O nama”/„Tim” (tim je samo u podnožju). Na mobilnom izborniku nema EN. | `s5-d-projekti.png`, `d-11250.png` |
| 6 | Novinar | „Kontakt” → „Za medije: Nikola Terzić · e-mail” | 1 / 2 | ~5 s / ~10 s | Kontakt je brz i točan. Nema „ukratko o agenciji”, logotipa ni priopćenja. Brojke (230+, 121, 50+, 23) nemaju izvor; postojeća stranica kaže „više od 150 naručitelja”, a interna analiza 212 za struju. To je rizik za vjerodostojnost. | `s6-d-kontakt.png`, `d-12653.png` |
| 7 | Samo mobitel | Izbornik je čitljiv i velik. U njemu nema EN ni „Pošaljite upit”. Stranica je visoka 15.988 px (~19 zaslona). | – | – | Natpisi na kartama i OJN grafici renderiraju se na **7–10 px visine**, što je nečitljivo. Okvir s Hrvatskom na mobitelu je gotovo prazan. | `m-00844.png`, `m-02954.png`, `m-07174.png`, `m-08018.png` |
| 8 | Djelatnik objavljuje u CMS-u | **Neprovjereno.** Koncept je samostalni statički HTML bez CMS-a. Brojke, vijesti i projekti upisani su ručno u kod. | – | – | Kako WordPress urednik mijenja status poziva, vijest ili brojku, nije pokazano. | – |

## 3. Trenuci skrolanja: **5 / 10**

**Karta suradnje** (pinirani dio od 4.140 px na računalu, oko 460vh, malo iznad gornje granice od 450vh u house-style): `d-00450`, `d-00900`, `d-01350`, `d-01800`, `d-02250`, `d-02700`.
- Ideja dodaje razumijevanje: općine se boje po broju usluga, pa „gdje već radimo” postane vidljivo.
- **Brojač i tekst se ne slažu.** Uz „1 / 25” piše „Tri ili više usluga… Osam gradova i općina”, a uz „16 / 25” piše „Jedna usluga… Ukupno 20 od 25”. Posjetitelj ne zna što broji brojač.
- „Tri ili više usluga i projekata” je H2 koji izvan konteksta nema smisla (vidi se u strukturi naslova i čitačima zaslona).
- Okvir „121 JLS diljem Hrvatske” pokazuje samo KKŽ i tri točke. Tvrdnja o 101 dodatnom gradu i općini na karti nije pokazana. Donja traka i dalje piše „KKŽ 20 / 25”.
- Prijelaz KKŽ → Hrvatska (`d-01800.png`) zahvati dvije karte preko jedne. Izgleda neuredno.
- Na mobitelu (`m-02954.png`) je karta Hrvatske izblijeđena ispod statistike, pa se trenutak gubi.

**OJN** (pinirani dio od 3.420 px, oko 380vh, trajanje je primjereno): `d-05850`, `d-06750`, `d-07200`, `d-07650`, `d-08100`, `d-09000`.
- Pet koraka s tekstom lijevo i putanjom desno jasno objašnjava postupak. To je koristan trenutak.
- **Natpisi aktivnih i prošlih koraka postaju bijeli na papiru i nestaju** (blokirajuće).
- Oblak od ~230 nasumično razbacanih točaka nema značenje (nije karta, nije po vrsti naručitelja) i prelazi preko natpisa koraka. To je ono što naručitelj zove „messy”.
- Brojač broji od 0 do 229 pa do „230+” dok se točke skupljaju, a naslov već kaže 230+. Dupla poruka.
- Na mobitelu grafika dobije donju trećinu zaslona, natpisi su ~10 px, a točke prekrivaju tekst (`m-07174.png`).

**Bez JavaScripta** (`nojs-d-full.png`): ispod heroja je ~3.000 px praznog plavog prostora jer se karta ne iscrta. OJN prikazuje samo 1. korak i „0 naručitelja”. To krši house-style pravilo da svaki reveal mora biti vidljiv bez JS-a.
**Reduced motion**: mapiranje radi, ali bug s bijelim natpisima ostaje (`reduced-d-7650.png`).

## 4. Vizualna kvaliteta prema house-style: **6 / 10**

Dobro:
- Podloga tamna tinta (#041A2C) i topli papir (#F1EEE6), postavljeni na `html` i `body`, pa nema bljeska.
- Display tipografija s pravim trackingom: H1 80 px, -0,045em.
- Gumbi su pilule, kartice zaobljene oko 28 px, fokus je vidljiv (3 px zeleno, provjereno Tabom).
- Nema bočnog skrolanja ni na jednoj širini. Nema grešaka u konzoli.

Loše:
- **Nema nijedne fotografije** (0 `<img>`). Brief traži „prava sredstva”. Karte su dobar materijal, ali stranica agencije koja radi radionice, elektrane i projekte izgleda bezlično. Postojeća stranica ima fotografije vijesti i logotipe EU programa.
- **Formula naslova:** svaki H2 ima jednu zelenu riječ i točku („Sve na *jednom* mjestu.”, „Znanje koje *radi* umjesto vas.”, „Europski novac, *lokalni* rezultati.”, „Što se *događa*.”). Nakon trećeg ponavljanja zvuči kao predložak, a ne kao REA Sjever.
- Dvije naglasne boje rade isto (zelena riječ, plave poveznice, plava OJN grafika, zeleni CTA). House-style traži jednu. Treba odlučiti: zelena za naglasak, plava za podlogu i poveznice.
- Velike prazne zone: ~250 px između usluga i OJN-a (`d-05850.png`) i ~200 px ispod projekata.
- Stavke usluga nemaju affordance poveznice.
- Bijeli natpisi u OJN-u, nasumične točke i preklapanje dviju karata najviše pridonose dojmu „neurednog”.
- Lenis se učitava s unpkg.com (hotlink). House-style kaže „Download, never hotlink”.

## 5. Usporedba s postojećom stranicom: **6 / 10**

Dokaz: `staro-d-0000.png`, `staro-d-full.png`, `staro-m-full.png`.

| Bolje u konceptu | Lošije u konceptu |
|---|---|
| H1 i jasna izjava tko je agencija i za koga radi (staro: nema H1) | Staro: **svaka usluga je 1 klik iz prvog zaslona**, uključujući višestambene zgrade i FNE na krovu. Novo: 2–3 klika, a višestambene nema |
| Nema kolačić-banera preko sadržaja, nema fotografije s tekstom u slici | Nema pretraživanja (staro ima) |
| Datirane vijesti s oznakom publike | Nema fotografija ni logotipa EU programa |
| Tablica projekata s ulogom REA Sjever (staro: vrtuljak bez uloge) | U navigaciji nema „O nama”, „Dokumentacija”, „Rad u REA”, „Upravno vijeće” |
| Kontakt za medije, ured u Varaždinu s adresom | EN vodi na staru EN stranicu, a na mobitelu EN nema |
| Usluge grupirane po svrsi (nabava, planovi, projekti, mještani) | Brojke bez izvora (230+ prema „više od 150” na staroj stranici) |

---

## 10 najvažnijih poboljšanja, poredano po učinku

| # | Poboljšanje | Konkretna izvedba | Trud |
|---|---|---|---|
| 1 | **Odblokirati gumbe u heroju na računalu** | `[data-stats]` dok je nevidljiv: `pointer-events:none` (ili `visibility:hidden` dok je opacity 0); `pointer-events:auto` tek kad uđe. Test: `elementFromPoint` u središtu svakog gumba na 1280/1440/1920. | S |
| 2 | **Popraviti nevidljive natpise OJN koraka** | Natpis aktivnog i prošlog koraka ostaje tamnoplav (#0B1E2D ili #02528A) na papiru. Ako mora biti bijel, staviti ga u plavu pilulu. Provjeriti `d-09000` i reduced-motion. | S |
| 3 | **Prave poveznice za svaku ulogu i podzadatak** | (a) Gumbi u heroju vode na `#za-koga-gradovi`, `#…-gradjani` itd., a odabrani redak se istakne. (b) Oznake u retcima postaju zasebne poveznice: „Višestambene zgrade” → `/energetska-obnova-visestambenih-zgrada/`, „Do 600 €/kW” → vijest ili stranica poziva, „Obnova kuće” → `/gradani-energetska-obnova-obiteljskih-kuca/`, „Što općina mora po zakonu” → `#usluge`. (c) Primjeru SECAP dodati CTA „Zajednički SECAP za vašu općinu →”. | S–M |
| 4 | **Smiriti OJN grafiku** (izravna želja naručitelja) | Umjesto nasumičnog oblaka: uredna mreža od 230 točaka (npr. 23 × 10) grupirana po vrsti naručitelja (općine, gradovi, županije, ustanove) s malom legendom. Na „Ovlaštenje” se mreža u redovima slije u čvor 1. Točke nikad ne prelaze preko natpisa (maska ili odmak). Jedna boja. Brojač pokazuje statičnih 230+. Na mobitelu: okomiti stepper s HTML natpisima ≥14 px umjesto smanjenog SVG-a. | M |
| 5 | **Uskladiti brojke i tekst na karti suradnje** | Brojač = kumulativni broj općina, a tekst kaže isto („8 općina koristi 3 ili više usluga”). H2 preimenovati u nešto smisleno. U okviru Hrvatske prikazati 121 JLS kao točke, a donju traku prebaciti na „HR 121”. Skratiti na ≤ 380vh. Na mobitelu ukloniti natpise manje od 12 px i ostaviti samo osnivače. | M |
| 6 | **Izvor i datum za svaku brojku** | Ispod statistike: „Izvor: Godišnje izvješće 2025 · stanje 12/2026” s poveznicom. Uskladiti 230+ / 212 / „više od 150” na jednu provjerenu vrijednost. Dodati kratko „Ukratko o agenciji” za medije. | S |
| 7 | **Ulazi za partnera i medije, potpun mobilni izbornik** | Dodati „Partneri / EN” i „Mediji” uz četiri uloge. U mobilni izbornik dodati EN, „Pošaljite upit” i telefon. „O nama / Tim” u glavnu navigaciju. | S |
| 8 | **Stanje bez JS-a i reduced-motion** | Bez `.js` klase karta se prikaže u završnom stanju (statični SVG), a svih 5 OJN koraka kao popis. Pinirane dijelove bez JS-a ne ostavljati 4.000 px visokima. | M |
| 9 | **Prava sredstva i manje predloška** | 2–3 vlastite fotografije (radionica, elektrana na školi, tim). Logotipi programa u tablici projekata. Ukloniti sat „Lokalno vrijeme”. Promijeniti formulu „zelena riječ + točka” na barem polovici H2. Jedna naglasna boja. Stavkama usluga dati strelicu i hover. Smanjiti praznine od ~250 px. | M |
| 10 | **Traka brzih veza i tehnička higijena** | Ispod heroja jedna mirna traka s 4 aktualne stavke: „OJN – sljedeći postupak, rok …”, „Poziv EnU-5/26 otvoren do …”, „EUCF do 21. 12.”, „Kontakt za medije”, sve s datumom provjere. Lenis spremiti lokalno (ne unpkg). Kontrast natpisa u heroju na ≥ 4,5:1. | M |

## Neprovjereno

- CMS scenarij (statički HTML).
- Stvarni uređaji i iOS Safari (testirano samo na Chromeu s mobilnom emulacijom).
- Točnost brojki 230+ / 121 / 50+ / 23: nemam pristup izvoru, pa samo ističem nesklad.

## Snimke (`snimke/`)

- Novo, računalo: `d-0000-first.png`, `d-00000.png` … `d-12653.png` (svakih 450 px).
- Novo, mobitel: `m-0000-first.png`, `m-00000.png` … `m-15144.png` (svakih 422 px).
- Scenariji: `s1-d-ojn-landing.png`, `s1-m-ojn-landing.png`, `s-m-menu.png`, `s2-*`, `s3-*`, `s5-*`, `s6-*`.
- Reduced motion: `reduced-d-*.png`. Bez JS-a: `nojs-d-0.png`, `nojs-d-full.png`. Fokus: `focus-d.png`.
- Postojeća stranica: `staro-d-0000.png`, `staro-d-full.png`, `staro-m-0000.png`, `staro-m-full.png`.
