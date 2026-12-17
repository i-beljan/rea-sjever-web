# Baseline postojeće stranice rea-sjever.hr (mjereno 17. 12. 2026.)

Agent: A5 (auditor). Sve brojke su **laboratorijske** (PageSpeed API nije dostupan, nema terenskih CrUX podataka). Ništa na stranici nije mijenjano; samo čitanje (GET/HEAD) i učitavanje u headless Chrome.

## 1. Metoda i alati

| Alat | Verzija / postavka | Napomena |
|---|---|---|
| Lighthouse | 13.9.0, mobilni profil (zadani simulirani throttling), 3 pokretanja po stranici, medijan | Chrome for Testing 158 headless, preko agent-proxyja. Lighthouse upozorava da je CPU stroja sporiji od očekivanog (2 jezgre), pa su **TBT, FCP, LCP i Speed Index vjerojatno pesimistični**. |
| axe-core | @axe-core/playwright, oznake wcag2a/aa, 21a/aa, 22aa, best-practice | Na 390 i 1440 px za svaku stranicu, nakon 2,5 s čekanja. Cookie banner nije zatvaran. |
| pa11y | WCAG2AA (HTML_CodeSniffer) | Samo `error` i `warning` brojke ispod; sirovi JSON u `raw/`. |
| W3C validacija | Nu Html Checker (vnu.jar) lokalno | Javni validator.w3.org vraćao je HTTP 429 (ograničenje kroz zajednički proxy), pa je korišten isti validator lokalno. HTML je dohvaćen GET-om (bez izvršavanja JS-a). |
| Meta/JSON-LD | cheerio nad dohvaćenim HTML-om | JSON-LD sintaksa provjerena `JSON.parse`; **formalna Schema.org validacija nije izvedena** (validator.schema.org preusmjerava i traži interaktivni unos), pa je provjera samo sintaksna i popis tipova. |
| Playwright | 390x844 (mobilni) i 1440x900, Chrome | Snimke, bočno pomicanje, ciljevi dodira, konzola, neuspjeli zahtjevi. |
| Provjera poveznica | HEAD/GET, 92 jedinstvene poveznice s 8 stranica | Nije potpuni crawl cijelog sitea (469 URL-ova u inventaru). |

Uzorak (8 stranica iz `ulazi/postojeca-stranica/inventar.csv`): naslovnica HR `/`, naslovnica EN `/en/home/`, usluga `objedinjena-javna-nabava-...`, SECAP, Kontakt, Novosti (popis), novija novost (`/vijesti/odrzana-zavrsna-konferencija-projekta-redesign/`, 11. 12. 2026.), Projekti.

**Vanjske domene i utjecaj na brojke.** Gotovo sve vanjske domene bile su dostupne (Google Tag Manager, Google Analytics, YouTube, fonts.gstatic, Cloudflare Insights). Neuspjeli zahtjevi: `www.chatbase.co/api/get-chatbot-styles/...` (HTTP 404 na svakoj stranici, to je i stvarna greška stranice, ne blokada), `challenges.cloudflare.com` i `brunhild.challenges.cloudflare.com` (Cloudflare Turnstile na Kontaktu: 401 odnosno tunel odbijen). Utjecaj: na Kontaktu je Turnstile djelomično blokiran, pa su Kontakt brojke (TBT, konzola) manje pouzdane; na ostalim stranicama utjecaj procjenjujem malim. Vanjski sadržaj (YouTube player 578 KB na naslovnici, GTM ~360 KB) ulazi u težinu stranice kao i kod stvarnog posjetitelja.

## 2. Lighthouse po stranici (medijan 3 pokretanja, laboratorijski)

| Stranica | Perf | A11y | BP | SEO | FCP s | LCP s | CLS | TBT ms | SI s | Težina KB | Zahtjeva |
|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| Naslovnica HR | 39 | 92 | 92 | 92 | 2,5 | **9,9** | 0 | **1474** | 7,2 | **4772** | 144 |
| Naslovnica EN | 52 | 92 | 96 | 92 | 2,5 | 5,5 | 0 | 1087 | 4,6 | 2004 | 89 |
| Usluga (OJN) | 67 | 92 | 96 | 100 | 2,5 | 2,8 | 0 | 973 | 5,1 | 2233 | 89 |
| SECAP | 63 | 96 | 96 | 100 | 2,5 | 3,2 | 0 | 1428 | 4,5 | 1751 | 88 |
| Kontakt | 57 | 96 | 96 | 92 | 2,4 | 3,6 | 0 | 1980 | 4,8 | 3178 | 99 |
| Novosti (popis) | 52 | 92 | 96 | 92 | 2,7 | 3,2 | **0,131** | 805 | 6,3 | 3659 | 104 |
| Novost | 58 | 96 | 96 | 92 | 2,5 | 3,0 | 0 | 1910 | 5,6 | 2276 | 99 |
| Projekti | 36 | 92 | 96 | 92 | 2,5 | **10,4** | **0,146** | 1888 | 4,9 | 2781 | 118 |

Pojedinačna LCP pokretanja (ms) u `raw/lighthouse-medijani.json`. Ciljevi rubrike: LCP ≤ 2,5 s, CLS ≤ 0,1, TBT ≤ 200 ms, naslovnica ≤ 1 MB. **Nijedna stranica ne zadovoljava LCP ni TBT; naslovnica je 4,7 MB (4,7x iznad granice); CLS prelazi 0,1 na Novostima i Projektima.** Glavni krivci težine na naslovnici: dva PNG-a novosti (535 KB i 454 KB, `-768x402.png`), YouTube player (578 KB), GTM/GA. Lighthouse još javlja: neoznačene dimenzije slika, nesažet JS/CSS, nekorišten JS, zastarjeli JS.

## 3. Meta, struktura i strukturirani podaci

| Stranica | HTTP | lang | title (znak.) | description (znak.) | canonical | hreflang | h1 | JSON-LD tipovi |
|---|--:|---|--:|--:|---|--:|--:|---|
| Naslovnica HR | 200 | hr | 43 | **nema** | da | 2 | **0** | WebPage, ImageObject, BreadcrumbList, WebSite, Organization |
| Naslovnica EN | 200 | en-GB | 9 ("REA North") | **nema** | da | 2 | **0** | WebPage, BreadcrumbList, WebSite, Organization |
| Usluga (OJN) | 200 | hr | 95 | 1001 | da | 0 | 1 | WebPage, ImageObject, BreadcrumbList, WebSite, Organization |
| SECAP | 200 | hr | 95 | 1001 | da | 0 | 1 | isto |
| Kontakt | 200 | hr | 40 | **nema** | da | 2 | **0** | WebPage, BreadcrumbList, WebSite, Organization |
| Novosti | 200 | hr | 40 | **nema** | da | 2 | **0** | isto |
| Novost | 200 | hr | 79 | **nema** | da | 0 | 1 | Article, WebPage, ImageObject, BreadcrumbList, WebSite, Organization, Person |
| Projekti | 200 | hr | 41 | **nema** | da | 0 | **0** | WebPage, BreadcrumbList, WebSite, Organization |

Dodatno: JSON-LD je sintaksno ispravan na svih 8 stranica. Nema tipova Service, FAQPage, GovernmentOrganization/LocalBusiness ni ContactPoint na stranici Kontakt. `robots.txt` dopušta sve osim `/wp-admin/` i blokira nekoliko SEO botova (Semrush, Ahrefs, MJ12, DotBot...); AI crawleri nisu blokirani (retci za GPTBot, ClaudeBot i dr. su zakomentirani). `sitemap_index.xml` radi (Yoast, lastmod 16. 12. 2026.); `sitemap.xml` i `wp-sitemap.xml` preusmjeravaju. Postoji `/llms.txt` (generirao Yoast 29.0, `text/plain`), što je eksperimentalna mjera bez dokazanog učinka. Opisi na stranicama usluga imaju 1001 znak (predugi, Google ih skraćuje, vjerojatno automatski izvučeni tekst). Hreflang postoji samo na parovima HR/EN (naslovnica, Kontakt, Novosti); EN verzija ima 4 stavke izbornika naspram oko 20 u HR (vidi `ulazi/postojeca-stranica/struktura.md`). Jedna 404 poveznica u novosti (`/cdn-cgi/l/email-protection`, artefakt Cloudflare zaštite e-pošte, vjerojatno bezopasno). Izjava o pristupačnosti: nije pronađena (probani uobičajeni URL-ovi vraćaju 404, inventar ne sadrži takvu stranicu).

## 4. Pristupačnost, valjanost, mobilno

| Stranica | axe 390 (crit/ser/mod/min) | axe 1440 | pa11y greške | W3C greške | Bočno pomicanje 390 | Ciljevi < 24 px (390) | Konz. greške+upozorenja |
|---|---|---|--:|--:|---|--:|--:|
| Naslovnica HR | 0/2/1/1 | 1/2/2/1 | 24 | 18 | ne | 8 | 5 |
| Naslovnica EN | 0/2/1/1 | 0/2/2/1 | 12 | 14 | ne | 2 | 2 |
| Usluga | 0/2/1/0 | 1/2/2/0 | 13 | 11 | ne | 5 | 2 |
| SECAP | 0/1/1/0 | 1/2/2/0 | 11 | 11 | **da** (610 > 390 px) | 5 | 2 |
| Kontakt | 0/1/1/0 | 1/2/2/0 | 17 | 12 | ne | 6 | 16 |
| Novosti | 0/3/1/1 | 1/3/2/1 | 50 | 23 | ne | 21 | 2 |
| Novost | 0/1/2/0 | 1/2/3/0 | 30 | 14 | ne | 4 | 2 |
| Projekti | 0/2/1/1 | 1/2/2/1 | 66 | 65 | ne | 5 | 2 |

Pravila axe po učestalosti (1440 px): `color-contrast` (serious, na svih 8 stranica, npr. oznake kategorija "News"), `link-name` (serious, poveznice na sličice novosti bez teksta), `aria-allowed-attr` (**critical**, `aria-expanded`/`aria-controls` na izborniku "Baza znanja" itd. bez `href`, na 7 stranica; na 390 px izbornik nije renderiran pa nema nalaza), `label-content-name-mismatch` (serious, "Read more about..." na popisu novosti), `heading-order`, `landmark-unique` (dva `nav` s istim imenom), `aria-allowed-role` (`role="listitem"` na `article`), `region`. pa11y: dominiraju G18/G145 (kontrast), H30.2 i H32.2 (poveznica bez teksta, obrazac bez gumba za slanje), F77 (duplicirani id-jevi). W3C: nevaljan `role` na `article`, `footer` unutar `footer`, `max-width:auto` i `align-items:space-between` u CSS-u, `style` u `body`, preskočeni nivoi naslova; **Projekti: 65 grešaka**.

Ručne provjere (Playwright, naslovnica HR, Usluga, Kontakt na 1440 px): tipkovnica dolazi do izbornika, podizbornika i sadržaja; fokus je vidljiv na svih 45 pritisnutih Tab koraka (outline/box-shadow); nema preskočne poveznice ("preskoči na sadržaj"); pretraga u zaglavlju je fokusirajući `DIV` (ne gumb); naslovnica, Kontakt i Novosti nemaju `h1`. Zoom 200 % (720 px) i 400 % (320 px): nema bočnog pomicanja na ispitane tri stranice. Kontrast: vidi axe nalaz. Cookie banner (Complianz) pri prvom posjetu na SECAP-u širi dokument na 610 px na 390 px (laboratorijski nalaz s prvim posjetom; moguće da pogađa stvarne posjetitelje). Ručna provjera nije izvedena za sve stranice nego za tri; ostalo je **neprovjereno**.

Konzola: svaka stranica ima grešku `404` za `chatbase.co/api/get-chatbot-styles/...` i `pageerror: Cannot read properties of undefined (reading 'theme')` (chatbot widget); Kontakt ima i Turnstile upozorenja; naslovnica ima upozorenje YouTube `postMessage` i `web-share` Permissions Policy. Funkcionalnost obrasca na Kontaktu **nije testirana** (nije slano ništa).

## 5. Nalazi po ozbiljnosti

| # | Ozbiljnost | Nalaz | Dokaz | Prijedlog za novu stranicu | Odgovorni |
|---|---|---|---|---|---|
| 1 | visoko | Naslovnica 4,7 MB, LCP 9,9 s, TBT 1,5 s (lab); Projekti LCP 10,4 s | `raw/lighthouse-home-hr-run*.json` | Optimizirane slike (WebP/AVIF, `srcset`, dimenzije), YouTube kao poster + učitavanje na klik, lazy-load ispod pregiba, minimalan JS | A4 (izrada) |
| 2 | visoko | Svih 8 stranica ne zadovoljava TBT ≤ 200 ms (805–1980 ms) | LH JSON | Bez teških page buildera/skripti trećih strana; odgoditi GTM/chatbot | A4 |
| 3 | visoko | Kritično axe kršenje `aria-allowed-attr` u izborniku (7 od 8 stranica) | `raw/axe-*-1440.json` | Izbornik s ispravnim ARIA obrascem (disclosure) | A4 |
| 4 | visoko | `h1` nedostaje na naslovnici HR/EN, Kontaktu, Novostima i Projektima | `raw/meta.json` | Točno jedan `h1` po stranici | A4, A3 |
| 5 | visoko | Meta description nema na 6 od 8 stranica; na uslugama 1001 znak | `raw/meta.json` | Jedinstven opis 120–155 znakova po stranici | A2, A4 |
| 6 | visoko | Nema izjave o pristupačnosti ni preskočne poveznice | probani URL-ovi, tabulatorski prolaz | Izjava o pristupačnosti (zakonska obveza za javna tijela, provjeriti primjenjivost), skip link | A2, A4 |
| 7 | srednje | Kontrast boja ne zadovoljava AA (axe + pa11y, sve stranice) | axe, pa11y JSON | Provjeriti par plava `#02528A` / zelena `#7FBE41` na bijeloj i tamnoj pozadini: zelena `#7FBE41` na bijeloj vjerojatno ne prolazi za običan tekst (**pretpostavka, izračunati u izradi**) | A3, A4 |
| 8 | srednje | W3C: 11–65 grešaka po stranici | `raw/w3c-*.json` | Semantički čisti predlošci | A4 |
| 9 | srednje | CLS 0,131 (Novosti) i 0,146 (Projekti) | LH | Fiksne dimenzije slika i kartica | A4 |
| 10 | srednje | Greške u konzoli na svim stranicama (chatbot widget 404, JS `theme`) | `raw/playwright.json` | Ukloniti ili ispravno integrirati widget | Naručitelj, A4 |
| 11 | srednje | Strukturirani podaci bez Service, FAQPage, ContactPoint, GovernmentOrganization/LocalBusiness | `raw/meta.json` | Dodati tipove gdje su sadržajno opravdani | A4, A2 |
| 12 | srednje | Bočno pomicanje na SECAP 390 px (cookie banner 610 px) | `raw/playwright.json` | Responzivan banner | A4 |
| 13 | srednje | Ciljevi dodira < 24 px: do 21 po stranici (Novosti) | `raw/playwright.json` | Min. 24 px (cilj 44 px) | A4 |
| 14 | nisko | EN naslov "REA North" (9 znakova), EN izbornik 4 stavke, hreflang samo na parovima | meta, struktura.md | Potpun EN sadržaj ili jasno označen djelomičan | A1, A2 |
| 15 | nisko | `sitemap.xml` preusmjerava (radi `sitemap_index.xml`); `llms.txt` postoji (eksperimentalno) | curl | Zadržati sitemap_index; llms.txt je neobvezan | A4 |

Kritičnih pogrešaka prema rubrici (nedostupan sadržaj tipkovnicom, curenje podataka, neispravan obrazac, slomljena navigacija na mobitelu): **nisu uočene** u provedenom uzorku; obrazac nije testiran.

## 6. Bodovanje referentne točke (samo kriteriji A5; prema sidrima rubrike)

| Kriterij | Max | Bodovi | Obrazloženje |
|---|--:|--:|---|
| SEO, GEO i AEO | 10 | 5 | Pozitivno: canonical, sitemap, robots, hreflang na dijelu stranica, Organization/WebSite/Article JSON-LD sintaksno valjan. Nedostaje: opis na 6/8, h1 na 4/8, Service/FAQPage, predugi opisi. Dalje od "1–2 nedostatka" (8 pts), pa 5. Formalna Schema validacija nije izvedena. GEO/AEO dijelom eksperimentalno. |
| Mobilno iskustvo | 5 | 3 | Bočno pomicanje samo na SECAP zbog bannera, manji ciljevi dodira na većini stranica; navigacija na mobitelu radi (snimke). |
| Pristupačnost | 5 | 1 | Critical axe na 7/8, 1–3 serious po stranici, nema izjave, nema skip linka. Pozitivno: fokus vidljiv, zoom 200/400 % bez pomicanja. |
| Performanse | 5 | 0 | LCP, TBT i težina naslovnice izvan granica, CLS izvan na 2 stranice. |
| Tehnička kvaliteta i funkcionalnost | 10 | 3 | Greške u konzoli na svih 8, 11–65 W3C grešaka po stranici; build nije primjenjiv; obrasci nisu testirani (neprovjereno, bez bodova za tu stavku). |
| **Zbroj** | 35 | **12** | = 34 %; prag za novu stranicu: svaki kriterij ≥ 80 %. |

Bodovi su subjektivna primjena sidara na izmjerene podatke.

## 7. Datoteke

`raw/`: `lighthouse-<stranica>-run1..3.json` (24), `lighthouse-medijani.json`, `axe-<stranica>-<390|1440>.json`, `pa11y-<stranica>.json`, `w3c-<stranica>.json`, `meta.json`, `playwright.json`, `tipkovnica-zoom.json`, `linkcheck.json`, `robots.txt`, `sitemap_index_head.xml`, `skripte/` (korištene skripte radi ponavljanja). `snimke/`: naslovnica HR i Usluga na 390 i 1440 px (vidljivi dio i cijela stranica).
