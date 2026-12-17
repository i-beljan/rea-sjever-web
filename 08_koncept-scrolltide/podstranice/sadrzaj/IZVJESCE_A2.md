# Izvješće A2 · sadržaj podstranica usluga · 17. 12. 2026.

Izlaz: 8 datoteka `<slug>.json` + `usluge.json` u ovoj mapi (UTF-8, valjan JSON, prema shemi iz briefa). Generirano skriptom izvan projekta; popisi referenci preuzeti strojno, točno kako su u `izvor-web/*.txt`.

## Provjereno na webu (izvor)
- **AP EnU:** obveza je ostala. ZEU NN 155/25, čl. 14 (https://narodne-novine.nn.hr/clanci/sluzbeni/full/2025_12_155_2318.html): plan za trogodišnje razdoblje donose županije i veliki gradovi, a ostali gradovi i općine mogu ga donijeti. Plan se donosi do 31. 12. za sljedeće tri godine, uz savjetovanje od najmanje 30 dana, a ministarstvu se dostavlja u roku od 15 dana. „Veliki grad” znači više od 35.000 stanovnika (ZLP(R)S čl. 19.a, NN 129/05). Godišnje izvješće o provedbi propisuje Pravilnik SMiV NN 98/21, čl. 9. Za akcijske planove taj pravilnik ostaje na snazi do donošenja novog pravilnika (ZEU čl. 73. st. 3).
- **ISGE:** ZEU čl. 16–18 i 74. Javna tijela unose potrošnju najmanje jednom mjesečno. Vozila i podatke o zgradama unose najmanje jednom godišnje, kao i analizu potrošnje. Javno tijelo odlukom imenuje odgovornu osobu, koja ima pravo na najmanje 4 sata tjedno. Daljinsko očitanje je obvezno na mjernim mjestima s troškom od 100.000 € ili više, s rokom 31. 12. 2026. Potrošnju treba smanjivati za 1,9 % godišnje. Pravilnik o sustavnom gospodarenju energijom (NN 18/15, 6/16) vrijedi do donošenja uredbe (čl. 73. st. 1).
- **Plan rasvjete:** Zakon o zaštiti od svjetlosnog onečišćenja NN 14/19 nije mijenjan (zakon.hr), čl. 12–13. Pravilnik NN 22/23 (https://narodne-novine.nn.hr/clanci/sluzbeni/2023_02_22_377.html) propisuje akcijski plan na pet godina, dostavu u roku od 15 dana i stručnog izrađivača. ZEU čl. 22 i 74. st. 17 traži zamjenu neučinkovite javne rasvjete do 31. 12. 2035.
- **OJN:** objedinjenanabava.hr navodi tri dokumenta (ovlaštenje, ugovor, račun za jedan mjesec), popis usluga i Zakon o javnoj nabavi (čl. 3. t. 29, čl. 186–187). Pet koraka na naslovnici time je potvrđeno.
- **Klimatsko potvrđivanje:** vijest od 17. 7. 2026. (smjernice 2021/C 373/01, fondovi, odgovori za česta pitanja). **Strategija ZUO:** priručnik MPGI-ja kao okvir navodi dva nacionalna programa (NN 147/21 i NN 143/21).

## Novo u odnosu na sadašnji web (treba znati)
- AP EnU sada navodi NN 155/25 umjesto prestalog zakona NN 127/14.
- Obveza smanjenja potrošnje od 1,9 % ima prijelazne rokove (ZEU čl. 74. st. 10–11): za gradove i općine s 5.000–49.999 stanovnika vrijedi od 2027., a za one s manje od 5.000 od 2030. Vijest agencije od 6. 8. 2026. to ne spominje, pa je na stranici ISGE-a dodano kao pitanje.
- Pitanje o roku za daljinsko očitanje u ISGE-u (31. 12. 2026.) zastarjet će za dva tjedna. Nakon toga ga treba preformulirati ili ukloniti.

## Izostavljeno (nije objavljeno ni potvrđeno)
Cijene i iznosi („Cijena: prema ponudi” prema gumbu „Kontaktirajte nas za ponudu”), trajanje izrade i koraci rada agencije za ISGE, SECAP, klimatsko potvrđivanje i ZUO. Izostavljeni su i reference za ZUO, kalendar postupaka OJN-a, rok za godišnje izvješće AP EnU (kraj veljače, jer nije jasno je li donesen novi pravilnik), brojke iz godišnjeg izvješća za 2025. te marketinški odlomci („Zašto odabrati REA Sjever”). S postojeće stranice SECAP-a nije prenesena rečenica o klimatskom potvrđivanju, koja je ondje stajala greškom. Poveznica „objedinjenanajava.hr” ispravljena je u objedinjenanabava.hr.

## Napomene za A0 (predložak)
- Dodana polja: `koraci.uvod` (OJN, plan rasvjete, AP EnU), `nositelji` (klimatsko i ZUO: D. Mandić i M. Viljevac, oba na postojećoj stranici; `nositelj` = D. Mandić) i `kontakt_usluge` za OJN (ojn@rea-sjever.hr). Za OJN je `nositelj: null`, jer postojeća stranica navodi samo e-adrese, bez uloge.
- Klimatsko potvrđivanje: popis prenesen točno, s jednim naručiteljem koji je fizička osoba (zgrada „Leut”). Prije objave treba odlučiti smije li ostati (vidi `otvoreno`).
- OJN reference imaju 125 stavki (95 za struju, 30 za plin). Predložak skraćuje popis na 30 stavki i dodaje gumb „Prikaži još”.

## Otvoreno (najviše 2 po stranici)
- OJN: Kada je sljedeći postupak za struju i plin i do kada se naručitelj može uključiti? Smije li se objaviti cijena ili način obračuna?
- ISGE: Vodite li ISGE i za općine, manje gradove i ustanove?
- Plan rasvjete: Koje podatke JLS dostavlja i koliko izrada traje?
- AP EnU: Izrađujete li plan i za gradove i općine koji ga donose dobrovoljno?
- SECAP: Koliko traje izrada i koje podatke JLS dostavlja?
- Klimatsko: Smije li ostati naručitelj koji je fizička osoba?
- ZUO: Postoje li strategije koje se smiju navesti kao reference?

## Naslovnica koncepta
Ispravak nije potreban. Tekstovi o AP EnU (trogodišnji plan i godišnja izvješća, županije i veliki gradovi s više od 35.000 stanovnika), ISGE-u, planu rasvjete, SECAP-u i pet koraka OJN-a slažu se s provjerenim izvorima i s podstranicama.
