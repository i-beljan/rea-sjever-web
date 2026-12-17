---
agent: A4
zadatak: tehnički spike platforme (1f) → prijedlog ADR-007
faza: F1
status: gotovo
datum: 2026-12-17
model: opus
ulazi: [00_projekt/PLAN.md, 00_projekt/ODLUKE.md, 00_projekt/HANDOFF_PREDLOZAK.md, ulazi/postojeca-stranica/SAZETAK.md, ulazi/postojeca-stranica/struktura.md, 04_razvoj/docs/BRIEF_spike.md, https://rea-sjever.hr/wp-json/wp/v2/]
izlazi: [04_razvoj/docs/ADR-007-platforma-prijedlog.md, 04_razvoj/docs/SAZETAK-spike.md, 04_razvoj/spike/]
---

## Sažetak (≤ 300 riječi)

Sve tri opcije pokrenute su lokalno na stvarnom sadržaju s rea-sjever.hr.

- **A, WordPress 7.2 s novom blok-temom** (SQLite, Polylang 3.9.3): postavljanje ispočetka traje ~11 s i završava bez grešaka. Uvezeno je 5 objava sa slikama i jednim povezanim HR/EN parom. URL-ovi su isti kao danas (`/vijesti/…`, `/en/news/…`). Urednica vidi 14 od 117 blokova, a predložak projekta je zaključan. Sučelje je na hrvatskom.
- **B, Astro 7.5 i Sveltia CMS 5.10:** build traje ~4 s, a stranice nemaju JavaScripta. Slike od 0,6–2,4 MB svedene su na WebP od 15–444 kB. Uvezeno je 27 zapisa javne nabave. CMS se učitava, ali uređivanje nije provjereno do kraja (treba GitHub OAuth).
- **C, headless:** Astro čita lokalni WP. Zato što besplatni Polylang ne daje jezik u REST-u, dodano je 10 redaka vlastitog koda.

Ključni nalaz: **81 % objava (287/353) već je u blok-uređivaču WordPressa**, a **52/54 stranice su u Elementoru**.

**Preporuka: A** (77/100), uz izradu nove teme na kopiji postojeće baze. B (73) je alternativa ako nitko neće održavati WordPress. C (55) se odbacuje. Ocjene su subjektivne, a težine može promijeniti naručitelj.

## Činjenice

Vidi ADR-007 § 1 i § 4 (izvori i datumi navedeni uz svaku stavku).

## Pretpostavke

- Izvođača za WordPress u Hrvatskoj lakše je naći nego za Astro i Git CMS.
- Na Cloudflare Pages promjena postaje javna 1–3 minute nakon spremanja.

## Preporuke

ADR-007 § 5.

## Subjektivne procjene

Ocjene 1–5 i težine u ADR-007 § 3.

## Neprovjereno

Uređivanje kroz Sveltia CMS do kraja; opcija A na MySQL-u i stvarnom hostingu; noviji planovi nabave i registri ugovora (stranica /javna-nabava/ navodi plan do 2025. i registar samo za 2021.).

## Otvorena pitanja i blokade

Za naručitelja (K4): tko održava WordPress; hosting i ugovor (U5); planovi i datumi isteka licenci Elementor Pro i Slider Revolution; broj urednika (U4); kamo idu upiti iz obrazaca (U10).

## Za sljedećeg agenta

A3: zelena #7FBE41 ima kontrast 2,25:1 na bijelom, pa nije za tekst; privremeno se koristi #3D6B17. A5: `spike/alati/tezina.mjs` je samo orijentacija. A2: sve uzorkovane slike nemaju alternativni tekst.
