# Plan rada — nova web stranica REA Sjever

Verzija 0.1 · 17. 12. 2026. · A0 Orkestrator · status: **čeka odobrenje naručitelja**

## 1. Arhitektura tima

| Agent | Izvršava se kao | Model | Razina razmišljanja | Zašto |
|---|---|---|---|---|
| A0 Orkestrator | glavna sesija (ovaj razgovor) | Opus 5.5 | visoka | Koordinacija, vrednovanje, odluke; jedini vidi sve |
| A1 Istraživač — 4 klasterska podagenta | zasebni podagenti, paralelno | Sonnet 5.5 | srednja | Mnogo pretraga i čitanja; dobar omjer kvalitete i troška |
| A1 Istraživač — sinteza | zasebni podagent | Sonnet 5.5 | visoka | Spaja klastere, razdvaja dokazano od dojma |
| A1/A2 Inventar postojeće stranice | zasebni podagent | Haiku 5.5 | niska | Mehanički popis URL-ova, dokumenata i tipova sadržaja |
| A2 Strateg i urednik sadržaja | zasebni podagent | Opus 5.5 | visoka | Najviše prosudbe i najveća šteta od pogrešnog smjera |
| A3 Dizajner — 3 smjera | 3 podagenta, paralelno | Opus 5.5 | srednja | Vizualna kvaliteta i originalnost; svaki smjer neovisno |
| A3 Dizajner — sinteza i design system | zasebni podagent | Opus 5.5 | visoka | Usporedba smjerova, odluke, specifikacija za developera |
| A4 Arhitekt i developer — jezgra | zasebni podagent | Opus 5.5 | visoka | Arhitektura, CMS, sigurnost, pristupačnost u kodu |
| A4 Developer — ponavljajući predlošci, migracija | zasebni podagent | Sonnet 5.5 | srednja | Rutinski rad prema specifikaciji jezgre |
| A5 Auditor | zasebni podagent | Sonnet 5.5 | srednja | Pokreće stvarne alate i tumači rezultate; ne gradi |
| A6 Neovisni kritičar | zasebni podagent, **čisti kontekst** | Opus 5.5 | visoka | Ne vidi zapisnik odluka ni izvješća graditelja; vidi samo zadatak, persone i stranicu |

Fable 5.2 (viša razina, skuplji) ne koristi se bez izričitog zahtjeva naručitelja. Jedina razumna upotreba: A6 kao „drugi model” radi veće neovisnosti procjene.

Definicije podagenata: `/home/claude/.claude/agents/rea-a*.md`. Ako ih okruženje ne učita kao imenovane tipove, A0 pokreće općeniti podagent s istim uputama i istim modelom (ista uloga, isti kontekst).

## 2. Faze, paralelnost i kontrolne točke

| Faza | Aktivnosti | Paralelno / sekvencijalno | Kontrolna točka |
|---|---|---|---|
| F0 Inicijalizacija | Ovaj dokument, struktura, definicije agenata | — | **K0: odobrenje naručitelja** |
| F1 Istraživanje | 1a A1 energetske agencije i javne energetske institucije (EU, HR i regija) · 1b A1 konzultantske, inženjerske i tehnološke kuće · 1c A1 javne institucije, istraživačke organizacije, edukacija korisnika · 1d A1 metodologija: SEO, GEO, AEO, WCAG 2.2, ZPMR, AI integracije · 1e inventar postojeće stranice (Haiku) + baseline mjerenja (A5) · 1f A4 tehnički spike: lokalni WordPress (PHP 8.3 + SQLite) i Astro + Git CMS | 1a–1f paralelno (najviše 5 istodobno), zatim sinteza A1 | K1 (A0): ≥ 20 stranica, svaki nalaz s izvorom, odvojene činjenice od procjena |
| F2 Strategija | A2: ciljne skupine, poruke, sitemap, putanje, sadržajni koncept, zahtjevi za dizajn | sekvencijalno | **K2: odobrenje naručitelja** + provjera točnosti usluga od strane djelatnika |
| F3 Dizajn | 3 smjera (institucionalni, tehnološki, edukativni) paralelno → sinteza, wireframe, design system | paralelno pa sekvencijalno | **K3: naručitelj bira smjer** |
| F4 Razvoj | ADR platforme → jezgra → predlošci (naslovnica, usluge, projekti, vijesti, stručni sadržaj, kontakt/obrasci, EN) | sekvencijalno; predlošci djelomično paralelno nakon jezgre | **K4: odobrenje platforme i troškova prije gradnje**; K5 (A0) nakon svakog inkrementa: build čist, testovi prolaze |
| F5 Evaluacija | A5 audit + A6 neovisna ocjena | paralelno, neovisno | K6 (A0): prag iz rubrike |
| F6 Iteracije | Ciljano vraćanje odgovornom agentu, regresijski testovi | po nalazu | najviše 5 bez dodatnog odobrenja |
| F7 Isporuka | Paket iz § 7 MASTER PROMPTA | — | **K7: prihvaćanje naručitelja** |

## 3. Prijenos informacija

1. A0 piše **brief** za svaki zadatak (≤ 1 stranica): cilj, ulazne datoteke, izlazne datoteke, kriterij gotovosti, zabrane.
2. Agent čita samo navedene ulaze, piše samo u svoju mapu.
3. Svaki izlaz počinje zaglavljem iz `HANDOFF_PREDLOZAK.md` (status, ulazi, izlazi, činjenice / pretpostavke / preporuke / procjene, otvorena pitanja).
4. A0 dobiva natrag samo sažetak (≤ 400 riječi) i putanje; puni nalazi ostaju u datotekama.
5. A0 bilježi svaku značajnu odluku u `DECISION_LOG.md`, napredak u `PROJECT_STATUS.md`, iteracije u `ITERACIJE.md`.
6. Neslaganje između agenata: A0 traži od obiju strana argument s dokazom u jednoj datoteci, odlučuje i bilježi ADR. Strateška neslaganja idu naručitelju.

## 4. Pravila rada (za sve agente)

- Ne izmišljati usluge, reference, brojke, cijene, klijente ni citate. Sve o REA Sjever dolazi iz `ulazi/` ili s rea-sjever.hr, uz poveznicu. Nepotvrđeno se označava `[PROVJERITI]`.
- Svaka tvrdnja o vanjskom svijetu ima izvor (URL + datum pristupa).
- Razlikovati: **činjenica** (s izvorom), **pretpostavka**, **preporuka**, **subjektivna procjena**.
- Ne kopirati tuđe stranice ni tekstove; citat najviše jedna kratka rečenica po izvoru.
- Ništa se ne objavljuje, ne mijenja na postojećoj stranici i ne plaća bez odobrenja naručitelja.
- Netestirano se označava kao **neprovjereno** i ne donosi bodove.

## 5. Upravljanje tokenima i kontekstom

- Podagent počinje bez konteksta razgovora: brief mora biti samodostatan, ali kratak; detalji su u datotekama.
- Mehanički posao → Haiku; istraživanje i audit → Sonnet; prosudba, dizajn, arhitektura, neovisna ocjena → Opus.
- Sirovi rezultati (HTML, JSON izvješća alata, snimke) nikad ne idu u razgovor; A0 čita sažetke.
- Snimke zaslona: najviše 2 po stranici u benchmarku, umanjene; vizualnu analizu radi samo agent kojem trebaju.
- Iteracija vraća posao samo agentu čiji je dio pao; ništa se ne radi ponovno „za svaki slučaj”.
- Najviše 5 podagenata istodobno (ograničenje preglednika u oblaku).
- A0 drži sesiju aktivnom dok podagenti rade; dugi poslovi se dijele u kraće jedinice s međuspremanjem u datoteke.

## 6. Okruženje i alati (provjereno 17. 12. 2026.)

| Mogućnost | Stanje |
|---|---|
| Podagenti s odvojenim kontekstom (Agent) | dostupno; modeli: Haiku, Sonnet, Opus, Fable; razina razmišljanja po agentu |
| Web pretraga i čitanje stranica (WebSearch, WebFetch) | dostupno |
| Preglednik u oblaku (snimke, interakcija) | dostupno; do 5 paralelnih agenata |
| Shell: Node 22, Python 3.13, PHP 8.3 (SQLite, MySQL, GD), Docker klijent, Chrome, Playwright | dostupno |
| npm: Lighthouse 13, axe-core CLI, pa11y, @wp-playground/cli, Astro, Sveltia CMS | dostupno iz registra |
| Mreža iz shella | samo dopuštene domene; rea-sjever.hr dostupan, većina drugih stranica 403 → benchmark ide preko WebFetch i preglednika |
| PageSpeed Insights API | 429 bez ključa → lokalni Lighthouse (laboratorijski podaci, ne terenski CrUX) |
| Artefakti: Design, Design System, Docs, Slides, Whiteboard, Data | dostupno za prezentaciju naručitelju |
| GitHub | nije povezan (nema repozitorija) |
| Mapa na računalu naručitelja | nije povezana |
| Trajnost radnog prostora | do 30 dana → potrebno trajno spremište (vidi RIZICI) |

## 7. Postojeća stranica (utvrđeno)

WordPress 7.2, tema Hello Elementor, Elementor + Elementor Pro, Polylang (HR/EN), Slider Revolution, Complianz (kolačići), Site Kit by Google, pojo-accessibility, Cloudflare Turnstile, Post Carousel Slider.
