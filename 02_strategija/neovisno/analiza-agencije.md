---
agent: A2
zadatak: neovisna analiza agencije (poslovni model, usluge, nositelji, kanali, buduće potrebe)
faza: F2 (neovisni dio, bez uvida u rezultate A1)
status: gotovo
datum: 2026-12-17
model: opus
ulazi: [rea-sjever.hr (REST API + HTML, 17. 12. 2026.), Godišnje izvješće o radu za 2025. (PDF s rea-sjever.hr), objedinjenanabava.hr, solarnamapa.hr, vireas.rea-sjever.hr, ulazi/interni-materijali/navodi-narucitelja.md, ulazi/postojeca-stranica/*, ulazi/brand/*, 00_projekt/MASTER_PROMPT_v1.md, FEDARENE, aea-al.org]
izlazi: [02_strategija/neovisno/analiza-agencije.md]
---

# Analiza agencije REA Sjever

Oznake: **[Č]** činjenica s izvorom · **[P]** pretpostavka · **[R]** preporuka · **[S]** subjektivna procjena · **[PROVJERITI]** nepotvrđeno, treba potvrdu naručitelja ili djelatnika.

Kratice izvora (svi pristupljeni 17. 12. 2026.):
- **GI2025** = Godišnje izvješće o radu s financijskim izvještajima za 2025., https://rea-sjever.hr/wp-content/uploads/2026/04/Spojeno-za-web.pdf (objavljeno na /sluzbeni-dokumenti/)
- **NAV** = `ulazi/interni-materijali/navodi-narucitelja.md` (interno, nije za javnu objavu bez potvrde)
- **WEB/[slug]** = stranica na https://rea-sjever.hr/[slug]/
- **OJNWEB** = https://www.objedinjenanabava.hr/

---

## 1. Tko je agencija

| Tvrdnja | Izvor |
|---|---|
| [Č] Javna ustanova, osnovana 2009., osnivači gradovi Varaždin, Koprivnica i Virovitica; djeluje prema Zakonu o ustanovama, djelatnost definirana Sporazumom o osnivanju | GI2025 § 2.1; WEB/o-nama |
| [Č] Upravlja Upravno vijeće (članove imenuju gradovi osnivači), vodi ravnatelj; 5. saziv UV konstituiran 17. 12. 2025. | GI2025 § 2.2; WEB/upravno-vijece-i-osnivaci |
| [Č] Ravnatelj: Ivan Šimić | https://fedarene.org/member/north-croatia-regional-energy-agency/ |
| [Č] 11 radnika na 31. 12. 2025., svi na neodređeno; prosjek 10,46 FTE; jedan stručni suradnik za komunikaciju | GI2025 § 2.3, Tablica 1 |
| [Č] Uredi: Koprivnica (Trg dr. Žarka Dolinara 1) i Varaždin (Trg bana Josipa Jelačića 17); Virovitica nema naveden ured | WEB/kontakt |
| [Č] Članstva: FEDARENE, Energy Cities, Hrvatski savjet za zelenu gradnju; podržava Sporazum gradonačelnika | WEB/o-nama |
| [Č] Nagrada Procura+ (s Gradom Koprivnicom) za EU projekt javne nabave inovacija — poveznica na vijest vraća **404** | WEB/o-nama; provjera curl 17. 12. 2026. |

## 2. Poslovni model — tko plaća koju uslugu

### 2.1 Struktura prihoda (2025.)

| Izvor prihoda | Udio | Izvor |
|---|---:|---|
| EU projekti | 49,9 % | GI2025 § 1 |
| Usluge na tržištu | 28,7 % | GI2025 § 1 |
| Sufinanciranje gradova osnivača | 19,0 % | GI2025 § 1 |
| Ostalo (izračun: 100 − zbroj) | ~2,4 % | izračun A2 |
| **Ukupni prihodi** | **839.886,03 EUR** (+26,1 % u odnosu na 2024.) | GI2025 § 1 |

[Č] Unutar tržišnih usluga **najveći udio čini OJN**, a zatim izrada planskih dokumenata i izvješća za JLS/županije (GI2025 § 1, § 8).
[Č] Tržišne usluge u najvećoj mjeri kupuje javni sektor, ponajprije JL(R)S (GI2025 § 8).

### 2.2 Tri modela plaćanja

| Model | Tko koristi | Tko plaća | Primjeri | Izvor |
|---|---|---|---|---|
| **A. Javna misija (financiraju osnivači)** | gradovi osnivači i njihove ustanove; građani gradova osnivača | gradovi osnivači | tehnička pomoć gradovima, ISGE za osnivače, pomoć kod prijava, besplatno savjetovanje građana (obiteljske kuće, višestambene zgrade, FNE) | GI2025 § 4–6; WEB/gradani-energetska-obnova-obiteljskih-kuca; NAV |
| **B. Tržišne usluge (ugovor/ponuda)** | ostale JL(R)S, javne ustanove, poduzeća, građani izvan gradova osnivača | naručitelj | OJN, AP EnU i godišnja izvješća, SECAP, plan rasvjete, ISGE, klimatsko potvrđivanje, strategija ZUO; građani izvan osnivača: personalizirana ponuda | GI2025 § 8; NAV |
| **C. EU projekti (sufinancirani programi)** | partneri, dionici, ciljne skupine projekata | programi EU (Interreg, LIFE, EUKI, Horizon…) | REDESIGN, E-WATER, CROSS-EV, INDIGENUM, GeoBuilding… | WEB/projekti; GI2025 |

[S] Stranica danas ne pokazuje ovu podjelu. Posjetitelj ne može saznati je li usluga za njega besplatna ili se plaća. Kod građana je to izravna prepreka: izvan gradova osnivača nije rečeno što ih čeka (NAV kaže: personalizirana ponuda) `[PROVJERITI]` smije li se to javno napisati.

### 2.3 Rizici poslovnog modela (iz samog izvješća agencije)

- [Č] Prijedlog VFO-a EU 2028.–2034. mogao bi ukinuti ili znatno smanjiti Interreg; to bi promijenilo strukturu prihoda (GI2025 § 1).
- [Č] Sve jača konkurencija malih obrta i poduzeća u istim uslugama, uz nepovoljniji porezni tretman agencije (GI2025 § 1).
- [Č] AI snižava troškove usluga konkurencije; agencija istražuje AI za produktivnost i kao novu uslugu (GI2025 § 1, § 10).
- [Č] Agencija se „sve više okreće jačanju prihoda iz drugih izvora” i pojačala je promociju; SEO i sadržaj radi interno (GI2025 § 1, § 9).
- [P] Iz toga slijedi da će uloga stranice kao **prodajnog kanala** prema JLS-ovima i javnim naručiteljima rasti, a uloga „arhive EU projekata” padati.

## 3. Usluge, dokazi i nositelji

| Usluga | Kome | Plaćanje | Dokaz / reference na webu | Nositelj (kontakt na webu) | Izvor |
|---|---|---|---|---|---|
| **Objedinjena javna nabava (OJN)** električne energije i plina | javni i sektorski naručitelji u cijeloj HR | tržišno (osnivači i njihove ustanove također sudjeluju) | Struja: 212 naručitelja, od toga 40 osnivači i njihove institucije; plin: 124 naručitelja, od toga 38 (2025.). Na webu popis 95 JLS za struju i 30 za plin. Usluga od 2016. | ojn@, Maja Mandić, Zoran Begić | GI2025 § 8; WEB/objedinjena-javna-nabava…; OJNWEB |
| **ISGE** upravljanje i održavanje | JL(R)S | osnivači; ostali tržišno, često u paketu s AP EnU; od kraja 2025. i za općine i manje gradove (zahtjev APN-a) | 15 navedenih referenci | Zvonimir Perko | GI2025 § 8; WEB/upravljanje-i-odrzavanje-…-isge |
| **Akcijski plan EnU + godišnja izvješća** | županije, veliki gradovi (>35.000 st.) | tržišno | 9 referenci; 2025.: 1 AP EnU (županija), GI za 1 veliki grad i 3 županije | Zvonimir Perko | WEB/akcijski-plan-energetske-ucinkovitosti; GI2025 § 8 |
| **SECAP** (izrada, dvogodišnja i četverogodišnja izvješća) | gradovi i općine potpisnici Sporazuma gradonačelnika | tržišno | „16 pojedinačnih i 1 zajednički” (17 navedenih); 2025.: 1 općina i 1 grad | Zvonimir Perko | WEB/akcijski-plan-energetski-i-klimatski-…-secap; GI2025 § 8 |
| **Plan rasvjete i AP gradnje/rekonstrukcije vanjske rasvjete** | JLS (zakonska obveza) | tržišno | 19 referenci; 2025.: 6 općina i 4 grada | Zvonimir Perko | WEB/plan-rasvjete-…; GI2025 § 8 |
| **Klimatsko potvrđivanje** (procjena otpornosti na klimatske promjene) | javni i privatni nositelji infrastrukturnih projekata s EU sredstvima | tržišno | „50+ dokumenata”, popis ~37 projekata, uključujući 6 privatnih (hoteli, poslovne zgrade); 2025.: 15 dokumenata za 6 naručitelja | Damir Mandić, Matej Viljevac | WEB/klimatsko-potvrdivanje; GI2025 § 8 |
| **Strategija zelene urbane obnove** | gradovi i općine | tržišno | nova usluga od 2025., bez referenci na webu | Damir Mandić, Matej Viljevac | WEB/strategija-zelene-urbane-obnove; GI2025 § 8 |
| **Besplatno savjetovanje građana** (obiteljske kuće, višestambene zgrade) | građani gradova osnivača | osnivači | stranice iz 1/2024 s letkom iz 2021. | opći kontakt / obrazac | WEB/gradani-…; WEB/energetska-obnova-visestambenih-zgrada |
| **One-stop-shop za FNE na kući** (informiranje, glavni projekt, izbor izvođača, nadzor) | građani; na naslovnici i „poslovni objekti” | `[PROVJERITI]` (besplatno za osnivače? naplata glavnog projekta?) | Mapa solarnog potencijala; 18 upita građana obrađeno 2025. (Varaždin) | obrazac | WEB/solarna-elektrana-na-krovu-vase-kuce; GI2025 § 4.4.1 |
| **Mapa solarnog potencijala** (solarnamapa.hr) | građani Varaždina, Koprivnice, Vinkovaca, Opatije, Općine Legrad | `[PROVJERITI]` (gradovi izvan osnivača su naručitelji?) | „© REA Sjever 2022”; izrada PDF investicijskog izračuna | — | https://www.solarnamapa.hr/; GI2025 § 4.4.1, § 10 |
| **VIREAS** (AI chatbot za građane) | građani (primarno), JLS | razvijeno u EU projektu BauNOW (Interreg Euro-MED) | dostupan na webu agencije i na vireas.rea-sjever.hr | — | GI2025 § 5.6.2.2, § 10; WEB vijest 30. 10. 2025.; https://info.aea-al.org/?p=1042799 |
| **PITAI** (virtualni asistent za općine) | općine | zasebna tržišna usluga | PITAI Legrad u razvojnom okruženju (12/2026); **nije VIREAS** | `[PROVJERITI]` | NAV; na webu nema traga |
| **Tehnička pomoć gradovima osnivačima** (priprema projekata, kontrola dokumentacije, javna nabava za EnO, koordinacija na gradilištu) | gradovi osnivači | osnivači | opisano u GI2025 § 4–6, na webu nije opisano kao usluga | — | GI2025 |
| **EU projekti** kao nositelj ili partner | partneri, JLS, građani | EU | 10 aktualnih, 17 provedenih na webu; 2025.: 7 u provedbi, 2 nova, 11 prijava (3 odobrene) + 2 od 6 LIFE (01/2026) | — | WEB/projekti; GI2025 § 1 |

Ostalo:
- [Č] **Usluge koje stranica spominje, a nemaju razrađenu ponudu:** „Priprema prijave za energetsku obnovu poslovnih objekata” (naslovnica, bez poveznice); „Postavite solarnu elektranu na krov vašeg poslovnog objekta” (vodi na stranicu za kućanstva) (WEB/ naslovnica).
- [Č] **Navodi koje stranica ne pokriva:** godišnja izvješća o provedbi AP EnU za gradove poput Splita i Osijeka (NAV; Split i Osijek su na stranici kao reference AP EnU); vlastiti alati: dimenzioniranje FNE na javnim zgradama i objedinjeni monitoring FNE portfelja JLS-ova (NAV); investicijski forum općina središnje Podravine (NAV); energetske zajednice: dokumentacija i studija isplativosti za osnivače (GI2025 § 10).
- [Č] FEDARENE navodi i „joint public procurement of … PV systems” (https://fedarene.org/member/north-croatia-regional-energy-agency/) `[PROVJERITI]`: je li objedinjena nabava FNE stvarna ili planirana usluga.
- [Č] Punionice za EV **nisu usluga** agencije, nego dio EU projekata (NAV). Na webu ima vijesti o postavljenim punionicama (npr. 12. 3. 2026.). [R] Stranica ih mora prikazivati kao rezultat projekta, ne kao uslugu.
- [Č] Living Lab Koprivnica (living-lab.hr) prikazan je na naslovnici i u „O nama” (WEB/ naslovnica). `[PROVJERITI]` je li još aktivan i u kojoj ulozi.

### 3.1 Nedosljedni brojevi (rizik za vjerodostojnost)

| Tema | Navodi | Gdje |
|---|---|---|
| OJN broj naručitelja | „više od 150” · „više od 230” · „110+” · izvješće: 212 (struja) i 124 (plin) | naslovnica · stranica OJN · O nama (2022.) · GI2025 |
| SECAP | „14 SECAP-a/SEAP-a, uključujući 2 Joint” · „16 pojedinačnih i 1 zajednički” · „20+ SEAP/SECAP i AP EnU” | O nama · stranica SECAP · O nama |
| Gospodarenje energijom | „200+ javnih zgrada” | O nama (izmjena 2022.) |
| Broj stručnjaka | „jedanaest stručnjaka” (2022.); 11 radnika, od toga 2 u financijama i općim poslovima (2025.) | O nama; GI2025 |

[R] Nova stranica treba **jedan izvor istine za ključne brojke**: polje u CMS-u s datumom stanja i izvorom, koje se prikazuje svugdje gdje se broj koristi. `[PROVJERITI]` sve brojke s nositeljima usluga prije objave.

## 4. Komunikacijski kanali i digitalni ekosustav

| Kanal | Stanje | Izvor |
|---|---|---|
| rea-sjever.hr | WordPress + Elementor, HR/EN (Polylang), 54 stranice, 353 objave, 263 jedinstvena PDF-a | ulazi/postojeca-stranica/SAZETAK.md |
| objedinjenanabava.hr | zasebna jednostranična stranica OJN-a: prednosti, usluge, potrebni dokumenti, obrazac „Želite da vas kontaktiramo?”, reference, poveznica „OJN Platforma” (prijava na ojn.cloudaiapp.org); kao podršku navodi REGEA, MENEA i REA Kvarner | OJNWEB (curl 17. 12. 2026.) |
| vireas.rea-sjever.hr + widget na webu | VIREAS; na rea-sjever.hr učitava se Chatbase widget | curl; HTML naslovnice |
| solarnamapa.hr | mapa solarnog potencijala za 5 JLS | https://www.solarnamapa.hr/ |
| living-lab.hr | Living Lab Koprivnica | poveznica s naslovnice |
| Facebook, LinkedIn (reanorth), YouTube | poveznice u podnožju; u 2025. naglasak na LinkedInu i Facebooku | HTML; GI2025 § 9 |
| E-pošta, telefon, osobni kontakt | opći: info@rea-sjever.hr, 048 289 245; po uslugama osobni e-mailovi i mobiteli; ojn@rea-sjever.hr | WEB/kontakt; stranice usluga |
| Događaji (radionice, tribine, treninzi, konferencije) | česti, uglavnom u okviru EU projekata; nZEB Ready treninzi 2023.–2024. | WEB/novosti; WEB/nzeb-ready |
| Partnerstvo s portalom Zgradonačelnik.hr (inicijativa Osunčajmo Hrvatsku) | od 2025. | GI2025 § 9 |
| Newsletter | nije pronađen na webu | HTML naslovnice (nema obrasca za prijavu) |

[S] Ekosustav je razlomljen na najmanje pet domena. Korisnik koji dođe na rea-sjever.hr ne vidi da agencija ima alate (VIREAS, solarna mapa, OJN platforma) kao skup vlastitih digitalnih rješenja. To je propuštena prilika za pozicioniranje „u eri AI-ja” jer agencija takve alate već ima.
`[PROVJERITI]` Je li Chatbase widget na rea-sjever.hr upravo VIREAS i tko održava njegovu bazu znanja.
`[PROVJERITI]` Broj pratitelja na društvenim mrežama (nije dohvaćeno; potrebno za planiranje distribucije sadržaja).

## 5. Projektni materijali i reference koje već postoje

- [Č] 27 projektnih stranica sa strukturiranim poljima: naziv, sažetak, vodeći partner, ostali partneri, program, trajanje. Polje „Rezultati projekta” ima 17 stranica, proračun samo ~10 (grep na sadržaju objava kategorije Projekti, REST API).
- [Č] U polju „Rezultati” uglavnom su **planirani ciljevi** („Povećati znanje…”), a ne ostvareni, mjerljivi rezultati (npr. WEB/projekti/aktualni-projekti/redesign).
- [Č] **Uloga REA Sjever** u projektu nije zasebno opisana ni na jednoj projektnoj stranici (0/27).
- [Č] Stvarni, mjerljivi rezultati postoje, ali su raspršeni po vijestima i izvješćima. Primjeri: 50 energetskih pregleda kućanstava u riziku od energetskog siromaštva (vijest 2025.); Solar Roofs for Green Virovitica i One Sun (procijenjena proizvodnja 797,09 i 981,87 MWh/god.; naslovnica); priručnik OUR-CEE; dokumenti I-PRODER (WEB/strucni-dokumenti; vijesti 2026.).
- [Č] Reference po uslugama su popisi naziva JLS-ova, bez godine, opsega i ishoda (stranice usluga).
- [Č] Stručni dokumenti: 3 za građane (letak i popis izvođača iz 2021.), 4 za javni sektor, 0 za privatni sektor (WEB/strucni-dokumenti).
- [Č] Godišnja izvješća o radu (2017.–2025.), financijski planovi, odluke UV-a, planovi nabave i ZPPI izvješća objavljeni su kao PDF-ovi (WEB/sluzbeni-dokumenti; WEB/javna-nabava).

[R] Najvrjedniji neiskorišteni sadržaj su **GI2025 i ranija godišnja izvješća**. U njima su provjereni, datirani brojevi (OJN 212/124 naručitelja, 15 klimatskih dokumenata, 10 planova rasvjete u 2025.…). Od njih se može složiti stranica „Rezultati” ili „Agencija u brojkama” s izvorom. To je bolji dokaz stručnosti od marketinških tvrdnji, a dobro odgovara i AI pretraživačima.

## 6. Buduće razvojne potrebe (s utjecajem na web)

| Potreba | Što traži od stranice | Hitnost | Izvor |
|---|---|---|---|
| **Prodaja OJN-a 2027.** (cilj +10 % ili +20 %; prodajne aktivnosti za struju do 15. 4. 2027., za plin do 1. 6. 2027.) | jasna stranica usluge s koracima pristupanja, rokovima, potrebnim dokumentima (ovlaštenje, ugovor, račun), obrascem za iskaz interesa, brojkama i referencama; usklađenost s objedinjenanabava.hr | **visoka; rok je vjerojatno prije gotove nove stranice** | NAV; OJNWEB |
| ISGE za općine i manje gradove (širenje obveze, APN) | stranica s objašnjenjem obveze, paketom (ISGE + AP EnU / GI) i upitom za ponudu | visoka | GI2025 § 8 |
| **PITAI** kao usluga za općine | zasebna stranica usluge (što je, proces uvođenja, primjer, upit); jasno odvojena od VIREAS-a | srednja (nakon pilota u Legradu) | NAV |
| VIREAS i daljnja lokalizacija | ugrađen, jasno označen, s objašnjenjem ograničenja; povezan sa sadržajem o sufinanciranju | srednja | GI2025 § 10 |
| Vlastiti alati (solarna mapa, dimenzioniranje FNE, monitoring FNE portfelja) | sekcija „Alati” ili „Digitalna rješenja”, s jasnom oznakom za koga je alat javan, a za koga usluga | srednja | NAV; GI2025 |
| Smanjenje ovisnosti o Interregu | jači komercijalni dio, generiranje upita, mjerenje konverzija | strateška | GI2025 § 1 |
| Novi EU projekti 2026. (FACTORENO, SKILLSBOOST SEE, LIFE, …) | predložak projekta koji se lako dodaje; EN sadržaj za partnere | stalna | vijesti 10/2026; GI2025 |
| Energetske zajednice, financijski instrument za obnovu kuća (forum općina, 12/2026) | mjesto za nove teme ili usluge u nastajanju bez prerane objave | niska do srednja | GI2025 § 10; NAV |
| Praćenje EOJN-a za prodajni pristup | interni alat, **ne** sadržaj stranice; eventualno integracija CRM-a | niska za web | NAV |

## 7. Ključni zaključci (A2)

1. [Č→S] Agencija je **financijski hibrid**: oko pola prihoda dolaze iz EU projekata, a stranica je prilagođena upravo tome (vijesti su većinom izvještaji s projektnih sastanaka). Strateški smjer agencije je, međutim, **rast tržišnih prihoda od javnog sektora** (GI2025). Stranica i strategija danas ne idu u istom smjeru.
2. [Č] Najveća komercijalna usluga (OJN) ima **nacionalni** doseg (naručitelji od Međimurja do Dalmacije). Riječ „regionalna” u imenu može podcijeniti doseg.
3. [Č] Većina tržišnih usluga proizlazi iz **zakonskih obveza** JLS-ova (ISGE, AP EnU, plan rasvjete, klimatsko potvrđivanje za EU sredstva). [S] To je jaka osnova za sadržaj koji odgovara na pitanje „što moram i do kada”, a takav sadržaj je i najbolji ulaz s tražilica i AI odgovora.
4. [Č] Agencija već ima **vlastita digitalna rješenja** (VIREAS, solarna mapa, OJN platforma, PITAI u razvoju), ali ih stranica ne povezuje u priču.
5. [S] Dokazi o stručnosti postoje (godišnja izvješća, popisi referenci), ali su nedosljedni ili zakopani u PDF-ovima. Najveći pojedinačni rizik za vjerodostojnost su nedosljedne brojke.
6. [Č] Javne usluge za građane ovise o raspisanim pozivima (2025. bio je samo poziv za FNE; GI2025). [P] Zato sadržaj za građane treba biti stalno ažuran vodič kroz sufinanciranje, a ne stranica „kampanje” koja zastari između poziva.
