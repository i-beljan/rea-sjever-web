# Rizici, ograničenja i ulazi koji nedostaju

## Ulazi koji nedostaju (od naručitelja)

| # | Ulaz | Zašto treba | Kad najkasnije |
|---|---|---|---|
| U1 | Pristup analitici (GA4 / Site Kit) i Google Search Consoleu, ili izvoz: top stranice, upiti za pretragu, izvori prometa, 12 mjeseci | Baseline i mjerljivi ciljevi; SEO migracija | F1 |
| U2 | Poslovni ciljevi i KPI (npr. broj upita za OJN, savjetovanja građana, prijave na radionice) | Bez toga se „mjerljivo unapređenje” ne može dokazati | F2 |
| U3 | Potvrđen popis usluga, nositelja usluga i referenci; smiju li se JLS-ovi navoditi kao klijenti | Zabrana izmišljanja; povjerenje | F2 |
| U4 | Tko uređuje stranicu (broj ljudi, iskustvo s WordPressom/Elementorom) | Izbor CMS-a | F4 |
| U5 | Hosting, domena, Cloudflare, tko održava, PHP verzija, ugovori; budžet za hosting i licence | Platforma i troškovi | F4 |
| U6 | Fotografije i video vlastitih projekata s pravima korištenja | Izbjegavanje generičkih fotografija | F3 |
| U7 | Interni materijali: strategija/misija, godišnja izvješća, prezentacije usluga | Pozicioniranje i sadržaj | F2 |
| U8 | Pravni status: je li REA Sjever tijelo javnog sektora u smislu Zakona o pristupačnosti mrežnih stranica (NN 17/19) | Obvezna izjava o pristupačnosti i razina obveza `[PROVJERITI]` | F2 |
| U9 | Opseg jezika (HR + EN?) | Arhitektura i sadržaj | F2 |
| U10 | Kamo idu upiti iz obrazaca (e-mail, CRM), tko odgovara, rok odgovora | Obrasci i GDPR privola | F4 |
| U11 | 3–5 stvarnih korisnika iz ciljnih skupina + 1 djelatnik-urednik za testiranje | AI simulacija ne zamjenjuje stvarne korisnike | F5 |
| U12 | Rok i ukupni budžet | Planiranje iteracija | K0 |

## Rizici

| Rizik | Vjerojatnost | Utjecaj | Mjera |
|---|---|---|---|
| AI agenti ocjenjuju rad AI agenata → napuhane ocjene | visoka | visok | Rubrika s mjerljivim sidrima; A6 u čistom kontekstu; stvarni alati; test sa stvarnim korisnicima prije prihvaćanja |
| Izmišljene činjenice o agenciji | srednja | visok | Pravilo izvora, oznaka `[PROVJERITI]`, provjera djelatnika na K2 |
| Gubitak radnog prostora (do 30 dana) | srednja | visok | Git u radnom prostoru već postoji; trajno spremište (ADR-008) |
| Podagent prekinut kad sesija miruje | srednja | srednji | Kratke jedinice posla, međuspremanje u datoteke, A0 aktivan dok agenti rade |
| Mreža shella ograničena na dopuštene domene | sigurno | srednji | Benchmark preko WebFetch i preglednika u oblaku |
| Lighthouse lokalno ≠ stvarni korisnici | sigurno | srednji | Laboratorijske brojke jasno označene; CrUX samo uz pristup Search Consoleu |
| Automatski alati pristupačnosti hvataju samo dio problema; čitač zaslona nije dostupan | sigurno | srednji | Ručne provjere tipkovnicom, fokusom, kontrastom, zoomom 200 %, strukturom; test s korisnikom koji koristi čitač zaslona `[preporuka]` |
| GEO/AEO bez dokazane učinkovitosti | sigurno | nizak | Odvajati dokazano (strukturirani podaci, jasni odgovori, autorstvo) od eksperimentalnog; ne jamčiti citiranje |
| Promjena platforme opterećuje mali tim | srednja | visok | Odluka na K4 s usporedbom troška, obuke i održavanja |
| Migracija: izgubljeni URL-ovi, PDF-ovi, arhiva javne nabave | srednja | visok | Inventar (1e), URL mapa, 301 preusmjerenja |
| Scroll animacija kao ukras bez svrhe | srednja | srednji | ADR-003; A6 procjenjuje korisnost bez vizualnih efekata |
| Trošak modela (Opus u više paralelnih agenata) | srednja | srednji | Raspodjela iz PLAN § 1; najviše 5 paralelno; sažeci umjesto sirovih podataka |

## Odgovori naručitelja (17. 12. 2026. 09:12)

- U4: sadržaj objavljuje **1 zaposlenik** agencije, radi u WordPressu.
- U5: WordPress održava vanjska firma **Kosinus**. Stranica je „hostana na Cloudflareu” — vjerojatno Cloudflare kao DNS/CDN/proxy ispred poslužitelja (WordPress se ne može izvršavati na samom Cloudflare Pagesu) `[PROVJERITI s Kosinusom: gdje je izvorni poslužitelj, PHP verzija]`. **Kopija baze zasad nije dostupna** → razvoj na čistoj instalaciji s uvozom sadržaja preko javnog REST API-ja (dokazano u spikeu), a završna migracija s Kosinusom.
- U10: upiti iz obrazaca idu na **info@rea-sjever.hr**.
