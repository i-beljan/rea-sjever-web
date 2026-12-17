---
agent: A6 (neovisni evaluator)
iteracija: 0 (statični predlošci, prije programiranja)
datum: 2026-12-17
ulazi: [06_evaluacija/iteracija-0/BRIEF.md, 00_projekt/MASTER_PROMPT_v1.md, 00_projekt/EVALUACIJA_RUBRIKA.md, 02_strategija/neovisno/ciljne-skupine.md, 03_dizajn/predlosci/*.html (samo u pregledniku), https://rea-sjever.hr/]
izlazi: [IZVJESCE.md, ocjene.json, snimke/]
---

# Neovisna procjena dizajna, iteracija 0

## Preporuka

**Nova iteracija (dizajn i sadržaj), prije programiranja.** Rezultat je **49,5 / 100**; prag je 90. Na statičnom prototipu provjerljivo je najviše 85 bodova, a ostvareno je 49,5 od 85 (58 %). Potvrđenih kritičnih pogrešaka nema. Jedan rizik treba pratiti: fontovi se učitavaju s Googlea.

Temelj je dobar i ne treba ga mijenjati: ulaz po zadatku, predložak usluge OJN, status poziva s datumom provjere, odvojeno „ostvareno” i „planirano” u projektima, pošteni opisi AI alata i čista pristupačnost. Prototip ipak pada na četiri od osam scenarija. Uzrok nije izgled. **Uzrok su predlošci koji nedostaju (višestambene zgrade, sve usluge, tim, mediji, EN dubina) i sadržaj koji nije prenesen.** To je jeftino ispraviti sada, a skupo nakon gradnje u WordPressu.

## Kako je testirano

- Playwright + Google Chrome; 22 predloška na 1440×900 i 390×844 (mobilni način s dodirom). Dodatno: 320, 360 i 430 px za bočno pomicanje te 720 px kao zamjena za zoom 200 %.
- Svaki scenarij prošao sam skriptom (klikovi po vidljivom tekstu, kao korisnik) i pregledao snimke. Zapis koraka: `snimke/scen.log`.
- axe-core 4 (WCAG 2.0/2.1/2.2 A i AA + best-practice) na svih 44 učitavanja: `snimke/axe.json`.
- Tipkovnica: redoslijed tabulatora, vidljivost fokusa, mega izbornik (Enter, Tab, Esc), mobilni izbornik (Esc).
- Obrasci: prazno slanje, neispravna e-pošta, ispravno slanje s testnim podacima. Obrasci u prototipu ništa ne šalju.
- Postojeća stranica: curl za 10 stranica i preglednik u oblaku (1440 i 500 px). Odbio sam nebitne kolačiće.
- **Vrijeme je stručna procjena, a ne mjerenje s korisnicima.** Računao sam oko 5 s po kliku i 6–10 s po pregledanom ekranu, iz broja klikova i položaja cilja na stranici (zapisan u `scen.log` u ekranima). Test s korisnicima (U11) nije proveden.
- Nije provjereno: W3C validator (preuzimanje validatora blokirano u okruženju), Lighthouse, pa11y, CMS.

## Scenariji

Legenda: **klikovi** = od naslovnice do mjesta gdje je odgovor ili konverzija. **#** = poveznica u prototipu ne vodi nikamo.

### S1 Općinski načelnik traži objedinjenu javnu nabavu energenata · prolazi strukturno

| | 1440 px | 390 px |
|---|---|---|
| Put | Naslovnica → panel „Za koga radimo” → „Nabava struje i plina” → usluga-ojn | isto (panel je odmah ispod hero teksta) |
| Klikovi do stranice / do obrasca | 1 / 2 | 1 / 2 |
| Položaj cilja | 0,3 ekrana | 0,8 ekrana |
| Procjena vremena | 20–30 s | 25–35 s |

Što radi: okvir „Ukratko” je iznad pregiba i sadrži za koga, model plaćanja, trajanje, sljedeći rok i gumb „Iskažite interes”. Prikaz „tko što radi” (vi / REA Sjever) je najjasniji dio prototipa. Postoje tablica rokova po energentu, popis „Što pripremiti”, FAQ i obrazac s unaprijed odabranom uslugom. Prazno slanje daje sažetak grešaka i `aria-invalid` na tri polja. Ispravno slanje daje potvrdu.

Gdje je zapelo: načelnikovo glavno pitanje je „do kada se moram javiti i koliko košta”. Odgovor je posvuda `[u pripremi]` (rok, razdoblje, trajanje, iznos naknade, predložak ovlaštenja). Popis „Tko je već u nabavi” je prazan. Struktura radi, a scenarij će proći tek kad nositelj usluge upiše rokove.

Snimke: `S1-1440-1-usluga-vrh.png`, `S1-1440-2-rokovi.png`, `S1-1440-4-validacija.png`, `obrazac-usluga-ojn-poslano.png`, `S1-390-1-usluga-vrh.png`.

Postojeća stranica: 1 klik (stupac „Javni sektor”). Stranica ima prednosti i podatak o „više od 230 naručitelja”, ali nema procesa, rokova ni obrasca. Naslovnica stare stranice istodobno kaže „Više od 150 naručitelja”. **Prototip je bolji.**

### S2 Pročelnik traži pomoć s energetskim i klimatskim dokumentima · djelomično, slijepa ulica

| | 1440 px | 390 px |
|---|---|---|
| Put A | Izbornik → Usluge (mega) → SECAP → **#** | izbornik → Usluge → **#** (nema podizbornika) |
| Put B | Gradovi i općine → „Što općina mora po zakonu” → tablica → SECAP → **#** | isto, 3 klika, SECAP na 3,9 ekrana |
| Klikovi do slijepe ulice | 2 | 3 |
| Procjena vremena | 30–45 s | 45–60 s |

Što radi: stranica „Za gradove i općine” ima dobar ulaz po zadatku („Što trebate riješiti?”), tablicu obveza (obveza, tko mora, rok, kako pomažemo), studiju slučaja „Sedam općina, jedan SECAP” i filtar referenci.

Gdje je zapelo:
1. Ne postoji predložak ni za jednu uslugu planskih dokumenata. T3 je pokazan samo na OJN-u, pa nije dokazano da isti predložak radi za SECAP, gdje su bitni metodologija, izvješća svake dvije godine i revizija.
2. Tablica obveza ima `[propis u pripremi]` i `[u pripremi]` u svim recima osim jednog. **Postojeća stranica već ima taj sadržaj**: rea-sjever.hr/akcijski-plan-...-secap/ navodi zakonsku osnovu, rok izrade od dvije godine nakon pristupanja Sporazumu i izvještavanje svake dvije godine. Prototip je u ovom dijelu siromašniji od stranice koju zamjenjuje.
3. Gumb „Studija slučaja” na stranici gradova vodi na #, iako predložak studije postoji.

Snimke: `S2-1440-1-gradovi.png`, `S2-1440-2-obveze.png`, `S2-390-2-obveze.png`, `s1-1440-usluge-izbornik.png`.

Postojeća stranica: 1 klik do stranice SECAP s pravim tekstom, ali bez procesa, cijene, referenci i CTA-a. **Struktura prototipa je bolja, sadržaj postojeće stranice je bolji.**

### S3 Građanin traži sufinanciranje energetske obnove · prolazi uz telefon

| | 1440 px | 390 px |
|---|---|---|
| Put | Naslovnica → „Obnova kuće” (panel Građani) → vodič → „Zakažite besplatno savjetovanje” → publika-gradani#savjet → gumb **#** | isto |
| Klikovi do vodiča / do konverzije | 1 / 2 (gumb mrtav, telefon radi) | 1 / 2 |
| Položaj CTA-a u vodiču | 3,7 ekrana | 4,8 ekrana |
| Procjena vremena | 25–40 s | 35–50 s |

Što radi: „Kratki odgovor” na vrhu vodiča je primjer dobrog AEO-a. Status poziva (Otvoreno / Najavljeno / Zatvoreno) ima davatelja, rok, poveznicu na službenu objavu i „Zadnju provjeru”. Upozorenje „Podatak možda nije aktualan” nakon 14 dana gradi povjerenje. Izbor „Gdje živite?” radi: za Varaždin javlja „Savjet je za vas besplatan”, a za „Drugo mjesto” daje razumnu poruku. Oznake „Radite vi / Zajedno” su korisne.

Gdje je zapelo:
1. **Glavna konverzija za građane („Zakažite besplatno savjetovanje”) nije oblikovana.** U vodiču vodi na kutiju na stranici Građani, a tamo gumb vodi na #. Nije odlučeno je li to obrazac, termin ili telefon. Kontakt obrazac ima temu „Savjet o obnovi kuće…”, ali na njega se ne vodi.
2. Poziv koji je stvarno otvoren u 12/2026 je FZOEU EnU-5/26 za sunčane elektrane (vijest 8. 12. 2026.). Za njega nema stranice: „Sunčana elektrana na kući” vodi na #. Građanin s tom namjerom završava u novostima.
3. Vodič ima mnogo oznaka (dokumenti, pogreške, trajanje, isplata). Struktura je dobra, ali bez savjetnikova sadržaja vodič ništa ne odgovara.
4. Građanin izvan gradova osnivača: `[savjetovanje uz ponudu: odluka naručitelja o objavi]` je otvoreno pitanje za naručitelja, a ne za dizajn.

Snimke: `S3-1440-1-vodic.png`, `S3-1440-2-zakazi.png`, `S3-1440-3-drugo-mjesto.png`, `S3-390-1-vodic.png`.

Postojeća stranica: 1 klik. Tekst kaže da se sljedeći poziv „očekuje u drugoj polovici sljedeće godine”, bez datuma. Ima e-letak i popis izvođača. **Prototip je bolji (status, koraci, pravo na besplatan savjet).**

### S4 Predstavnik suvlasnika traži obnovu višestambene zgrade · pada

| | 1440 px | 390 px |
|---|---|---|
| Put A | Naslovnica → „Rokovi koji su važni sada” → „Informativna radionica za suvlasnike” → **#** | isto, 3,1 ekrana niže |
| Put B | Građani → „Obnova višestambene zgrade” → **#** | isto |
| Put C | Status javnih poziva → „Obnova višestambenih zgrada: Zatvoreno, sljedeći poziv [nije najavljen]” → „zakažite savjetovanje” | isto |
| Procjena vremena | > 60 s, bez odgovora | > 60 s |

Gdje je zapelo: nema predloška za višestambene zgrade ni za događaj ili radionicu. Suvlasnik ne može saznati kako se donosi odluka suvlasnika, koju dokumentaciju treba ni kada je radionica. To je baš ono što `ciljne-skupine.md` § 5 traži. Radionica s Gradom Varaždinom je stvarna i aktualna (vijest 1. 12. 2026. na postojećoj stranici), a u prototipu je samo redak s `[datum u pripremi]`.

Snimke: `S4-1440-1-radionica.png`, `S4-1440-2-visestambena.png`, `S4-1440-3-pozivi.png`, `S4-390-2-visestambena.png`.

Postojeća stranica: 1 klik do vlastite stranice. Sadržaj je zastario (poziv iz 2022.), ali postoji i ima kontakt. **Ovdje je postojeća stranica bolja.**

### S5 Međunarodni partner traži stručnost i reference · djelomično

| | 1440 px | 390 px |
|---|---|---|
| Put EN | gumb EN → en-naslovnica → „Our EU projects” → REDESIGN **#** / „Our team and areas of expertise” **#** | izbornik → English → isto |
| Put HR | Projekti → tablica (program, trajanje, status, uloga) → REDESIGN | isto |
| Klikovi | EN: 1 do naslovnice, dalje 28 poveznica na # · HR: 2 do projekta | EN: 2 · HR: 3 |
| Procjena vremena | 30 s do EN naslovnice; HR projekt 30–40 s | 40–50 s |

Što radi: „At a glance” (status, osnovano, osnivači, uredi) je točno ono što partner traži u prvih 10 sekundi. Na HR strani popis 29 projekata s ulogom (vodeći partner / partner) i trajanjem te stranica REDESIGN s odvojenim „Ostvareno” i „Planirano” uz izvor su najbolji dokaz stručnosti u prototipu. Činjenice iz vijesti REDESIGN provjerio sam na rea-sjever.hr i podudaraju se.

Gdje je zapelo:
1. EN dio ima samo naslovnicu, a 28 EN poveznica vodi na #. U tablici EN projekata svaka uloga i svaki program je „to be confirmed” (osim BauNOW), iako HR tablica već ima uloge za iste projekte. Dva predloška iste činjenice ne dijele.
2. Ni na jednom jeziku nema stranice tima ili stručnosti s imenima i ulogama, a postojeća stranica ima „Naš tim”. Partner bira ljude, ne ustanovu.
3. PIC i kontakt osoba za projektnu suradnju su „to be confirmed”.

Snimke: `S5-1440-1-en.png`, `S5-1440-2-en-projekti.png`, `S5-390-1-en.png`, puni `1440-projekti-full.png`, `1440-projekt-full.png`.

Postojeća stranica: EN naslovnica ima popis područja stručnosti i EN vijesti; HR ima stranicu tima. **Pregled je bolji u prototipu, dubina i ljudi na postojećoj stranici.**

### S6 Novinar traži provjerene informacije i kontakt · djelomično

| | 1440 px | 390 px |
|---|---|---|
| Put A | Podnožje „Za medije” → novosti#med-h → info@ i telefon; „Materijali za medije” **#** | podnožje je na 14,7 ekrana |
| Put B | Kontakt → „Novinar ste” → **#** | isto |
| Klikovi | 1–2 | 2 |
| Procjena vremena | 40–60 s | 60+ s (dugo pomicanje do podnožja) |

Što radi: „Agencija ukratko” na naslovnici (status, godina osnivanja, osnivači, uredi, opseg suradnje, „Stanje: prosinac 2026.”) daje provjerljive činjenice s datumom. Popis novosti s filtrima po vrsti i projektu je pregledan.

Gdje je zapelo: nema imenovane osobe za medije. „Za medije” je samo opći info@ i centrala. Nema logotipa za preuzimanje ni priopćenja kao vrste sadržaja. Dvije poveznice („Za medije” u podnožju i „Novinar ste” na kontaktu) vode na različita mjesta, a druga na #. Novinar u roku traži ime i mobitel.

Snimke: `S6-1440-1-mediji.png`, `S6-390-1-mediji.png`, `1440-kontakt-full.png`.

Postojeća stranica: nema sekcije za medije. **Prototip je nešto bolji, ali scenarij nije riješen.**

### S7 Korisnik samo na mobitelu · djelomično

- Bočno pomicanje: nema ga na 320, 360, 390 i 430 px, na 6 provjerenih predložaka i na svih 22 na 390 px.
- Ciljevi dodira: nijedan interaktivni element nije manji od 24 px osim 4 poveznice unutar teksta (iznimka po WCAG 2.5.8).
- Zaglavlje ima „Nazovite” (tel:), „Pretraga” i „Izbornik”. Izbornik se otvara, zatvara s Esc i ima `aria-expanded`. Snimka `S7-390-izbornik.png`.
- **Mobilni izbornik nema usluga.** „Usluge →” vodi na nepostojeću stranicu „Sve usluge”, a desktopni mega izbornik na mobitelu ne postoji. Usluge su dostupne samo pomicanjem po naslovnici ili preko stranica publike.
- Naslovnica je 12.680 px, odnosno 15 ekrana. Karta KKŽ s legendom zauzima oko 2 ekrana; nazivi općina su nečitljivi, a uputa kaže „pređite mišem preko karte”.
- Polje pretrage na naslovnici šalje na `naslovnica.html?q=…`, ne na predložak pretrage (vrijedi i za desktop).
- Sve slijepe ulice iz S2–S6 iste su i na mobitelu.

Postojeća stranica na 500 px: cijeli prvi ekran je ukrasna fotografija sunčanih panela, bez ijedne riječi (`postojeca-500-naslovnica.jpg`). **Prototip je na mobitelu znatno bolji.**

### S8 Djelatnik objavljuje novi sadržaj u CMS-u · neprovjereno

CMS ne postoji, pa je ocjena 0 po rubrici. Procijenio sam samo razumljivost sadržajnog modela vidljivog na predlošcima:
- Dobro: tipizirana polja umjesto slobodnog rasporeda (za koga, model plaćanja, trajanje, sljedeći rok, status poziva, zadnja provjera, ostvareno/planirano s izvorom). Polje „Oznaka financiranja” je izbor, a ne da/ne, i objašnjeno je uredniku. Vijest bez slike je normalan slučaj.
- Rizik za jednog urednika: mnogo ručno održavanih vremenski osjetljivih podataka. „121” se pojavljuje 24 puta u 5 predložaka, „230+” 7 puta u 5, „Zadnja provjera” 13 puta u 8, „Stanje: prosinac 2026.” 9 puta u 6. Ako brojke nisu jedan izvor (opcija ili globalno polje), ponovit će se nedosljednost stare stranice (150 naspram 230 naručitelja).

## Nalazi po ozbiljnosti

### Kritično (blokira scenarij)

| # | Nalaz | Dokaz | Odgovoran |
|---|---|---|---|
| K1 | Nema predloška za višestambene zgrade ni za događaj ili radionicu; S4 pada na svim putanjama | S4, `S4-*-2-visestambena.png` | A3 (predložak), A2 (sadržaj vodiča) |
| K2 | Glavna konverzija građana „Zakažite besplatno savjetovanje” nije oblikovana (vodi na #); trenutačno otvoreni poziv za sunčane elektrane nema stranicu | S3 | A3 (tok), A2 (sadržaj FNE) |
| K3 | Mobilni izbornik nema usluga; „Usluge” i „Sve usluge” vode na nepostojeću stranicu na obje širine | S7, `S7-390-izbornik.png`, `scen.log` | A3 |

### Visoko

| # | Nalaz | Dokaz | Odgovoran |
|---|---|---|---|
| V1 | Postojeći provjereni sadržaj nije prenesen: tablica obveza i SECAP imaju `[propis u pripremi]`, a rea-sjever.hr već navodi zakonsku osnovu i rokove | S2; usporedba s /akcijski-plan-...-secap/ | A2 |
| V2 | Samo 1 od 11 usluga ima predložak; nije dokazano da T3 odgovara planskim dokumentima i klimatskom potvrđivanju | link graf: 10 usluga → # | A3 (drugi primjer T3: SECAP) |
| V3 | Partner i novinar: nema stranice tima ni stručnosti, nema imenovanog kontakta za medije ni projektnu suradnju; EN dio je jedna stranica s 28 mrtvih poveznica | S5, S6 | A2 (sadržaj, imena), A3 (predlošci Tim, Za medije, EN projekt) |
| V4 | Neusklađene brojke vidljive čitatelju: naslovnica „+101 JLS u 8 županija izvan KKŽ” i „121 JLS”, reference „72 reference u 17 županija”. Nije objašnjeno što se broji | `1440-naslovnica-full.png`, `1440-reference-full.png` | A2 (definicija brojki, jedan izvor) |
| V5 | Fontovi se učitavaju s fonts.googleapis.com / gstatic.com (IP posjetitelja ide Googleu bez privole); javna ustanova, GDPR | mrežni zahtjevi naslovnice | A4 (lokalno posluživanje u gradnji) |
| V6 | Na naslovnici i u izborniku nema ulaza za poslovne subjekte, a postojeća stranica ima stupac „Privatni sektor”. MASTER PROMPT § 3 ih navodi kao ciljnu skupinu. Odluka mora biti svjesna, a ne propust | usporedba naslovnica | A2 (uz odluku naručitelja) |

### Srednje

| # | Nalaz | Dokaz | Odgovoran |
|---|---|---|---|
| S1 | Obrazac pretrage na naslovnici šalje na naslovnica.html?q= umjesto na pretragu | `scen.log` | A3/A4 |
| S2 | „Za medije” (podnožje) i „Novinar ste” (kontakt) vode na različita odredišta | S6 | A3 |
| S3 | Mobilna naslovnica ima 15 ekrana; karta KKŽ zauzima oko 2 ekrana i važna je samo za KKŽ (20/25), a ne za 101 JLS izvan nje. Na mobitelu uputa kaže „mišem” | S7 | A3 |
| S4 | SEO osnova u predlošku: 0 JSON-LD, nema canonical ni hreflang (ni na HR/EN paru), nema og: oznaka | `misc` provjera | A4 uz nadzor A5 |
| S5 | Gumb „Studija slučaja” na stranici gradova vodi na #, iako predložak postoji | link graf | A3 |
| S6 | EN tablica projekata nema uloge koje HR tablica već ima | S5 | A2/A4 (jedan izvor po projektu) |

### Nisko

- axe „region”: poveznica za preskakanje i gornja traka su izvan orijentira (moderate, svi predlošci). Odgovoran A3/A4.
- Motiv kompasa iz loga nije iskorišten; identitet bez loga nosi samo par boja. Odgovoran A3, nije uvjet.

## Procjena prema pitanjima iz MASTER PROMPTA

| Pitanje | Procjena |
|---|---|
| Brzina pronalaska | Za JLS i ustanove odlično: 1 klik do usluge, ulaz po zadatku. Za suvlasnike, novinare i partnere na EN-u slijepe ulice. |
| Razumljivost | Jasan, kratak jezik bez žargona; „Kratki odgovor”, „Radite vi / Zajedno”, „Što ne radi” kod AI alata. Najbolji dio prototipa. |
| Povjerenje | Visoko po pristupu (izvori, datum provjere, ostvareno/planirano, upozorenje o zastarjelosti), a nisko po trenutačnom stanju: 245 oznaka `[u pripremi]` i neusklađene brojke rade obrnuto. |
| Jasnoća usluga | Struktura od 4 skupine × 11 usluga je jasna i dosljedna na naslovnici, izborniku i stranicama publike. Detalj usluge postoji samo za OJN. |
| Suvišni koraci | Vodič → stranica Građani → mrtvi gumb (jedan korak viška i bez cilja). Podnožje „Za medije” na mobitelu je na 14,7 ekrana. |
| Korisno ili dekorativno | Korisno: status poziva, tablica obveza, swimlane procesa, filtri referenci, „Agencija ukratko”. Dijelom dekorativno: karta KKŽ na naslovnici (prevelika za vrijednost izvan jedne županije), numerirane oznake „01 · Aktualno”. Lažni razgovor PITAI je ilustracija, označena kao statična, prihvatljivo. |
| Prepoznatljiv identitet | Dosljedan brendu, bez generičkih fotografija i kartica. Prepoznatljiv je po boji, ne po obliku. Podsjeća na državne sustave oblikovanja. |
| Korisna bez vizualnih efekata | Da. Stranica je u biti tekst, tablice i poveznice; nijedna funkcija ne ovisi o animaciji ili slici. |
| Bolja od postojeće? | Bolja: mobitel, OJN, građani (status poziva), pregled projekata, pristupačnost, struktura usluga. Lošija: višestambene zgrade (nema stranice), tim (nema stranice), privatni sektor (nestao), sadržaj SECAP-a (postojeći tekst zamijenjen oznakama). |

## Ocjene po rubrici

| Kriterij | Max | Bodovi | Status | Glavni dokaz |
|---|---:|---:|---|---|
| Korisnost za ciljne skupine | 20 | 10 | djelomično | 2 prolaze, 4 djelomično, 1 pada, 1 neprovjeren |
| Korisničko iskustvo i navigacija | 15 | 10 | provjereno | desktop izbornik odličan; mobilni bez usluga; pretraga s naslovnice ne vodi na rezultate |
| Kvaliteta i struktura sadržaja | 15 | 6 | provjereno | 1/11 usluga; 245 oznaka; postojeći sadržaj nije prenesen; neusklađene brojke |
| Vizualni identitet i originalnost | 10 | 7 | provjereno | dosljedno brendu; prepoznatljivo samo po boji |
| Tehnička kvaliteta i funkcionalnost | 10 | 5 | djelomično | 0 grešaka u konzoli, obrasci rade; HTML validacija i build neprovjereni |
| SEO, GEO i AEO | 10 | 4 | djelomično | jedinstveni naslovi i opisi, AEO odgovori; nema Scheme, canonicala ni hreflanga |
| Mobilno iskustvo | 5 | 3,5 | provjereno | nema bočnog pomicanja, ciljevi ≥ 24 px; izbornik bez usluga |
| Pristupačnost | 5 | 4 | djelomično | axe 0 critical/serious; fokus i zoom u redu; tipkovnica nije provjerena na svim putanjama |
| Performanse | 5 | 0 | neprovjereno | Lighthouse nije pokrenut |
| Održavanje i skalabilnost | 5 | 0 | neprovjereno | nema CMS-a |
| **Ukupno** | **100** | **49,5** | | prag 90; na 80 % je samo pristupačnost (4/5) |

## Konkretne korekcije za iteraciju 1 (prije programiranja)

| Prioritet | Korekcija | Odgovoran | Kriterij prihvaćanja (provjerit će A6) |
|---|---|---|---|
| 1 | Predložak „Obnova višestambene zgrade” (faze od odluke suvlasnika do izvedbe, status poziva, prijava na radionicu) i predložak događaja ili radionice | A3 + A2 | S4 ≤ 3 klika na 1440 i 390 bez # |
| 2 | Odlučiti i oblikovati konverziju „Zakažite besplatno savjetovanje” (obrazac s unaprijed odabranom temom i gradom, i/ili telefon s terminima); stranica „Sunčana elektrana na kući” povezana s otvorenim pozivom | A3 (tok), A2 (sadržaj), naručitelj (građani izvan osnivača) | S3: CTA vodi na radni obrazac ili telefon u ≤ 2 klika |
| 3 | Stranica „Sve usluge” i usluge u mobilnom izborniku (podizbornik ili akordeon po 4 skupine) | A3 | svaka usluga u ≤ 2 dodira iz mobilnog izbornika |
| 4 | Drugi primjer T3 za SECAP (ili klimatsko potvrđivanje) s prenesenim postojećim tekstom o zakonskoj osnovi i rokovima | A3 + A2 | S2 prolazi; tablica obveza bez `[propis u pripremi]` tamo gdje postojeća stranica već ima podatak |
| 5 | Predlošci „Tim i stručnost” (ime, uloga, linija usluge, kontakt) i „Za medije” (imenovana osoba, činjenice s datumom, logo, priopćenja); jedno odredište za sve poveznice za medije | A3 + A2 | S5 i S6 ≤ 2 klika do imenovane osobe |
| 6 | EN: barem predložak projekta i tima; uloge i programi iz istog izvora kao HR | A3 + A2 | S5 na EN bez # u glavnom putu |
| 7 | Definirati brojke (što je „121”, što „72 reference”, koliko županija) i učiniti ih jednim izvorom | A2 | nema proturječja između naslovnice, referenci i EN |
| 8 | Pretraga s naslovnice → rezultati; „Studija slučaja” → predložak; skratiti mobilnu naslovnicu (karta KKŽ prebačena na reference ili sažeta); uputa za kartu bez „mišem” | A3 | mobilna naslovnica ≤ 10 ekrana; nijedna glavna poveznica ne vodi na # |
| 9 | Ulaz za poslovne subjekte: zadržati (klimatsko potvrđivanje) ili svjesno ukinuti uz zapis odluke | A2 + naručitelj | odluka zapisana |
| 10 | Za gradnju (ne blokira iteraciju 1): lokalni fontovi, JSON-LD (Organization / GovernmentOrganization, Service, FAQPage, Article), canonical, hreflang HR↔EN, sitemap; W3C validator i Lighthouse | A4 uz nadzor A5 | rubrika SEO ≥ 8, performanse izmjerene |

Ne mijenjati: ulaz po zadatku na naslovnici i stranici gradova, predložak OJN (okvir „Ukratko”, swimlane, rokovi, FAQ, obrazac s unaprijed odabranom uslugom), status poziva s datumom provjere i upozorenjem o zastarjelosti, odvojeno „ostvareno” i „planirano” na projektima, opise AI alata sa „Što ne radi”, sustav fokusa i obrazaca.

## Snimke (`snimke/`)

- Puni predlošci: `1440-<predložak>-full.png` i `390-<predložak>-full.png` (46 datoteka).
- Scenariji: `S1-*` … `S7-*` (koraci po širini), `s1-1440-usluge-izbornik.png` (mega izbornik), `s1-1440-pretraga.png`.
- Obrasci: `S1-*-4-validacija.png`, `obrazac-usluga-ojn-poslano.png`, `obrazac-kontakt-poslano.png`.
- Pristupačnost: `fokus-1440-izbornik.png`, `kb-1440-mega-fokus.png`, `zoom200-usluga-ojn.png`, `axe.json`.
- Postojeća stranica: `postojeca-1440-naslovnica.jpg`, `postojeca-500-naslovnica.jpg`.
- Zapis koraka scenarija: `scen.log`.
