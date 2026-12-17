# Audit koncepta v2 · naslovnica REA Sjever · 17. 12. 2026.

Predmet: `08_koncept-scrolltide/krug-1/index-v2.html` (213 853 B, 98 515 B gzip). Posluženo lokalno (python http.server, bez kompresije i HTTP/2), pa su sve brojke **laboratorijske**; Lighthouse 13.9.0 (simulirano throttlanje), Chrome headless, 2 jezgre. Sirovi izlazi i skripte: `raw/`. Kod nije mijenjan.

## 1. Lighthouse (3 pokretanja, medijan)

| Profil | Perf | A11y | Best pr. | SEO | FCP | LCP | TBT | CLS | SI | Bajtovi |
|---|---|---|---|---|---|---|---|---|---|---|
| Mobilni | 94 (93/94/94) | 100 | 96 | 100 | 2,52 s | 2,52 s | 3 ms | 0 | 2,52 s | 220 KB |
| Desktop | 100 | 100 | 96 | 100 | 0,63 s | 0,65 s | 0 ms | 0,017 | 0,63 s | 220 KB |

- Mobilni FCP/LCP kasni zbog render-blocking `lenis.css` i `lenis.min.js` s unpkg.com (Lighthouse: procijenjena ušteda 440 ms; lanac HTML -> unpkg).
- Best practices 96: jedina zamjerka je 404 za `/favicon.ico` (nema `<link rel=icon>`).
- Desktop CLS 0,017 (dobro, < 0,1). Nema nijednog slikovnog zahtjeva; fontovi su inline base64 (2 woff2, ~54 KB).
- Informativno: 78 % CSS-a neiskorišteno na prvom prikazu (normalno za jednu stranicu), 4 KB neminificiranog inline JS-a.

## 2. Pristupačnost

axe-core 4.14 (wcag2a/aa, 21, 22aa, best-practice) na 1440 i 390 px u 4 stanja (vrh, 40 % `#mreza`, 40 % `#ojn`, dno); pa11y (WCAG2AA, HTML_CodeSniffer) isto 1440/390 x 3 stanja.

| Nalaz | Alat | Stanja |
|---|---|---|
| color-contrast 3,62:1 (`.eyebrow` zelena #7FBE41 na plavoj #02528A, 11,5 px) "Kontakt" | axe + pa11y | dno, oba viewporta |
| isti kontrast "Iz prakse · središnja Podravina" (tamna sekcija SECAP) | pa11y | sva stanja |
| page-has-heading-one | axe | 40 % `#ojn` i dno, oba viewporta |
| Sve ostalo | | 0 kršenja |

Ručno/Playwright: Tab prolazi 63 fokusabilna elementa, redoslijed logičan (skip link, navigacija, hero, ...), 0 elemenata izvan prikaza u prvih 70 tabova, svaki ima vidljiv fokus (3 px zelena kontura); zoom 200 % (720 px) i reflow 320 px bez vodoravnog pomicanja; scrollWidth = clientWidth na 1440 i 390 u svim stanjima. Struktura naslova: jedan H1, H2 > H3 bez preskakanja; H2 panela u pinned sekciji je `aria-hidden`, a ima sr-only ekvivalent. Landmarks: header, main, footer, nav "Podnožje", skip link.

## 3. HTML i poveznice

- W3C Nu: **0 HTML pogrešaka**; 6 info (trailing slash na void elementima). 7 "CSS pogrešaka" su `vector-effect` i `paint-order` (SVG svojstva koja validator ne poznaje; lažno pozitivno).
- Duplikata id-eva nema; svih 10 unutarnjih sidara postoji.
- 29 vanjskih URL-ova: 26 prema rea-sjever.hr (i vireas.rea-sjever.hr) dohvaćeno curlom: svi 200; jedini 301 je `/en/` -> `/en/home/` (nisko: linkati izravno na `/en/home/`). Ostale domene (samo popis, nedohvaćeno): unpkg.com (lenis), objedinjenanabava.hr, pitai.opcinalegrad.hr, solarnamapa.hr. Plus mailto info@ i nikola.terzic@, 2 tel:.
- Sirovo: `raw/links-rea-sjever.txt`, `raw/vnu.json`.

## 4. Performanse skrolanja (Playwright, programatski skrol 7 s kroz cijelu sekciju, rAF intervali)

| Viewport | CPU | Sekcija | Prosj. ms | p95 ms | p99 ms | max ms | okvira >33 ms | dugi zadatak |
|---|---|---|---|---|---|---|---|---|
| 1440 | 1x | mreza | 16,67 | 16,7 | 16,8 | 16,8 | 0 | 0 |
| 1440 | 1x | ojn | 16,67 | 16,8 | 16,8 | 16,8 | 0 | 0 |
| 1440 | 4x | mreza | 19,66 | **33,4** | 50,0 | 83,3 | 12/356 | 1 (83 ms) |
| 1440 | 4x | ojn | 17,63 | 33,3 | 33,4 | 50,1 | 4/397 | 0 |
| 390 | 1x | mreza | 16,67 | 16,8 | 16,8 | 16,8 | 0 | 0 |
| 390 | 1x | ojn | 16,67 | 16,7 | 16,8 | 16,8 | 0 | 0 |
| 390 | 4x | mreza | 17,03 | 16,8 | 33,3 | 50,0 | 1/411 | 1 (56 ms) |
| 390 | 4x | ojn | 17,28 | 16,8 | 33,4 | 33,5 | 1/405 | 0 |

Ograda: headless s programskim skrolom, bez GPU-a i bez prave mobilne dodirne inercije; throttling 4x je simulacija. Najslabije mjesto je karta na desktopu pod 4x (p95 = 2 okvira). Na pravom srednjem Androidu treba ponoviti.

## 5. SEO osnova

| Stavka | Stanje |
|---|---|
| lang | `hr` (OK) |
| title | 65 znakova, OK |
| meta description | **202 znaka** (SERP skraćuje ~155-160) |
| H1 | 1, "Stručni partner općina i gradova za energiju i klimu." |
| canonical, og:*, twitter:*, favicon, hreflang | **nema** |
| JSON-LD | **nema** |
| robots meta | nema (Lighthouse is-crawlable OK) |

Napomena (eksperimentalno, bez jamstva vidljivosti u AI odgovorima): strukturirani podaci su dokazano korisni za razumijevanje entiteta u tražilicama; učinak na AI sažetke nije dokazan.

## 6. Nalazi po ozbiljnosti

**Kritično:** nema.

**Visoko**
1. **Nevidljive oznake koraka OJN-a (vizualni, axe ih ne vidi).** `.o-node.on text{fill:#fff}` (redak 179) pogađa i `<text class="o-label">` unutar iste grupe, pa su oznake aktivnog koraka ("Ovlaštenje", "Analiza potrošnje") bijele na papirnoj pozadini, kontrast oko 1,1:1, na 1440 i 390 (snimke `raw/snimke/1440-ojn-40.png`, `390-ojn-40.png`). Zelena točka "rider" još prekriva broj 2. Popravak: `.o-node.on > text:not(.o-label){fill:#fff}` i `.o-label{fill:var(--text)}`; pomaknuti rider iza broja. Odgovoran: Agent 3 (OJN/frontend).

**Srednje**
2. **Kontrast eyebrow 3,62:1** (zelena #7FBE41 na plavoj #02528A, 11,5 px; WCAG 1.4.3). Popravak: na plavoj pozadini rabiti #fff/#EEF2F5 ili zelenu posvijetliti (na #02528A treba svijetlija od #7FBE41, npr. #A8D77A daje oko 5:1) ili povećati na >=18,66 px bold. Odgovoran: dizajn/frontend.
3. **Nema H1 u pristupnom stablu nakon skrolanja:** hero dobiva `visibility:hidden` pri out>0,99 (redak 854), pa H1 nestaje za čitače zaslona i axe (page-has-heading-one). Popravak: ukloniti `visibility` s H1 (sakriti samo vizualno opacityjem) ili staviti sr-only H1 izvan hero bloka. Odgovoran: frontend.
4. **Reduced motion ne gasi scroll-jacking:** s `prefers-reduced-motion` samo se isključuje Lenis; pinned sekcije ostaju visoke (4140 i 3420 px pri 900 px visine) i sadržaj korak-po-korak ovisi o skrolu. Popravak: u reduced motion prikazati statični raspored (karta završno stanje, svih 5 koraka OJN-a kao lista). Odgovoran: frontend.
5. **Sadržaj OJN-a dostupan samo po jedan korak** (`aria-live`, SVG `aria-hidden`): čitač zaslona čuje samo trenutni korak i živu regiju koja se oglašava tijekom skrola. Popravak: sr-only `<ol>` sa svih 5 koraka, `aria-live` ukloniti. Odgovoran: frontend.
6. **SEO/dijeljenje:** nema canonical, og:title/description/image/url, favicon (404, vidljivo i u Lighthouseu), JSON-LD. Popravak: dodati navedeno (predložak dolje). Odgovoran: Agent SEO/frontend, uz potvrdu činjenica od naručitelja.
7. **Vanjska ovisnost unpkg (render-blocking CSS+JS):** +440 ms mobilnom FCP/LCP, a pad CDN-a gasi Lenis (stranica se degradira na nativni skrol). Popravak: ugraditi lenis (~5 KB) inline/self-host, s `defer`; lenis.css (759 B) inline. Odgovoran: frontend.

**Nisko**
8. Meta description 202 znaka: skratiti na <=155 (npr. "Javna neprofitna agencija gradova Koprivnice, Varaždina i Virovitice: nabava struje i plina, ISGE, planski dokumenti, klimatsko potvrđivanje.").
9. `/en/` poveznica daje 301 na `/en/home/`: ažurirati href.
10. Karta KKŽ na 390 px: oznake gradova ~5-6 px, praktički nečitljive (vizualni dojam; dekorativno uz sr-only popis).
11. Footer poveznice 21 px visoke (<24 px), prolaze samo kroz iznimku razmaka (WCAG 2.5.8): povećati padding.
12. Skrol karte na desktopu pod CPU 4x: p95 33 ms i jedan dugi zadatak 83 ms; razmotriti `will-change`, manje ažuriranja DOM-a po okviru; provjeriti na stvarnom uređaju.
13. 6 info poruka vnu-a (`/>` na void elementima) i 7 CSS lažnih pozitiva; bez posljedica.

## 7. Predložak JSON-LD (minimalno; činjenice potvrditi s naručiteljem)

```json
{"@context":"https://schema.org","@type":"GovernmentOrganization","name":"Regionalna energetska agencija Sjever","alternateName":"REA Sjever","url":"https://rea-sjever.hr/","logo":"https://rea-sjever.hr/<putanja-logotipa>","email":"info@rea-sjever.hr","telephone":"+38548289245","address":{"@type":"PostalAddress","streetAddress":"Trg dr. Žarka Dolinara 1","postalCode":"48000","addressLocality":"Koprivnica","addressCountry":"HR"},"areaServed":"HR","sameAs":[]}
```
Napomene: `GovernmentOrganization` je kompatibilan s tipom ustanove (alternativa `Organization`); drugi ured u Varaždinu dodati kao `location`; `sameAs` popuniti samo stvarnim profilima. Validirati u Schema.org validatoru nakon dodavanja (nije moguće izvršiti prije nego JSON-LD postoji).

## 8. Ocjena (sidra rubrike nisu ponovno učitana; procjena prema nalazima, 0-10)

| Kriterij | Bod | Obrazloženje |
|---|---|---|
| SEO/GEO/AEO | 6 | osnova (lang, title, H1, strukturirani naslovi) dobra; nema canonical, og, JSON-LD, favicon |
| Pristupačnost | 7 | axe/Lighthouse čisti, tipkovnica i zoom OK; ali kontrast 3,62, nevidljive oznake OJN-a, H1 nestaje, reduced motion |
| Performanse | 8 | mobilni lab 94, desktop 100, CLS ~0; render-blocking CDN, 4x CPU p95 33 ms |
| Mobilno | 8 | bez vodoravnog skrola, reflow 320 OK; sitne oznake karte, OJN oznake nevidljive |
| Tehnička kvaliteta | 8 | 0 HTML pogrešaka, sve poveznice 200; vanjski CDN, nema favicona |

Neprovjereno: stvarni uređaji, kompresija i HTTP/2 produkcije, čitači zaslona (NVDA/VoiceOver), Schema.org validacija (JSON-LD ne postoji), crawl cijele stranice (samo naslovnica).
