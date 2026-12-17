# Rubrika evaluacije (sidra i dokazi)

Prag: ukupno ≥ 90/100, svaki kriterij ≥ 80 % svojih bodova, nula kritičnih pogrešaka. Neprovjereno = 0 bodova.

| Kriterij | Max | Puni bodovi kad | 80 % kad | Dokaz |
|---|---:|---|---|---|
| Korisnost za ciljne skupine | 20 | Svih 8 scenarija A6 riješeno u ≤ 3 klika / ≤ 60 s, bez slijepih ulica | 7 od 8 | A6 zapis scenarija; test s korisnicima (U11) |
| Korisničko iskustvo i navigacija | 15 | Svaka usluga dostupna iz izbornika i s naslovnice; pretraga radi; CTA jasan na svakoj stranici usluge | jedna manja prepreka | Mapa klikova, snimke, A6 |
| Kvaliteta i struktura sadržaja | 15 | Svaka usluga: za koga, što dobiva, kako teče, rok/trošak ako javan, kontakt; nula `[PROVJERITI]` | ≤ 2 nedostatka | Kontrolna lista A2, provjera djelatnika |
| Vizualni identitet i originalnost | 10 | Dosljedno brandu; ne podsjeća na predložak; A6 prepoznaje identitet bez loga | manja odstupanja | A6, usporedba s benchmarkom |
| Tehnička kvaliteta i funkcionalnost | 10 | Build bez pogrešaka; nula grešaka u konzoli; obrasci rade s validacijom; HTML valjan | ≤ 2 manje greške | Playwright, W3C validator |
| SEO, GEO i AEO | 10 | Jedinstveni naslovi i opisi; Schema (Organization, GovernmentOrganization ili LocalBusiness, Service, Article, FAQPage gdje ima smisla) valjana; sitemap, robots, kanonski URL-ovi, hreflang; jasni odgovori na ključna pitanja | 1–2 nedostatka | Schema validator, crawl, A5 |
| Mobilno iskustvo | 5 | Nema bočnog pomicanja na 360–430 px; ciljevi dodira ≥ 24 px; sve putanje rade na mobitelu | jedna manja greška | Playwright snimke, A6 mobilni scenarij |
| Pristupačnost | 5 | axe: 0 critical/serious; tipkovnica i fokus na svim putanjama; kontrast AA; zoom 200 %; izjava o pristupačnosti | 0 critical, ≤ 2 serious s planom | axe, pa11y, ručna lista |
| Performanse | 5 | Lighthouse mobilno (medijan 3): LCP ≤ 2,5 s, CLS ≤ 0,1, TBT ≤ 200 ms, naslovnica ≤ 1 MB | jedan pokazatelj blizu granice | Lighthouse JSON |
| Održavanje i skalabilnost | 5 | Djelatnik bez pomoći objavi vijest, doda projekt i uredi uslugu u ≤ 10 min po zadatku; upute postoje | jedan zadatak uz pomoć | Test s urednikom (U11), upute |

Kritične pogreške (automatski neprihvaćanje): nedostupan sadržaj tipkovnicom, curenje osobnih podataka, neispravan obrazac, slomljena navigacija na mobitelu, izmišljena činjenica o agenciji.
