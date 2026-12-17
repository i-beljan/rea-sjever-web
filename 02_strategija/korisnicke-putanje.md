---
agent: A2
zadatak: korisničke putanje — 8 scenarija iz MASTER PROMPTA § 3 (Agent 6) + građanin izvan grada osnivača + gradonačelnik grada osnivača
faza: F2 (faza 2)
status: gotovo, prijedlog za K2
datum: 2026-12-17
model: opus
ulazi: [00_projekt/MASTER_PROMPT_v1.md § 3, 00_projekt/EVALUACIJA_RUBRIKA.md, 02_strategija/neovisno/ciljne-skupine.md, 02_strategija/informacijska-arhitektura.md, 02_strategija/funkcionalnosti.md, 05_audit/baseline-postojeca/BASELINE.md]
izlazi: [02_strategija/korisnicke-putanje.md]
---

# Korisničke putanje

Putanje su **ciljno stanje nove stranice**, a ne opis postojeće. Služe A3 za wireframe, A4 za testove (Playwright) i A6 kao polazište za neovisnu provjeru. Profili su hipoteze (CS); potvrda dolazi iz testa sa stvarnim korisnicima (U11).

**Brojanje klikova.** Broji se od prve stranice na koju korisnik dođe na rea-sjever.hr do stranice cilja; klik na „pošalji” se ne broji. Prag iz rubrike: **≤ 3 klika i ≤ 60 s** (EVALUACIJA_RUBRIKA.md). Ako korisnik dođe izravno s Googlea na ciljnu stranicu, broj klikova je 0; zato za svaki scenarij navodim i najlošiji ulaz (naslovnica).

Oznake funkcionalnosti (F..) su iz `funkcionalnosti.md`.

## 0. Pregled

| # | Scenarij | Najčešći ulaz | Cilj (konverzija) | Najviše klikova (s naslovnice) | Kritične ovisnosti |
|---|---|---|---|---:|---|
| S1 | Načelnik traži informacije o OJN-u | e-pošta agencije ili Google | iskaz interesa za OJN | 3 | F06, F07, F08, F13; N6 |
| S2 | Pročelnik traži pomoć za energetske i klimatske dokumente | Google (obveza) | upit za ponudu za uslugu | 3 | F05, F06, F14, F31 |
| S3 | Građanin traži sufinanciranje energetske obnove | Facebook ili Google, mobitel | zakazano savjetovanje | 3 | F24, F25, F26, F31 |
| S4 | Predstavnik suvlasnika, obnova višestambene zgrade | Google ili najava radionice | prijava na radionicu ili savjetovanje | 3 | F24, F31, F37 |
| S5 | Međunarodni partner traži stručnost i reference | FEDARENE, e-pošta partnera, Google | kontakt za projektnu suradnju | 3 | F20, F21, F23 |
| S6 | Novinar traži provjerene informacije i kontakt | Google ili naslovnica | kontakt za medije | 2 | F13, F40 |
| S7 | Korisnik samo na mobitelu (ravnatelj vrtića, OJN) | poveznica iz e-pošte | poziv ili iskaz interesa | 2 | F01, F06, F10 |
| S8 | Zaposlenik samostalno objavljuje sadržaj | administracija | objavljen sadržaj u ≤ 10 min | — | F49–F51 |
| S9 | Građanin izvan grada osnivača | Google ili Facebook | upit za ponudu ili samostalno rješenje | 3 | F25; odluka K2 |
| S10 | Gradonačelnik grada osnivača | naslovnica ili materijali UV-a | pregled rezultata za grad | 2 | F16, F17 |

---

## S1 · Općinski načelnik traži informacije o objedinjenoj javnoj nabavi energenata

**Tko.** Načelnik općine od nekoliko tisuća stanovnika izvan gradova osnivača [P]. Nema vremena za detalje; odluku priprema pročelnik.

**Ulazne točke.** (a) poveznica iz prodajne e-pošte agencije na stranicu OJN-a (s UTM oznakama izvora, bez osobnih podataka u URL-u); (b) Google „objedinjena nabava struje za općine”; (c) naslovnica.

**Koraci (najlošiji ulaz: naslovnica).**
1. Naslovnica: u bloku „Aktualno” vidi „Objedinjena nabava struje 2027.: rok za pristupanje [datum]” → klik 1 na stranicu OJN-a. Druga mogućnost: „Gradovi i općine” (klik 1) → zadatak „Nabava struje i plina” (klik 2).
2. Stranica OJN-a, prvi ekran: za koga, što općina dobiva, model plaćanja, sljedeći rok. Ispod: koraci pristupanja, potrebni dokumenti, tko je već u nabavi (popis i filtar po županiji, F14), česta pitanja, kontakt.
3. CTA „Iskažite interes” → obrazac s već odabranom uslugom OJN (klik 2 ili 3). Upisuje općinu, kontakt osobu, rok isteka postojećeg ugovora.
4. Potvrda: što slijedi i do kada se agencija javlja `[PROVJERITI]`.

**Cilj.** Poslan iskaz interesa. Sekundarno: proslijeđena stranica pročelniku (ispis, F11).

**Najviše klikova:** 3.

**Rizici.**
- Dva weba za OJN s različitim brojkama i obrascima (P3). Rješava odluka N6.
- Brojka naručitelja nije potvrđena (S5): do potvrde se ne prikazuje (F13).
- Interni prodajni rokovi (15. 4. i 1. 6. 2027., NAV) nisu isto što i javni rok za pristupanje `[PROVJERITI]`. Na stranicu ide samo javni rok.
- Nova stranica vjerojatno neće biti gotova prije 15. 4. 2027. (R9): brzi popravci postojeće stranice su odluka K2-4.

---

## S2 · Pročelnik traži stručnu pomoć pri izradi energetskih i klimatskih dokumenata

**Tko.** Pročelnik ili službenik koji pokriva energetiku, nabavu i EU fondove [P]. Poznaje propise djelomično; mora znati rok i cijenu.

**Ulazne točke.** (a) Google s pitanjem o obvezi („plan rasvjete obveza općine”, „ISGE unos općina”); (b) naslovnica; (c) preporuka susjedne općine.

**Koraci (ulaz s Googlea na vodič).**
1. Vodič „Plan rasvjete: što općina mora i do kada” (F31): kratki odgovor na vrhu, koraci, izvori, datum zadnje provjere.
2. Na kraju vodiča: „Želite da to napravimo za vas?” → klik 1 na uslugu Plan rasvjete.
3. Usluga: za koga, zakonska osnova, što dobiva, kako teče, okvirno trajanje, model plaćanja, reference (filtar „moja županija”, F14), studija slučaja ako postoji.
4. CTA „Pošaljite upit za ponudu” → obrazac s uslugom (klik 2).

**Koraci (najlošiji ulaz: naslovnica).** „Gradovi i općine” (1) → „Što moram po zakonu?” → usluga (2) → upit (3).

**Cilj.** Upit za ponudu s označenom uslugom.

**Najviše klikova:** 3.

**Rizici.**
- Vodiči zastarijevaju kad se mijenja propis (USP N3): vlasnik i interval provjere obavezni (F31, F51).
- Ako pročelnik ne zna naziv usluge, stranica „Što moram po zakonu?” mora obveze nazvati njegovim riječima, ne kraticama.
- Model cijene „prema ponudi” bez ikakve orijentacije može usporiti odluku `[PROVJERITI]` smije li se navesti raspon.

---

## S3 · Građanin traži informacije o sufinanciranju energetske obnove

**Tko.** Vlasnik obiteljske kuće u gradu osnivaču; okidač je račun za grijanje ili vijest o pozivu [P]. Uglavnom na mobitelu.

**Ulazne točke.** (a) objava agencije ili grada na Facebooku → `/gradani/javni-pozivi/`; (b) Google „sufinanciranje obnove kuće [grad]” → vodič; (c) naslovnica.

**Koraci (najlošiji ulaz: naslovnica).**
1. Naslovnica: „Građani” (klik 1) ili blok „Aktualno” sa statusom poziva.
2. Stranica Građani, prvi ekran: **status poziva** (otvoren / najavljen / zatvoren, zadnja provjera) i pitanje „Gdje živite?” (Koprivnica, Varaždin, Virovitica, drugo mjesto). Odabir grada osnivača prikazuje: „Savjet je za vas besplatan.” (F25)
3. Vodič „Energetska obnova obiteljske kuće korak po korak” (klik 2): koraci, dokumenti, česte pogreške, poveznica na službeni poziv.
4. CTA „Zakažite besplatno savjetovanje” → obrazac s temom i gradom (klik 3). Uz obrazac telefon.
5. Neobavezno: VIREAS na klik, s oznakom da je AI (F35).

**Ako je poziv zatvoren.** Stranica to kaže na vrhu i nudi: savjetovanje i pripremu za sljedeći poziv, a kad bude dostupno, prijavu na obavijest (F27, Poželjno). Nema slijepe ulice.

**Cilj.** Zakazano savjetovanje.

**Najviše klikova:** 3.

**Rizici.**
- Zastarjeli status poziva je gori od nikakvog: upozorenje kad je provjera starija od 14 dana (F24).
- Opseg besplatnog savjetovanja nije potvrđen `[PROVJERITI]` (uključuje li pomoć pri prijavi, glavni projekt FNE).
- Dug tekst na mobitelu: kratki odgovor na vrhu, koraci kao popis.

---

## S4 · Predstavnik suvlasnika traži informacije o obnovi višestambene zgrade

**Tko.** Predstavnik suvlasnika, volonter, često stariji [P]; ili upravitelj zgrade.

**Ulazne točke.** (a) najava radionice (vijest, Facebook, letak grada) → stranica događaja; (b) Google „energetska obnova zgrade suvlasnici”; (c) naslovnica.

**Koraci (najlošiji ulaz: naslovnica).**
1. „Građani” (klik 1) → „Obnova višestambene zgrade” (klik 2).
2. Vodič po fazama: odluka suvlasnika, energetski pregled, projekt, prijava na poziv, izvedba. Status poziva za višestambene zgrade. Materijali za sastanak suvlasnika (HTML + PDF za ispis).
3. Blok „Nadolazeće radionice” (iz Događaja) → prijava (klik 3) ili CTA „Zakažite savjetovanje za zgradu”.

**Cilj.** Prijava na radionicu ili upit za savjetovanje za zgradu.

**Najviše klikova:** 3.

**Rizici.**
- Danas je jedina aktualna informacija vijest o radionici (P4); vodič mora postojati prije sljedećeg poziva.
- Postotak suglasnosti suvlasnika i drugi pravni uvjeti moraju imati izvor i datum provjere `[PROVJERITI]` s nositeljem.
- Za zgrade izvan gradova osnivača vrijedi S9.

---

## S5 · Međunarodni partner traži informacije o stručnosti i projektnim referencama

**Tko.** Voditelj prijave iz druge EU energetske agencije ili sveučilišta koji slaže konzorcij [P].

**Ulazne točke.** (a) FEDARENE profil člana → rea-sjever.hr; (b) poveznica iz e-pošte partnera; (c) Google „REA Sjever” (HR naslovnica).

**Koraci (ulaz na HR naslovnicu).**
1. Prebacivanje na EN (klik 1) → `/en/`: tko je agencija u dvije rečenice, pravni status, osnivači, teme, istaknuti projekti.
2. „Projects” (klik 2): filtar po temi i programu.
3. Stranica projekta (klik 3): uloga REA Sjever, partneri, ostvareni rezultati, financiranje.
4. Kontakt za projektnu suradnju dostupan sa svake EN stranice (jedan klik). Neobavezno: profil partnera (F22).

**Cilj.** Kontakt za projektnu suradnju.

**Najviše klikova:** 3 do projekta; kontakt +1.

**Rizici.**
- Uloga REA Sjever nije opisana ni na jednoj od 27 projektnih stranica (S4): bez tog podatka scenarij ne prolazi.
- EN sadržaj traži stalno održavanje; zato je opseg ograničen (IA § 3.2).
- PIC broj i službeni EN naziv `[PROVJERITI]`.

---

## S6 · Novinar traži provjerene informacije i kontakt

**Tko.** Novinar lokalnog ili nacionalnog medija, piše o cijenama energije ili pozivu za građane; ima malo vremena [P].

**Ulazne točke.** (a) Google „REA Sjever”; (b) naslovnica; (c) priopćenje e-poštom s poveznicom.

**Koraci.**
1. Naslovnica → podnožje ili „O agenciji” → „Za medije” (klik 1–2).
2. Stranica Za medije: tko je agencija u tri rečenice, ključne brojke s datumom stanja i izvorom (F13), kontakt za medije (ime, telefon, e-mail kao tekst), logo, fotografije s pravima, posljednja priopćenja.

**Cilj.** Kontakt za medije ili preuzet materijal.

**Najviše klikova:** 2.

**Rizici.**
- Nepotvrđene brojke se ne smiju pojaviti ni ovdje.
- Tko je kontakt za medije `[PROVJERITI]`.

---

## S7 · Korisnik pristupa stranici isključivo mobilnim uređajem

**Tko.** Ravnateljica vrtića koju je osnivač (općina) uputio na OJN; otvara poveznicu iz e-pošte na mobitelu [P].

**Ulazna točka.** Poveznica na stranicu OJN-a ili na `/javne-ustanove/`.

**Koraci.**
1. Stranica se učitava brzo (proračun performansi: LCP ≤ 2,5 s) i bez bočnog pomicanja na 360–430 px.
2. Banner kolačića ne prekriva sadržaj i ne izlazi iz širine ekrana (BL 12); „Odbij” jednako istaknut.
3. Prvi ekran: što je OJN za ustanove i sljedeći rok. Česta pitanja ustanova kao rasklopivi odjeljci.
4. Dva puta do cilja: „Nazovite” (poveznica `tel:`, klik 1) ili „Iskažite interes” → obrazac (klik 1–2) s ispravnim tipovima polja (e-pošta, telefon), automatskim popunjavanjem i porukama o greškama uz polje.

**Cilj.** Poziv ili iskaz interesa.

**Najviše klikova:** 2.

**Rizici i zahtjevi.** Ciljevi dodira ≥ 24 px (cilj 44 px; BL 13); tablice (rokovi, dokumenti) čitljive na mobitelu; ništa važno samo u PDF-u; izbornik dostupan tipkovnicom i čitačem zaslona (BL 3).

Isti zahtjevi vrijede za S3 i S4, gdje je mobitel vjerojatno primaran uređaj.

---

## S8 · Zaposlenik agencije želi samostalno objaviti novi sadržaj

**Tko.** Stručni suradnik za komunikaciju ili nositelj usluge; zna osnove WordPressa [P]. Danas radi u Elementoru (52/54 stranice; SAZETAK-spike.md).

**Ulaz.** Prijava u administraciju (CMS). Koraci su neovisni o platformi; A4 ih prilagođava odabranom sustavu (K4).

**Zadatak A: objava vijesti s projekta** (cilj ≤ 10 min)
1. Novo → Vijest.
2. Naslov, sažetak (brojač znakova 120–155), tekst u blokovima koje predložak dopušta.
3. Slika: učitavanje, **obavezan alternativni tekst** (bez njega se ne može objaviti).
4. Vrsta: „projektna vijest”; relacija: projekt (izbor s popisa); teme i publike (izbor, ne slobodan unos).
5. „Istaknuto za javnost”: da/ne (određuje pojavljuje li se na naslovnici).
6. Pregled → Objavi. Vijest se automatski pojavljuje na stranici projekta i u Novostima.
7. EN: ako je vijest za partnere, „Dodaj prijevod” stvara povezanu EN objavu.

**Zadatak B: promjena statusa javnog poziva** (cilj ≤ 3 min)
1. Javni pozivi → odabrati poziv.
2. Status: otvoren; datum otvaranja i rok; poveznica na službenu objavu.
3. „Zadnja provjera” se postavlja na današnji datum.
4. Spremi. Status se mijenja na stranici Građani, u vodičima i na naslovnici.

**Zadatak C: nova referenca** (cilj ≤ 5 min)
1. Reference → Nova.
2. Naručitelj (izbor s popisa organizacija ili nova organizacija sa županijom), usluga, godina.
3. Dopuštenje za objavu: da (datum, tko je dao).
4. Spremi. Referenca se pojavljuje na stranici usluge i u filtru.

**Zadatak D: ažuriranje brojke** (cilj ≤ 3 min; samo vlasnik ili administrator)
1. Brojke → npr. „OJN naručitelji, električna energija”.
2. Nova vrijednost, datum stanja, izvor (dokument), status „potvrđeno”.
3. Spremi. Brojka se mijenja svugdje gdje se prikazuje.

**Cilj.** Svaki zadatak bez pomoći developera i u zadanom vremenu (rubrika, kriterij Održavanje).

**Rizici.** Previše slobode u rasporedu vraća probleme Elementora: predlošci su zaključani (F49). Taksonomije uređuje samo administrator. Potrebne su kratke upute s primjerima i obuka (MASTER_PROMPT_DOPUNE t. 12).

---

## S9 · Građanin izvan grada osnivača

**Tko.** Vlasnik kuće u općini koja nije osnivač, npr. u istoj županiji [P]. Vidio je objavu agencije na Facebooku.

**Ulazne točke.** Facebook ili Google → `/gradani/` ili vodič.

**Koraci.**
1. Stranica Građani: status poziva (isti za sve). Na pitanje „Gdje živite?” odabire „Drugo mjesto” (klik 1).
2. Jasna poruka: što može sam (vodiči, službeni poziv, Mapa solarnog potencijala ako je dostupna za njegov grad, VIREAS) i što nudi agencija: savjetovanje uz personaliziranu ponudu `[PROVJERITI]` smije li se javno objaviti i u kojem obliku.
3. Dva izlaza: vodič (klik 2) ili „Zatražite ponudu za savjetovanje” → obrazac (klik 2–3).

**Varijanta ako K2 ne dopusti objavu da se usluga plaća.** Poruka: „Savjetovanje je besplatno za građane Koprivnice, Varaždina i Virovitice. Ako živite drugdje, javite nam se i reći ćemo vam koje su mogućnosti.” Tada je cilj upit, a ne ponuda.

**Cilj.** Upit za ponudu ili samostalno rješenje kroz vodič.

**Najviše klikova:** 3.

**Rizici.** Građanin se osjeća odbijenim; zato prvo dobiva korisne besplatne izvore, a tek onda informaciju o cijeni. Lokalni grad možda ima vlastiti program `[P]`.

---

## S10 · Gradonačelnik grada osnivača

**Tko.** Gradonačelnik Koprivnice, Varaždina ili Virovitice, ili član Upravnog vijeća. Želi vidjeti što grad dobiva za sufinanciranje (19 % prihoda agencije; GI2025 § 1) i to pokazati gradskom vijeću [P].

**Ulazne točke.** (a) naslovnica; (b) poveznica u materijalima za sjednicu UV-a; (c) Google „REA Sjever Virovitica”.

**Koraci.**
1. Naslovnica → „O agenciji” → „Gradovi osnivači” (klik 1–2), ili blok povjerenja na naslovnici (osnivači) izravno.
2. Stranica `/osnivaci/`, odjeljak za njegov grad: projekti u gradu, savjetovanja građana, tehnička pomoć gradu i ustanovama, sudjelovanje u OJN-u, rezultati s datumom stanja (iz godišnjeg izvješća; F16, F17).
3. Poveznica na posljednje godišnje izvješće (Dokument) i na stranicu Građani s porukom „besplatno za građane [grada]”.

**Cilj.** Pregled rezultata za grad; preuzeto izvješće.

**Najviše klikova:** 2.

**Rizici.**
- Rezultati po gradu danas postoje samo u PDF-u od 56 stranica; netko ih mora izvući i održavati jednom godišnje (vlasnik: ravnateljstvo `[PROVJERITI]`).
- Na stranici UV-a Virovitica danas vodi na varazdin.hr (S, § 3.3): ispraviti pri migraciji.
- Jednak tretman triju gradova: isti predložak i ista dubina za sva tri.

---

## Napomena za A6

Ovo su ciljne putanje autora strategije. A6 ih ne smije preuzeti kao očekivani rezultat, nego samostalno provjeriti na izrađenoj stranici (MASTER_PROMPT_DOPUNE t. 10).
