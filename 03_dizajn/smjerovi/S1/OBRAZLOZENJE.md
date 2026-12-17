---
agent: A3
zadatak: F3 vizualni smjer S1, institucionalni i autoritativni
faza: F3
status: gotovo (prototip za K3)
datum: 2026-12-17
model: opus
ulazi: [00_projekt/PLAN.md § 4, 00_projekt/HANDOFF_PREDLOZAK.md, 03_dizajn/BRIEF_F3_smjerovi.md, 02_strategija/PROJEKTNI_ZADATAK_UX_UI.md, 02_strategija/sadrzajni-koncept.md, 02_strategija/informacijska-arhitektura.md (izbornik, OJN), 02_strategija/USPOREDBA_A1_A2.md § 5 i § 7, 02_strategija/pozicioniranje-i-poruke.md § 1.3, 02_strategija/korisnicke-putanje.md S1, ulazi/interni-materijali/POTVRDENO_iz_materijala.md, brosura-str-1.png, brosura-str-2.png, pitai-list-1.png, REA_Sjever_brosura_v3.pdf (izrez karte), navodi-narucitelja.md, ulazi/postojeca-stranica/inventar.csv (naslovi i datumi vijesti), ulazi/brand/logo-color.svg, logo-white.svg]
izlazi: [03_dizajn/smjerovi/S1/naslovnica.html, usluga-ojn.html, komponente.html, OBRAZLOZENJE.md, snimke/*.png (13)]
---

# S1 · Institucionalni i autoritativni

## Ideja u pet rečenica

Agencija se predstavlja kao **javna služba koja polaže račune**: tko je, tko ju je osnovao, što radi i s kojim brojkama to dokazuje. Vizualni jezik je izravni nastavak brošure iz prosinca 2026.: plave trake preko cijele širine, zelene brojke na plavoj, svijetloplave plohe usluga s ikonom u krugu, četiri numerirane grupe usluga, karta „S nama već rade” i okvir „Iz prakse”. Na webu taj jezik dobiva red **registra**: popisi i tablice s ravnalima umjesto mreže kartica, svaki redak s rokom, statusom, ulogom ili izvorom. Prvi ekran ima osobnu iskaznicu agencije (status, godina osnivanja, osnivači, uredi, doseg) pa se javni status vidi prije prve usluge. Ukrasa nema; autoritet daju brojke s datumom stanja, potpuni nazivi usluga i dosljedna mreža.

## Ključne odluke

| Područje | Odluka | Zašto |
|---|---|---|
| Tipografija | Hanken Grotesk 400/600/700 (3 datoteke, `latin-ext`), fallback Arial. H1 56/60 (mob. 34), H1 podstranice 48 (mob. 32), H2 36 (mob. 28), H3 22, uvod 20, tekst 18/28 (mob. 17), mali 15, nadnaslov 14 verzal +0,09 em, brojke 80 (mob. 56) s tabularnim znamenkama | brand font; velik osnovni tekst za starije korisnike i JLS službenike; verzalni nadnaslovi iz brošure |
| Boje | plava #02528A nosi sve: tekst, poveznice, trake. Zelena #7FBE41 **samo** za velike brojke i drugi redak H1 na plavoj te za ne-tekst (crta iznad kartice, karta). Dodane: plava 900 #013A63, plava 50 #EDF3F8, zelena svijetla #B9DD94 (mali tekst na plavoj), zelena tamna #3D6B17 (zeleni tekst na bijelom) | brošura stavlja malu zelenu slovnu oznaku na plavu (3,63:1, pada AA); #B9DD94 zadržava dojam, a prolazi 5,37:1 |
| Mreža | 12 stupaca, sadržaj 1240 px, razmak 32 px (mob. 20 px). Ritam odjeljaka 96 / 64 px. Odnos 8:4 u uvodu, 7:5 u zaglavljima odjeljaka, 3:8 na podstranici (sadržaj stranice + tekst) | stroga mreža = institucionalni red; jedan obrazac zaglavlja odjeljka na cijeloj stranici |
| Izbornik | dvije grupe s vidljivim oznakama **ZA KOGA** (Gradovi i općine, Javne ustanove, Građani, Poduzeća) i **ŠTO NUDIMO** (Usluge, Projekti, Znanje i alati, O agenciji), odvojene crtom; „Usluge” otvara panel s četiri grupe iz brošure (uzorak disclosure, Esc zatvara). Gornja traka: javni status i osnivači + Novosti, Kontakt, Pretraga, English | odgovor na primjedbu A0 (USP § 7) o dvije taksonomije; na mobitelu Traži i Kontakt ostaju izvan izbornika |
| Komponente | osobna iskaznica agencije; ulazi po publici kao 4 stupca s ravnalima i 2–3 zadatka; „Aktualno” kao tablica obavijesti (rok · što · za koga · status); usluge u 4 svijetloplave plohe (jedina „kartična” ploha na stranici); brojke na plavoj traci; karta s legendom; „Iz prakse” s velikom zelenom sedmicom; alati i projekti kao registarske tablice; novosti kao 3 naslova s datumom | manje kartica, više tablica; ista tablica služi i urednicima (polja, ne slike) |
| Usluga OJN | plava traka s H1, uvodom i brojkom 230+; desno panel **Ključne informacije** (za koga, model plaćanja, što obuhvaća, sljedeći rok) s jednim primarnim CTA „Iskažite interes za nabavu 2027.”; ispod sadržaj stranice (sticky na desktopu) i odjeljci iz `sadrzajni-koncept.md` § 4, tablica rokova, popis naručitelja s filtrom koji radi i bez JS, rasklopiva pitanja, iskaz interesa s kanalima uz bok | CTA i model plaćanja u prvom ekranu na 1440 px; put naslovnica → OJN → obrazac = 2 klika |
| Ikonografija | linijske ikone 24 px, potez 1,8, u plavom krugu samo za grupe usluga (kao u brošuri); drugdje samo strelice i funkcionalne ikone | ikone ne nose značenje same, uvijek s tekstom |
| Pokret | nema animacija; samo prijelazi 150 ms na strelici izbornika i rasklopnim pitanjima, isključeni uz `prefers-reduced-motion`; glatko pomicanje samo uz `no-preference` | autoritet ne treba pokret; scroll prototip se u S1 ne koristi |
| Slike | nema fotografija. Karta KKŽ i mala karta Hrvatske izrezane su iz PDF-a brošure (WebP, 54 + 9 KB) | vlastiti materijal agencije; za produkciju treba SVG karta iz podataka |

## Prednosti

- Najbrže odgovara na „tko ste i smijem li vam vjerovati”: javni status, osnivači i godina osnivanja vidljivi su na prvom ekranu na 1440 i 390 px.
- Kontinuitet s brošurom: načelnik koji je dobio brošuru prepoznaje istu strukturu (4 grupe, iste brojke, ista karta).
- Tablice i popisi lako se održavaju: izgled ne ovisi o fotografijama ni ilustracijama po stranici.
- Lagano: naslovnica 193 KB HTML (karte i logotipi ugrađeni) + 3 datoteke fonta; bez JS biblioteka, JS samo za izbornik.

## Nedostaci i rizici

- **Hladnoća prema građanima**: građani dobivaju jedan stupac i zelenu oznaku „Besplatno”, ali ton je službeni. Ublažava se stranicom publike Građani (T2) s izborom „Gdje živite?”.
- **Sličnost s državnim portalima**: razlikovnost nose zelene brojke na plavoj i karta; bez njih smjer bi bio anoniman.
- **Gustoća na mobitelu**: naslovnica na 390 px ima oko 13 500 px visine; osobna iskaznica gura ulaze po publici na početak drugog ekrana (oko 1110 px). Ako test prvog ekrana pokaže problem, iskaznica se na mobitelu može sažeti u jedan redak.
- **Mnogo `[u pripremi]`**: tablice alata i projekata izgledaju dobro tek kad postoje uloga i rezultat. Bez tog sadržaja registarski prikaz otkriva praznine (što je i namjera, ali traži urednički rad prije objave).
- **Karta kao slika**: nazivi općina u slici nisu dostupni čitaču zaslona; nijanse 1/2/3 usluge međusobno imaju slab kontrast. Za produkciju: SVG s uzorkom ili brojem na općini i tekstualna tablica (već predviđena kao rasklopivi „Popis kao tekst”).
- Tablica popisa naručitelja na 390 px se pomiče bočno unutar vlastitog okvira (dopušteno za podatkovne tablice, okvir je fokusabilan); bolje rješenje u sintezi: složeni retci.

## Samoprocjena prema § 13.5 projektnog zadatka (subjektivna procjena)

| Kriterij | Težina | Ocjena 1–5 | Obrazloženje |
|---|---:|---:|---|
| Razumljivost u 5 s | 20 % | 5 | H1 + uvod + iskaznica kažu tko, za koga i tko je osnivač; bez animacije prije teksta |
| Korisnost za prioritet 1 (OJN ≤ 3 klika) | 20 % | 5 | 3 ulaza na OJN s naslovnice (Aktualno, zadatak u stupcu Gradovi i Ustanove, grupa usluga); obrazac na istoj stranici: 2 klika |
| Pristupačnost | 15 % | 4 | svi tekstualni parovi ≥ 4,5:1; fokus 3 px; ciljevi dodira ≥ 24 px (glavni 44–52 px); preskočna poveznica; jedan H1; orijentiri. Nije pokrenut axe ni čitač zaslona (**neprovjereno**); karta je slaba točka |
| Identitet | 15 % | 4 | jasno izveden iz brošure; bez logotipa prepoznatljiv po plavim trakama i zelenim brojkama; manje originalan od smjera koji gradi vlastiti motiv |
| Performanse | 10 % | 5 | procjena: ~195 KB HTML + ~75 KB fontova; Lighthouse nije pokrenut (**neprovjereno**) |
| Održivost za urednike | 10 % | 5 | nijedan predložak ne traži sliku; sve su polja (rok, status, uloga, brojka s datumom) |
| Prikladnost i originalnost | 10 % | 3 | vrlo prikladno za javnu ustanovu; originalnost umjerena (registarska tablica, osobna iskaznica, karta) |
| **Ukupno (ponderirano)** | | **4,55 / 5** | |

## Kontrasti (WCAG 2.x, izračunato)

| Prednji plan | Pozadina | Omjer | Upotreba | Prag |
|---|---|---:|---|---|
| #02528A plava | #FFFFFF | 8,15 | naslovi, poveznice, gumbi | AA tekst |
| #FFFFFF | #02528A | 8,15 | tekst na plavim trakama, tekst gumba | AA tekst |
| #7FBE41 zelena | #02528A | 3,63 | samo H1 drugi redak (34–56 px, 700) i brojke 44–120 px | AA veliki tekst |
| #B9DD94 zelena svijetla | #02528A | 5,37 | nadnaslovi 14 px na plavoj, citat u „Iz prakse” | AA tekst |
| #D7E6F2 plava 100 | #02528A | 6,40 | stanje i izvor, oznake u iskaznici | AA tekst |
| #FFFFFF | #013A63 | 11,75 | podnožje, gornja traka, iskaznica | AA tekst |
| #D7E6F2 | #013A63 | 9,23 | sekundarni tekst podnožja | AA tekst |
| #7FBE41 | #013A63 | 5,23 | zelena crta iznad iskaznice (ne-tekst) | ≥ 3 |
| #B9DD94 | #013A63 | 7,74 | naslovi stupaca podnožja | AA tekst |
| #1B2733 tinta | #FFFFFF | 15,17 | osnovni tekst | AA tekst |
| #1B2733 | #EDF3F8 | 13,56 | tekst na plohama | AA tekst |
| #4A5966 siva | #FFFFFF | 7,21 | sekundarni tekst | AA tekst |
| #4A5966 | #EDF3F8 | 6,45 | opisi usluga na plohama | AA tekst |
| #02528A | #EDF3F8 | 7,29 | poveznice usluga na plohama | AA tekst |
| #3D6B17 zelena tamna | #FFFFFF | 6,34 | status „Otvoren”, kvačice | AA tekst |
| #3D6B17 | #EDF3F8 | 5,67 | broj grupe usluga | AA tekst |
| #3D6B17 | #F1F8EA | 5,84 | oznaka „Besplatno” | AA tekst |
| #5A6570 rub | #FFFFFF | 5,95 | rub polja obrasca, status „Zatvoren” | ≥ 3 |
| #5A6570 | #E3E8EC | 4,82 | tekst onemogućenog gumba | (izuzeto; ipak > 4,5) |
| #B3261E crvena | #FFFFFF | 6,54 | poruka o grešci, rub polja s greškom | AA tekst |
| #0B0F14 fokus | #FFFFFF / #EDF3F8 | 19,22 / 17,18 | obrub fokusa | ≥ 3 |
| #FFFFFF fokus | #02528A | 8,15 | obrub fokusa na plavoj | ≥ 3 |
| #7A4D00 | #FFF4DC | 6,65 | oznaka `[u pripremi]` (samo prototip) | AA tekst |
| #7FBE41 | #FFFFFF | 2,25 | **ne koristi se** za tekst | — |
| #C9D6E0 crta | #FFFFFF | 1,48 | samo ukrasne razdjelne crte, ne nose značenje | — |

## Činjenice (izvori)

- Brojke 230+, 121, 50+, 23, 20/25, +101 u 8 županija, „7 općina, jedan SECAP”, 4 grupe usluga i njihovi opisi, poruka „Stručni partner općina i gradova za energiju i klimu”: `ulazi/interni-materijali/POTVRDENO_iz_materijala.md` i brošura v3 (stanje prosinac 2026.).
- 2009., osnivači, uredi i adrese, FEDARENE i Energy Cities: `02_strategija/PROJEKTNI_ZADATAK_UX_UI.md` § 2 i `pozicioniranje-i-poruke.md` § 2 (GI2025, rea-sjever.hr/o-nama).
- OJN: „plaća naručitelj” i „vodi postupak i komunikaciju u žalbenom postupku” iz `pozicioniranje-i-poruke.md` § 2; „Jedan postupak za više naručitelja – od dokumentacije do okvirnog sporazuma” iz brošure; potrebni dokumenti iz `sadrzajni-koncept.md` § 4 (označeno `[PROVJERITI]`).
- Naslovi i datumi vijesti (REDESIGN, CROSS-EV, GeoBuilding, OUR-CEE, EUCF 60.000 €, 600 €/kW, informativna radionica, OJN ključne prednosti): `ulazi/postojeca-stranica/inventar.csv`.

## Pretpostavke i neprovjereno

- Statusi u „Aktualno” (Najavljeno/Otvoren) i rokovi su ilustracija; svi označeni `[PROVJERITI]` ili `[datum u pripremi]`. Interni prodajni rokovi 15. 4. i 1. 6. 2027. namjerno **nisu** prikazani (korisničke putanje S1: samo javni rok).
- Opisi alata VIREAS i OJN platforma nepotpuni (`[u pripremi]`); PITAI prikazan prema letku.
- Koraci 2 i 4 OJN postupka pretpostavka su prema strukturi objedinjenanabava.hr, označeni `[PROVJERITI]`.
- „Poduzeća” u izborniku ostavljeno prema projektnom zadatku (uvjetno, K2).
- Pristupačnost provjerena izračunom kontrasta, pregledom snimki i skriptom za ciljeve dodira i bočno pomicanje (0 nalaza nakon popravaka na 390 px). axe, Lighthouse i čitač zaslona **nisu pokrenuti**.

## Za sljedećeg agenta

- Snimke: `snimke/` (naslovnica i usluga na 1440 i 390, prvi ekran i cijela stranica; otvoren izbornik na mobitelu; panel Usluge na desktopu; fokus preskočne poveznice; stilski list komponenti).
- Ako se S1 odabere ili kombinira: (1) karta kao SVG iz podataka s tekstualnom tablicom; (2) mobilna inačica iskaznice u jednom retku; (3) složeni retci za tablicu naručitelja; (4) banner kolačića nije u prototipu.
- Prototip je generiran iz jednog CSS-a i zajedničkih dijelova; tokeni su na vrhu `<style>` u svakoj HTML datoteci (`:root`).
