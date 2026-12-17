---
agent: A2
zadatak: funkcionalnosti — kome služe, zašto, kategorija (Obavezno v1 / Poželjno v1 / Budući razvoj), ovisnost, napor, vlasnik sadržaja
faza: F2 (faza 2)
status: gotovo, prijedlog za K2
datum: 2026-12-17
model: opus
ulazi: [02_strategija/USPOREDBA_A1_A2.md, 02_strategija/neovisno/*, 01_istrazivanje/SAZETAK.md, 01_istrazivanje/metodologija/{ai-integracije.md,pravni-okvir.md}, 05_audit/baseline-postojeca/BASELINE.md, 00_projekt/MASTER_PROMPT_DOPUNE.md, 00_projekt/EVALUACIJA_RUBRIKA.md]
izlazi: [02_strategija/funkcionalnosti.md]
---

# Funkcionalnosti

**Kategorije.** **Obavezno** = bez toga v1 ne ide na K6 (rubrika, zakon ili glavna konverzija). **Poželjno** = v1 ako stane u plan, inače prvo nakon objave. **Budući** = nakon v1, uz uvjet naveden u ovisnosti.

**Napor** (S ≤ 1 dan · M 2–5 dana · L > 5 dana) je **procjena A2** za izradu i postavljanje, bez pisanja sadržaja. Točnu procjenu daje A4 na K4.

**Vlasnik sadržaja** navodim po ulozi, ne po imenu. Raspodjelu potvrđuje naručitelj `[PROVJERITI]`. Prema NAV, različite osobe vode linije (1) SECAP, ISGE, plan rasvjete; (2) OJN; (3) klimatsko potvrđivanje; (4) virtualni asistent.

Izvori: USP = `USPOREDBA_A1_A2.md`; A1 = `01_istrazivanje/SAZETAK.md`; BL = `05_audit/baseline-postojeca/BASELINE.md` § 5; S/P = nalazi u `neovisno/analiza-postojece-stranice.md` § 3; CS = `neovisno/ciljne-skupine.md`; NAV = navodi naručitelja; IA = `informacijska-arhitektura.md`.

## 1. Tablica

### Navigacija i pronalaženje

| ID | Funkcionalnost | Kome služi | Zašto (dokaz) | Kategorija | Ovisnost | Napor | Vlasnik sadržaja |
|---|---|---|---|---|---|---|---|
| F01 | Navigacija u slojevima (publika → zadaci), mobilni izbornik, krušne mrvice, preskočna poveznica | svi | USP N1, Z1; BL 3, 6 | Obavezno | IA § 2 | M | komunikacija (struktura izbornika) |
| F02 | Stranice publika (Gradovi i općine, Javne ustanove, Građani; Poduzeća uvjetno) s 3–5 zadataka | JLS, ustanove, građani | USP Z1; A1 nalazi 1–2 | Obavezno | F01; sadržaj | M | komunikacija + nositelji usluga |
| F03 | Pretraga po cijeloj stranici, rezultati grupirani po tipu, bez vanjske usluge koja postavlja kolačiće | svi; novinari, stručna javnost | A1 (d) i ai-integracije.md: pretraga prije AI asistenta; P5 | Obavezno | sadržajni model | M | — |
| F04 | Stranica 404 s pretragom i ulazima po publici | svi | A1 (c); rubrika: bez slijepih ulica | Obavezno | F03 | S | — |

### Usluge i upiti

| ID | Funkcionalnost | Kome služi | Zašto (dokaz) | Kategorija | Ovisnost | Napor | Vlasnik sadržaja |
|---|---|---|---|---|---|---|---|
| F05 | Predložak usluge: za koga, model plaćanja (uvijek vidljiv), kako teče, što pripremiti, reference, česta pitanja, jedan primarni CTA | JLS, ustanove, poduzeća | USP Z3, Z4; S3 | Obavezno | IA § 6.1 | M | nositelji usluga |
| F06 | Obrazac upita s izborom usluge (prepopunjen sa stranice usluge), vrsta naručitelja, naziv JLS ili ustanove, rok; obavijest o obradi podataka; potvrda primitka | JLS, ustanove, građani, poduzeća | USP Z4; P1 (današnji obrazac nudi samo teme za građane) | Obavezno | U10 (kamo idu upiti, tko odgovara); tekst obavijesti (pravnik) | M | ravnateljstvo (usmjeravanje upita) |
| F07 | OJN: stranica usluge s koracima pristupanja, potrebnim dokumentima, rokovima i iskazom interesa | načelnici, ustanove | NAV (prodaja do 15. 4. i 1. 6. 2027.); GI2025 § 8; objedinjenanabava.hr | Obavezno | F06; odluka N6 (K2-3); potvrđena brojka OJN | M | nositelj OJN |
| F08 | Kalendar OJN-a: rokovi (Događaj vrste „rok”) prikazani na stranici OJN i na stranici Javne ustanove | načelnici, ustanove | NAV; CS § 1 t. 4 | Obavezno | F07; javni rokovi `[PROVJERITI]` | S | nositelj OJN |
| F09 | Rokovi OJN-a kao datoteka za kalendar (.ics) | načelnici, ustanove | CS § 1 | Poželjno | F08 | S | nositelj OJN |
| F10 | Kanali kontakta uz bok: obrazac, telefon, e-mail, uredi, radno vrijeme | svi | A1 (c) „preuzeti”; GOV.UK | Obavezno | K2: opći ili osobni kontakt | S | komunikacija |
| F11 | Stranica usluge prilagođena ispisu („proslijedi načelniku”) | pročelnik → načelnik | CS § 1 t. 5 | Poželjno | F05 | S | — |
| F12 | Stranica usluge PITAI (virtualni asistent za općine) | općine | NAV | Budući (prelazi u Poželjno ako K2 odobri) | odluka K2; pilot Legrad | S | nositelj virtualnog asistenta |

### Dokaz i povjerenje

| ID | Funkcionalnost | Kome služi | Zašto (dokaz) | Kategorija | Ovisnost | Napor | Vlasnik sadržaja |
|---|---|---|---|---|---|---|---|
| F13 | Brojka kao jedan izvor istine: datum stanja, izvor, status potvrde; nepotvrđena se ne prikazuje | svi; mediji; AI sustavi | USP Z2; S5 (OJN 110+/150+/230+) | Obavezno | potvrda brojki na K2 | M | komunikacija + nositelji |
| F14 | Reference: popis na svakoj usluzi (naručitelj, godina) i `/reference/` s filtrom usluga × županija × godina | JLS | USP Z2; A1 nalaz 4 | Obavezno | U3 (smiju li se JLS-ovi navoditi); godine referenci | M | nositelji usluga |
| F15 | Studije slučaja (3–5 u v1): opseg, uloga REA Sjever, rezultat s metodom | JLS, partneri | A1 nalaz 4 (Ramboll, Energy Saving Trust) | Obavezno | F14; suglasnost naručitelja | M | nositelji usluga |
| F16 | Stranica Rezultati (agencija u brojkama) iz godišnjih izvješća | osnivači, mediji, partneri | analiza-agencije.md § 5 | Obavezno | F13 | S | komunikacija |
| F17 | Stranica Gradovi osnivači: što agencija radi za svaki grad | gradonačelnici osnivača, UV | CS § 3 | Obavezno | sadržaj iz GI2025 | S | ravnateljstvo + komunikacija |
| F18 | Izjava naručitelja (citat) u studiji slučaja | JLS | A1 (Ramboll) | Poželjno | pisana suglasnost | S | nositelji usluga |
| F19 | Karta referenci i projekata | JLS, partneri | A1 nalaz 8; korist za konverziju nepoznata | Budući | F14 | L | — |

### Projekti i partneri

| ID | Funkcionalnost | Kome služi | Zašto (dokaz) | Kategorija | Ovisnost | Napor | Vlasnik sadržaja |
|---|---|---|---|---|---|---|---|
| F20 | Popis projekata s filtrom (tema, program, status, uloga); radi i bez JavaScripta | partneri, stručna javnost | USP Z6; S4 | Obavezno | IA § 6.3 | M | voditelji projekata |
| F21 | Predložak projekta: uloga REA Sjever, ostvareni rezultati, partneri, oznaka EU financiranja, automatske vijesti i događaji | partneri | S4 (uloga opisana 0/27) | Obavezno | podaci o ulozi `[PROVJERITI]` | M | voditelji projekata |
| F22 | Profil partnera na EN (jedna stranica, za ispis ili PDF) | partneri | CS § 7 | Poželjno | F23; PIC `[PROVJERITI]` | S | voditelj EU projekata `[PROVJERITI]` |
| F23 | HR + EN: zaseban EN sadržaj za partnere (8 stranica + projekti); hreflang samo na stvarnim parovima; pravilo prebacivanja jezika | partneri | USP Z6; S8; BL 14 | Obavezno | IA § 3.2 | M | voditelji projekata + komunikacija |

### Građani i suvlasnici

| ID | Funkcionalnost | Kome služi | Zašto (dokaz) | Kategorija | Ovisnost | Napor | Vlasnik sadržaja |
|---|---|---|---|---|---|---|---|
| F24 | Status javnih poziva: otvoren · najavljen · zatvoren, izvor, zadnja provjera; upozorenje ako je provjera starija od 14 dana | građani, suvlasnici | USP Z8; P4 (stranice iz 1/2024) | Obavezno | vlasnik i ritam provjere (K2) | M | savjetnici za građane `[PROVJERITI]` |
| F25 | Jasno pravo na besplatno savjetovanje (građani osnivača) i što čeka ostale | građani | S3; NAV | Obavezno | K2: smije li se objaviti | S | komunikacija |
| F26 | Zakazivanje savjetovanja (obrazac F06 s temom i gradom; termin potvrđuje djelatnik) | građani | CS § 4 | Obavezno | F06 | S | savjetnici za građane |
| F27 | Prijava na obavijesti o javnim pozivima (e-pošta, dvostruka potvrda, odjava jednim klikom) | građani, suvlasnici, JLS | P6; CS § 4 | Poželjno | alat za e-poštu (trošak, ugovor o obradi), vlasnik | M | komunikacija |
| F28 | Upozorenje na nepoštene ponude u vodičima za građane | građani | A1 (France Rénov') | Poželjno | sadržaj; postoji li problem u HR `[PROVJERITI]` | S | savjetnici za građane |
| F29 | Online rezervacija termina savjetovanja | građani | — | Budući | kapacitet savjetnika; alat | M | — |
| F30 | Kalkulator (npr. okvirna isplativost obnove) | građani | A1 nalaz 8; solarna mapa već radi izračun za FNE | Budući | izvor podataka, održavanje | L | — |

### Znanje, alati, događaji, vijesti

| ID | Funkcionalnost | Kome služi | Zašto (dokaz) | Kategorija | Ovisnost | Napor | Vlasnik sadržaja |
|---|---|---|---|---|---|---|---|
| F31 | Vodiči (8–10), svaki s vlasnikom, datumom provjere i povezanom uslugom | JLS, građani, stručna javnost | USP N3, Z8 | Obavezno | IA § 6.5 | M | nositelji usluga |
| F32 | Baza znanja: dokumenti s filtrom (vrsta, tema, publika, godina, projekt) i HTML opisom uz PDF | stručna javnost, JLS | CS § 8 („Stručni dokumenti” ima 7 stavki) | Obavezno | migracija PDF-ova | M | komunikacija |
| F33 | Pretraga punog teksta unutar PDF-ova | stručna javnost | — | Budući | F03 | M | — |
| F34 | Sekcija Alati: stranica po alatu (opis, ograničenja, privatnost, dostupnost, status) | svi | USP Z5; S7 | Obavezno | IA § 6.9 | S | vlasnici alata |
| F35 | **VIREAS prema N2:** stranica alata s oznakom AI (AI Act čl. 50), opsegom i izvorima; pokretanje na klik ili na vireas.rea-sjever.hr; widget se ne učitava na svakoj stranici; ugradnja tek kad radi bez grešaka | građani | USP N2; BL 10 (greške konzole na 8/8, 404 na chatbase.co) | Obavezno | odluka naručitelja o widgetu; vlasnik baze znanja `[PROVJERITI]` | S | nositelj virtualnog asistenta |
| F36 | VIREAS ugrađen u vodiče za građane, odgovori s izvorima iz provjerenog sadržaja | građani | USP N2: uvjet je evaluacija točnosti | Budući | evaluacija točnosti na testnom skupu pitanja | L | nositelj virtualnog asistenta |
| F37 | Događaji: popis, stranica događaja, prijava (vanjska poveznica ili e-pošta), materijali nakon događaja | stručna javnost, suvlasnici, JLS | analiza-agencije.md § 4 (česti događaji) | Obavezno | IA § 6.7 | S | organizator događaja |
| F38 | Prijava na događaj vlastitim obrascem s potvrdom | isto | — | Poželjno | F06 | S | organizator događaja |
| F39 | Novosti s filtrom (tema, publika, vrsta); projektne vijesti na stranicama projekata; RSS | svi | S2 (oko 70 % vijesti su izvještaji s projekata) | Obavezno | IA § 6.4 | S | komunikacija |

### O agenciji, mediji, zakonske obveze

| ID | Funkcionalnost | Kome služi | Zašto (dokaz) | Kategorija | Ovisnost | Napor | Vlasnik sadržaja |
|---|---|---|---|---|---|---|---|
| F40 | Sekcija za medije: tko smo u 3 rečenice, brojke s datumom, kontakt za medije, logo (SVG i PNG), fotografije s pravima, priopćenja | novinari | S9 | Obavezno | U6 (fotografije) | S | komunikacija |
| F41 | Rad u REA Sjever: otvoreni i zatvoreni natječaji, dokumenti | kandidati | CS § 9 (stranica nije mijenjana od 2022.) | Obavezno | migracija | S | opći poslovi |
| F42 | Tim kao strukturirani podaci (tekst, ne slike) | svi | R10; BL | Obavezno | K2: tko se prikazuje i s kojim kontaktom | S | opći poslovi |
| F43 | Transparentnost: pravo na pristup informacijama (službenik, obrasci, ispravna e-pošta), službeni dokumenti, javna nabava, Upravno vijeće | podnositelji zahtjeva, nadzor | pravni-okvir.md; ZPPI čl. 10; `mailto:info@menea.hr` | Obavezno | pravnik potvrđuje popis obveznih objava | M | službenik za informiranje |
| F44 | Izjava o pristupačnosti, način povratne informacije, odgovor u 15 dana | svi | ZPM NN 17/19; BL 6 | Obavezno | U8 (status obveznika); rezultati testa A5 | S | komunikacija + A5 |
| F45 | Kolačići: ništa nenužno prije privole; „Prihvati” i „Odbij” jednako istaknuti; izbor po svrsi; „Postavke kolačića” u podnožju; vlastita politika kolačića | svi | ZEK NN 76/22 čl. 43(4); A1 nalaz 11 | Obavezno | F46 | S | komunikacija + pravnik |
| F46 | Analitika usklađena s GDPR-om: alat bez nenužnih kolačića (samostalno hostan ili s obradom u EU); mjerenje upita po usluzi i izvoru | komunikacija, ravnateljstvo | MASTER_PROMPT_DOPUNE t. 13; BL 2 (skripte trećih strana); A1 (e) | Obavezno | K4 (alat i trošak); pravnik: treba li privola `[PROVJERITI]` | M | komunikacija |
| F47 | Zaštita obrazaca od neželjenih poruka bez kolačića za praćenje | — | danas Cloudflare Turnstile | Obavezno | izbor A4 | S | — |
| F48 | Strukturirani podaci (GovernmentOrganization ili Organization, Service, Article, Event, BreadcrumbList, Person) i jedinstveni meta opisi | tražilice, AI sustavi | USP § 3; BL 5, 11 | Obavezno | sadržajni model | M | A4 + urednici (opisi) |

### Uređivanje, održavanje, migracija, integracije

| ID | Funkcionalnost | Kome služi | Zašto (dokaz) | Kategorija | Ovisnost | Napor | Vlasnik sadržaja |
|---|---|---|---|---|---|---|---|
| F49 | Uređivanje bez developera: zaključani predlošci, uloge (urednik, administrator), obavezna polja, pregled prije objave | zaposlenici | MASTER PROMPT (Agent 4); rubrika: zadatak ≤ 10 min | Obavezno | K4 | M | — |
| F50 | Datum zadnje provjere vidljiv korisniku (usluge, vodiči, statusi poziva) | svi | A1 (c) „datum izmjene” | Obavezno | sadržajni model | S | vlasnici sadržaja |
| F51 | Interni popis „za provjeru” (sadržaj kojem je istekao interval) | urednici | USP N3 | Obavezno | F49 | S | komunikacija |
| F52 | Automatski podsjetnik vlasniku e-poštom | vlasnici sadržaja | USP N3 | Poželjno | F51 | S | — |
| F53 | 301 preusmjeravanja, očuvanje PDF putanja, mapa URL-ova | svi; tražilice | rizici R1, R3 | Obavezno | inventar; Search Console `[PROVJERITI]` | M | A4 |
| F54 | Integracija upita s CRM-om | prodaja OJN-a | NAV (ideja praćenja EOJN-a za prodaju) | Budući | U10; odabir CRM-a | M | — |
| F55 | Portal za OJN naručitelje (dokumenti, ugovori) | ustanove | OJN platforma već postoji izvan stranice | Budući | odluka N6 | L | — |
| F56 | Lagani jezik i znakovni jezik | građani s teškoćama | A1 (KEA-BW) | Budući | sadržaj, prevoditelj | M | — |

## 2. Zbroj po kategorijama

| Kategorija | Broj | Napor (S / M / L) |
|---|---:|---|
| Obavezno (v1) | 39 | 19 S · 20 M · 0 L |
| Poželjno (v1 ako stane) | 8 | 7 S · 1 M · 0 L |
| Budući razvoj | 9 | 1 S · 4 M · 4 L |
| **Ukupno** | **56** | |

[S] 39 obaveznih zvuči mnogo, ali polovica su male stavke (S) koje proizlaze iz zakona ili rubrike (izjava o pristupačnosti, kolačići, 404, datum provjere). Najveći rizik za rok nije razvoj nego **sadržaj**: F07, F13–F17, F21, F24 i F31 traže potvrde i tekstove od nositelja usluga.

## 3. Svjesno isključeno (ne radimo u v1 ni kasnije bez novog dokaza)

| Što | Zašto |
|---|---|
| Chat widget koji se učitava na svakoj stranici | BL 2 i 10 (TBT, greške konzole); USP N2 |
| Slideri i karuseli | A1 lista „izbjeći”; današnji Slider Revolution |
| Video koji se sam pokreće; hero s dugom animacijom prije informacije | A1 nalaz 12; USP § 5; ADR-014 |
| Plutajući gumbi i widgeti preko sadržaja | A1 nalaz 9 |
| Brojači koji se animiraju od 0 | A1 (kssena.si: brojači na 0) |
| Strojni prijevod cijele stranice na EN | USP Z6; A1 (Sweco) |
| Ugrađeni feedovi društvenih mreža | privatnost (kolačići trećih strana), performanse |
| Skočni prozori za prijavu na obavijesti | ometaju zadatak; pristupačnost |
| Ulaganje u `llms.txt` i „GEO” trikove | USP § 3 (bez mjerljivog učinka); ako ga platforma generira bez troška, može ostati |
| FAQ označavanje radi rich results | USP N4 |

## 4. Ovisnosti koje blokiraju obavezne funkcionalnosti

| Ovisnost | Blokira | Tko odlučuje |
|---|---|---|
| Potvrđene brojke (OJN, SECAP, reference) | F07, F13, F16, F40 | naručitelj + nositelji (K2) |
| Uloga REA Sjever po projektu | F21, F23 | voditelji projekata |
| Dopuštenje za navođenje JLS-ova kao referenci (U3) | F14, F15 | naručitelj |
| Kamo idu upiti i tko odgovara (U10) | F06, F07, F26 | naručitelj |
| Uloga objedinjenanabava.hr (N6) | F07, F08 | naručitelj (K2-3) |
| Status obveznika ZPM (U8) i pravni tekstovi | F43, F44, F45, F46 | pravnik agencije |
| Platforma (ADR-007) | F49, F51, F53 | naručitelj (K4) |
| Vlasnik baze znanja VIREAS-a i odluka o widgetu | F35 | naručitelj |
