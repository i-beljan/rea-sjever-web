---
agent: A4
zadatak: tehnički spike platforme i prijedlog ADR-007
faza: F1 (1f), ulaz za K4
status: gotovo
datum: 2026-12-17
model: opus
ulazi: [00_projekt/PLAN.md, 00_projekt/ODLUKE.md, 00_projekt/HANDOFF_PREDLOZAK.md, 00_projekt/RIZICI_I_ULAZI.md, ulazi/postojeca-stranica/SAZETAK.md, ulazi/postojeca-stranica/struktura.md, 04_razvoj/docs/BRIEF_spike.md, ulazi/brand/logo-color.svg, https://rea-sjever.hr/wp-json/wp/v2/ (posts, pages)]
izlazi: [04_razvoj/docs/ADR-007-platforma-prijedlog.md, 04_razvoj/docs/SAZETAK-spike.md, 04_razvoj/spike/**]
---

# ADR-007 · Platforma i CMS · prijedlog

**Status:** predloženo, čeka odluku naručitelja na K4. Ništa se ne gradi prije odobrenja.

## Sažetak (≤ 300 riječi)

Isprobane su tri opcije, svaka na stvarnom sadržaju s rea-sjever.hr: A) WordPress s novom blok-temom bez Elementora, B) Astro i Sveltia CMS (Git), C) WordPress kao skriveni sadržajni sustav uz Astro. Sve tri su pokrenute u sandboxu, ali uređivanje kroz Sveltia CMS nije provjereno do kraja.

Dva podatka najviše utječu na odluku. Prvi: **287 od 353 objave (81 %) već je napisano u blok-uređivaču WordPressa**, a Elementor koristi samo 27 objava. Urednici već poznaju alat za vijesti. Drugi: **52 od 54 stranice napravljeno je u Elementoru**. Te stranice treba iznova složiti na bilo kojoj platformi, a ionako se pišu iznova prema novoj strategiji (F2).

**Preporuka: opcija A.** Postojeća WordPress instalacija dobiva novu temu na kopiji baze (staging). Uklanjaju se Elementor, Slider Revolution i ostali dodaci za prikaz. Objave, PDF-ovi, HR/EN parovi i URL-ovi ostaju na mjestu. Spike je potvrdio iste putanje (`/vijesti/<slug>/`, `/en/news/<slug>/`), pa preusmjeravanja nisu potrebna. Licence za Elementor Pro i Slider Revolution mogu se ukinuti nakon objave. Polylang ostaje u besplatnoj verziji.

**Opcija B** daje najbolju sigurnost, brzinu i trošak hostinga (0 € na besplatnoj razini). Zato je ozbiljna alternativa ako REA nema nikoga za redovita ažuriranja WordPressa. Cijena je veća ovisnost o developeru: obrasci, prijava urednika preko GitHuba i spremište za PDF-ove. Migracija je također teža.

**Opcija C se odbacuje.** Za mali tim znači dva sustava koja treba održavati, a prednosti nisu dovoljne.

Odluka ovisi o tri odgovora naručitelja: tko radi ažuriranja, kakav je ugovor o hostingu i trebaju li svi urednici GitHub račun.

## 1. Kontekst (činjenice)

| Činjenica | Izvor |
|---|---|
| Postojeća stranica: WordPress, PHP/8.4.28, iza Cloudflarea (`server: cloudflare`) | HTTP zaglavlja https://rea-sjever.hr/, 17. 12. 2026. |
| 353 objave: 287 blok-uređivač (Gutenberg), 27 Elementor, 39 klasični uređivač (2016–2021); od 2023. gotovo sve Gutenberg | `spike/_podaci/analiza-sadrzaja.json` (REST `/wp/v2/posts`, 17. 12. 2026.) |
| 54 stranice: 52 Elementor, 2 prazne | isto, REST `/wp/v2/pages` |
| REST ne izlaže Polylang jezik ni prijevodne parove (ni na postojećoj stranici, ni u besplatnom Polylangu lokalno) | REST odgovori, 17. 12. 2026.; Polylang: „The feature is available only in Polylang Pro” (https://polylang.pro/doc/rest-api/, pristup 17. 12. 2026.) |
| Svih 5 uzorkovanih objava ima istaknutu sliku bez alternativnog teksta; slike u tekstu imaju `alt=""` | `spike/_podaci/objave-5.json`, izlaz `A-wordpress/uvoz.php` |
| Postojeća objava (mobilno, dekodirano): 33 skripte ≈ 2,6 MB JS, 36 CSS ≈ 757 kB, 14 fontova ≈ 633 kB | `spike/alati/tezina.mjs`, 17. 12. 2026. (laboratorijski, indikativno; službeni baseline radi A5) |
| Stranica /javna-nabava/ navodi planove nabave 2014.–2025. i registar ugovora samo za 2021. | `spike/_podaci/javna-nabava.json`, 17. 12. 2026. `[PROVJERITI]` s naručiteljem jesu li noviji dokumenti objavljeni drugdje |

## 2. Što je isprobano u sandboxu

| Opcija | Što je napravljeno | Radilo | Nije radilo / ograničenje |
|---|---|---|---|
| **A** WordPress blok-tema | WordPress 7.2 + SQLite (bez MySQL-a), Polylang 3.9.3, tema `rea-sjever` (theme.json: boje i Hanken Grotesk lokalno), tipovi `projekt` i `dokument` + taksonomija vrste, ograničenje blokova, JSON-LD, uvoz 5 objava sa slikama, HR/EN par, hrvatsko sučelje | Postavljanje ispočetka za ~11 s (`postavi.sh`), bez grešaka u `debug.log`; iste URL putanje kao danas; hreflang HR/EN; urednica vidi 14 od 117 blokova; predložak projekta zaključan; 0 grešaka u konzoli | WP-CLI se nije mogao preuzeti u ovom okruženju → instalacija preko WordPressovog API-ja u PHP skriptama. `php -S` je jednonitni → `PHP_CLI_SERVER_WORKERS=4`. Polylang u CLI-ju ne primjenjuje svoje URL filtere → pravila se regeneriraju pri prvom zahtjevu. Uvoz iz REST-a daje gotov HTML (ne izvorne blokove; za njih treba prijava ili WXR) |
| **B** Astro + Sveltia | Astro 7.5.2, kolekcije `novosti` (HR/EN, slike uz tekst) i `dokumenti` (YAML), uvoz 5 objava (turndown) i **27 zapisa javne nabave**, hreflang, sitemap, JSON-LD, Sveltia CMS 5.10 posluživan s vlastite domene | Build 8 stranica za ~4 s; 0 kB JavaScripta na stranicama; naslovne slike 0,6–2,4 MB → WebP 15–444 kB; shema je pri buildu zaustavila predugi sažetak (dobra zaštita); CMS se učitava i prihvaća konfiguraciju | **Uređivanje kroz CMS nije provjereno do kraja.** Za to treba GitHub OAuth (posrednik na Cloudflare Workers) ili lokalni repozitorij u pravom pregledniku. Slike u tekstu i dalje se učitavaju s rea-sjever.hr, a u HTML-u su ostali dijelovi `<figure>`. Integracija za sitemap ne povezuje HR i EN inačice s različitim slugovima. Predlošci projekta s GitHuba nisu dostupni (github.com 400), pa je projekt složen ručno |
| **C** Headless | Astro učitava objave iz lokalnog WP-a (A) preko REST-a | Build 6 stranica | Polylang besplatni ne daje jezik u REST-u → dodano 10 redaka koda (`rea-sadrzaj.php`, polja `jezik`, `prijevodi`); `?lang=` filter ne radi bez Pro |

Težina iste objave (mobilni prikaz, lokalno i nekomprimirano, služi samo za usporedbu): A ima HTML 62 kB, JS 48 kB i fontove 53 kB. B ima HTML 10 kB, CSS 5 kB, JS 0 kB i fontove 53 kB. Snimke zaslona su u `spike/snimke/`.

## 3. Usporedba

Ocjene 1–5 su **subjektivna procjena** A4 na temelju spikea; težine su prijedlog i može ih mijenjati naručitelj.

| Kriterij (težina) | A WordPress blok-tema | B Astro + Git CMS | C Headless WP + Astro |
|---|---|---|---|
| Uređivanje za netehničko osoblje (20) | **4** Isti uređivač kao za 81 % današnjih objava. Medijska biblioteka, zakazivanje, revizije i uloge rade bez dodatnog razvoja. Rizik: Site Editor treba sakriti od urednika | **3** Jednostavni obrasci. Promjena je vidljiva 1–3 min nakon builda `[PRETPOSTAVKA]`. Svaki urednik treba GitHub račun ili posebnu uslugu za prijavu | **3** Uređivač je WP, ali pregled ne izgleda kao javna stranica. Objava se vidi tek nakon builda |
| Ovisnost o developeru (15) | **4** Za WordPress se lako nađe izvođač `[PRETPOSTAVKA]`. Tema je mala i bez builda | **2** Za promjene predložaka, Git, build, obrasce i OAuth treba developer | **1** Treba znati oba sustava |
| Sigurnost i održavanje (15) | **3** PHP i dodaci traže redovita ažuriranja. Površina napada je mala: 2–4 dodatka umjesto današnjih ~10, XML-RPC i javni popis korisnika su isključeni | **5** Javna stranica nema poslužiteljskog koda. Ovisnosti se ažuriraju samo pri buildu | **2** WP i dalje treba održavati, a dolazi i drugi sustav |
| Migracija (10) | **5** Rad na kopiji postojeće baze. 353 objave, 335 PDF-ova, HR/EN parovi i URL-ovi ostaju (provjereno na 5 URL-ova). Iznova se slaže 52 Elementor stranice | **3** Uvoz radi, ali treba riješiti: slike iz teksta, alternativni tekst, ostatke HTML-a, HR/EN parove (nema ih u REST-u, treba administratorski izvoz) i 263 PDF-a u Git ili posebno spremište | **4** Sadržaj ostaje u WP-u; novi je samo prikaz |
| Dokumenti i javna nabava (10) | **4** Tip `dokument`, vrsta, godina, datum i PDF iz medijske biblioteke (provjereno) | **4** Strukturirani zapis (provjereno na 27). PDF-ovi u Gitu povećavaju repozitorij; ograničenje je 25 MiB po datoteci na Cloudflare Pages | **4** kao A |
| Trošak (10) | **3** PHP hosting (postojeći ugovor `[PROVJERITI]`). Licence: Polylang besplatni, Elementor Pro i Slider Revolution se ukidaju | **5** Cloudflare Pages i Workers na besplatnoj razini, GitHub Free | **2** Oba hostinga |
| Performanse (5) | **4** Bez jQueryja i Elementora; 48 kB JS (navigacija) | **5** 0 kB JS, slike se optimiziraju automatski | **5** kao B |
| Višejezičnost (5) | **4** Polylang: HR bez prefiksa, EN pod `/en/`, par se povezuje u uređivaču, hreflang (provjereno) | **4** Mapa po jeziku, ključ prijevoda, hreflang (provjereno); za sitemap treba malo koda | **3** Jezik u REST-u traži vlastiti kod ili Pro |
| Obrasci i GDPR (5) | **4** Obrada na vlastitom poslužitelju, bez treće strane; privola i zapis u bazu | **2** Treba serverless funkcija (Workers, 100 000 zahtjeva dnevno besplatno) ili vanjska usluga | **2** kao B |
| Spremnost za chatbot i kalkulatore (5) | **4** Kalkulator kao JS modul u vlastitom bloku. Chatbot može indeksirati sadržaj kroz REST | **5** JS „otoci”; sadržaj u Markdownu izravno je pogodan za indeks chatbota | **4** |
| Pristupačnost (bez težine) | Jednako: ovisi o temi i disciplini urednika. U obje opcije provjereno: semantički HTML, poveznica za preskakanje, fokus. Zelena #7FBE41 na bijelom ima kontrast **2,25:1**, pa nije prikladna za tekst (A3) | | |
| **Ukupno (od 100)** | **77** | **73** | **55** |

**Osjetljivost:** ako se težina sigurnosti i održavanja udvostruči na 30 (npr. nitko ne radi ažuriranja), B prestiže A (76,5 : 74,8, normirano na 100). Odluka zato ponajprije ovisi o tome **tko će održavati WordPress**.

## 4. Troškovi (samo s izvorom)

| Stavka | Iznos | Izvor (pristup 17. 12. 2026.) |
|---|---|---|
| Elementor (Pro razina), 1 godina | Essential 60 USD/1 stranica; Advanced 108 USD/3; Expert 204 USD/25 | https://elementor.com/pricing.md · koji plan REA plaća: `[PROVJERITI]` |
| Slider Revolution | Starter 39 €/god., 1 stranica (bez PDV-a) | https://account.sliderrevolution.com/portal/pricing/ · plan REA: `[PROVJERITI]` |
| Polylang Pro (nije potreban u A ni C) | 99 €/god., 1 stranica | https://polylang.pro/pricing/polylang-pro/ |
| Cloudflare Pages, besplatno | 500 buildova/mj., 20 000 datoteka, 25 MiB po datoteci | https://developers.cloudflare.com/pages/platform/limits/ |
| Cloudflare Workers, besplatno / plaćeno | 100 000 zahtjeva dnevno / najmanje 5 USD mjesečno | https://developers.cloudflare.com/workers/platform/pricing/ |
| GitHub Free | neograničeno privatnih repozitorija i suradnika; 2 000 min Actions/mj. | https://docs.github.com/en/get-started/learning-about-github/githubs-plans |
| PHP hosting za A | `[PROVJERITI]` postojeći ugovor (U5) | — |
| Sveltia CMS, Astro, WordPress, Polylang | 0 € (otvoreni kod) | licence u paketima (MIT / GPL) |

## 5. Preporuka (A) i tehničke postavke

1. Napraviti **staging kopiju** postojeće baze i datoteka. Za to treba administratorski pristup ili pristup hostingu (U5).
2. Instalirati novu blok-temu iz ovog spikea, razvijenu prema design systemu A3. Isključiti Elementor, Elementor Pro, Slider Revolution, Post Carousel Slider i pojo-accessibility. Za posljednji treba provjeriti s A5 je li i dalje potreban kad tema sama zadovoljava WCAG.
3. Zadržati najviše 4 dodatka: Polylang (besplatni), SEO dodatak (Yoast već ima meta-podatke za 353 objave; odluka s A2), zaštitu obrazaca (Cloudflare Turnstile ili skriveno polje) i po potrebi pristanak na kolačiće. Ako analitika bude bez kolačića, Complianz možda nije potreban (`[PROVJERITI]`).
4. Vlastiti kod drži se samo u temi i jednom mu-pluginu u Gitu: tipovi sadržaja, Schema.org, ograničenja uređivača i REST polja za budući chatbot.
5. Postavke: `DISALLOW_FILE_EDIT`, automatska sigurnosna ažuriranja, dnevne sigurnosne kopije, isključen XML-RPC, zatvoren `/wp/v2/users`, 2FA za administratore i PHP ≥ 8.3.
6. Urednici: uloga *Urednik* sa 14 dopuštenih blokova i zaključanim predlošcima za projekt i dokument. Site Editor koristi samo administrator.
7. Kalkulatori se rade kao samostalni JS moduli (Web Components) s vlastitim blokom, pa se mogu prenijeti i na B ako se platforma kasnije promijeni.

## 6. Rizici

| Rizik | Opcija | Mjera |
|---|---|---|
| Ažuriranja se ne rade redovito → sigurnosni propust | A, C | Imenovati osobu ili ugovor održavanja (K4); automatska ažuriranja; malo dodataka |
| Urednici razbiju dizajn ili hijerarhiju naslova | A | Ograničeni blokovi, zaključani predlošci i uzorci, kratka obuka |
| 52 Elementor stranice treba iznova složiti | A, B, C | Ionako se pišu iznova prema strategiji F2 (A2); stari URL-ovi → 301 |
| Ostaci Elementora i klasičnog uređivača u 66 starih objava | A | Prikazuju se kao HTML; po potrebi čišćenje skriptom ili prihvaćanje za arhivu |
| GitHub računi i OAuth za urednike; PDF-ovi u Gitu | B | Sveltia Authenticator na Workers ili Sveltia CMS Additions; PDF-ovi u objektnom spremištu (R2) uz dodatni razvoj |
| Obrasci ovise o serverless funkciji | B, C | Cloudflare Worker sa zapisom i e-mailom; developer održava |
| Nedostaje alternativni tekst slika (sadržajni dug) | sve | A2/urednici: popis slika bez alt teksta prije objave |
| Spike koristi SQLite; produkcija koristi MySQL/MariaDB | A | Na stagingu testirati s istom bazom kao na hostingu |

## 7. Pitanja za naručitelja (K4)

1. **Tko će održavati WordPress** (mjesečna ažuriranja, kopije)? Netko iz REA-e, vanjski ugovor ili nitko? O tome najviše ovisi izbor između A i B.
2. **Hosting (U5):** tko je pružatelj, kakav je ugovor i trošak, ima li staging i sigurnosne kopije? Možemo li dobiti kopiju baze i `wp-content` za staging?
3. **Licence:** koji plan Elementor Pro i Slider Revolution REA plaća i kad ističu? Pitanje je zbog ušteda nakon objave.
4. **Urednici (U4):** koliko ih je i koriste li danas WordPress samostalno? Je li prihvatljivo da svaki urednik ima GitHub račun (samo za B)?
5. **Obrasci (U10):** kamo idu upiti (e-mail, CRM)?

## Neprovjereno

- Uređivanje kroz Sveltia CMS (prijava, spremanje, objava) i trajanje builda na Cloudflare Pages.
- Rad opcije A na MySQL-u i na postojećem hostingu; ponašanje stvarne baze s Elementorom nakon isključivanja dodatka.
- Postojanje novijih planova nabave i registara ugovora izvan stranice /javna-nabava/.

## Za sljedećeg agenta

- A3: paleta u `spike/A-wordpress/tema/rea-sjever/theme.json` je privremena. Zelenu za tekst (#3D6B17, 6,34:1) treba potvrditi.
- A5: za službeni baseline koristiti `spike/alati/tezina.mjs` samo kao orijentaciju; mjeriti Lighthouseom.
- A2: Schema tip organizacije (`Organization` ili `GovernmentOrganization`) je `[PROVJERITI]`.
