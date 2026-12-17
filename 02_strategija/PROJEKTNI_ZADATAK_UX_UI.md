---
agent: A2
zadatak: projektni zadatak za UX/UI dizajnera (A3) — samostalan dokument
faza: F2 → ulaz za F3
status: gotovo, prijedlog za K2 (vrijedi nakon odobrenja naručitelja; otvorene odluke označene)
datum: 2026-12-17
model: opus
ulazi: [02_strategija/{USPOREDBA_A1_A2.md,pozicioniranje-i-poruke.md,informacijska-arhitektura.md,funkcionalnosti.md,korisnicke-putanje.md,sadrzajni-koncept.md}, 01_istrazivanje/SAZETAK.md, 05_audit/baseline-postojeca/{SAZETAK.md,BASELINE.md}, 04_razvoj/docs/SAZETAK-spike.md, ulazi/brand/*, 00_projekt/MASTER_PROMPT_v1.md § 3 (Agent 3)]
izlazi: [02_strategija/PROJEKTNI_ZADATAK_UX_UI.md]
---

# Projektni zadatak za UX/UI dizajn: nova web stranica REA Sjever

Ovaj dokument možeš čitati bez ostalih. Detalji su u `02_strategija/` (poveznice u § 17), ali sve što trebaš za tri vizualna smjera i kontrolnu točku K3 je ovdje.

Oznake: [Č] činjenica s izvorom · [R] preporuka · `[PROVJERITI]` nepotvrđeno, ne koristiti kao činjenicu u prototipu.

---

## 1. Cilj

**Cilj stranice.** Stranica mora biti alat koji informira, gradi povjerenje, pokazuje stručnost i donosi upite za usluge. Ne smije biti arhiva vijesti i projekata (MASTER PROMPT § 3, Agent 2). Konačni prag kvalitete je 90/100 prema rubrici, uz najmanje 80 % u svakom kriteriju. Vizualni identitet i originalnost nose 10 bodova, a korisnost, navigacija i sadržaj 50.

**Cilj ovog zadatka.**
1. Tri konceptualno različita vizualna smjera (§ 13) na istom sadržaju, za usporedbu na K3.
2. Nakon što naručitelj odabere smjer: wireframe svih predložaka, design system i specifikacija za developera (§ 14).

Ne radiš strategiju, tekstove ni kod produkcijske stranice. Tekstovi u prototipu su radni (§ 12).

## 2. Agencija u pet rečenica

- [Č] REA Sjever (Regionalna energetska agencija Sjever) je javna, neprofitna ustanova, osnovana 2009. Osnivači su gradovi Koprivnica, Varaždin i Virovitica (Godišnje izvješće 2025., § 2.1).
- [Č] Uredi su u Koprivnici (Trg dr. Žarka Dolinara 1) i Varaždinu (Trg bana Josipa Jelačića 17). Na kraju 2025. agencija je imala 11 zaposlenih (GI2025 § 2.3).
- [Č] Prihodi 2025.: 49,9 % iz EU projekata, 28,7 % od usluga na tržištu (najviše objedinjena javna nabava struje i plina), 19 % od gradova osnivača (GI2025 § 1).
- [Č] Usluge za gradove, općine, županije i javne ustanove: objedinjena javna nabava električne energije i prirodnog plina (OJN), ISGE, akcijski planovi energetske učinkovitosti, SECAP, plan rasvjete, klimatsko potvrđivanje, strategija zelene urbane obnove (rea-sjever.hr, stranice usluga).
- [Č] Građanima gradova osnivača savjetovanje je besplatno. Agencija ima vlastite digitalne alate: VIREAS (AI asistent za građane), Mapu solarnog potencijala (solarnamapa.hr) i OJN platformu (GI2025 § 10; navodi naručitelja).

## 3. Publike i prioriteti

| Prioritet | Publika | Što mora moći napraviti | Primarna konverzija |
|---|---|---|---|
| 1 | Gradovi, općine i županije (načelnik, pročelnik, službenik) | naći uslugu po obvezi ili cilju; vidjeti proces, cijenu ili model plaćanja i reference iz svoje županije | upit za ponudu; za OJN iskaz interesa |
| 1 | Javne ustanove i poduzeća (škole, vrtići, bolnice…) | razumjeti kako ući u objedinjenu nabavu i do kada | iskaz interesa za OJN |
| 2 | Građani gradova osnivača | vidjeti status poziva za sufinanciranje i pravo na besplatan savjet | zakazano savjetovanje |
| 2 | Suvlasnici višestambenih zgrada | proći faze obnove zgrade; naći radionicu | prijava na radionicu ili savjetovanje |
| 2 | Gradovi osnivači (gradonačelnik, Upravno vijeće) | vidjeti što agencija radi za njihov grad | pregled rezultata |
| 3 | EU i nacionalni partneri (na engleskom) | procijeniti kompetencije, ulogu u projektima i rezultate | kontakt za suradnju |
| 3 | Poduzeća | klimatsko potvrđivanje za projekt s EU sredstvima | upit |
| 3 | Stručna javnost | naći dokumente, vodiče, događaje | preuzimanje, prijava |
| 4 | Novinari, kandidati za posao, podnositelji zahtjeva za informacije | naći činjenice, kontakt, natječaje, službene dokumente | kontakt |

[P] Građani i suvlasnici vjerojatno dolaze uglavnom mobitelom, s Facebooka ili Googlea. Podataka iz analitike još nema `[PROVJERITI]`.

## 4. Pozicioniranje i ton

**Pozicioniranje (radno, nije copy):** javna, neprofitna energetska agencija koja gradovima, općinama i njihovim ustanovama u cijeloj Hrvatskoj pomaže ispuniti energetske i klimatske obveze i smanjiti troškove energije, a građanima gradova osnivača daje besplatan i neovisan savjet, uz vlastite alate i provjerljive rezultate.

Otvoreno za K2: regionalni identitet s nacionalnim dosegom usluga (preporuka) ili regionalni fokus. Za dizajn to mijenja samo uvodni tekst.

**Pet poruka:** (1) javni smo i neprofitni, osnovali su nas Koprivnica, Varaždin i Virovitica; (2) preuzimamo energetske i klimatske obveze grada ili općine, od plana do izvješća; (3) zajedno kupujemo struju i plin za javni sektor; (4) građanima osnivača savjetujemo besplatno; (5) razvijamo vlastite digitalne alate.

**Ton:** jasno prije stručnog; konkretno (rok, korak, dokument); „vi” malim slovom; iskreno o granicama (zatvoren poziv, plaćena usluga); bez „vodeći”, „jedinstveni”, „zelena budućnost”.

**Što to znači za izgled** [R]: ozbiljno i pregledno kao dobra javna služba, ne kao reklama; brojke i rokovi su prvorazredni elementi sučelja; nijedan ukras ne smije biti važniji od teksta.

## 5. Informacijska arhitektura (sažetak)

**Glavni izbornik HR:** Gradovi i općine · Javne ustanove · Građani · Poduzeća (uvjetno, ovisi o K2) · Usluge · Projekti · Znanje i alati · O agenciji. **Pomoćna traka:** Novosti · Kontakt · Pretraga · EN.

Načelo: gornja razina su publike, unutar svake 3–5 zadataka. Usluge, projekti i znanje imaju vlastite popise. Na mobitelu Kontakt i Pretraga ostaju vidljivi izvan izbornika.

**Razina 2 (izbor):**
- Usluge: OJN · ISGE · Akcijski plan energetske učinkovitosti · SECAP · Plan rasvjete · Klimatsko potvrđivanje · Strategija zelene urbane obnove · Savjetovanje građana · Reference
- Građani: Status javnih poziva · Besplatno savjetovanje · Obnova kuće · Sunčana elektrana na kući · Obnova višestambene zgrade
- Znanje i alati: Vodiči · Alati (VIREAS, Mapa solarnog potencijala, OJN platforma) · Dokumenti i publikacije · Događaji
- O agenciji: Rezultati · Gradovi osnivači · Upravno vijeće · Tim · Transparentnost · Rad u REA Sjever · Za medije

**EN (za partnere, ne prijevod svega):** Home · About · Expertise · Projects · Tools · News · Contact.

**Podnožje:** kontakt i uredi · osnivači · Transparentnost (Pravo na pristup informacijama, Službeni dokumenti, Javna nabava, Zaštita osobnih podataka) · Izjava o pristupačnosti · Politika kolačića · **Postavke kolačića** · Za medije · Rad u REA Sjever · članstva · društvene mreže (obične poveznice) · tekuća godina. Podnožje ne ponavlja cijeli izbornik.

## 6. Predlošci koje treba dizajnirati

Za K3 (svaki smjer): **naslovnica** i **stranica usluge OJN**, desktop 1440 px i mobitel 390 px. Nakon K3: svi predlošci ispod.

| # | Predložak | Funkcionalni zahtjevi |
|---|---|---|
| T1 | **Naslovnica** | blokovi redom (§ 7); jedan H1; ulazi po publici vidljivi na prvom ili drugom ekranu mobitela; blok „Aktualno” s najviše 3 stavke s rokom; brojke s datumom stanja; oznaka AI uz VIREAS |
| T2 | **Stranica publike** (Gradovi i općine; Javne ustanove; Građani) | H1 i rečenica; 3–5 zadataka; aktualno za publiku; dokaz; kontakt. Građani: **status poziva** i izbor „Gdje živite?” (Koprivnica, Varaždin, Virovitica, drugo mjesto) na prvom ekranu |
| T3 | **Usluga** | blok ključnih informacija (za koga · **model plaćanja** · trajanje · sljedeći rok · primarni CTA); zašto je potrebno; što dobivate; kako teče (koraci); što pripremiti; reference s filtrom po županiji; česta pitanja (rasklopivo); povezano; kontakt; datum zadnje provjere. Jedan primarni CTA. OJN dodatno: tablica rokova, odjeljak za ustanove |
| T4 | **Reference: popis** | filtri usluga × županija × godina; rezultat kao popis (naručitelj, županija, usluga, godina), ne kao mreža kartica; broj rezultata; rad bez JavaScripta (filtri kao obrazac) |
| T5 | **Studija slučaja** | sažetak u tri retka; ključni podaci; uloga REA Sjever; rezultat s izvorom; izjava naručitelja (opcionalno); CTA „Trebate isto?” |
| T6 | **Projekti: popis** | filtri tema · program · status · uloga; svaki projekt s akronimom, punim nazivom, ulogom REA Sjever, razdobljem |
| T7 | **Projekt** | ključni podaci (program, trajanje, status, **uloga REA Sjever**); što REA radi; **ostvareni rezultati** (ili jasno „planirani”); ishodi; veza na uslugu; vijesti i događaji projekta; partneri; **oznaka EU financiranja i izjava** |
| T8 | **Novosti: popis i vijest** | filtri tema, publika, vrsta; vijest: datum, vrsta, povezani projekt ili usluga; slika s alt tekstom ili bez slike |
| T9 | **Vodič** | kratki odgovor na vrhu; koraci kao numerirani popis; dokumenti; česte pogreške; status povezanog poziva; „Želite pomoć?” s uslugom; izvori; zadnja provjera i odgovorna osoba; sadržaj stranice („Na ovoj stranici”) |
| T10 | **Generički popis s filtrima** (dokumenti, događaji, vodiči) | isti uzorak filtara i rezultata na svim popisima; dokument: vrsta, godina, veličina i format datoteke |
| T11 | **Kontakt i obrazac** | izbor usluge (prepopunjen kad se dolazi sa stranice usluge); vrsta naručitelja; naziv JLS ili ustanove; rok; oznake polja iznad polja; poruke o greškama uz polje i u sažetku; obavijest o obradi podataka; potvrda nakon slanja; kanali uz bok (telefon, e-mail, uredi, radno vrijeme) |
| T12 | **Alati: popis i stranica alata** | za koga, što radi i **što ne radi**, dostupnost, privatnost, status (javno · pilot · za naručitelje); VIREAS: vidljiva oznaka „AI asistent”, opseg, izvori, pokretanje tek na klik |
| T13 | **Status javnih poziva** | oznaka statusa (otvoren · najavljen · zatvoren) koja ne ovisi samo o boji; rok; izvor; zadnja provjera; upozorenje „Podatak možda nije aktualan”; „Kako pomažemo” |
| T14 | **Rezultati pretrage** | polje pretrage; rezultati grupirani po tipu; prazan rezultat s prijedlozima |
| T15 | **404** | jasna poruka; pretraga; ulazi po publici; kontakt |
| T16 | **EN naslovnica** | tko smo u dvije rečenice; pravni status i osnivači; teme; istaknuti projekti s ulogom; kontakt za suradnju; napomena da je EN sadržaj za partnere |
| T17 | **Stranica teksta** (O nama, Transparentnost, Izjava o pristupačnosti, Za medije) | dug tekst, tablice, popisi dokumenata; Za medije: preuzimanje logotipa |

**Zajedničke komponente:** zaglavlje i izbornik (desktop, mobitel, otvoreno i zatvoreno stanje); preskočna poveznica; krušne mrvice; prebacivanje jezika; CTA (primarni, sekundarni, tekstualna poveznica); oznaka modela plaćanja; oznaka statusa poziva; **brojka s datumom stanja i izvorom**; oznaka AI; filtri i paginacija; polja obrasca sa svim stanjima; rasklopivi odjeljak; tablica rokova; datum zadnje provjere; oznaka EU financiranja; banner kolačića s jednako istaknutim „Prihvati” i „Odbij”; podnožje.

## 7. Naslovnica: blokovi i namjena

| # | Blok | Namjena |
|---|---|---|
| 1 | Zaglavlje | orijentacija |
| 2 | Uvod: H1 (tko smo i za koga) i 1–2 rečenice | odgovor u 5 sekundi; bez animacije prije teksta |
| 3 | Ulazi po publici, svaki s 2–3 zadatka | glavni put |
| 4 | Aktualno: najviše 3 stavke s rokom | što je danas važno |
| 5 | Usluge za javni sektor, grupirane | komercijalna jezgra |
| 6 | Dokaz: 3–4 brojke s datumom + 1–2 reference | povjerenje (mogući prostor za funkcionalnu animaciju, § 13.4) |
| 7 | Alati | razlikovna prednost |
| 8 | Projekti: 2–3 s ulogom i rezultatom | europska suradnja kao dokaz |
| 9 | Novosti: 3 | aktualnost |
| 10 | Povjerenje: osnivači, javni status, članstva | legitimitet |
| 11 | Kontakt | izlaz |
| 12 | Podnožje | obvezne objave |

## 8. Brand

| Element | Vrijednost | Pravilo |
|---|---|---|
| Plava | **#02528A** (Pantone 2945 C) | kontrast s bijelom **8,15 : 1** (izračun A2): prolazi AA za sav tekst |
| Zelena | **#7FBE41** (Pantone 376 C) | s bijelom **2,25 : 1**: **nije za tekst ni za ikone koje nose značenje na bijelom**; na plavoj #02528A **3,63 : 1**: samo za veliki tekst (≥ 24 px, ili ≥ 18,66 px podebljano) i netekstualne elemente; s crnom 9,34 : 1 |
| Tamnija zelena (privremeno) | #3D6B17 (prijedlog A4) | s bijelom 6,34 : 1; A3 odlučuje o proširenju palete |
| Font | **HK Grotesk**; na webu **Hanken Grotesk** (OFL) | licenca HK Grotesk za web `[PROVJERITI]`; lokalno posluživanje, podskup s hrvatskim znakovima (č, ć, đ, š, ž) |
| Logo | `ulazi/brand/logo-color.svg`, `ulazi/brand/logo-white.svg` (kompas, „Sjever” zeleno) | iz PDF-a naručitelja `ulazi/brand/Sifre_boja_REA_Sjever_Logo.pdf`; ne mijenjati oblik ni boje |

Kontrasti su izračunati formulom WCAG 2.x; A3 provjerava svaku kombinaciju koju uvede.

Poštuj identitet, ali ne današnja rješenja (Elementor raspored, slider, slogan na svakoj stranici).

## 9. Obvezni zahtjevi (pristupačnost)

Cilj je **WCAG 2.2 AA**. Agencija je vjerojatno obveznik Zakona o pristupačnosti mrežnih stranica (NN 17/19) `[PROVJERITI]`.

| Zahtjev | Mjera |
|---|---|
| Kontrast teksta | ≥ 4,5 : 1 (veliki tekst ≥ 3 : 1) |
| Kontrast netekstualnih elemenata (rubovi polja, ikone, fokus) | ≥ 3 : 1 |
| Ciljevi dodira | **≥ 24 × 24 px** (WCAG 2.5.8); cilj 44 px za glavne radnje |
| Fokus | uvijek vidljiv, kontrast ≥ 3 : 1, ne skriva se ispod ljepljivog zaglavlja ili bannera (2.4.11) |
| Reflow i zoom | bez bočnog pomicanja na 320 px širine; tekst do 200 % bez gubitka; zum se ne blokira |
| Pokret | animacije imaju svrhu; **`prefers-reduced-motion`** daje statičnu inačicu; ništa ne treperi |
| Boja | status, greška i odabir nikad samo bojom (dodati tekst ili ikonu) |
| Struktura | jedan H1; logičan slijed naslova; orijentiri (header, nav, main, footer) |
| Obrasci | vidljive oznake; greška uz polje i u sažetku; ne oslanjati se na placeholder |
| Izbornik | uzorak „disclosure”, upotrebljiv tipkovnicom (danas kritična greška axe na 7/8 stranica) |
| Slike | bez teksta u slikama; kontakti tima kao tekst |
| Plutajući elementi | ništa ne prekriva sadržaj (chat, gumbi, banner) |

## 10. Proračun performansi

| Pokazatelj (Lighthouse, mobilni profil, medijan 3) | Cilj | Danas (naslovnica) |
|---|---|---|
| LCP | **≤ 2,5 s** | 9,9 s |
| CLS | **≤ 0,1** | do 0,146 (Projekti) |
| TBT | **≤ 200 ms** | 805–1980 ms |
| Težina naslovnice | **≤ 1 MB** | 4,7 MB |

Što to znači za dizajn [R]: najviše jedna velika slika iznad pregiba (ili nijedna); fiksni omjeri slika; najviše 3 datoteke fonta; ikone kao SVG; bez videa koji se sam pokreće, slidera i teških biblioteka za animaciju; sve važno radi bez JavaScripta.

## 11. Izbjeći

Iz istraživanja (22 stranice), mjerenja postojeće stranice i MASTER PROMPTA:
- hero bez opisa usluge; kampanja ili animacija umjesto informacije o tome tko smo;
- usluge skrivene pod „O nama”; „#” stavke izbornika; duplicirani izbornici i dvije taksonomije;
- generički CTA („Saznajte više”, „Kontaktirajte nas”) bez radnje;
- brojke bez datuma i izvora; brojači koji se animiraju od 0;
- slideri i karuseli; video koji se sam pokreće;
- plutajući widgeti i gumbi preko sadržaja; chat widget na svakoj stranici;
- banner kolačića bez jednako istaknutog „Odbij” ili širi od ekrana;
- blokiranje zuma; sitni ciljevi dodira (danas do 21 po stranici ispod 24 px);
- miješanje HR i EN na istoj stranici;
- PDF umjesto stranice;
- tekst i kontakti u slikama; generičke stock fotografije;
- višak kartica, nepotrebni gradijenti, animacije bez funkcije (MASTER PROMPT, Agent 3);
- zelena #7FBE41 kao boja teksta na bijelom.

## 12. Sadržaj u prototipu

- Koristi stvarne nazive usluga, projekata i stranica iz § 5. Bez „lorem ipsum”.
- **Brojke:** nijedna brojka o agenciji još nije potvrđena za javnu objavu. U prototipu koristi oznaku `[broj]` i uz nju „stanje [datum]”, ili primjer iz godišnjeg izvješća jasno označen kao „primjer, čeka potvrdu”.
- **Fotografije:** bez stock fotografija. Koristi neutralne zamjenske plohe s opisom („fotografija s radionice za suvlasnike”) dok naručitelj ne dostavi fotografije s pravima korištenja (U6).
- PITAI i „Poduzeća” prikaži samo kao mogućnost (uvjetno).

## 13. Tri vizualna smjera

Svaki smjer radi **isti sadržaj, istu IA i iste zahtjeve iz § 9–10**. Razlikuju se izraz, hijerarhija, gustoća i način na koji se prikazuju dokazi. Smjerovi nastaju neovisno (tri podagenta).

### 13.1 Smjer 1: institucionalni i autoritativni

- **Teza:** agencija kao pouzdana javna služba. Red, jasnoća, dokumenti i brojke kao glavni vizualni materijal.
- **Najbolje služi:** načelnicima, pročelnicima, osnivačima, novinarima.
- **Rizik:** hladno i birokratski; teško ga je razlikovati od državnih portala; građani se ne osjećaju dobrodošlo.

### 13.2 Smjer 2: moderan, tehnološki i inovativan

- **Teza:** agencija koja razvija vlastite digitalne alate i koristi podatke. Alati, karte i vizualizacija podataka nose identitet.
- **Najbolje služi:** partnerima, stručnoj javnosti, mlađim građanima.
- **Rizik:** „AI izlog” koji obećava više nego što alati rade; teži za performanse; starijim korisnicima manje razumljiv. Postojeći scroll prototip spada ovdje, uz ograničenje iz § 13.4.

### 13.3 Smjer 3: korisnički orijentiran, pristupačan i edukativan

- **Teza:** agencija koja objašnjava i vodi korak po korak. Pitanja, koraci, statusi i jasni pozivi na radnju nose identitet.
- **Najbolje služi:** građanima, suvlasnicima, manjim općinama.
- **Rizik:** previše „pomoćnički”, pa slabi dojam stručnosti prema JLS-ovima; može djelovati kao FAQ portal.

[R] Konačan smjer smije biti kombinacija, ali mora imati jednu vodeću ideju.

### 13.4 Napomena o scroll prototipu

Postojeći prototip `03_dizajn/prototipi/scroll-koncept-v1` („zora”) **ne smije biti hero**: animacija zauzima oko 520 svh prije nego što posjetitelj sazna tko je agencija i za koga radi (odluka A0, ADR-014). Smije se predložiti kao prikaz rezultata u bloku 6 naslovnice, samo ako pomaže razumjeti brojke, uz statičnu inačicu za `prefers-reduced-motion` i unutar proračuna performansi.

### 13.5 Kriteriji usporedbe na K3

| Kriterij | Težina | Kako se provjerava |
|---|---:|---|
| Razumljivost: tko je agencija i za koga radi, vidljivo u 5 s na desktopu i mobitelu | 20 % | test prvog ekrana (A6 ili 3–5 korisnika) |
| Korisnost za prioritet 1 (put do usluge OJN i do upita ≤ 3 klika) | 20 % | klik-put na prototipu |
| Pristupačnost (kontrasti, fokus, ciljevi dodira, reduced motion) | 15 % | izračun kontrasta, provjera tipkovnicom, axe na HTML prototipu |
| Identitet: prepoznatljiv bez loga, usklađen s brandom | 15 % | A6; usporedba s benchmarkom |
| Performanse (procijenjena težina i broj resursa) | 10 % | Lighthouse na prototipu |
| Održivost za urednike (ovisi li izgled o posebnim slikama i ilustracijama za svaku stranicu) | 10 % | popis sadržaja koji urednik mora pripremiti |
| Prikladnost za javnu ustanovu i originalnost (ne izgleda kao predložak) | 10 % | A6; naručitelj |

## 14. Isporuke

**Za K3 (svaki smjer, u `03_dizajn/smjerovi/<smjer>/`):**
1. HTML prototip naslovnice (1440 i 390 px) i stranice usluge OJN (1440 i 390 px).
2. Snimke zaslona na 1440 i 390 px.
3. Paleta s izračunatim kontrastima za sve korištene parove.
4. Tipografska ljestvica (veličine, težine, prored).
5. Ključne komponente: izbornik (mobitel otvoren), CTA, oznaka modela plaćanja, brojka s datumom, oznaka statusa poziva, oznaka AI, stanje fokusa.
6. Obrazloženje na jednoj stranici: vodeća ideja, prednosti, nedostaci, procjena prema § 13.5.

**Nakon K3 (sinteza odabranog smjera):**
1. Wireframe svih predložaka iz § 6 (desktop i mobitel).
2. Design system: tokeni (boje, tipografija, razmaci, radijusi, sjene ako ih ima), komponente sa stanjima (zadano, hover, fokus, aktivno, onemogućeno, greška), pravila za slike i ikone, pravila za brojke i datume.
3. `SPECIFIKACIJA.md` za A4: predlošci, komponente, ponašanje na prijelomnim točkama, zahtjevi pristupačnosti po komponenti.
4. Napomene za urednike: što urednik smije mijenjati u svakom predlošku.

## 15. Kriteriji prihvaćanja na K3

Smjer ide naručitelju na izbor samo ako:
- [ ] naslovnica ima jedan H1 koji kaže tko je agencija i za koga radi, vidljiv bez pomicanja na 1440 i 390 px;
- [ ] ulazi po publici vidljivi su na prvom ili drugom ekranu na 390 px;
- [ ] put naslovnica → OJN → obrazac ima ≤ 3 klika;
- [ ] stranica usluge pokazuje model plaćanja i jedan primarni CTA;
- [ ] svi tekstualni parovi boja imaju ≥ 4,5 : 1 (veliki ≥ 3 : 1); zelena #7FBE41 nije tekst na bijelom;
- [ ] fokus je vidljiv na svim interaktivnim elementima; izbornik radi tipkovnicom;
- [ ] ciljevi dodira ≥ 24 px; nema bočnog pomicanja na 320–430 px;
- [ ] postoji inačica za `prefers-reduced-motion`;
- [ ] Lighthouse na prototipu naslovnice: LCP ≤ 2,5 s, CLS ≤ 0,1, težina ≤ 1 MB (laboratorijski);
- [ ] nijedna izmišljena brojka, referenca ni usluga; nema stock fotografija;
- [ ] nijedna stavka s popisa § 11.

## 16. Otvorene odluke koje utječu na dizajn

| Odluka | Utjecaj | Kad |
|---|---|---|
| Regionalno ili nacionalno (N5) | tekst uvoda | K2 |
| „Poduzeća” u glavnom izborniku | 7 ili 8 stavki | K2 |
| PITAI kao usluga u v1 | jedna stranica usluge više | K2 |
| Opći ili osobni kontakt na uslugama | blok kontakta: osoba s fotografijom ili opći kanali | K2 |
| Službeni engleski naziv agencije | EN zaglavlje i logo | K2 |
| Fotografije s pravima korištenja (U6) | udio fotografije u smjeru | prije sinteze |
| Platforma (WordPress blok-tema ili Astro) | ograničenja komponenata u uredniku | K4 (dizajn mora raditi na obje) |

## 17. Detalji (za provjeru, nije nužno za početak)

`02_strategija/pozicioniranje-i-poruke.md` · `informacijska-arhitektura.md` · `funkcionalnosti.md` · `korisnicke-putanje.md` · `sadrzajni-koncept.md` · `USPOREDBA_A1_A2.md` · `01_istrazivanje/SAZETAK.md` · `05_audit/baseline-postojeca/BASELINE.md`
