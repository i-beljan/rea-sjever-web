---
agent: inventar (mehanički, bez A-oznake)
zadatak: inventar sadržaja postojeće stranice rea-sjever.hr
faza: F? (ulaz za planiranje migracije)
status: gotovo
datum: 2026-12-17
model: haiku
ulazi: [/home/claude/rea-sjever-web/ulazi/postojeca-stranica/BRIEF_inventar.md, /home/claude/rea-sjever-web/00_projekt/HANDOFF_PREDLOZAK.md]
izlazi: [/home/claude/rea-sjever-web/ulazi/postojeca-stranica/inventar.csv, /home/claude/rea-sjever-web/ulazi/postojeca-stranica/dokumenti.csv, /home/claude/rea-sjever-web/ulazi/postojeca-stranica/struktura.md, /home/claude/rea-sjever-web/ulazi/postojeca-stranica/SAZETAK.md]
---

## Sažetak (≤ 300 riječi)

Stranica: rea-sjever.hr, WordPress s Yoast SEO i Polylang dodatkom. Javni REST API i sitemape su dostupni. Dohvat je obavljen uz 1 zahtjev u sekundi, PDF-ovi nisu preuzimani.

Brojevi: 54 stranice (49 HR, 5 EN), 353 objave (260 HR, 93 EN), 335 zapisa PDF-a u medijskoj biblioteci (263 jedinstvena URL-a; 281 zapis povezan je sa stranicom ili objavom, 54 nije). Svi PDF-ovi su HR. Dodatno u sitemapama: 10 HR i 2 EN kategorije, 26 HR i 7 EN oznaka, 3 autora, 14 zapisa "rad u REA" (CPT).

Glavne sekcije (HR izbornik): O nama (tim, upravno vijeće, zaštita podataka), Usluge (ISGE, plan rasvjete, AP EnU, klimatsko potvrđivanje, SECAP, OJN, zelena urbana obnova), Projekti, Dokumentacija (stručni dokumenti, javna nabava, službeni dokumenti), Novosti, nZEB Ready, Kontakt. EN izbornik ima 4 stavke: Home, Our Team, News, Contact.

Uočeni problemi: testni ili ostatci stranica (home-copy, v-educa-2, 5685-2, probna, _istaknuto-test); nekonzistentni URL-ovi za zaštitu podataka i osnivače; 72 duplo uploadana PDF-a; EN verzija vrlo nepotpuna (većina od 49 HR stranica nema vidljiv EN par); izbornik "Dokumentacija" je bez vlastite stranice.

Ograničenja: izbornik je izveden iz HTML-a naslovnice jer REST menus nije dostupan. Parovi HR/EN nisu provjereni izravno. Slomljene poveznice nisu sustavno provjerene. Sekcije PDF-ova su utvrđene pretragom sadržaja, pa 54 zapisa nemaju sekciju.

## Činjenice (svaka s izvorom: URL ili putanja + datum)

- Sitemape: https://rea-sjever.hr/sitemap_index.xml, 17. 12. 2026.
- REST pages, posts, media (PDF), categories, pll/v1/languages: https://rea-sjever.hr/wp-json/wp/v2/, 17. 12. 2026.
- Izbornik: https://rea-sjever.hr/ i https://rea-sjever.hr/en/home/, 17. 12. 2026.

## Pretpostavke

- Jezik je određen po putanji `/en/`. Polylang polje `lang` nije izloženo kroz REST.

## Preporuke

- Prije migracije provjeriti slomljene poveznice i parove HR/EN.

## Subjektivne procjene

Nema.

## Neprovjereno

- Slomljene poveznice (nije sustavno provjereno).
- Točni parovi HR/EN stranica.

## Otvorena pitanja i blokade

- Nema blokada.

## Za sljedećeg agenta

- Datoteke `inventar.csv` i `dokumenti.csv` su separator `;`, a `;` u naslovima zamijenjen je zarezom.
- `dokumenti.csv` sadrži 335 redaka, uključujući duple uploade.
