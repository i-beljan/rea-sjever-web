# A4 · Izrada, krug 1 (22. 12. 2026.)

Izgrađeno: `10_koncept-price/dist/` (39 stranica, 8 priča). Gradnja: `python3 10_koncept-price/build.py`; `DIST=/druga/mapa` gradi drugamo.
**Provjera:** puna `provjera.js` nad `dist/`: **PROLAZI**, 0 grešaka. Jedino upozorenje: `datePublished` nedostaje u 8 priča (datum objave ne postoji, pa nije izmišljen).

## Ugrađeno
| Točka | Što |
|---|---|
| Scene (A3) | Svih 8; do 880 px, uz smanjeni pokret i bez JS-a stoji završno stanje. |
| Popravci A3 | Bez odbrojavanja u pričama, brojke u uvodu, izrezi (Loptica, mapa, dvorac, punionica, forum), vidljivi potpisi, navodnik, „povezane”. Mreža 3 + 2 + 2 za 7 kartica, uredna i za druge brojeve. |
| Uvod | „Što smo napravili: …” (`sto_smo_napravili`, 19–24 riječi), „Za koga”, razdoblje. |
| Izvori | Samo javni URL-ovi; nazivi i datumi iz `izvori_nazivi.json` (preuzeti s rea-sjever.hr). |
| Poveznice | Natpis prema odredištu; Loptica je nema (nema točnog odredišta). |
| Naslovnice, popis | Prema odluci orkestratora i `REDOSLIJED.txt`. |
| A6: 7, 10, 11, 12 | Skupine vode na priče; EUCF maknut iz zadataka, u novostima „zatvoreno”; kratki predmeti e-pošte; „61 %” se ne lomi; natpisi gradova na 390 px dolaze tek nakon uvoda. |
| Podravina | Svugdje „Koprivnička Podravina”, kako piše u vijesti od 13. 1. 2023. |
| SECAP | Dodan jedan rezultat: dio od ukupno 23 grada i općine (podatak već u JSON-u usluge). |

**A5:** izbornik (pozadina `inert`, Tab kruži, Esc, povrat fokusa); zum 200 % na obje naslovnice; navigacija bez JS-a; istaknuta slika popisa bez `lazy`, s `fetchpriority`; `srcset` 720/1280 i JPEG q70; rezervirana visina koraka nabave; vlastiti naslov, opis i canonical verzije B.

| Lab, 390 px (Performance API) | LCP prije → sada | CLS prije → sada |
|---|---|---|
| Popis priča | 3,1 s → 1,2 s | – → 0 |
| Priča 36 elektrana | 2,5 s → 1,1 s | – → 0 |
| Naslovnica | 1,0–1,1 s → 0,8 s | 0,092 → 0,014 |

## Nova polja u JSON-ima
`kratki_naziv`, `sto_smo_napravili`, `za_koga` (2 priče), `brojke[0].t_kartica` (kratak natpis na kartici). Polje `naručitelj` nije mijenjano.
U 08 su mijenjani `izvor.html`, `izvor-kkz.html` i tri JSON-a; `08/index*.html` i `08/stranice` obnovljeni su gradnjom.

## Odstupanja
- „Naručitelj” piše kao „Za koga”: u EU projektima naručitelja nema (A1, A2).
- Zum 200 % nije složen statično, kako predlaže A5: brojke zamjenjuju ploču, karta je prigušena.
- Bez JS-a na užim ekranima gumb „Izbornik” vodi na popis poveznica pri dnu, umjesto prelomljenog glavnog izbornika.

## Nije napravljeno / za naručitelja
- Fotografija vrtića i kadar elektrana ne postoje među objavljenima.
- A1 pita za SECAP Grada Bakra: ako je na popisu, broj 23 treba ispraviti na svim stranicama.
- „Obnova obiteljske kuće” i dalje vodi na sadašnji rea-sjever.hr (A6, scenarij 4; izvan zadatka).
- Neprovjereno: Safari, Firefox, čitač zaslona, stvarni uređaji, ponovni Lighthouse.

**Pogledano po kadru:** 8 priča, popis i obje naslovnice na 1440×900 i 390×844; dvije priče na 1280×720; smanjeni pokret (2 priče) i bez JS-a (3 priče i naslovnica).
