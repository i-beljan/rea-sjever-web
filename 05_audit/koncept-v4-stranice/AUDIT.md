# A5 kratka provjera, koncept v4 (28 stranica), 17. 12. 2026.
Metoda: lokalni http.server, Lighthouse 13 (laboratorijske brojke, simulirano; PageSpeed API nedostupan), vnu.jar --errors-only, cheerio, curl. Sirovi izlazi: `raw/`.
Napomena: noindex je namjeran; Lighthouse SEO 63 dolazi samo od is-crawlable (bez te stavke 100). Ne računa se kao greška.

## 1. Lighthouse (Perf / Pristup. / Najbolje prakse / SEO)
| Stranica | Mobilno | Desktop | LCP mob. | TBT mob. | CLS mob. |
|---|---|---|---|---|---|
| index | 89* / 100 / 100 / 63 | 100/100/100/63 | 2,0-2,7 s | 290-1670 ms | 0 |
| usluge | 99/100/100/63 | 100/100/100/63 | 1,7 s | 40 ms | 0,002 |
| objedinjena-javna-nabava... | 98/100/100/63 | 100/100/100/63 | 1,9 s | 40 ms | 0,001 |
| gradovi-i-opcine | 98/100/100/63 | 100/100/100/63 | 1,7 s | 110 ms | 0,001 |
*index mobilno: 3 pokretanja 67, 89, 90 (medijan 89). Prvo pokretanje je odstupanje (TBT 1,67 s), ostala dva TBT 290-330 ms.

## 2. W3C (vnu), samo greške: 261 poruka, 224 su lažno pozitivni CSS-ovi
- 224x: vnu CSS provjera ne poznaje `vector-effect` (6/str.), `paint-order` (2/str.); 28x `transition-behavior`. To su valjana moderna CSS svojstva, ne popravljati.
- Stvarne HTML greške: 9 (na 8 stranica), vidi nalaze.

## 3. SEO/GEO/AEO
- Naslovi: 28/28 jedinstveni, opisi 28/28 jedinstveni, točno 1 H1 svugdje, `lang=hr`, og:title svugdje.
- JSON-LD: svih 28 se parsira; tipovi: GovernmentOrganization (index), WebPage/Service/CollectionPage/ContactPage/AboutPage + BreadcrumbList; FAQPage na 7 usluga (SECAP, AP EnU, OJN, rasvjeta, ISGE, klimatsko, strategija ZUO; sve s neprazno mainEntity).
- Opisi 81-155 znakova (norma 120-160): kratki su novosti (81), geobuilding (108).
- Naslovi 16-71 znakova: većina 16-35 (preusko za SERP).
- Eksperimentalno (GEO/AEO): FAQPage i Q&A struktura pomažu strojnom čitanju, ali vidljivost u AI odgovorima se ne može jamčiti; Google je 2023. ograničio FAQ rich results na državne/zdravstvene stranice.

## 4. Vanjske poveznice (74 jedinstvene, 67 na rea-sjever.hr)
Sve 200, osim: `https://objedinjenanabava.hr` vraća 302 na `https://www.objedinjenanabava.hr/` (200). Nema 404/5xx.

## Popis grešaka
| # | Težina | Stranica | Nalaz | Prijedlog | Odgovoran |
|---|---|---|---|---|---|
| 1 | Visoko | kontakt, novosti, o-nama, tim, projekti + 9 projekt-*.html (14 str.) | `link rel=canonical` je relativan (npr. `kontakt.html`); u produkciji nevaljan/nejasan, nedosljedno s ostalih 14 koje imaju apsolutni `https://rea-sjever.hr/...` | Apsolutni kanonski `https://rea-sjever.hr/kontakt/` itd., usklađeno s og:url | Agent koda |
| 2 | Srednje | akcijski-plan-energetske-ucinkovitosti, SECAP, klimatsko-potvrdivanje, OJN, plan-rasvjete, ISGE | `aria-label` na `<p class="refs-count">` (vnu greška; ARIA se ignorira na p bez role) | Ukloniti aria-label ili dodati `role="text"`/vidljivi tekst; npr. `<span class="sr-only">na popisu</span>` | Agent koda |
| 3 | Srednje | akcijski-plan-energetske-ucinkovitosti, SECAP, plan-rasvjete (redak ~727) | `<span>` kao dijete `<ol>` (nevaljano) | Zamijeniti `<span class="ink">` unutar ol s `<li aria-hidden>` ili premjestiti izvan ol | Agent koda |
| 4 | Srednje | index (mobilno) | Nestabilan TBT: 1,67 s u 1 od 3 pokretanja (perf 67 prema 89-90), glavna nit ~1,1 s skripte | Razbiti inicijalizaciju scroll/karta skripte, odgoditi kartu (`map-data`) do ulaska u viewport | Agent koda |
| 5 | Nisko | 7 usluga s FAQPage vs. gradani, gradovi-i-opcine, javne-ustanove, poduzeca, usluge, kontakt | Vidljivi FAQ (9-11 pitanja, `<details>`) bez FAQPage JSON-LD | Dodati FAQPage (opcionalno, nizak učinak) | Agent SEO |
| 6 | Nisko | naslovi (npr. "Kontakt · REA Sjever", "Tim", "SECAP") | Naslovi 16-35 znakova, SECAP samo "SECAP"; slab opisni signal | Proširiti na 45-60 znakova, npr. "SECAP: akcijski plan energetski i klimatski održivog razvitka" | Agent sadržaja |
| 7 | Nisko | novosti (81 zn.), projekt-geobuilding (108 zn.) | Prekratki meta opisi | Proširiti na 120-155 znakova | Agent sadržaja |
| 8 | Nisko | objedinjenanabava.hr poveznica | 302 na www | Zamijeniti izravnim `https://www.objedinjenanabava.hr/` | Agent sadržaja |
Nije testirano (izvan opsega): ručna tipkovnica/zoom, hreflang (nema, a stranica je samo HR), slomljene unutarnje poveznice (A0 provjerio).
