---
agent: A0
zadatak: kritička usporedba neovisnih rezultata A1 (istraživanje) i A2 (analiza agencije) + prijedlog smjera
faza: F2
status: gotovo, prijedlog za K2
datum: 2026-12-17
model: opus
ulazi: [01_istrazivanje/SAZETAK.md, 01_istrazivanje/benchmark.csv, 02_strategija/neovisno/*, 05_audit/baseline-postojeca/SAZETAK.md, 04_razvoj/docs/ADR-007-platforma-prijedlog.md, 04_razvoj/docs/SAZETAK-spike.md]
izlazi: [02_strategija/USPOREDBA_A1_A2.md]
---

# Kritička usporedba A1 ↔ A2 i prijedlog smjera

A1 i A2 radili su neovisno (ADR-010). Kad oba došla do istog zaključka različitim putem, taj zaključak smatram čvrstim. Kad se razilaze, odlučujem ja ili, ako je strateški, naručitelj.

## 1. Zajednički zaključci (oba izvora, različit dokaz)

| # | Zaključak | A1 dokaz (vani) | A2 dokaz (agencija) | Snaga |
|---|---|---|---|---|
| Z1 | **Ulaz po publici je obavezan**, s posebnim paketom za JLS | 6 od 22 stranica, najbolje Energieinstitut, eNu, EST; HR agencije ga nemaju | JLS i ustanove su prioritet 1; danas postoji nepotpun ulaz, ustanove se ne spominju | jaka |
| Z2 | **Dokaz učinka je glavna praznina i glavna prilika** | Većina sektora bez brojki ili bez metode | Brojke nedosljedne (OJN 110+/150+/230+), projekti bez rezultata i bez uloge REA | jaka |
| Z3 | **„Besplatno ili plaćeno” mora se vidjeti** uz svaku uslugu | Jasno samo kod 3 od 22 | Model financiranja jasan interno, nevidljiv na stranici | jaka |
| Z4 | **Jedan primarni poziv na akciju po ulazu**, s obrascem koji zna uslugu | Generički CTA na pola uzorka; GOV.UK i EST rade dobro | „Kontaktirajte za ponudu” vodi na obrazac samo za građane | jaka |
| Z5 | **Alati kao proizvod su razlikovna prednost** | Imaju ih najbolji (KEA-BW, Energieinstitut, France Rénov'); HR/SI agencije nemaju | Agencija već ima VIREAS, solarnu mapu, OJN platformu; nisu predstavljeni | jaka |
| Z6 | **Engleski mora služiti partnerima**, a ne biti djelomični prijevod | Djelomičan EN (Sweco) kao loša praksa | EN naslovnica prikazuje HR vijesti; nema projekata ni usluga | jaka |
| Z7 | **Javni status i osnivači grade povjerenje** | REGEA, IRENA: osnivači i transparentnost kao legitimitet | Neprofitna javna ustanova; transparentnost već postoji | srednja |
| Z8 | **Vodič u koracima i status poziva za građane** | France Rénov' (6 koraka), FZOEU vremenska crta | Stranice za građane iz 2024., bez statusa poziva | srednja |

## 2. Neslaganja i kako ih razrješavam

| # | Napetost | A1 kaže | A2 kaže | Odluka A0 |
|---|---|---|---|---|
| N1 | **Ulaz po publici ili po zadatku?** | Dokazani obrazac je publika (O) | H3: ulaz po zadatku/pitanju, publika nedovoljna | **Oboje, u slojevima:** gornja razina = publika (dokazano, prepoznatljivo); unutar svake publike 3–5 zadataka (H3). Naslovnica: publika + 3 najaktualnija zadatka. |
| N2 | **AI asistent na stranici?** | Nijedna od 22 stranice ga nema; dokazi o riziku (GOV.UK 18 mj. do 90 %, Air Canada); preporuka: prvo pretraga i alati | VIREAS već postoji i to je dio identiteta „u eri AI-ja” | **VIREAS ostaje, ali kao alat, ne kao navigacija.** Predstavljen u sekciji Alati i u vodičima za građane, jasno označen kao AI (AI Act čl. 50), s opsegom i izvorima. Danas widget baca greške na svakoj stranici (A5) — popraviti ili ukloniti do evaluacije točnosti. |
| N3 | **Koliko sadržaja znanja?** | Vodiči i FAQ grade povjerenje i ulaze s tražilica | 1 osoba za komunikaciju; vodiči zastarijevaju | **Ograničeno: najviše 8–10 vodiča u v1**, svaki s vlasnikom (nositelj usluge) i datumom zadnje provjere; ono što nitko ne održava ne objavljuje se. |
| N4 | **FAQ** | FAQ rich results ukinuti (sekundarni izvor) | FAQ kao odgovor na česta pitanja ustanova | **FAQ za ljude, ne za Google.** Bez očekivanja rich results. |
| N5 | **Regionalno ili nacionalno?** | Nema izravnog dokaza | OJN i klimatsko imaju nacionalni doseg | **Prijedlog:** identitet regionalni (osnivači, „Sjever”), usluge za JLS i ustanove u cijeloj Hrvatskoj. → **naručitelj odlučuje (K2-1)** |
| N6 | **Gdje živi OJN?** | — | objedinjenanabava.hr je zaseban kanal | Prijedlog: rea-sjever.hr je kanonski izvor informacija o usluzi; OJN platforma ostaje alat za naručitelje. → **naručitelj (K2-3)** |

## 3. Primjenjivost trendova na REA Sjever

| Trend | Razina dokaza | Primjenjivost | Odluka |
|---|---|---|---|
| Ulazi po publici + općinski paket | opaženo, višestruko | visoka | uvesti |
| Studija slučaja s metodom, godinom i naručiteljem | opaženo (2 uzora) | visoka | uvesti kao tip sadržaja „Referenca” |
| Alati kao ulaz u uslugu | opaženo | visoka (alati postoje) | uvesti sekciju Alati |
| Javni AI asistent | eksperimentalno, rizično | srednja (VIREAS postoji) | samo kao označen alat, ne kao glavni put |
| Strukturirani podaci (Organization/GovernmentOrganization, Service, Article, Event, BreadcrumbList) | dokazano korisno za tražilice | visoka | uvesti |
| llms.txt, „GEO” trikovi | bez mjerljivog učinka | niska | ne ulagati; čist HTML i jasni odgovori dovoljni |
| Core Web Vitals | dokazano (Google) | visoka (danas 0/5) | proračun performansi u specifikaciji |
| Pristupačnost (ZPM, WCAG 2.2 AA) | zakon + norma | obavezno (vjerojatan obveznik) | izjava o pristupačnosti, axe 0 critical/serious |
| Velike scroll-animacije u heroju | nema dokaza koristi; A1: hero bez opisa usluge je loša praksa | niska kao hero | vidi § 5 |

## 4. Predloženo pozicioniranje (za K2)

Hibrid koji A2 predlaže potvrđujem, uz jednu korekciju redoslijeda iz A1 (publika prije zadatka):

> **Javna, neprofitna energetska agencija koja gradovima, općinama i njihovim ustanovama u cijeloj Hrvatskoj pomaže ispuniti energetske i klimatske obveze i smanjiti troškove energije, a građanima gradova osnivača daje besplatan i neovisan savjet — uz vlastite alate i provjerljive rezultate.**

(Radna formulacija pozicioniranja, nije tekst za stranicu.)

- **Komercijalna jezgra (H1):** usluge za JLS i ustanove; OJN istaknut.
- **Okvir (H3):** zadatak → odgovor/alat → usluga; vodiči ograničenog broja; alati kao dokaz stručnosti.
- **Temelj povjerenja (H2):** javni status, osnivači, transparentnost, besplatno za građane osnivača.
- **Dokaz:** jedan izvor istine za brojke (s datumom stanja), reference s godinom, opsegom i ulogom REA.

## 5. Samokritika: scroll prototip (ADR-003)

Moj ranije izrađen „zora” prototip (`03_dizajn/prototipi/scroll-koncept-v1`) u svjetlu nalaza **ne smije biti hero**: prvih 520 svh zauzima animacija prije nego što posjetitelj vidi tko je agencija i za koga radi (A1 nalaz 12 i lista „izbjeći”). Može ostati kao kandidat za sekciju „Rezultati” niže na stranici, ako A3 pokaže da pomaže razumijevanju brojki, uz prigušenu verziju za `prefers-reduced-motion`.

## 6. Ključne strateške odluke za naručitelja (K2)

1. Pozicioniranje iz § 4 (da / izmjena).
2. Regionalni identitet + nacionalni doseg usluga (N5).
3. Uloga objedinjenanabava.hr (N6).
4. Brzi popravci postojeće stranice prije roka OJN-a (15. 4. 2027.): usklađene brojke, obrazac s izborom usluge, popravak `mailto:info@menea.hr`, chatbot greške. Zahtijeva izmjenu produkcije → samo uz odobrenje.
5. Platforma (ADR-007): A4 preporučuje WordPress s novom blok-temom (77/100) ispred Astro + Git CMS (73). Odluka na K4, ali IA i sadržajni model pišu se tako da rade na obje.

## 7. Pregled A0 nakon faze 2 (17. 12. 2026.)

Provjereno: kontrasti u projektnom zadatku točni (zelena/bijela 2,25:1, zelena/plava 3,63:1, plava/bijela 8,15:1); odluke N1–N4 primijenjene; otvorene odluke ostavljene kao varijante.

Primjedba za A3 i A6 (ne mijenja strategiju): glavni izbornik od 8 stavki miješa dvije osi — publiku (1–4) i ponudu (5–8). A1 upozorava na „dvije taksonomije”. Prihvatljivo je samo ako svaka usluga ima **jedan kanonski URL**, a stranice publike su kurirani ulazi koji vode na iste stranice usluga. A3 treba vizualno razdvojiti dvije grupe i, kao varijantu, testirati spajanje „Gradovi i općine” + „Javne ustanove” u „Javni sektor” (7 stavki). Odluku donosi test putanja (A6), ne ukus.
