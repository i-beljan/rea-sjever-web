# Struktura postojeće stranice rea-sjever.hr (stanje 17. 12. 2026.)

Izvori: XML sitemape (Yoast: page, post, category, post_tag, project_category, author, rad_u_rea), WordPress REST API (pages, posts, media?mime_type=application/pdf, categories, pll/v1/languages), naslovne stranice HR i EN (nav HTML). Dohvat: 1 zahtjev u sekundi, PDF-ovi samo popisani, ne preuzeti.

Napomena: `wp-sitemap.xml` i `sitemap.xml` vraćaju 301 (preusmjeravanje), koristio sam `sitemap_index.xml`. `robots.txt` dopušta sve osim `/wp-admin/`.

## Stablo izbornika

Izbornik nije dostupan preko REST-a (`/wp-json/menus/v1/menus` vraća 404), pa je stablo izvedeno iz `<nav>` HTML-a naslovnice. Redoslijed je onaj iz HTML-a. Ugniježđenost je provjerena samo za "Dokumentacija" (`#`), ostale razine nisam posebno potvrdio.

### HR (naslovnica https://rea-sjever.hr/)
- REA Sjever (početna)
- O nama
  - Naš tim (/tim/)
  - Rad u REA Sjever (/rad-u-rea-sjever/)
  - Upravno vijeće i osnivači (/upravno-vijece-i-osnivaci/)
  - Pravo na pristup informacijama (/zastita-podataka/)
  - Zaštita podataka (/zastita-podataka-gdpr/)
- Usluge (/usluge/)
  - ISGE (/upravljanje-i-odrzavanje-informacijskog-sustava-za-gospodarenje-energijom-isge/)
  - Plan rasvjete i Akcijski plan gradnje i/ili rekonstrukcije vanjske rasvjete
  - Akcijski plan energetske učinkovitosti
  - Klimatsko potvrđivanje
  - SECAP
  - Objedinjena javna nabava električne energije i prirodnog plina
  - Strategija zelene urbane obnove
- Projekti (/projekti/)
- Dokumentacija (#, bez vlastite stranice)
  - Stručni dokumenti (/strucni-dokumenti/)
  - Javna nabava (/javna-nabava/)
  - Službeni dokumenti (/sluzbeni-dokumenti/)
- Novosti (/novosti/)
- nZEB Ready (/nzeb-ready/)
- Kontakt (/kontakt/)
- Prebacivanje jezika: English (/en/home/)

### EN (naslovnica https://rea-sjever.hr/en/home/)
- REA North (/en/home/)
- Our Team (/en/our-team/)
- News (/en/news/)
- Contact (/en/contact/)
- Prebacivanje jezika: Hrvatski (/)

EN izbornik ima 4 stavke, dok HR ima oko 20 izravnih i podrazinskih poveznica.

## Broj stavki po tipu i jeziku

Izvor: `inventar.csv` (ukupno 469 redaka).

| Tip | HR | EN |
|---|---|---|
| stranica | 49 | 5 |
| objava | 260 | 93 |
| kategorija (sitemap) | 10 | 2 |
| oznaka (post_tag) | 26 | 7 |
| autor | 3 | 0 |
| rad u REA (CPT, sitemap rad_u_rea) | 14 | 0 |

Ukupno u sitemapama: 54 stranice, 353 objave, 335 PDF datoteka u medijskoj biblioteci (vidi `dokumenti.csv`).

Napomena: `jezik` je izveden iz URL-a (putanja `/en/`). REST polje `lang` nije izloženo, pa parovi HR/EN nisu provjereni izravno.

## Kategorije vijesti (REST, kategorije za objave)

- Vijesti: 228 objava (HR)
- News: 93 objave (EN)
- Projekti: 29 (nadređena), od toga Provedeni projekti 17 i Aktualni projekti 10
- Nekategorizirano: 9
- Natječaji za posao: 3; Zatvoreni natječaji za posao: 1
- Uncategorized @hr: 1

Kategorije s nultim brojem objava: `_istaknuto-test`, `Otvoreni natječaji za posao`, `Uncategorized`.

## Učestalost objava po godinama (sve objave, datum objave)

2016: 2 | 2017: 8 | 2018: 8 | 2019: 6 | 2020: 5 | 2021: 4 | 2022: 63 | 2023: 62 | 2024: 80 | 2025: 56 | 2026: 59

Podjela po jeziku po godinama je u `inventar.csv` (filter po stupcu `jezik`).

## Dokumenti (PDF u medijskoj biblioteci)

- Ukupno zapisa u medijskoj biblioteci: 335, od toga 263 jedinstvena URL-a (72 URL-a pojavljuje se dvaput, uglavnom kao dupli upload s "-2" u slugu).
- Po godini uploada: 2020: 105 | 2021: 58 | 2022: 44 | 2023: 39 | 2024: 20 | 2025: 42 | 2026: 27
- Povezanost sa stranicom: 281 zapis nađen je u sadržaju stranice ili objave (po nazivu datoteke); 54 zapisa nisu povezana ni s jednom stranicom ili objavom (samo u medijskoj biblioteci).
- Svi PDF-ovi označeni su kao HR.

## Stranice bez EN para

- HR stranica: 49. EN stranica: 5 (`/en/home/`, `/en/home-copy/`, `/en/news/`, `/en/our-team/`, `/en/contact/`).
- Vidljivo je samo 5 EN stranica, pa je većina od 49 HR stranica bez vidljivog EN para. Točan popis parova nije moguće izvući iz javnog API-ja, pa je ova procjena heuristička.
- EN objave: 93 (kategorija News), HR objave: 260.

## Očiti problemi uočeni usput

- Testne ili ostatke stranica: `home-copy` (EN), `v-educa-2`, `5685-2`, `2-i-pol-minute-do-ponoci`, `infinite-solutions`, `evcc`, `osnivaci`, `green-aura`, `probna` (kategorija), `_istaknuto-test` (kategorija), `Uncategorized @hr` (kategorija).
- Nekonzistentni nazivi: "Pravo na pristup informacijama" nosi URL `/zastita-podataka/`, a "Zaštita podataka" nosi `/zastita-podataka-gdpr/`, a postoji i `/zastita-podataka-i-gdpr/`. Slično, `/osnivaci/` i `/upravno-vijece-i-osnivaci/` se preklapaju.
- Dupli PDF uploadi: 72 URL-a dvaput u medijskoj biblioteci.
- Dokumentacija u izborniku je `#` (nema vlastite stranice).
- Naslovnica EN je bitno siromašnija od HR (4 izborne stavke naspram oko 20).
- Slomljene poveznice: NISAM sustavno provjerio (nije bilo u zahtjevu kao obavezno, a ne bih trošio zahtjeve za 1/s). Nisam ništa potvrdio ni opovrgnuo.
- Preusmjeravanje za `/wp-sitemap.xml` i `/sitemap.xml` (301) nije pratio; koristio sam `sitemap_index.xml`.
