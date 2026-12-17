---
agent: A1
zadatak: K4 — SEO / GEO / AEO
faza: F1
status: gotovo
datum: 2026-12-17
model: sonnet
ulazi: [BRIEF_F1_val1.md (K4), PLAN.md § 4, rea-sjever.hr (robots.txt, HTML naslovnice)]
izlazi: [metodologija/seo-geo-aeo.md, izvori-K4.csv]
---

## Sažetak

Službena Googleova dokumentacija (prosinac 2026.) kaže da za AI preglede i AI Mode **nije potrebna posebna optimizacija**: stranica mora biti indeksirana i prikladna za isječak; llms.txt, posebne oznake i Markdown se ne koriste. Zato je „GEO/AEO” u praksi dobar SEO plus jasna struktura odgovora, autorstvo, svježina i tehnička dostupnost sadržaja. Eksperimentalno (bez potvrde na stvarnim tražilicama): akademski GEO rad, preporuke dobavljača, llms.txt. Važna promjena: **Google je u svibnju 2026. prestao prikazivati FAQ rich results** (i ranije HowTo na mobitelu), pa FAQPage više ne donosi vidljiv dobitak u Googleu. Za REA Sjever: čist HTML sadržaj usluga s odgovorima na konkretna pitanja općina i građana, imenovani autori, Organization/GovernmentOrganization + BreadcrumbList + Article oznake, ispravan hreflang za HR/EN i lokalni SEO za Koprivnicu i Varaždin.

## Činjenice (izvor + datum pristupa 2026-12-17)

**Dokazano / službena dokumentacija**
- Google, AI features and your website (ažurirano 2026-12-02): AI pregledi i AI Mode ne traže zasebnu strategiju; „najbolje prakse SEO-a i dalje vrijede”; uvjet je da je stranica indeksirana i prikladna za isječak; llms.txt, posebne datoteke za AI, posebne oznake i Markdown se ne koriste; strukturirani podaci nisu obvezni; u Search Consoleu postoje izvješća o učinku u generativnim značajkama (https://developers.google.com/search/docs/appearance/ai-features).
- Google, Intro to structured data (ažurirano 2025-12-10): preporučeni format JSON-LD; oznake ne jamče rich result; provjera alatom Rich Results Test i URL Inspection (https://developers.google.com/search/docs/appearance/structured-data/intro-structured-data).
- **FAQ rich results:** u kolovozu 2023. ograničeni na „poznate, autoritativne vladine i zdravstvene” stranice, HowTo ukinut na mobitelu; **7. 5. 2026. FAQ rich results više se ne prikazuju**; lipanj 2026.: ukinuti izvještaj i podrška u Rich Results Testu; kolovoz 2026.: kraj podrške u Search Console API-ju; FAQPage označavanje ostaje valjano i ne šteti (izvor: Search Engine Journal, 10. 5. 2026., https://www.searchenginejournal.com/google-drops-faq-rich-results-from-search/574429/; izvorna Googleova objava iz 2023.: https://developers.google.com/search/blog/2023/08/howto-faq-changes). Sekundarni izvor za 2026.; Googleovu primarnu objavu o ukidanju nisam dohvatio.
- Google, Creating helpful content (ažurirano 2026-10-05): E-E-A-T nije izravan faktor rangiranja, ali pomaže procjeni; „Tko, Kako, Zašto”: jasan autor s bylineom povezanim s biografijom, objasniti kako je sadržaj nastao (uključujući AI), lažne persone su obmana; masovni AI sadržaj radi manipulacije rangiranjem krši pravila o neželjenom sadržaju (https://developers.google.com/search/docs/fundamentals/creating-helpful-content).
- Google, Organization structured data (2026-09-08): nema obveznih svojstava; preporučena: name, legalName, url, logo (≥ 112×112 px), address, contactPoint, sameAs, te identifikatori (vatID, taxID...) (https://developers.google.com/search/docs/appearance/structured-data/organization).
- Google, Breadcrumb (2026-09-08): BreadcrumbList s najmanje dva elementa, put korisnika, a ne nužno struktura URL-a (https://developers.google.com/search/docs/appearance/structured-data/breadcrumb).
- Schema.org: GovernmentOrganization postoji kao podtip Organization („vladina organizacija ili agencija”) (https://schema.org/GovernmentOrganization).
- Google, hreflang (2026-09-21): tri istovrijedna načina (HTML link, HTTP zaglavlje, sitemap); svaka verzija navodi sebe i sve ostale; povratne poveznice obvezne; x-default kao zamjena; Google ne koristi hreflang ni atribut `lang` za prepoznavanje jezika; lokalizirane stranice nisu duplikati ako je glavni sadržaj preveden (https://developers.google.com/search/docs/specialty/international/localized-versions).
- Google, Page experience (2026-09-22): nema jedinstvenog „signala”; Core Web Vitals su samo jedan ulaz; dobri CWV ne jamče vrh rezultata (https://developers.google.com/search/docs/appearance/page-experience).
- Google, Common crawlers (2026-12-04): Google-Extended je samo token u robots.txt-u, bez zasebnog user-agenta; što točno kontrolira, ta stranica ne kaže (https://developers.google.com/search/docs/crawling-indexing/google-common-crawlers).

**Stanje postojeće stranice** (curl/WebFetch, 2026-12-17): `<html lang="hr">`; canonical postoji; hreflang oznake za `hr`, `en` i `en-GB` (zadnje dvije mogu biti suvišne; provjeriti reciprocitet i x-default); jedan JSON-LD blok na naslovnici (sadržaj nije analiziran; vjerojatno Yoast/Site Kit — [PROVJERITI]); robots.txt dopušta sve osim /wp-admin/ i blokira SemrushBot; blokovi za GPTBot, Bytespider, ClaudeBot, Amazonbot postoje **ali su zakomentirani** („smanjiti opterećenje crawlera”) (https://rea-sjever.hr/robots.txt). Nema dokaza o izjavama o autorstvu na naslovnici.

**Eksperimentalno / nedovoljno dokazano**
- GEO rad (Aggarwal i dr., KDD 2024): predlaže okvir i benchmark GEO-bench; navodi povećanje vidljivosti u odgovorima generativnih tražilica „do 40 %”; učinkovitost ovisi o domeni (https://arxiv.org/abs/2311.09735). Ograničenje: sažetak, laboratorijska postavka s vlastitim sustavom; „do 40 %” je gornja granica; nije dokaz za Google AI preglede. Dohvaćen samo sažetak rada.
- llms.txt: analiza SE Rankinga na ~300.000 domena (studeni 2025.) nije našla mjerljivu vezu s učestalošću citiranja; Google ga ne koristi (https://www.searchenginejournal.com/llms-txt-shows-no-clear-effect-on-ai-citations-based-on-300k-domains/561542/). Dodavanje je jeftino i vjerojatno bezopasno; ne očekivati učinak.
- Pew Research (srpanj 2025., 900 odraslih u SAD-u, 68.879 pretraga, ožujak 2025.): kad se pojavi AI sažetak, 8 % posjeta klika običnu poveznicu, bez sažetka 15 %; 1 % klika poveznicu unutar sažetka (https://www.pewresearch.org/short-reads/2025/07/22/google-users-are-less-likely-to-click-on-links-when-an-ai-summary-appears-in-the-results/). Samo SAD i samo Google; prijenos na hrvatsko tržište i tematiku energetike nije dokazan.
- Microsoft Advertising (listopad 2025.) — preporuke dobavljača: usklađeni title/opis/H1, jasni H2/H3, pitanja s kratkim odgovorima, liste i tablice, JSON-LD, svježina; izbjegavati ključne odgovore skrivene u karticama/harmonikama i samo u PDF-u ili slici; nema jamstva uključivanja (https://about.ads.microsoft.com/en/blog/post/october-2025/optimizing-your-content-for-inclusion-in-ai-search-answers). Dobavljačka smjernica, ne neovisno istraživanje.

## Pretpostavke
1. Većina upita ciljne publike (općine, ustanove, građani) dolazi preko Googlea na hrvatskom jeziku; udio Binga, Copilota, ChatGPT-a u HR nije poznat.
2. Ciljna publika često traži izravna pitanja („tko izrađuje SECAP”, „kako ishoditi energetski certifikat”, „tko pomaže pri javnoj nabavi energije”) [pretpostavka, treba potvrditi stvarnim upitima iz Search Consolea].

## Preporuke

**1. Temelj (SEO, najviši prioritet)**
- Jedna stranica po usluzi i po projektu, vlastiti URL, jedan H1, naslov i opis koji opisuju stvarni sadržaj; unutarnje poveznice iz usluga na projekte, vodiče i kontakt.
- Sav ključni sadržaj kao **HTML** (ne samo u PDF-u, slici ili slajderu); PDF kao dodatak.
- XML sitemap, jasan robots.txt, kanonski URL-ovi, 301 preusmjerenja sa starih URL-ova (migracija! popis URL-ova: zadatak inventara).
- Search Console i Bing Webmaster Tools; praćenje indeksiranja i izvješća o AI značajkama.

**2. Struktura odgovora (AEO, jeftino i korisno i bez AI-ja)**
- Pri vrhu stranice usluge: 2–4 rečenice koje odgovaraju „što je to, za koga, što dobivate, koliko košta ili je li besplatno, kako se javiti”, zatim detalji.
- Pitanja kao naslovi (H2/H3) tamo gdje se doista postavljaju; odgovor u prvom odlomku; tablice za usporedbe (npr. što agencija radi za općine, a što za građane).
- Odgovori **vidljivi u HTML-u** (ne skriveni u karticama koje se učitavaju klikom) — preporuka Microsofta i uobičajena praksa; Google to za AI preglede izričito ne traži [procjena].
- FAQ stranica ima smisla za korisnike i redovite upite; FAQPage oznaka nije štetna, ali **ne očekivati rich result**.

**3. Strukturirani podaci (JSON-LD, minimalan i točan skup)**
- Naslovnica/„O nama”: `GovernmentOrganization` (ili `Organization`; odlučiti nakon potvrde pravnog statusa) s name, legalName, url, logo, address (Koprivnica; Varaždin kao posebni `Place`/`LocalBusiness`-sličan zapis [ispravnost tipa provjeriti]), contactPoint, sameAs (LinkedIn, Facebook…), taxID (OIB, ako ga agencija želi javno) [PROVJERITI].
- `WebSite`; `BreadcrumbList` na svim podstranicama; `Article`/`NewsArticle` s autorom (`Person`) i datumima objave i izmjene za vijesti i stručne članke; `Event` za radionice i forume; `Service` za stranice usluga (vokabular iz Schema.org-a, bez Googleove rich-result podrške; vrijednost za razumijevanje entiteta, nije dokazana); `Dataset` za otvorene podatke ako se objavljuju.
- Oznake moraju odgovarati vidljivom sadržaju; nikakvih izmišljenih ocjena ni reference (PLAN § 4).
- Provjera: Rich Results Test (za podržane tipove), Schema.org Validator, CI test koji pada na nevaljan JSON-LD.

**4. Autorstvo i povjerenje (E-E-A-T)**
- Imenovani autor i recenzent za stručne tekstove, kratka biografija i poveznica na stranicu autora; datum objave i „zadnje ažurirano”; izvori navedeni; stvarni djelatnici i kontakti.
- Brojke o rezultatima (ušteđena energija, broj gradova…) samo s izvorom i godinom [PLAN § 4: ne izmišljati].
- Ako se sadržaj piše uz AI, dokumentirati ljudski pregled; ne objavljivati masovno generirane stranice (pravila o neželjenom sadržaju).

**5. Lokalni SEO**
- Google Business Profile za urede u Koprivnici i Varaždinu (NAP: naziv, adresa, telefon, identično na stranici, u oznakama i profilu). Točan popis ureda i radnog vremena dobiti od agencije [PROVJERITI]. Činjenica o profilu i trenutačnom stanju profila nije provjerena.
- Stranice po gradovima osnivačima i po županijama samo ako postoji stvarna razlika u sadržaju (inače tanak, ponavljajući sadržaj).

**6. Višejezičnost**
- HR kao izvorni jezik, EN kao prijevod ključnih stranica; `hreflang` za `hr` i `en` (+ `x-default`), međusobno uparene i s oznakom same-sebe; ne objavljivati EN stranice koje su neprevedeni HR tekst; `lang` atribut točan zbog pristupačnosti, ne zbog Googlea. Ukloniti suvišan `en-GB` osim ako stvarno postoji zasebna britanska verzija.

**7. AI crawleri**
- Odluka naručitelja (strateška): dopustiti ili ograničiti pristup AI robotima. Činjenice: roboti za pretraživanje i roboti za trening mogu se razlikovati po tvrtki; Google navodi token Google-Extended, ali njegov točan učinak nije dokumentiran u dohvaćenoj stranici [PROVJERITI]. Preporuka (procjena): za javnu stručnu organizaciju koja želi biti citirana, ne blokirati bez razloga; ograničiti samo stvarno problematično opterećenje (rate limit na CDN-u umjesto cjelovite zabrane).
- Za mjerenje: pratiti poveznice s AI usluga u analitici (referrer) i upite „zakaži/javi se” iz njih.

**8. Mjerenje (KPI-ji koji imaju smisla uz „zero-click”)**
Impressions/klikovi i CTR iz Search Consolea po skupinama upita, upiti za brendom, izravni upiti (obrazac/telefon/e-mail), preuzimanja dokumenata, provedeni upiti iz ciljnih skupina; ne mjeriti uspjeh samo prometom. Brojke prije/poslije moraju se usporediti s baselineom postojeće stranice (zadatak A5) [bez baselinea nema dokaza uspjeha].

## Subjektivne procjene
- Najveći dobitak za REA Sjever je izvan „GEO trikova”: dobra struktura usluga, aktualan sadržaj s izvorima i izbjegavanje PDF-getoa. To procjenjujem prema Googleovoj dokumentaciji, a ne prema mjerenju na ovoj domeni.
- FAQ-blokovi na stranici i dalje vrijede za korisnika; nemojte ih graditi radi rich resulta.
- Obrazac „jedan odgovor u 40–60 riječi” čest je u SEO literaturi; ovdje ga nisam našao potvrđenog izvorom; tretirati kao uredničko pravilo, ne kao činjenicu.

## Neprovjereno
- Googleova primarna obavijest o ukidanju FAQ rich resulta (2026.).
- Točni uvjeti i podržani tipovi za Event, Service, LocalBusiness oznake (Googleove stranice nisu dohvaćene).
- Stvarni sadržaj postojećeg JSON-LD-a; sadržaj sitemap-a; stanje Search Consolea; indeksiranje i stvarni upiti.
- Učinak blokade pojedinih AI crawlera na prisutnost u odgovorima.
- Bing „AI Performance” u Webmaster Tools (naveden u rezultatima pretrage, veljača 2026.; nije dohvaćen).

## Otvorena pitanja i blokade
1. Ima li naručitelj pristup Search Consoleu postojeće domene (upiti, stranice)? Bez toga nema baselinea.
2. Odluka o AI crawlerima (dopustiti / ograničiti): za naručitelja.
3. Imaju li gradovi osnivači poveznice na rea-sjever.hr (domenski autoritet, migracija URL-ova)?

## Za sljedećeg agenta
A2: sadržajni koncept po obrascu „odgovor pri vrhu, detalji ispod”; popis autora i recenzenata; popis pitanja iz stvarnih upita. A4: JSON-LD predlošci u temi, hreflang, sitemap, 301 mapa; CI validacija. A5: baseline (indeksirani URL-ovi, strukturirani podaci, hreflang, robots).
