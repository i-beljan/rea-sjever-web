---
agent: A2
zadatak: faza 2 — strategija, IA, funkcionalnosti, putanje, sadržajni koncept, projektni zadatak za dizajnera (BRIEF_A2_faza2.md)
faza: F2
status: gotovo, prijedlog za K2
datum: 2026-12-17
model: opus
ulazi: [02_strategija/BRIEF_A2_faza2.md, 02_strategija/USPOREDBA_A1_A2.md, 02_strategija/neovisno/*, 01_istrazivanje/SAZETAK.md, 01_istrazivanje/metodologija/{pravni-okvir.md,ai-integracije.md}, 05_audit/baseline-postojeca/{SAZETAK.md,BASELINE.md}, 04_razvoj/docs/SAZETAK-spike.md, ulazi/*, 00_projekt/{PLAN.md,MASTER_PROMPT_v1.md,MASTER_PROMPT_DOPUNE.md,EVALUACIJA_RUBRIKA.md,RIZICI_I_ULAZI.md,DECISION_LOG.md}]
izlazi: [02_strategija/pozicioniranje-i-poruke.md, 02_strategija/informacijska-arhitektura.md, 02_strategija/funkcionalnosti.md, 02_strategija/korisnicke-putanje.md, 02_strategija/sadrzajni-koncept.md, 02_strategija/PROJEKTNI_ZADATAK_UX_UI.md, 02_strategija/SAZETAK-faza2.md]
---

## Sažetak (≤ 500 riječi)

Odluke A0 iz USPOREDBE primijenio sam bez izmjene. Otvorene odluke (N5, N6, brzi popravci) imaju preporuku i varijantu.

**Pozicioniranje.** Radna formulacija iz USPOREDBE § 4. Preporuka za N5: regionalni identitet, nacionalni doseg usluga (varijanta A), jer OJN i AP EnU imaju naručitelje izvan sjevera. Pet poruka, svaka s dokazom i statusom dokaza. Brojka OJN se ne objavljuje dok K2 ne potvrdi službeni broj. Terminologija: 30 pojmova; u izbornicima riječi korisnika („gradovi i općine”, „sunčana elektrana”), kratice tek u tekstu.

**Informacijska arhitektura.** Glavni izbornik: Gradovi i općine · Javne ustanove · Građani · (Poduzeća) · Usluge · Projekti · Znanje i alati · O agenciji. „Poduzeća” je uvjetna: ulazi samo ako K2 potvrdi barem dvije usluge, inače bi se ponovilo današnje obećanje bez sadržaja. EN ima 8 stranica i projekte za partnere. Svi URL-ovi usluga i vijesti ostaju; projekti dobivaju trajni `/projekti/[slug]/` s 301. Sadržajni model ima 13 tipova. Ključni su Brojka (jedan izvor istine, datum stanja, izvor, nepotvrđeno se ne prikazuje) i Javni poziv (status sa zadnjom provjerom i upozorenjem nakon 14 dana).

**Funkcionalnosti.** 56 stavki: 39 obaveznih, 8 poželjnih, 9 za budući razvoj. Polovica obaveznih su male stavke koje traže zakon ili rubrika. VIREAS je obavezan kao stranica alata s AI oznakom i pokretanjem na klik; ugradnja u vodiče dolazi tek nakon evaluacije točnosti. Deset stvari svjesno isključujem (chat widget na svakoj stranici, slideri, strojni EN i dr.).

**Putanje.** 10 scenarija, svi ≤ 3 klika s naslovnice. Za zaposlenika četiri zadatka u CMS-u s ciljanim vremenom. Najslabije točke: S5 (partner) pada bez opisa uloge REA Sjever u projektima; S1 (OJN) ovisi o N6 i potvrđenoj brojci; S3 ovisi o tome tko i koliko često ažurira status poziva.

**Sadržajni koncept.** Naslovnica ima 12 blokova; uvod mora u 5 sekundi reći tko smo i za koga radimo. Uz to: predlošci usluge, reference, projekta i vodiča, model „pitanje → odgovor → alat → usluga”, devet pravila za brojke i datume. Plan sadržaja v1 ima 9 vodiča s vlasnicima i 11 brojki koje čekaju potvrdu.

**Projektni zadatak za A3** je samostalan dokument. Sadrži 17 predložaka, brand s izračunatim kontrastima (zelena 2,25:1 na bijeloj, 3,63:1 na plavoj), WCAG 2.2 AA, proračun performansi, popis „izbjeći”, tri smjera s ponderiranim kriterijima i 11 kriterija prihvaćanja na K3.

**Glavni rizik nije dizajn ni razvoj, nego sadržaj.** Bez potvrđenih brojki, opisa uloge u projektima, dopuštenja za reference i imenovanih vlasnika ne mogu se dovršiti obavezne funkcionalnosti F07, F13–F17, F21, F24 i F31.

## Činjenice
U pojedinim datotekama, s izvorom (GI2025, rea-sjever.hr, NAV, A1, A5), pristup 17. 12. 2026. Kontrasti boja izračunati su formulom WCAG 2.x.

## Pretpostavke
Profili korisnika i udio mobilnog prometa nisu potvrđeni analitikom ni intervjuima. Procjene napora (S/M/L) su moje i ne zamjenjuju procjenu A4.

## Preporuke
Varijanta A za N5; „Poduzeća” uvjetno; 9 vodiča; sve brojke kroz tip Brojka; isti sadržaj za sva tri smjera dizajna.

## Subjektivne procjene
Odabir kandidata za naslov, gornja granica od 8 stavki izbornika, težine kriterija na K3.

## Neprovjereno
Pravna točnost obveznih objava (ZPPI, ZPM, kolačići, analitika) i pravila programa EU za oznake financiranja.

## Otvorena pitanja i blokade
Nema blokada za A3. Za K2 vidi popis ispod (A, B).

## Za sljedećeg agenta
A0: definicija uloge A3 (`rea-a3-dizajner.md`) spominje `zahtjevi-za-dizajn.md` i `sitemap.md`. Njihov sadržaj je u `PROJEKTNI_ZADATAK_UX_UI.md` i `informacijska-arhitektura.md`; brief za A3 treba uputiti na te datoteke. A4: mapa 301 i sadržajni model u IA § 5–8. A6: `korisnicke-putanje.md` su ciljne putanje autora, ne očekivani rezultat.

---

## Ažurirani popis `[PROVJERITI]` za naručitelja (47)

**A. Strateške odluke (K2)**
1. Pozicioniranje (pozicioniranje-i-poruke.md § 1.1): da ili izmjena.
2. N5: regionalni identitet i nacionalni doseg (A) ili regionalni fokus (B).
3. N6: uloga objedinjenanabava.hr.
4. Brzi popravci postojeće stranice prije 15. 4. 2027. (brojke, obrazac s izborom usluge, `mailto:info@menea.hr`, greške chatbota).
5. Koje usluge za poduzeća postoje osim klimatskog potvrđivanja (odlučuje o stavci „Poduzeća”).
6. PITAI kao usluga u v1; smije li se predstaviti prije kraja pilota u Legradu.
7. Opći ili osobni kontakt na stranicama usluga.
8. Objava modela cijena ili raspona, ili samo „prema ponudi”.
9. Smije li se javno napisati da građani izvan osnivača dobivaju personaliziranu ponudu i plaćaju.
10. Zadržati li slogan „UPORNI · DOSLJEDNI · POUZDANI”.
11. VIREAS: je li Chatbase widget VIREAS; popraviti ili ukloniti widget; tko održava bazu znanja.

**B. Brojke i reference**
12. Službeni broj OJN naručitelja (struja, plin) i datum stanja.
13. Jedna brojka po usluzi s datumom: SECAP (14 / 16 + 1 / 20+), plan rasvjete, ISGE, AP EnU, klimatsko („50+”).
14. Vrijede li još „200+ javnih zgrada” i „11 stručnjaka”.
15. Definicija i broj EU projekata (10 + 17 na webu prema 7 u provedbi 2025.).
16. Smiju li se JLS-ovi i ustanove navoditi kao reference i treba li suglasnost (U3); godine referenci.
17. Izbor 3–5 studija slučaja i suglasnost naručitelja.
18. Uloga REA Sjever i ostvareni rezultati za 27 projekata; objavljuje li se udio u proračunu.
19. Nagrada Procura+: godina, projekt, izvor.
20. Solarna mapa za Vinkovce i Opatiju: jesu li to reference.

**C. Opseg usluga**
21. Opseg besplatnog savjetovanja; one-stop-shop za FNE (što je besplatno, glavni projekt, poslovni objekti).
22. Postoji li pomoć pri prijavi na EU i nacionalna sredstva kao tržišna usluga za JLS izvan osnivača.
23. Objedinjena nabava FNE (navodi FEDARENE): postoji li.
24. OJN: javni rok za pristupanje (nije isto što i interni prodajni rok), potrebni dokumenti, javnost predloška ovlaštenja, podrška tijekom ugovora.
25. Tvrdnja „ne prodajemo opremu ni izvođačke radove”.
26. Living Lab Koprivnica: je li aktivan.
27. Ured u Virovitici; radno vrijeme ureda.
28. Rok odgovora na upite.
29. Suvlasnici: tko plaća savjet; pravni uvjeti (postotak suglasnosti) s izvorom.
30. Postoji li problem nepoštenih ponuda građanima (za upozorenje u vodičima).

**D. Identitet i podaci**
31. Službeni engleski naziv agencije („REA North” ili „North Croatia Regional Energy Agency”).
32. PIC broj.
33. Kontakt za medije.
34. Licenca HK Grotesk za web (ili samo Hanken Grotesk).
35. Fotografije s pravima korištenja (U6).
36. „Sunčana” ili „solarna” elektrana kao standardni izraz.

**E. Pravno (pravnik agencije)**
37. Status obveznika Zakona o pristupačnosti mrežnih stranica (U8).
38. Popis obveznih ZPPI objava.
39. Treba li privola za odabrani analitički alat; tekst obavijesti uz obrasce.
40. Ograničenja oglašavanja tržišnih usluga za javnu ustanovu.
41. Osnovni podaci pravne osobe u podnožju (OIB i dr.).
42. Obavezne oznake i izjave o EU financiranju po programu; popis programa i nazivi uloga u projektu.

**F. Organizacija i podaci**
43. Vlasnici sadržaja po imenu (usluge, vodiči, statusi poziva, VIREAS, rezultati za osnivače) i koliko sati mjesečno imaju.
44. Kamo idu upiti iz obrazaca i tko odgovara (U10).
45. Pristup Google Analyticsu i Search Consoleu (U1): kanonska SECAP stranica, arhive oznaka, prioriteti migracije.
46. Broj pratitelja na Facebooku, LinkedInu i YouTubeu.
47. Sudbina starih stranica (održiva mobilnost, testna vožnja, stari projekti).
