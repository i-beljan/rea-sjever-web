# A5 mjerenja, krug 1 (laboratorij, 22. 12. 2026.)

Predmet: `dist/` od 18. 12. 10:34 (37 str.). `build.py` je mijenjan 22. 12. u 15:58, a `dist/` nije ponovno izgrađen.
Ponavljanje: `node 12_iteracije-price/provjera.js` (6–9 min, pokretati u pozadini; `--brzo` oko 2 min; `--v` svi nalazi).

**Prolazi:** axe bez nalaza (37 str. na 1440 i 390); bez prelijevanja (320, 360, 390, 720, 768, 1024, 1440); bez JS grešaka, slomljenih lokalnih poveznica, sidara i vanjskih zahtjeva; smanjeni pokret i brojači ispravni.

## Kritično
1. **Izbornik ne zadržava fokus** (svih 37 str., 390 i 1024). Tab izlazi iz `#menu` (`aria-modal`) na sadržaj iza njega. Popravak: pri otvaranju staviti `inert` na sve ostale elemente u `body`, pri zatvaranju maknuti. Enter, Escape i povrat fokusa rade.
2. **Zoom 200 % (720×450), obje naslovnice, scena karte:** brojke `.stats` ispisane preko naslova i broja u `.panel` (skrol oko 3 visine; KKŽ i 2,5–3,5). U heroju natpis „Pomaknite stranicu” prekriva gumbe. Popravak: `@media (max-height:560px)` složiti scenu statično, kao `.rm`.

## Važno
3. **Bez JS-a:** gumb „Izbornik” vidljiv i mrtav (37 str.); 18 str. na 390 nema vidljivu navigaciju na usluge ni priče. Popravak: `html:not(.js) .menu-btn{display:none}` i prikazati `.nav-links` s prelamanjem.
4. **LCP `price-iz-prakse` 3,1 s** (Lighthouse 3,8 s): istaknuta slika ima `loading="lazy"`. Popravak: eager + `fetchpriority="high"`, `srcset` 800/1600.
5. **LCP priče o 36 elektrana 2,5 s** (LH 3,2 s); 4 slike od 296–314 KB. Isti `srcset`, WebP ili JPEG q70 (LH: ušteda 280–820 KB po stranici).
6. **CLS:** naslovnica 0,092 (`.ojn__art` i `.ojn__cta` skoče 45 px i natrag; rezervirati visinu koraka). Na priči o 36 elektrana 0,24 u 1 od 3 LH pokretanja (tekstni blok `.case-hero`).

## Sitno
- `index*.html` @390: fokusiranu poveznicu „Klimatsko potvrđivanje” skriva preklopnik A/B. `html{scroll-padding-bottom:5rem}`.
- `index.html` i `index-kkz.html`: isti title, opis i canonical; varijanti B dati vlastite.
- 8 naslova > 65 znakova (do 114): kraći `<title>`, H1 ostaje.
- Article na 6 priča nema `image`, `datePublished`, `author`: `image` i `author` (organizacija) dodati, datum samo ako je objavljen.
- 15 str. ima `img` bez `width/height` (provjeriti nakon novog builda).

## Lighthouse (mobilni, medijan 3; lokalni poslužitelj)
| Stranica | Perf | A11y | BP | LCP s | CLS | TBT ms | KB |
|---|--|--|--|--|--|--|--|
| naslovnica | 86 | 100 | 100 | 2,0 | 0 | 516 | 194 |
| popis priča | 85 | 100 | 100 | 3,8 | 0,031 | 205 | 1244 |
| priča 36 elektrana | 80 | 100 | 100 | 3,2 | 0 | 523 | 542 |
| priča Virovitica | 96 | 96* | 100 | 1,9 | 0,012 | 211 | 490 |

SEO 66 je zbog namjernog noindexa. *Kontrast `.eyebrow` izmjeren tijekom animacije pojavljivanja; axe nakon nje prolazi.

Performance API (390 px, CPU 4×, 1,6 Mbit/s, do kraja skrola): naslovnica LCP 1,0–1,1 s, 461–1088 KB; popis 3,1 s, 1245 KB; 36 elektrana 2,5 s, 1122 KB; Virovitica 1,4 s, 332 KB.

**Neprovjereno:** čitač zaslona, stvarni uređaji, Safari/Firefox, terenski podaci.
