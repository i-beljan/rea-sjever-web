# A2 · Promjene sadržaja, krug 2 (22. 12. 2026.)

Svi JSON-i su valjani. Build nije pokrenut, prikaz nije provjeren. Web poziva: 3; ostalo prema tekstovima vijesti koje je A1 danas preuzeo.

## Ispravljeno
| Nalaz | Promjena |
|---|---|
| 1 SECAP | Uklonjena je tvrdnja o dijeljenju troška i posla, i u priči i u koracima 1 i 2 scene. Sada piše: jedan dokument umjesto sedam, uz podršku projekta Climate Action Zlatibor. Usluga SECAP i stranice skupina tu tvrdnju nisu imale. |
| 2a Virovitica | `projekti.json`: oko 740 kW (veljača 2024.), u opisu projekta 700 kW. **Ne „planirano/postavljeno”:** i 740 kW je u izvoru najava („bit će”), a izvedena snaga nije objavljena. |
| 2b Projekti | Dodani FACTORENO i SKILLSBOOST SEE (LIFE), bez novih stranica; brojka 5 → 7. Razdoblje nije objavljeno, pa stoji datum početnog sastanka. |
| 2c Forum | Održan 30. 6., vijest 7. 7. Ista zamjena datuma postojala je i na drugim projektima: 27 poveznica sada ima oblik „(vijest 7. 7. 2026.)”. |
| 4 Ponavljanje | „Naše rješenje” skraćeno u šest priča; umjesto ponovljenog dodano je ono čega u sceni nema. U priči o 36 elektrana popis gradova u rezultatima zamijenjen je popisom osam malih općina. |
| 5 Putovnice | Dodana obnova OŠ Vladimir Nazor (gotovo tri milijuna eura), bez veze sa smjernicama i bez statusa radova. Treća zgrada objašnjena: Dječji vrtić Varaždin, podružnica „Gortanova”. |
| 9 Novosti | Webinar 3. 11.: „održano”. **Radionica 16. 12.: „termin prošao”**, jer je objavljen samo poziv, ne i potvrda da je održana. |
| Navodnici | „HNK Varaždin” i „Leut”. |

## Druge tvrdnje jače od izvora
- `gradani.json`: „održali smo radionicu 16. 12.” → „pozvali smo na radionicu”. Isti razlog kao gore.
- Putovnice: „do 30 % više” pripisano je istraživanjima predstavljenima na konferenciji, ne nalazima projekta. Smjernice smo „izradili”, ne samo „predstavili”.
- Mapa: uklonjeno „htio je građanima olakšati odluku”; ostaje cilj iz vijesti.
- Sedam elektrana: snaga je označena kao očekivana.
- SECAP: „lakša provedba mjera” označena je kao očekivani učinak.

## Ispravak nalaza A6
Vijest o EUCF-u (12. 11. 2026.), četvrti izvor priče, ipak spominje dijeljenje troškova i administrativnog tereta, ali kao **opći model** zajedničkog SECAP-a, ne za ovih sedam općina. Na stranici usluge smjelo bi se navesti kao opća mogućnost; nisam dodao.

## Za A4 (nije u mojim datotekama)
1. `izvor.html` i `izvor-kkz.html`, odjeljak Projekti: „Pet projekata u tijeku (Interreg i EUKI) s partnerima iz Hrvatske, Mađarske, Slovenije i drugih zemalja.” → „Sedam projekata u tijeku (Interreg, EUKI i LIFE) s partnerima iz Hrvatske, Mađarske, Slovenije i drugih zemalja. U tablici je pet.” Ili u tablicu dodati oba nova retka iz `projekti.json`.
2. Nakon builda provjeriti: „Naše rješenje” bez natuknica (kućanstva, putovnice), prvi korak SECAP scene na 390 px, prelamanje duljih gumba s „(vijest …)” i duži stupac Trajanje na `projekti.html`.

## [PROVJERITI] za naručitelja
1. Jesu li općine dijelile trošak ili posao za zajednički SECAP?
2. OŠ Vladimir Nazor: status radova i veza sa smjernicama.
3. Izvedena snaga sedam virovitičkih elektrana.
4. Je li radionica 16. 12. održana?
5. FACTORENO i SKILLSBOOST SEE: razdoblje provedbe i uloga (upisano „Partner”, prema vijestima o sastanku partnera).
6. Danas je objavljena vijest o Investicijskom forumu 15. 12. s opisom PITAI-ja Legrad. Želite li je u Novostima? Nisam je dodao.
