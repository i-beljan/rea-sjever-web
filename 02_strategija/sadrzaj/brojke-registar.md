---
zadatak: I1-A2 (1) registar brojki, jedan izvor istine
tip sadržaja: Brojka (IA § 6.10)
datum: 2026-12-17
autor: A2
status: prijedlog; brojke sa statusom „čeka potvrdu” ne prikazuju se nigdje
---

# Registar brojki

Oznake: **[Č]** činjenica s izvorom · **[P]** pretpostavka · **[R]** preporuka · `[PROVJERITI]` treba potvrdu.

Kratice izvora (pristup 17. 12. 2026.): **BRO** = `ulazi/interni-materijali/REA_Sjever_brosura_v3.pdf` (str. 1, „Iskustvo u brojkama” i karta „S nama već rade”, stanje: prosinac 2026.) · **WEB/[slug]** = https://rea-sjever.hr/[slug]/ · **NAV** = `ulazi/interni-materijali/navodi-narucitelja.md` (interno).

## 1. Pravila prikaza (iz IA § 6.10, primjena)

1. Brojka ima jednu oznaku i upisuje se samo ovdje. Predlošci je dohvaćaju po oznaci (`{{brojka:ojn-narucitelji}}`), a ne prepisuju je.
2. Uz svaku prikazanu brojku stoji **tekst za prikaz** iz ovog registra (ne skraćuje se) i **datum stanja**. Izvor je jedan klik dalje.
3. Brojka sa statusom **čeka potvrdu** ili **povučeno** ne prikazuje se.
4. [R] Brojke iz različitih definicija ne stoje jedna uz drugu bez teksta koji ih razlikuje. To je bio uzrok nalaza V4: „121 JLS” uz „72 reference u 17 županija”.

## 2. Potvrđene brojke (smiju se prikazati)

| Oznaka | Tekst za prikaz HR | Tekst EN `[PROVJERITI prijevod]` | Vrijednost | Definicija: što se broji | Stanje | Izvor | Vlasnik | Status | Sljedeća provjera |
|---|---|---|---|---|---|---|---|---|---|
| `ojn-narucitelji` | javnih naručitelja u objedinjenoj nabavi struje i plina | public contracting authorities in joint procurement of electricity and gas | 230+ | javni naručitelji (gradovi, općine, županije, ustanove, trgovačka društva) za koje je REA Sjever kao središnje tijelo provela objedinjenu nabavu. `[PROVJERITI]` ukupno kroz sve postupke ili samo u aktualnom postupku | prosinac 2026. | BRO str. 1; WEB/objedinjena-javna-nabava-elektricne-energije-i-prirodnog-plina („više od 230 naručitelja”) | nositelj OJN `[PROVJERITI ime]` | potvrđeno | 1. 6. 2027. (nakon postupka za plin, NAV) |
| `jls-suradnja` | gradova i općina s kojima surađujemo | cities and municipalities we work with | 121 | jedinice **lokalne** samouprave (gradovi i općine) s kojima agencija surađuje. **= `kkz-jls` (20) + `jls-izvan-kkz` (101)**. Županije nisu uključene. `[PROVJERITI]` razdoblje: aktivna suradnja ili ikad | prosinac 2026. | BRO str. 1 | ravnatelj ili osoba koju odredi `[PROVJERITI]` | potvrđeno (vrijednost); definicija razdoblja čeka potvrdu | 6 mjeseci |
| `kkz-jls` | od 25 gradova i općina Koprivničko-križevačke županije surađuje s nama | of 25 cities and municipalities in Koprivnica-Križevci County work with us | 20 | gradovi i općine KKŽ s barem jednom uslugom ili projektom; karta dijeli na 1 / 2 / 3+ usluga ili projekata | prosinac 2026. | BRO str. 1, karta „S nama već rade” (izvor karte: REA Sjever; granice geoBoundaries / © OpenStreetMap) | kao gore | potvrđeno | 6 mjeseci |
| `jls-izvan-kkz` | gradova i općina diljem Hrvatske izvan Koprivničko-križevačke županije | cities and municipalities across Croatia outside Koprivnica-Križevci County | 101 | gradovi i općine izvan KKŽ s kojima agencija surađuje | prosinac 2026. | BRO str. 1 | kao gore | potvrđeno | 6 mjeseci |
| `zupanije-suradnja` | županija s kojima surađujemo | counties we work with | 8 | **županije kao naručitelji ili suradnici** (područna samouprava), vidi § 3.1 | prosinac 2026. | BRO str. 1 („+101 jedinica lokalne samouprave diljem Hrvatske te 8 označenih županija”) | kao gore | **čeka potvrdu tumačenja** (§ 3.1) | nakon potvrde |
| `klimatsko-dokumenti` | dokumenata klimatskog potvrđivanja | climate proofing assessments | 50+ | izrađeni dokumenti procjene otpornosti na klimatske promjene, za javne i privatne naručitelje, ukupno | prosinac 2026. | BRO str. 1; WEB/klimatsko-potvrdivanje („50+ dokumenata”); vijest 17. 7. 2026. („više od 50”) | nositelji klimatskog potvrđivanja (D. Mandić, M. Viljevac, WEB/klimatsko-potvrdivanje) | potvrđeno | 6 mjeseci |
| `secap-jls` | gradova i općina obuhvaćenih SECAP-om | cities and municipalities covered by a SECAP | 23 | gradovi i općine za koje je agencija izradila SECAP: 16 pojedinačnih + 7 općina u jednom zajedničkom SECAP-u (16 + 7 = 23) | prosinac 2026. | BRO str. 1; WEB/akcijski-plan-energetski-i-klimatski-odrzivog-razvitka-secap (popis: 16 + zajednički za 7 općina) | Z. Perko (kontakt usluge na WEB) | potvrđeno, **izvori se slažu** | 6 mjeseci |
| `secap-dokumenti` | izrađenih SECAP-a (16 pojedinačnih i 1 zajednički) | SECAPs prepared (16 individual, 1 joint) | 17 | dokumenti, ne JLS | stanje stranice 16. 1. 2026. | WEB/akcijski-plan-energetski-i-klimatski-odrzivog-razvitka-secap („16 pojedinačni i 1 zajednički SECAP”) | Z. Perko | potvrđeno [R] prikazivati samo na stranici SECAP-a, uz `secap-jls` | 6 mjeseci |
| `osnovano` | godina osnivanja | founded | 2009. | godina osnivanja ustanove (u sklopu programa Intelligent Energy Europe) | — | WEB/o-nama | — | potvrđeno | nije potrebna |
| `gradovi-osnivaci` | grada osnivača: Koprivnica, Varaždin, Virovitica | founding cities | 3 | gradovi osnivači | — | WEB/upravno-vijece-i-osnivaci; NAV | — | potvrđeno | nije potrebna |
| `uredi` | ureda: Koprivnica i Varaždin | offices | 2 | Trg dr. Žarka Dolinara 1, Koprivnica; Trg bana Josipa Jelačića 17, Varaždin | — | WEB/kontakt | — | potvrđeno | 12 mjeseci |

## 3. Pomirenje proturječja

### 3.1 „121 JLS” i „+101 u 8 županija” (nalaz V4)

- [Č] Brošura piše: „+101 jedinica lokalne samouprave diljem Hrvatske **te** 8 označenih županija” (BRO str. 1, mala karta Hrvatske).
- [Č] 20 (KKŽ) + 101 (izvan KKŽ) = **121**. Zbroj se slaže s brojkom „121 jedinica lokalne samouprave s kojima surađujemo” (BRO str. 1).
- [P] **Prototip je pogrešno pročitao brošuru.** „Te 8 označenih županija” ne znači da je 101 JLS smješteno u 8 županija. Znači da agencija, uz 101 grad i općinu, surađuje i s 8 županija kao naručiteljima. Čitanje „101 JLS u 8 županija” nije moguće: samo javni popisi referenci četiriju planskih usluga imaju gradove i općine iz 15 županija izvan KKŽ (§ 3.2). Županije nisu jedinice lokalne samouprave, pa nisu ni u zbroju 121.
- [Č] Na javnim popisima referenci (§ 3.2) kao naručitelji su imenovane županije Koprivničko-križevačka, Brodsko-posavska, Dubrovačko-neretvanska, Ličko-senjska i Varaždinska (AP EnU i ISGE), a kod klimatskog potvrđivanja i Sisačko-moslavačka. To je 6 imenovanih županija, što nije u sukobu s brojem 8.
- **Kako pisati** [R]:
  - Naslovnica i „Agencija ukratko”: „**121** grad i općina te **8** županija s kojima surađujemo” `[PROVJERITI tumačenje „8 županija”]`. Dok se tumačenje ne potvrdi, prikazuje se samo „121 grad i općina s kojima surađujemo”, a broj 8 se ne prikazuje.
  - Karta: „20 od 25 gradova i općina Koprivničko-križevačke županije” i „još 101 grad i općina diljem Hrvatske”. Riječ „u” se izbjegava.
  - Ne pisati „121 JLS” u naslovima (terminologija: „gradovi i općine”).

### 3.2 „72 reference u 17 županija” (nalaz V4)

- [Č] Broj 72 nije javna brojka agencije. Izračunao ga je A3 iz popisa „Reference” na pet stranica usluga (`03_dizajn/predlosci/NAPOMENE-2a.md` § 2). Ni brošura ni stranica ga ne objavljuju.
- [Č] A2 je ponovno prebrojio iste javne popise (pristup 17. 12. 2026.):

| Usluga | Imenovanih naručitelja na popisu | Izvor |
|---|---|---|
| SECAP | 23 grada i općine (16 + 7 u zajedničkom) | WEB/akcijski-plan-energetski-i-klimatski-odrzivog-razvitka-secap |
| Plan rasvjete | 19 gradova i općina („izradila ili izrađuje”) | WEB/plan-rasvjete-akcijski-plan-gradnje-rekonstrukcije-vanjske-rasvjete |
| AP EnU i godišnja izvješća | 9 (5 županija, 4 grada) | WEB/akcijski-plan-energetske-ucinkovitosti |
| ISGE | 15 (3 županije, 12 gradova i općina) | WEB/upravljanje-i-odrzavanje-informacijskog-sustava-za-gospodarenje-energijom-isge |
| Klimatsko potvrđivanje | 35 imenovanih projekata (29 javnih, 6 privatnih), „neki od” 50+ | WEB/klimatsko-potvrdivanje |

  - Četiri planske usluge zajedno imaju 66 zapisa, odnosno 45 različitih naručitelja (40 gradova i općina i 5 županija). Ti naručitelji su iz 16 županija. Županije je A2 dodijelio prema sjedištu naručitelja, pa je to izračun, a ne objavljena brojka. Status: **čeka potvrdu**.
  - Ni 72 ni 17 ne mogu se ponoviti iz izvora bez A3-ovih pravila (koji su projekti klimatskog potvrđivanja uzeti, kako je brojen zajednički SECAP).
- **Kako pisati** [R]:
  - **Ukupan broj referenci se ne prikazuje.** Popisi na stranicama usluga nisu potpuni (klimatsko: „neki od njih”; rasvjeta: „izradila ili izrađuje”). Zbroj bi izgledao kao ukupan broj poslova, a to nije.
  - Na `/reference/` piše: „Popis naručitelja koje smo javno naveli po uslugama. Popis nije potpun.” Uz svaku uslugu stoji broj zapisa **u filtru** (računa se automatski iz zapisa tipa Referenca), a ne brojka iz registra.
  - Broj županija za reference se ne prikazuje, jer bi stajao uz „8 županija” i opet stvorio proturječje.
  - Brojke 72 i 17 **povlače se** (§ 4).

### 3.3 SECAP: 14, 16 + 1, 20+, 23

- [Č] Stare tvrdnje: „14 SECAP-a / SEAP-a i 2 Joint SECAP-a” (WEB/secap, stara stranica); „14 SECAP-a/SEAP-a, uključujući 2 Joint SECAP-a” i „20+ održivih planova” (WEB/o-nama, izmjena 4. 3. 2022.). Nova stranica: „16 pojedinačni i 1 zajednički” (izmjena 16. 1. 2026.). Brošura: 23 grada i općine.
- Pomirenje: 23 = 16 + 7. Vrijedi `secap-jls` (23) i, samo na stranici usluge, `secap-dokumenti` (17). Stare brojke su povijesne i ne prenose se (vidi `migracija` napomene u `usluga-secap.md`).
- Otvoreno: stara stranica spominje „2 Joint SECAP-a”, a nova „1 zajednički” `[PROVJERITI]` je li drugi zajednički SECAP izostavljen s novog popisa ili je bio SEAP.

### 3.4 OJN: 110+, 150+, 230+

- [Č] WEB/o-nama (2022.): „110+ javnih naručitelja”. Naslovnica rea-sjever.hr (pristup 17. 12. 2026.): „Više od 150 naručitelja u Hrvatskoj”. WEB/OJN i BRO: 230+.
- Vrijedi `ojn-narucitelji` (230+), ADR-018. 110+ i 150+ se povlače.

## 4. Povučene brojke (ne prikazuju se, ne migriraju se kao tvrdnja)

| Brojka | Gdje se pojavljuje | Razlog |
|---|---|---|
| 72 reference | prototip `reference.html` | izračun A3, nije javna brojka, nije ponovljiva (§ 3.2) |
| 17 županija (reference) | prototip `reference.html` | izračun A3; A2 dobiva 16 za 4 usluge; proturječi broju 8 (§ 3.1) |
| „101 JLS u 8 županija” | prototip naslovnica | pogrešno pročitana brošura (§ 3.1) |
| 110+ / 150+ OJN naručitelja | WEB/o-nama; naslovnica WEB | zamijenjeno s 230+ (ADR-018) |
| 14 SECAP-a, 2 Joint, 20+ planova | WEB/secap; WEB/o-nama | zamijenjeno s 23 / 17 |
| „preko 30 lokalnih i regionalnih planova EnU”, „200+ javnih zgrada”, „preko 200 projekata upravljanja energijom” | WEB/o-nama (2022.) | stanje 2022., bez definicije `[PROVJERITI]` ako ih agencija želi zadržati, potrebna nova vrijednost i datum |
| „105 SECAP-a u projektu C-Track 50” | WEB/secap | izradili partneri u projektu zajedno, ne agencija sama; smije se spomenuti samo na stranici projekta C-Track 50, s tom napomenom |
| „jedanaest stručnjaka” | WEB/o-nama (2022.) | danas na WEB/tim ima 11 osoba (stanje 15. 9. 2026.), ali broj zaposlenih nije potvrđen kao javna brojka `[PROVJERITI]` |
| „smanjite račune do 70 %” | WEB/solarna-elektrana-na-krovu-vase-kuce | tvrdnja bez metode (A1 nalaz 3) |

## 5. Brojke koje nisu brojke agencije

Iznosi iz javnih poziva (npr. EnU-5/26: 600 €/kW, najviše 50 %, 4,8 milijuna eura) pripadaju zapisu tipa **Javni poziv**, a ne ovom registru. Ažuriraju se sa službenim izvorom poziva i datumom zadnje provjere (`javni-poziv-fzoeu-enu-5-26.md`).
