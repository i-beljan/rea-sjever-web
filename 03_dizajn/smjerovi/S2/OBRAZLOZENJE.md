---
agent: A3
zadatak: F3 vizualni smjer S2 — moderan, tehnološki i inovativan
faza: F3
status: gotovo (prijedlog za K3)
datum: 2026-12-17
model: opus
ulazi: [00_projekt/PLAN.md § 4, 00_projekt/HANDOFF_PREDLOZAK.md, 03_dizajn/BRIEF_F3_smjerovi.md, 02_strategija/PROJEKTNI_ZADATAK_UX_UI.md, 02_strategija/sadrzajni-koncept.md, 02_strategija/USPOREDBA_A1_A2.md § 4–7, 02_strategija/informacijska-arhitektura.md (dijelovi), ulazi/interni-materijali/{POTVRDENO_iz_materijala.md, navodi-narucitelja.md, brosura-str-1.png, brosura-str-2.png, pitai-list-1.png, REA_Sjever_brosura_v3.pdf (slika karte)}, ulazi/postojeca-stranica/inventar.csv (naslovi vijesti), ulazi/brand/*.svg, 03_dizajn/prototipi/scroll-koncept-v1 (snimke)]
izlazi: [03_dizajn/smjerovi/S2/naslovnica.html, 03_dizajn/smjerovi/S2/usluga-ojn.html, 03_dizajn/smjerovi/S2/snimke/*.png, 03_dizajn/smjerovi/S2/_izvor/*, 03_dizajn/smjerovi/S2/OBRAZLOZENJE.md]
---

# S2 · „Karta i instrumenti”

## Sažetak (≤ 300 riječi)

S2 prikazuje agenciju kroz podatke i alate, a ne kroz slike. Glavni element je **interaktivna karta suradnje** Koprivničko-križevačke županije. Napravljena je iz stvarnih granica općina (geoBoundaries / OpenStreetMap) i razvrstavanja s karte iz brošure (prosinac 2026.). Načelnik u izborniku nađe svoju općinu, karta je istakne i ispiše razinu suradnje. Primjer „7 općina, jedan SECAP” jednim klikom pokaže tih sedam općina na karti. Brojke iz brošure prikazane su kao očitanja: tabularne znamenke, datum stanja i poveznica na izvor uz svaku.

Alati (PITAI, VIREAS, Mapa solarnog potencijala, OJN platforma) predstavljeni su kao proizvodi. Svaki ima tehnički list: za koga je, što radi, **što ne radi** i status. Asistenti imaju oznaku AI, a VIREAS se pokreće tek na klik. Uz popis alata stoji statični primjer PITAI-ja iz letka.

Naslovnica na prvom ekranu odgovara tko je agencija i za koga radi. H1 je poruka iz brošure, a do njega je ploča „Za koga radimo” s tri publike i zadacima. Ispod je polje „Što trebate riješiti?”, a na dnu prvog ekrana traka s četiri potvrđene brojke. Stranica OJN-a ima ljepljivi blok „Ukratko” s modelom plaćanja, rokom i jednim primarnim CTA-om. Proces je prikazan kao dijagram s dvije trake („Vi” i „REA Sjever”), da se odmah vidi tko što radi.

Pokret postoji samo kao odgovor na radnju korisnika (isticanje na karti, strelice na hoveru) i gasi se uz `prefers-reduced-motion`. Naslovnica teži 198 KB s fontom, ima 4 resursa i nijednu sliku. Fokus je vidljiv, nema bočnog pomicanja na 320 px i nema ciljeva dodira manjih od 24 px (automatska provjera). Svi tekstualni parovi boja imaju najmanje 4,5 : 1.

Glavni rizik je održavanje karte: urednik mora za svaku općinu voditi razinu suradnje. Uz to, razvrstavanje je preneseno s rasterske slike i treba ga potvrditi.

## 1. Ideja smjera u pet rečenica

1. Agencija koja razvija vlastite alate treba izgledati kao alat: precizno, mjerljivo i provjerljivo.
2. Identitet ne nose fotografije ni ilustracije. Nose ga stvarni podaci: karta suradnje, brojke s datumom stanja i alati s tehničkim listom.
3. Kompas iz loga i ime „Sjever” daju opravdanje za kartografski jezik: karta je dokaz, a ne ukras.
4. Sučelje je mirno (bijele plohe, tanke linije, sistemski monospace za metapodatke), a boja se troši samo na podatke i radnje.
5. Pokret postoji samo kad korisnik nešto pita, na primjer „gdje je moja općina?”, i tada odgovara na to pitanje.

## 2. Ključne odluke

### Tipografija

| Uloga | Font | Veličina / prored (desktop → mobitel) | Težina |
|---|---|---|---|
| H1 naslovnica | Hanken Grotesk | 60/1,04 → 36/1,08 | 700 |
| H1 usluga | Hanken Grotesk | 52/1,06 → 32/1,1 | 700 |
| H2 odjeljka | Hanken Grotesk | 40/1,15 → 30 (usluga 32 → 26) | 650 |
| H3 | Hanken Grotesk | 20–24/1,3 → 18–20 | 650 |
| Uvod (lead) | Hanken Grotesk | 20–21/1,55 → 17 | 400 |
| Tijelo | Hanken Grotesk | 18/1,55 → 17 | 400 |
| Pomoćni tekst | Hanken Grotesk | 15–16/1,45 | 400–550 |
| Metapodaci (stanje, izvor, oznake, indeks odjeljka) | sistemski monospace (`ui-monospace`, Cascadia, Roboto Mono, Menlo, Consolas) | 12,5–13 | 400–500, verzal za oznake |
| Brojke | Hanken Grotesk, tabularne znamenke (`tnum`) | 34 (traka) / 56 (usluga) / 72 (20 / 25) / 96 (primjer „7”) | 700 |

- Hanken Grotesk je **jedna varijabilna datoteka po podskupu** (latin + latin-ext, 54 KB), pa nema više datoteka po težini. Za produkciju je predviđeno lokalno posluživanje (licenca za HK Grotesk na webu `[PROVJERITI]`).
- Monospace je sistemski, pa ne preuzima ništa. Tehnički ton dobivamo bez dodatnog fonta.

### Boje

Brand ostaje osnova: plava #02528A za radnje, poveznice i naslove, zelena #7FBE41 za podatke i velike brojke na plavoj. Proširenja:
- **#013A63** (duboka plava): tamne plohe (alati, podnožje, pomoćna traka).
- **#3D6B17**: zelena za tekst na bijeloj (status „otvoren”, oznaka modela plaćanja, brojevi grupa).
- **#2F5A10**: najtamniji razred karte. S #7FBE41 ima 3,61 : 1 i jasno se razlikuje od razreda 2.
- Razred „1 usluga” ima šrafuru (zelene crte na #D3E8BC), da se ne razlikuje samo bojom.
- **#8A4B00**: status „najavljen”. Uz boju ga uvijek prati oblik (prazni krug) i riječ.
- Siva skala: #10212F (tekst), #4A5966 (sekundarni tekst), #71808D (rubovi kontrola, ≥ 3 : 1), #D5DEE6 (ukrasne linije), #F4F7FA i #EEF4F9 (plohe).
- **Bez gradijenata.** Jedini uzorak je šrafura na karti i na zamjenskim oznakama, gdje ima funkciju.

### Mreža i razmaci

- 12 stupaca, sadržaj najviše 1280 px, razmak između stupaca 24 px (18 px ispod 420 px).
- Ljestvica razmaka: 4 · 8 · 12 · 16 · 24 · 32 · 48 · 64 · 96. Odjeljci imaju 96 px na desktopu i 64 px na mobitelu.
- Odjeljci počinju **indeksom** (`01 · Aktualno`) i tankom crtom. Indeks služi za orijentaciju na dugoj naslovnici, kao u tehničkoj dokumentaciji.
- **Umjesto kartica koristim popise s crtama i tablice.** Kartica postoji samo ondje gdje je jedan predmet zaista zaseban: ploča „Za koga radimo”, blok „Ukratko” i primjer PITAI razgovora.

### Komponente (prikazane u prototipu)

| Komponenta | Gdje | Bilješka |
|---|---|---|
| Zaglavlje: pomoćna traka + glavni izbornik u dvije skupine (publike · ponuda) | obje stranice | odgovara na primjedbu A0 o dvije osi; skupine su vizualno odvojene crtom i imaju zasebne `aria-label` |
| Mobilni izbornik (disclosure, Esc zatvara) | 390 px | Pretraga i Kontakt ostaju vidljivi izvan izbornika; snimka `naslovnica-390-izbornik-otvoren.png` |
| Preskočna poveznica | obje | prva stavka za tipkovnicu |
| Ploča publika sa zadacima | naslovnica | na prvom ekranu desktopa; na 390 px od drugog ekrana |
| Polje „Što trebate riješiti?” s čestim zadacima | naslovnica | radi bez JS-a (GET); u produkciji traži kuriran rječnik sinonima |
| Brojka s datumom stanja i izvorom | traka, usluga, karta | uvijek „Stanje: prosinac 2026.” i poveznica „izvor” |
| Stavka „Aktualno” (rok · status · naslov · publika) | naslovnica | cijeli redak je cilj klika; fokus se ocrtava na retku |
| Oznaka statusa poziva: otvoren · najavljen · zatvoren | naslovnica, usluga | boja + oblik + riječ |
| Oznaka modela plaćanja | usluga | „Plaćena usluga” `[PROVJERITI]` |
| Oznaka AI | usluge, alati | tekstualna, ne samo ikona |
| Interaktivna karta + tablični ekvivalent | naslovnica | izbor općine, isticanje razreda, primjer „7 općina”; `<details>` s tablicom svih 25 |
| Tehnički list alata | naslovnica | za koga · što radi · što ne radi · status |
| Blok „Ukratko” (ljepljiv) | usluga | za koga · model plaćanja · trajanje · sljedeći rok · primarni CTA |
| Sadržaj stranice („Na ovoj stranici”) | usluga | |
| Dijagram procesa s dvije trake | usluga | na mobitelu numerirani popis s oznakom tko radi |
| Tablica rokova | usluga | na mobitelu se slaže u retke s oznakama |
| Filtar referenci (obrazac) + tablica rezultata | usluga | radi bez JS-a |
| Česta pitanja (`<details>`) | usluga | |
| CTA traka | usluga | ista radnja kao u bloku „Ukratko” |
| Podnožje s „Postavke kolačića” kao gumbom | obje | |
| Zamjenska oznaka sadržaja `[…]` | posvuda | iscrtkani okvir: odmah se vidi što nedostaje |

Nisu nacrtani, ali ih predviđam za sintezu: banner kolačića, obrazac upita sa svim stanjima, paginacija, oznaka EU financiranja, prebacivanje jezika na EN stranici.

### Ikonografija

- Linijske ikone 24 × 24, debljina crte 1,8, `currentColor`, inline SVG. Četiri ikone grupa usluga slijede motive iz brošure (munja, popis, euro, ljudi) i stoje u plavom krugu kao u brošuri.
- Strelica znači „idi na stranicu”, ikona vanjske poveznice znači „napušta stranicu” (uz skriveni tekst „vanjska stranica”).
- Bez dekorativnih ikona uz naslove odjeljaka. Indeks odjeljka preuzima tu ulogu.

### Pokret

| Pokret | Svrha | Bez pokreta (`prefers-reduced-motion`) |
|---|---|---|
| Isticanje općina na karti (prozirnost 150 ms) | pokazuje odgovor na korisnikov izbor | isticanje bez prijelaza |
| Pomak na kartu nakon „Prikaži na karti” | vodi pogled do odgovora | skok bez animacije |
| Strelica se pomakne 3–4 px na hoveru | najavljuje da je cijeli redak poveznica | bez pomaka |

Nema animacije pri učitavanju, brojača od nule, slidera ni videa.

### Procjena scroll prototipa „zora” (`prototipi/scroll-koncept-v1`)

**Ne preuzimam ga, ni u bloku „Dokaz”.**
- Scena sa suncem i krovovima traje ~520 svh i ilustrativna je: ne objašnjava brojku, samo je uokviruje.
- Brojke u njoj (MWh, t CO₂) nisu u `POTVRDENO_iz_materijala.md`.
- Ilustracija tri grada traži stalno crtanje za nove sadržaje, što loše utječe na održivost za urednike.
- Težina i JS-ovisnost ugrožavaju proračun performansi.

Iz njega zadržavam **jednu ideju: brojka vezana uz mjesto.** U S2 tu ulogu ima karta suradnje, i to sa stvarnim granicama, stvarnim razvrstavanjem i interakcijom na zahtjev.

## 3. Prednosti

1. **Dokaz je provjerljiv, a ne deklarativan.** Načelnik vidi svoju općinu i susjede, što je jači argument od slogana.
2. **Jasno razlikovanje od državnih portala i od predložaka.** Karta, tehnički listovi alata i tabularne brojke prepoznatljivi su i bez loga.
3. **Vrlo lagano:** 198 KB s fontom, 4 resursa, bez slika. Nema ovisnosti o fotografijama s pravima (U6).
4. **Iskreno o granicama.** Odjeljak „Što ne radi” uz svaki alat odgovara na rizik „AI izloga” iz projektnog zadatka § 13.2.
5. **Put prioriteta 1 je kratak.** Na OJN se s naslovnice dolazi jednim klikom, s četiri mjesta (ploča publika, česti zadaci, Aktualno, usluge). Obrazac je drugi klik, a CTA je na prvom ekranu stranice usluge.
6. **Dijagram s dvije trake** odmah kaže koliko posla ima naručitelj, a to je glavno pitanje ravnatelja ustanove.

## 4. Nedostaci i rizici

| Rizik | Težina | Ublažavanje |
|---|---|---|
| Razvrstavanje 25 općina **preneseno je s rasterske karte iz brošure**, očitavanjem boja | visoka dok se ne potvrdi | potvrda nositelja; u CMS-u polje „razina suradnje” po JLS-u (tip Brojka/Referenca), karta se generira iz podataka |
| Karta treba održavanje (granice + podatak po općini) | srednja | granice se rijetko mijenjaju; podatak se održava jednom godišnje uz brošuru; skripta `_izvor/karta_kkz.py` |
| „+101 JLS u 8 županija” nema kartu jer nemamo popis | niska | kad popis postoji, ista komponenta radi za cijelu Hrvatsku (razina županija) |
| Tamni odjeljak alata i PITAI primjer mogu se doživjeti kao tehnološki izlog | srednja | tehnički list sa „Što ne radi”, statični primjer s izvorom, nema pokretanja bez klika |
| Polje „Što trebate riješiti?” bez dobre pretrage šteti | srednja | u v1 rječnik sinonima i ručno kurirani rezultati za 20–30 čestih upita; inače polje ukloniti |
| Monospace oznake starijim korisnicima mogu djelovati „tehnički” | niska | monospace samo za metapodatke, nikad za upute ni radnje; veličina ≥ 12,5 px |
| Puno zamjenskih oznaka `[…]` (rokovi, uloge u projektima, model plaćanja) | srednja za dojam na K3 | to je stvarno stanje sadržaja; popis u § 7 |
| Izbor općine u karti traži JS | niska | bez JS-a ostaju karta s `<title>` po općini i tablica svih 25 |
| Susjedni razredi 2 i 1 imaju nizak kontrast boje (1,72 : 1) | niska | razred 1 ima šrafuru, granice su bijele, a isti podatak je u tablici, u izborniku i u očitanju |

## 5. Samoprocjena prema kriterijima § 13.5

| Kriterij | Težina | Ocjena (0–100) | Obrazloženje |
|---|---:|---:|---|
| Razumljivost u 5 s | 20 % | 85 | Na 1440 px H1, uvod i sve tri publike su na prvom ekranu. Na 390 px su H1 i uvod na prvom ekranu, a publike počinju na dnu prvog i završavaju na drugom. H1 iz brošure („općina i gradova”) ne spominje građane, što nadoknađuje uvodna rečenica. Test s korisnicima nije proveden. |
| Korisnost za prioritet 1 (OJN ≤ 3 klika) | 20 % | 90 | Naslovnica → OJN: 1 klik. OJN → obrazac: 2. klik. „Ukratko” i CTA su na prvom ekranu (desktop) i odmah ispod uvoda (mobitel). Odbitak jer model plaćanja i rokovi nisu potvrđeni. |
| Pristupačnost | 15 % | 80 | Kontrasti izračunati (§ 6). Fokus vidljiv (3 px, na tamnom #9FD16B). Ciljevi dodira ≥ 24 px provjereni skriptom. Nema bočnog pomicanja na 320 px. Postoji `prefers-reduced-motion`, jedan H1 i orijentiri. Karta ima tablični ekvivalent. **axe i čitač zaslona nisu pokrenuti (neprovjereno).** |
| Identitet | 15 % | 80 | Brand boje i font, ikone i karta iz brošure, zelena brojka na plavoj u primjeru „7”. Prepoznatljiv je i bez loga, ali više po karti nego po boji. |
| Performanse | 10 % | 95 | Naslovnica 198 KB (143 KB HTML + 54 KB font), 4 resursa, lokalni LCP 0,4 s. Lighthouse nije pokrenut. |
| Održivost za urednike | 10 % | 75 | Nema slika po stranici. Karta i brojke traže podatke iz CMS-a, ne dizajnera. Tehnički list alata traži disciplinu u pisanju „Što ne radi”. |
| Prikladnost i originalnost | 10 % | 80 | Mirno i službeno, bez reklamnog tona. Originalnost dolazi iz podataka agencije, a ne iz efekta. |
| **Ponderirano** | | **≈ 84** | |

Napomena: ocjene su moja subjektivna procjena. Ocjenu za K3 daje A6.

## 6. Kontrasti korištenih parova (WCAG 2.x, izračunato skriptom)

| Prvi plan | Pozadina | Uporaba | Omjer | Zahtjev | Rezultat |
|---|---|---|---:|---|---|
| `#10212F` | `#FFFFFF` | osnovni tekst | 16,40 : 1 | ≥ 4,5 | prolazi |
| `#4A5966` | `#FFFFFF` | sekundarni tekst, meta | 7,21 : 1 | ≥ 4,5 | prolazi |
| `#4A5966` | `#F4F7FA` | sekundarni tekst na sivoj | 6,71 : 1 | ≥ 4,5 | prolazi |
| `#02528A` | `#FFFFFF` | poveznice, naslovi, fokus | 8,15 : 1 | ≥ 4,5 | prolazi |
| `#02528A` | `#F4F7FA` | poveznice na sivoj plohi | 7,58 : 1 | ≥ 4,5 | prolazi |
| `#02528A` | `#EEF4F9` | oznaka AI, hover | 7,35 : 1 | ≥ 4,5 | prolazi |
| `#FFFFFF` | `#02528A` | tekst na plavoj (gumb, traka) | 8,15 : 1 | ≥ 4,5 | prolazi |
| `#FFFFFF` | `#013A63` | tekst na tamnoj plohi | 11,75 : 1 | ≥ 4,5 | prolazi |
| `#C9D8E6` | `#013A63` | meta na tamnoj plohi | 8,09 : 1 | ≥ 4,5 | prolazi |
| `#DCE7F1` | `#013A63` | sekundarni tekst na tamnoj | 9,37 : 1 | ≥ 4,5 | prolazi |
| `#DCE7F1` | `#02528A` | meta u bloku primjera | 6,50 : 1 | ≥ 4,5 | prolazi |
| `#7FBE41` | `#02528A` | velika zelena brojka / naslov na plavoj | 3,63 : 1 | ≥ 3 (samo veliki tekst) | prolazi |
| `#10212F` | `#7FBE41` | tekst gumba na tamnoj plohi | 7,30 : 1 | ≥ 4,5 | prolazi |
| `#9FD16B` | `#013A63` | fokus na tamnoj plohi | 6,61 : 1 | ≥ 3 (netekstualno) | prolazi |
| `#9FD16B` | `#02528A` | fokus na plavoj | 4,58 : 1 | ≥ 3 (netekstualno) | prolazi |
| `#3D6B17` | `#FFFFFF` | zelena za tekst (status otvoren) | 6,34 : 1 | ≥ 4,5 | prolazi |
| `#3D6B17` | `#EFF6E7` | oznaka modela plaćanja | 5,74 : 1 | ≥ 4,5 | prolazi |
| `#8A4B00` | `#FFFFFF` | status najavljen | 6,80 : 1 | ≥ 4,5 | prolazi |
| `#71808D` | `#FFFFFF` | rubovi polja i kontrola | 4,06 : 1 | ≥ 3 (netekstualno) | prolazi |
| `#FFFFFF` | `#2F5A10` | natpis na karti, razred 3+ | 8,11 : 1 | ≥ 4,5 | prolazi |
| `#10212F` | `#7FBE41` | natpis na karti, razred 2 | 7,30 : 1 | ≥ 4,5 | prolazi |
| `#10212F` | `#D3E8BC` | natpis na karti, razred 1 | 12,52 : 1 | ≥ 4,5 | prolazi |
| `#10212F` | `#E4E9EE` | natpis na karti, razred 0 | 13,42 : 1 | ≥ 4,5 | prolazi |
| `#10212F` | `#EEF4F9` | pitanje u PITAI primjeru | 14,79 : 1 | ≥ 4,5 | prolazi |
| `#10212F` | `#EFF6E7` | odgovor u PITAI primjeru | 14,84 : 1 | ≥ 4,5 | prolazi |
| `#2F5A10` | `#7FBE41` | razred 3+ uz razred 2 na karti | 3,61 : 1 | ≥ 3 (netekstualno) | prolazi |
| `#7FBE41` | `#D3E8BC` | razred 2 uz razred 1 | 1,72 : 1 | — | razred 1 ima šrafuru i tekstualni ekvivalent |
| `#7FBE41` | `#FFFFFF` | zelena na bijeloj | 2,25 : 1 | — | **ne koristi se za tekst**, samo kao ukrasni rub uz tekst |

Natpisi na karti imaju obrub (halo) u boji pozadine, pa ostaju čitljivi i kad prelaze granicu općine.

## 7. Činjenice (izvori)

- Brojke 230+, 121, 50+, 23, 20 / 25 i +101 (8 županija); poruka „Stručni partner općina i gradova za energiju i klimu.”; četiri grupe usluga s opisima; primjer „7 općina, jedan SECAP”; PITAI (tri jezika, ne čuva povijest, primjer upita, PITAI Legrad). Izvor: `ulazi/interni-materijali/POTVRDENO_iz_materijala.md`, snimke brošure i letka (prosinac 2026.).
- Razvrstavanje općina na karti: očitano sa slike karte u `REA_Sjever_brosura_v3.pdf` (str. 1). Zbroj se slaže s 20 / 25. `[PROVJERITI]` pojedinačno.
- Granice: geoBoundaries HRV ADM2 (gbOpen, izvor OpenStreetMap, CC BY-SA 2.0), https://www.geoboundaries.org/api/current/gbOpen/HRV/ADM2/, pristup 17. 12. 2026.
- Naslovi i datumi vijesti: `ulazi/postojeca-stranica/inventar.csv`.
- VIREAS razvijen u projektu BauNOW (Interreg Euro-MED): `02_strategija/neovisno/analiza-agencije.md` (GI2025).
- Uredi, telefon, e-pošta: `02_strategija/PROJEKTNI_ZADATAK_UX_UI.md` § 2; brošura.

## 8. Pretpostavke

- OJN je plaćena usluga (GI2025 je svrstava u prihode s tržišta). Tko plaća i kako nije poznato, pa je uz oznaku `[provjeriti]`.
- Koraci OJN-a (iskaz interesa → ovlaštenje i podaci → postupak → okvirni sporazum) složeni su iz brošure i `sadrzajni-koncept.md` § 4. Nositelj usluge ih mora potvrditi.
- Statusi u bloku „Aktualno” i u tablici rokova su **primjeri prikaza** i tako su označeni.

## 9. Neprovjereno

- axe-core, Lighthouse i test čitačem zaslona nisu pokrenuti; alati nisu dostupni u okruženju bez preuzimanja. Provjereno je skriptom u Playwrightu: broj H1, položaj H1, ciljevi dodira < 24 px, bočno pomicanje na 320 i 390 px, redoslijed fokusa u zaglavlju te težina i broj resursa.
- Prikaz u Safariju i Firefoxu.
- Hanken Grotesk se u prototipu učitava s Google Fontsa. Za produkciju je predviđeno lokalno posluživanje.

## 10. Otvorena pitanja (za naručitelja i nositelje)

1. Potvrda razine suradnje za svaku od 25 općina (tablica u prototipu, `<details>` ispod karte).
2. Popis 101 JLS-a i 8 županija, ako se želi karta Hrvatske.
3. OJN: model plaćanja, javni rok za iskaz interesa, trajanje koraka, smije li predložak ovlaštenja biti javan.
4. VIREAS i Mapa solarnog potencijala: tekst „Što ne radi” i odgovorna osoba.
5. Uloga REA Sjever i ostvareni rezultati za REDESIGN, OUR-CEE i CROSS-EV.
6. „Poduzeća” u izborniku: S2 ga ne prikazuje (7 stavki). Ako se doda, ide u skupinu publika.

## 11. Za sljedećeg agenta (A3 sinteza, A4, A6)

- Prototipi su samostalni HTML-ovi koje sastavlja `_izvor/build.py` (`python3 -I build.py`). Izvori su `stil.css` (tokeni), `zaglavlje.html`, `podnozje.html` i `*.tpl.html`. Mijenja se izvor, ne gotov HTML.
- Kartu generira `_izvor/karta_kkz.py`: pojednostavljuje geoBoundaries i projicira u SVG 800 × 563. Razvrstavanje je rječnik `KKZ` na vrhu skripte. Za produkciju podatak treba ići iz CMS-a.
- Ako se odabere S2 ili njegov dio, preporuke za prijenos u sintezu: karta suradnje (blok „Dokaz”), brojka s datumom stanja, tehnički list alata, blok „Ukratko” i dijagram s dvije trake. Ti elementi rade i u institucionalnom (S1) i u edukativnom (S3) izrazu.
- Snimke: `snimke/` (prvi ekran i cijela stranica na 1440 i 390 px; dodatno karta u interakciji, fokus, otvoren mobilni izbornik i ljepljivi blok „Ukratko”).
