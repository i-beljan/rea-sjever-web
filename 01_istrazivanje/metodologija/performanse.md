---
agent: A1
zadatak: K4 — performanse (Core Web Vitals, mjerenje)
faza: F1
status: gotovo
datum: 2026-12-17
model: sonnet
ulazi: [BRIEF_F1_val1.md (K4), PLAN.md § 4 i § 6]
izlazi: [metodologija/performanse.md, izvori-K4.csv]
---

## Sažetak

Core Web Vitals čine tri metrike s pragovima za 75. percentil posjeta, odvojeno za mobitel i desktop: LCP ≤ 2,5 s, INP ≤ 200 ms, CLS ≤ 0,1. INP je zamijenio FID. Terenski podaci (CrUX, RUM) odlučuju; Lighthouse je laboratorijski i ne mjeri INP (zamjenjuje ga TBT). Mali promet znači da CrUX možda neće imati podataka za rea-sjever.hr, pa treba vlastito mjerenje (RUM). Prema Web Almanacu 2025. samo 45 % WordPress stranica prolazi CWV na mobitelu, a Elementor je najčešći graditelj stranica, uz veći DOM i JS/CSS; izvor, međutim, navodi da je varijacija više posljedica konfiguracije nego jezgre. Google navodi da CWV nisu jedini niti jamstveni faktor rangiranja. Preporuka: proračun performansi u CI-ju, mjerenje na mobitelu, lokalni fontovi i slike, minimum skripti trećih strana.

## Činjenice (izvor + datum pristupa 2026-12-17)

- **Pragovi** (web.dev, ažurirano 31. 10. 2024.): LCP dobar ≤ 2,5 s; INP dobar ≤ 200 ms; CLS dobar ≤ 0,1; ocjena na 75. percentilu učitavanja stranice, odvojeno za mobitel i desktop; stranica prolazi ako sve tri zadovoljavaju (https://web.dev/articles/vitals).
- **INP** (web.dev, ažurirano 2. 9. 2025.): dobar ≤ 200 ms, treba poboljšanja do 500 ms, loš > 500 ms; uzima u obzir sve klikove, dodire i tipke (ne pomicanje ni lebdenje); zamjenjuje FID; preporučeni način mjerenja je terenski (RUM, CrUX), biblioteka `web-vitals` (`onINP`); u laboratoriju TBT kao približni pokazatelj (https://web.dev/articles/inp). Datum zamjene FID-a u dohvaćenom izvoru nije naveden (poznato iz općeg znanja: ožujak 2024.; [nije potvrđeno ovdje]).
- **Alati:** terenski: CrUX, PageSpeed Insights, izvještaj Core Web Vitals u Search Consoleu; laboratorijski: Lighthouse i Chrome DevTools; laboratorijski podaci nisu zamjena za terenske (web.dev, isto).
- **CrUX pokrivenost** (Chrome Developers): stranice i origini ispod nepoznatog praga posjeta uopće nisu u skupu; uključeni su samo korisnici Chromea (desktop i Android) s uključenim izvješćivanjem; Chrome na iOS-u i drugi Chromium preglednici ne doprinose (https://developer.chrome.com/docs/crux/methodology). **Posljedica: za mali promet moguće nema terenskih podataka.**
- **Google o page experienceu** (ažurirano 22. 9. 2026.): nema jedinstvenog signala; CWV su jedan ulaz; dobri rezultati ne jamče visok položaj (https://developers.google.com/search/docs/appearance/page-experience).
- **Web Almanac 2025 — Performance** (podaci srpanj 2025.): 48 % stranica na mobitelu i 56 % na desktopu ima dobar CWV; LCP dobar 62 % (mobitel) / 74 % (desktop); INP 77 % / 97 %; CLS 81 % / 72 %; medijan TBT na mobitelu porastao 58 % na 1.916 ms; LCP element je slika na 76 % mobilnih stranica; oko 16–17 % stranica odgođeno učitava (lazy-load) LCP sliku, što šteti; `fetchpriority="high"` na 17 %; preload ~2 % (https://almanac.httparchive.org/en/2025/performance).
- **Web Almanac 2025 — CMS:** WordPress 45 % prolaznosti CWV na mobitelu (godišnji rast ~4 %); WordPress LCP „dobar” 53 % (rečenica u izvoru dvosmislena); CLS ~84 %; izvor kaže da je varijacija „više posljedica konfiguracije nego jezgre”; ~60 % WordPress stranica koristi graditelja stranica; Elementor 43 % (mobitel) / 42 % (desktop) u 2025., pad s ~56 % u 2024.; graditelji često daju složeniji DOM i veće CSS/JS pakete (https://almanac.httparchive.org/en/2025/cms).
- **Postojeća stranica:** WordPress 7.2, Hello Elementor, Elementor Pro, Slider Revolution, Complianz, Site Kit, Turnstile, Post Carousel Slider (PLAN § 7). Stvarne terenske i laboratorijske vrijednosti **nisu izmjerene** u ovom zadatku (baseline: A5; PageSpeed API vraća 429 bez ključa, vidi PLAN § 6).

## Pretpostavke
1. Posjećenost rea-sjever.hr je mala do srednja i dio posjeta dolazi s iOS-a (nije u CrUX-u); stvarne brojke nepoznate (Search Console / analitika).
2. Većina korisnika iz javnih ustanova koristi desktop i uredska računala; građani i mobilni uređaji presudni za naslovnicu i vijesti [pretpostavka; provjeriti analitikom].

## Preporuke

**Ciljevi (prijedlog za rubriku A5/A6)**
- Terenski (p75): LCP ≤ 2,5 s, INP ≤ 200 ms, CLS ≤ 0,1 na mobitelu i desktopu, kad podaci postoje.
- Laboratorijski, mobilni profil Lighthouse (simulirani): rezultat performansi ≥ 90 i TBT, LCP, CLS u „zelenom” po predlošku; prag je prijedlog, ne zahtjev standarda; Lighthouse 13 (PLAN § 6).
- Proračun resursa (prijedlog, A4 potvrđuje): JS po stranici manji od ~150 KB sažet; CSS ~50 KB; hero slika ≤ 150 KB (AVIF/WebP, responzivno); bez pojedinačnog zahtjeva trećih strana prije privole. Brojke su orijentacijske i moraju se potvrditi mjerenjem na stvarnom predlošku.

**Mjerenje**
1. Lokalni Lighthouse po predlošku (naslovnica, usluga, projekt, vijest, članak, kontakt) — mobilni i desktop profil; više ponavljanja i medijan jer rezultati variraju (PLAN § 6: laboratorijski podaci).
2. `web-vitals` biblioteka (onLCP, onINP, onCLS) → lagani vlastiti prikupljač (bez osobnih podataka, bez kolačića; vidi pravni-okvir.md) → mjesečni pregled p75. Vrijedi i za iOS, koji CrUX ne vidi.
3. CrUX / PageSpeed Insights / Search Console samo ako ih ima; ne tretirati odsutnost podataka kao problem.
4. Lighthouse CI u pipelineu: build pada ako prekorači proračun.

**Tehničke mjere (neovisno o platformi)**
- Ne odgađati učitavanje (lazy-load) LCP slike; dati joj `fetchpriority="high"`; sve ostale slike lazy-load s unaprijed zadanim dimenzijama (CLS).
- Slike: AVIF/WebP, `srcset`, bez slikovnih klizača (Slider Revolution) na naslovnici; ako treba slider, minimalan i pristupačan.
- Fontovi: lokalni (self-hosted) WOFF2, podskup za latinicu + hrvatska slova (č, ć, đ, š, ž), `font-display: swap`, najviše 2–3 težine; **provjeriti licencu HK Grotesk** (brand font; licencu za web nisam provjerio) [PROVJERITI].
- JavaScript: manje je bolje; INP ovisi o glavnoj niti; izbjegavati velike biblioteke za jednostavne interakcije; trećestranske skripte (Site Kit, Turnstile, chat, ugrađeni videozapisi) učitavati tek kad su potrebne i uz privolu (Turnstile samo na stranicama s obrascem).
- Predmemorija (page cache) i CDN (Cloudflare već postoji, PLAN § 7); HTTP/2+; Brotli.
- Mape i videozapisi: „klikni za učitavanje” (performanse + privatnost).
- Platforma: Web Almanac pokazuje da konfiguracija presuđuje više od CMS-a; statički generirana stranica (Astro) ili strogo vođen WordPress oboje mogu proći; odluka je u tehničkom spikeu F1f. Podatak WebAIM-a (Astro stranice imaju manje grešaka pristupačnosti) i Almanac-a ne dokazuje da je Astro bolji; **ne koristiti kao argument bez vlastitog mjerenja**.

## Subjektivne procjene
- Najveći dobitak na postojećoj stranici vjerojatno daje uklanjanje slidera, teških graditeljskih predložaka i nepotrebnih skripti; to je procjena dok A5 ne izmjeri baseline.
- Za stranicu s relativno malo interaktivnosti INP vjerojatno neće biti problem ako se izbjegnu teški widgeti; LCP i CLS (slike, fontovi, banner kolačića) su vjerojatnije slaba točka.

## Neprovjereno
- Izmjerene vrijednosti rea-sjever.hr (lab i polje).
- Posjećenost, uređaji, udio iOS-a.
- Točan datum zamjene FID-a INP-om u izvoru; novi eksperimentalni pokazatelji.
- Licenca HK Grotesk za web fontove.
- Preporučeni brojčani proračuni resursa (prijedlozi bez izvora).

## Otvorena pitanja i blokade
1. Ima li naručitelj pristup analitici/Search Consoleu (promet, uređaji)?
2. Je li prihvatljiv vlastiti RUM prikupljač (bez osobnih podataka) uz banner kolačića?

## Za sljedećeg agenta
A4: proračun performansi i Lighthouse CI u prvom inkrementu; `web-vitals` RUM; usporedba WordPress i Astro i na mjerljivim kriterijima u spikeu. A5: baseline postojeće stranice (laboratorijski, 6 predložaka, 5 ponavljanja, mobilni i desktop).
