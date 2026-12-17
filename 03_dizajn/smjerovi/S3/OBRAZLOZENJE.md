---
agent: A3
zadatak: F3 · vizualni smjer S3 — korisnički orijentiran, pristupačan i edukativan
faza: F3
status: gotovo (za K3)
datum: 2026-12-17
model: opus
ulazi: [00_projekt/PLAN.md § 4, 00_projekt/HANDOFF_PREDLOZAK.md, 03_dizajn/BRIEF_F3_smjerovi.md, 02_strategija/PROJEKTNI_ZADATAK_UX_UI.md, 02_strategija/sadrzajni-koncept.md, 02_strategija/USPOREDBA_A1_A2.md § 5–7, 02_strategija/pozicioniranje-i-poruke.md § 1.3, ulazi/interni-materijali/{POTVRDENO_iz_materijala.md,navodi-narucitelja.md,brosura-str-1.png,brosura-str-2.png,pitai-list-1.png}, ulazi/brand/logo-color.svg, ulazi/postojeca-stranica/inventar.csv]
izlazi: [03_dizajn/smjerovi/S3/naslovnica.html, 03_dizajn/smjerovi/S3/usluga-ojn.html, 03_dizajn/smjerovi/S3/snimke/*.png, 03_dizajn/smjerovi/S3/OBRAZLOZENJE.md]
---

# S3 · „Pitanje, korak, rok”

## Ideja u pet rečenica

1. Stranica se ponaša kao dobar šalter javne službe: prvo pita „Što trebate riješiti?”, a tek onda pokazuje što agencija nudi.
2. Identitet ne nose slike, nego tri elementa koja korisnik koristi: **numerirani koraci** sa zelenim krugovima (iz PITAI letka), **oznake statusa i roka** i **zeleni fokus** koji se vidi na svakoj poveznici.
3. Ulazi po publici pisani su u prvom licu („Radim u općini…”, „Živim u Koprivnici…”), pa se posjetitelj prepozna u rečenici, a ne u kategoriji.
4. Plava traka sa zelenim brojkama ostaje kao jedini „glasni” trenutak (jezik brošure), da stručnost i opseg rada budu vidljivi i načelniku.
5. Sve ostalo su popisi s crtama, velika slova (19 px osnovni tekst) i jasne radnje; ništa se ne pomiče samo od sebe.

## Ključne odluke

| Područje | Odluka | Zašto |
|---|---|---|
| Tipografija | Hanken Grotesk 400/600/700 (jedna varijabilna datoteka, Google Fonts, `display=swap`, fallback system-ui). Ljestvica: H1 52/57 (mob. 34/37), H2 34/40 (26/31), H3 23/29 (20/26), uvodni tekst 23/34 (20/30), osnovni **19/30** (mob. 18/28), mali 16/24, oznake 13–15 px podebljano. Mjera teksta ≤ 68 znakova. | Uzor GOV.UK (19 px): čitljivost starijim korisnicima i na mobitelu bez zumiranja. |
| Boje | Bijela podloga; plava #02528A za naslove, poveznice i jednu traku; svijetloplava #EEF4F9 (iz brošure) za plohe pomoći; zelena #7FBE41 **samo** kao ploha (brojevi koraka, fokus, krugovi grupa) i za velike brojke na plavoj. Proširenje palete: tamnozelena #3D6B17 (status „Otvoreno”), jantar #7A4B00/#FFF3D6 („Najavljeno”), siva („Zatvoreno”), crvena #B3261E (greške), tinta #14212B (tekst). | Brand ostaje prepoznatljiv, a svaka tekstualna kombinacija prolazi AA. |
| Mreža | Spremnik 1232 px, 12 stupaca; uvod 7/5; usluge 2 × 2 grupe (kao u brošuri); stranica usluge 260 px sadržaj stranice + tekst ≤ 760 px. Prijelomi 760 i 1080 px. | Duge rečenice ostaju čitljive; isti raspored radi u WordPress blokovima i u Astru. |
| Komponente | Okvir „Ukratko” (za koga · model plaćanja · rok · brojka + jedan CTA); koraci s oznakom **tko radi** (Vi · Agencija · Zajedno); red roka s velikim datumom; oznaka statusa s ikonom i tekstom; „Na ovoj stranici”; rasklopiva pitanja; obrazac s greškom uz polje i u sažetku; oznaka AI; oznaka plaćanja „Besplatno za građane gradova osnivača”; vidljiva oznaka `[sadržaj u pripremi]`. | Svaka komponenta odgovara na pitanje korisnika (Za mene? Koliko? Do kada? Što ja radim?). |
| Ikonografija | 20-ak linijskih SVG ikona (2–2,25 px potez) u jednom spriteu; publike u plavim krugovima kao u brošuri. Logo inline kao `<symbol>`, jednom u dokumentu. | Nema fotografija s pravima; ikone su lake i održive za urednika. |
| Pokret | Samo pomak strelice na hover (3 px) i pritisak gumba; `prefers-reduced-motion` gasi sve. Nema brojača ni scroll animacija. Scroll prototip nije korišten. | Pokret bez funkcije zabranjen je; S3 namjerno ostaje miran. |
| Navigacija | Glavni izbornik vizualno podijeljen u dvije skupine s oznakom: **Za koga** (4) i **Što nudimo** (4), kako je A0 tražio. Mobitel: „Nazovite”, „Pretraga” i „Izbornik” uvijek vidljivi; izbornik je disclosure gumb (`aria-expanded`, Esc zatvara), bez JS-a izbornik je otvoren. | Rješava primjedbu o dvije osi izbornika bez skrivanja ijedne. |

## Što je na prototipima

- **Naslovnica:** uvod (H1 „Javna energetska agencija za gradove, općine i građane”, kandidat 1 iz pozicioniranja) + okvir „Što trebate riješiti?” s pretragom i tri najčešća pitanja → ulazi po publici (4, Poduzeća označena kao uvjetna) → Rokovi i pozivi (3, s legendom statusa) → usluge u 4 grupe iz brošure + „Ne znate koja vam usluga treba?” → plava traka s 4 potvrđene brojke (stanje prosinac 2026.) i primjerom „7 općina, jedan SECAP” → vodiči (6 naslova iz plana sadržaja) i alati (VIREAS s oznakom AI, pokretanje na klik) → projekti i novosti (stvarni naslovi s rea-sjever.hr) → Tko smo → Kontakt → podnožje.
- **Usluga OJN:** krušne mrvice → H1 i uvod → „Ukratko” s jednim primarnim CTA → „Na ovoj stranici” → Što dobivate → Kako teče (5 koraka s „tko radi”) → Što pripremiti → tablica rokova (na mobitelu se slaže u retke) → Za škole i vrtiće (rasklopivo) → Tko je već u nabavi (filtar kao obrazac) → Česta pitanja i Povezano → obrazac za iskaz interesa (usluga unaprijed odabrana; validacija s porukom uz polje i sažetkom; `?greske` u URL-u prikazuje stanje greške) → zadnja provjera.
- **Put naslovnica → OJN → obrazac:** 2 klika (npr. „Nabava struje i plina za 2027.” → „Iskažite interes”, sidro na istoj stranici).

## Prednosti

1. Najbolja razumljivost za građane, suvlasnike i manje općine; odgovor „tko ste i što trebate” na prvom ekranu.
2. Rokovi i statusi su prvorazredni elementi, što izravno služi prodaji OJN-a do 15. 4. 2027.
3. Okvir „Ukratko” i koraci s „tko radi” pokazuju da je usluga razrađena, pa grade povjerenje i kod načelnika.
4. Urednik ne treba slike ni ilustracije; sve je tekst, popis i ikona iz skupa. Najjeftiniji smjer za održavanje.
5. Lagano: 4 zahtjeva, oko 150 kB nekomprimirano (HTML s ugrađenim logom ~94 kB + font).

## Nedostaci i rizici

1. **Rizik iz zadatka § 13.3 je stvaran:** previše pitanja i oznaka može djelovati kao FAQ portal i oslabiti dojam stručnosti prema JLS-ovima. Ublaženo plavom trakom s brojkama i grupama usluga iz brošure, ali S3 je i dalje najmanje „reprezentativan”.
2. Ovisi o urednoj održbi rokova i statusa. Zastario status je gori od nikakvog; treba vlasnik i datum isteka (IA § 6).
3. Pretraga u uvodu ima smisla samo ako produkcijska pretraga dobro radi na hrvatskom (fleksija). Ako ne radi, okvir treba svesti na „Najčešće traženo”.
4. Malo vizualne posebnosti: bez loga ga je moguće zamijeniti za dobro uređen državni portal. Prepoznatljivost nose zeleni krugovi koraka, zeleni fokus i plava traka.
5. Puno oznaka `[sadržaj u pripremi]` na OJN stranici (model plaćanja, trajanje, odgovori). Prototip time pokazuje koji sadržaj nedostaje za rok prodaje OJN-a.

## Samoprocjena prema § 13.5 (subjektivna procjena)

| Kriterij | Težina | Ocjena (0–10) | Obrazloženje |
|---|---:|---:|---|
| Razumljivost u 5 s | 20 % | 9 | H1 kaže tko i za koga, uz lead i osnivače; na 390 px H1 i lead su na prvom ekranu, ulazi po publici na drugom. |
| Korisnost za prioritet 1 | 20 % | 8 | OJN → obrazac u 2 klika, rok na naslovnici; „Ukratko” na prvom ekranu usluge. Slabije: model plaćanja još nepoznat. |
| Pristupačnost | 15 % | 9 | Kontrasti izračunati (ispod), fokus ≥ 3:1 na svim podlogama, cilj dodira ≥ 24 px (provjereno skriptom: 0 malih neinline elemenata), bez bočnog pomicanja na 320/390/1440 px, reduced motion, jedan H1, orijentiri. axe nije pokrenut (nije instaliran): **neprovjereno**. |
| Identitet | 15 % | 6 | Brand boje, font i logo poštovani; plava traka i zeleni krugovi iz brošure. Najslabija točka smjera. |
| Performanse | 10 % | 9 | 4 resursa, ~150 kB, lokalni LCP 0,37 s (file://, nije Lighthouse: **neprovjereno** na mreži). |
| Održivost za urednike | 10 % | 9 | Nema slika po stranici; urednik priprema tekst, rokove, statuse i datume provjere. |
| Prikladnost i originalnost | 10 % | 7 | Vrlo prikladno za javnu ustanovu; prvo lice u ulazima, „tko radi” u koracima i zeleni fokus odmiču ga od predloška. |
| **Ponderirano** | | **8,2** | |

## Kontrasti korištenih parova (WCAG 2.x, izračunato 17. 12. 2026.)

| Par | Boje | Omjer | Upotreba / prag |
|---|---|---:|---|
| plava na bijeloj | #02528A / #FFFFFF | 8,15 : 1 | naslovi, poveznice · AA |
| plava na svijetloplavoj | #02528A / #EEF4F9 | 7,35 : 1 | plohe pomoći, Ukratko · AA |
| tinta na bijeloj | #14212B / #FFFFFF | 16,38 : 1 | osnovni tekst |
| tinta na svijetloplavoj | #14212B / #EEF4F9 | 14,77 : 1 | tekst na plohama |
| sekundarni tekst na bijeloj | #44535F / #FFFFFF | 7,93 : 1 | opisi, meta |
| sekundarni na svijetloplavoj | #44535F / #EEF4F9 | 7,15 : 1 | opisi na plohama |
| bijela na plavoj | #FFFFFF / #02528A | 8,15 : 1 | traka, dokaz, gumb |
| bijela na tamnoplavoj | #FFFFFF / #013A63 | 11,75 : 1 | hover gumba |
| zelena na plavoj | #7FBE41 / #02528A | 3,63 : 1 | **samo** brojke ≥ 48 px podebljano · AA veliki tekst |
| tinta na zelenoj | #14212B / #7FBE41 | 7,29 : 1 | brojevi koraka i grupa, tekst u fokusu |
| zelena na bijeloj | #7FBE41 / #FFFFFF | 2,25 : 1 | **nikad tekst**; samo ploha uz tamni sadržaj |
| status Otvoreno | #3D6B17 / #EEF6E4 | 5,71 : 1 | i oznaka plaćanja · AA |
| status Najavljeno | #7A4B00 / #FFF3D6 | 6,72 : 1 | AA |
| status Zatvoreno | #4A5560 / #F0F2F4 | 6,78 : 1 | AA |
| oznaka u pripremi | #5B4300 / #FFF3D6 | 8,47 : 1 | AA |
| greška | #B3261E / #FFFFFF | 6,54 : 1 | AA |
| rub polja | #77889A / #FFFFFF | 3,64 : 1 | netekstualno ≥ 3 : 1 |
| fokus: tamna crta / bijela | #14212B / #FFFFFF | 16,38 : 1 | indikator fokusa na bijeloj |
| fokus: zelena ploha / plava | #7FBE41 / #02528A | 3,63 : 1 | indikator fokusa na plavoj traci ≥ 3 : 1 |

Fokus: zelena ploha iza elementa + 4 px tamna crta ispod (uzorak GOV.UK, u boji branda); na poljima zeleni okvir + unutarnja tamna crta. U načinu visokog kontrasta prelazi u `outline` sustavne boje.

## Neprovjereno

- axe i Lighthouse nisu pokrenuti (alati nisu dostupni u okruženju); provjereni su samo bočno pomicanje, broj H1, veličine ciljeva dodira i lokalni LCP skriptom u Playwrightu.
- Rokovi 15. 4. 2027. i 1. 6. 2027. potječu iz navoda naručitelja o prodajnim rokovima, ne iz službenog kalendara postupka; statusi „Otvoreno/Najavljeno” su primjer prikaza. Označeno `[PROVJERITI]`.
- Opis VIREAS-a, Mape solarnog potencijala i OJN platforme, popis dokumenata za OJN, model plaćanja, trajanje, radno vrijeme, uloga i rezultati projekata: `[sadržaj u pripremi]` ili `[PROVJERITI]`.
- Koraci 3–5 na OJN stranici izvedeni su iz rečenice brošure „od dokumentacije do okvirnog sporazuma”; označeni kao radni prikaz.

## Za sljedećeg agenta (sinteza, A6)

- Ako se odabere drugi smjer, iz S3 vrijedi preuzeti: okvir „Ukratko”, korake s „tko radi”, red roka sa statusom i legendom, izbornik u dvije označene skupine, zeleni fokus i ulaze po publici u prvom licu.
- Test 5 sekundi i klik-put OJN → obrazac provjeriti na mobitelu s 3–5 korisnika iz općina; posebno pitati djeluje li stranica dovoljno stručno.
