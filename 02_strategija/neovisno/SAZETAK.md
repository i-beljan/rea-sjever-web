---
agent: A2
zadatak: neovisna analiza agencije i postojeće stranice (brief BRIEF_A2_neovisna_analiza.md)
faza: F2
status: gotovo
datum: 2026-12-17
model: opus
ulazi: [02_strategija/BRIEF_A2_neovisna_analiza.md, 00_projekt/PLAN.md, 00_projekt/HANDOFF_PREDLOZAK.md, 00_projekt/MASTER_PROMPT_v1.md, ulazi/postojeca-stranica/*, ulazi/interni-materijali/navodi-narucitelja.md, ulazi/brand/*, rea-sjever.hr (REST + HTML), Godišnje izvješće o radu za 2025. (PDF s rea-sjever.hr), objedinjenanabava.hr, solarnamapa.hr, vireas.rea-sjever.hr, fedarene.org, info.aea-al.org]
izlazi: [02_strategija/neovisno/analiza-agencije.md, 02_strategija/neovisno/analiza-postojece-stranice.md, 02_strategija/neovisno/ciljne-skupine.md, 02_strategija/neovisno/hipoteze-pozicioniranja.md, 02_strategija/neovisno/SAZETAK.md]
---

## Sažetak (≤ 500 riječi)

**Neovisnost.** Nisam čitao 01_istrazivanje/, 04_razvoj/ ni 05_audit/. Samo su nazivi datoteka u 01_istrazivanje/ bili vidljivi u ispisu stabla direktorija.

**Poslovni model** [Č, GI2025]. Prihodi u 2025. iznosili su 839.886 EUR: 49,9 % EU projekti, 28,7 % tržište, 19 % osnivači. Na tržištu najveći udio ima OJN (212 naručitelja za struju, 124 za plin), zatim planski dokumenti za JLS. Agencija sama navodi da će jačati tržišne prihode zbog neizvjesnosti Interrega nakon 2028., jače konkurencije i AI-ja. Iz toga slijedi da će web sve više biti prodajni kanal prema JLS-ovima i ustanovama.

**Postojeća stranica.** Ima solidne stranice usluga za javni sektor (obveza → što dobivate → reference → kontakt), popise referenci i potpunu transparentnost (UV, financije, ZPPI). Glavni problemi:
1. nema vrijednosne ponude; oko 70 % vijesti u 2025.–26. su izvještaji s EU projekata;
2. CTA „Kontaktirajte nas za ponudu” vodi na obrazac koji nudi samo teme za građane;
3. ključne brojke su nedosljedne (OJN „110+ / 150+ / 230+”; SECAP „14 / 16+1 / 20+”);
4. stranice za građane su iz 2024. i sadržajno zastarjele; nema statusa poziva ni obavijesti;
5. ne vidi se što je besplatno, a što se plaća;
6. projekti prikazuju ciljeve, a ne rezultate ni ulogu REA Sjever;
7. EN verzija ne služi partnerima (EN naslovnica prikazuje HR vijesti);
8. vlastiti alati (VIREAS, solarna mapa, OJN platforma) nisu predstavljeni;
9. kontakti tima su u slikama;
10. niz sitnih grešaka (404 na Procura+, `mailto:info@menea.hr`, Virovitica → varazdin.hr).

**Ciljne skupine.** Prioritet 1: ostale JLS (načelnik odlučuje, pročelnik radi) i javne ustanove (većina OJN naručitelja). Prioritet 2: gradovi osnivači, njihovi građani i suvlasnici. Prioritet 3: EU partneri, poduzeća, stručna javnost. Za svaku skupinu definirani su zadatak, mjerilo i prepreka. Preporuka: jedna primarna konverzija po skupini, a model „besplatno ili plaćeno” kao vidljiv atribut usluge.

**Pozicioniranje (bez odluke).**
- **H1** B2G partner lokalne samouprave: najjači za prihode i mjerljivost, slab za javnu misiju i partnere.
- **H2** regionalni javni servis: siguran prema osnivačima, ali rastresen i podcjenjuje nacionalni doseg OJN-a.
- **H3** znanje + alati + usluge: najbolje pristaje cilju „u eri AI-ja” i povezuje informativno s komercijalnim, ali traži najviše sadržajnog kapaciteta.

Radno stajalište: H3 kao okvir, H1 kao komercijalna jezgra, iz H2 javni status i besplatne usluge za građane osnivača.

**Hitno.** Prodajni rok za OJN (struja) je 15. 4. 2027. Nova stranica vjerojatno neće biti gotova do tada. Predlažem brze popravke na postojećoj stranici i objedinjenanabava.hr, uz odobrenje naručitelja.

## Činjenice
U datotekama, svaka s izvorom (URL ili putanja, 17. 12. 2026.). Najvažniji novi izvor je GI2025: https://rea-sjever.hr/wp-content/uploads/2026/04/Spojeno-za-web.pdf

## Pretpostavke
Profili ciljnih skupina nisu potvrđeni intervjuima ni analitikom. Klasifikacija vijesti je heuristička (po naslovu).

## Preporuke
Jedan izvor istine za brojke; stranica „Rezultati” iz godišnjih izvješća; obrazac s izborom usluge; trajni URL-ovi projekata; EN kao zaseban sadržaj za partnere; sekcija za medije; sekcija „Alati”.

## Subjektivne procjene
Bodovanje hipoteza u hipoteze-pozicioniranja.md.

## Neprovjereno
Analitika (GA/Search Console); sustavna provjera slomljenih poveznica; postoji li pretraživanje na stranici; je li Chatbase widget VIREAS.

## Otvorena pitanja i blokade
Nema blokada. Sedam strateških pitanja za naručitelja nalazi se na kraju hipoteze-pozicioniranja.md.

## Za sljedećeg agenta
A0: usporediti s nalazima A1, posebno s pitanjima ulaza po zadatku i po ulozi, AI asistenata i EN za partnere. Za migraciju koristiti analiza-postojece-stranice.md § 5.

---

## Stavke [PROVJERITI] za naručitelja

**Brojke i reference (prije bilo kakve objave)**
1. Službeni broj OJN naručitelja za javnu komunikaciju (110+ / 150+ / 230+ / 212 i 124) i datum stanja.
2. Broj SECAP-a (14 / 16 + 1 / 20+) i broj planova rasvjete, AP EnU i klimatskih dokumenata (50+).
3. „Gospodarenje energijom za 200+ javnih zgrada” i „11 stručnjaka”: jesu li još točni?
4. Nagrada Procura+: godina, projekt, izvor (poveznica je 404).
5. PIC broj i drugi podaci za EU partnere.

**Usluge i poslovni model**
6. Smije li se javno navesti da su usluge za građane izvan osnivača plaćene (personalizirana ponuda), i kako?
7. One-stop-shop za FNE: što je besplatno, a što se naplaćuje (npr. glavni projekt)? Vrijedi li i za poslovne objekte?
8. Koje usluge stvarno postoje za poduzeća osim klimatskog potvrđivanja („priprema prijave za energetsku obnovu poslovnih objekata”)?
9. Objedinjena nabava FNE (navodi FEDARENE): postoji li kao usluga?
10. PITAI: naziv, nositelj, smije li se predstaviti prije završetka pilota u Legradu?
11. Je li Chatbase widget na stranici VIREAS? Tko održava bazu znanja?
12. Solarna mapa za Vinkovce i Opatiju: jesu li to naručitelji usluge (referenca)?
13. Living Lab Koprivnica: je li aktivan i treba li ostati na naslovnici?
14. Postoji li ured u Virovitici?
15. Podrška OJN naručiteljima tijekom ugovora: postoji li i kako se komunicira? Smije li predložak ovlaštenja biti javan?
16. Ima li agencija kao javna ustanova ograničenja u oglašavanju tržišnih usluga?

**Strateške odluke (vidi hipoteze-pozicioniranja.md)**
17. Prioritet: tržišni prihodi ili prikaz javne misije?
18. „Regionalna” ili nacionalna poruka za OJN i klimatsko potvrđivanje?
19. Sudbina objedinjenanabava.hr (zasebna, spojena ili podijeljene uloge).
20. Objavljivanje modela cijena.
21. Osobni ili opći kontakt na stranicama usluga.
22. Tko i koliko sati mjesečno održava vodiče i statuse poziva.

**Podaci**
23. Pristup Google Analyticsu i Search Consoleu (Site Kit) za stvarne podatke o posjetima i upitima.
24. Broj pratitelja na Facebooku, LinkedInu i YouTubeu.
25. Odobrenje za brze popravke na postojećoj stranici prije prodajnog roka OJN-a (15. 4. 2027.).
