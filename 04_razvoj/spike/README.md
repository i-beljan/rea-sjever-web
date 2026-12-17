# Tehnički spike ADR-007 (17. 12. 2026.)

Dokaz izvedivosti, **ne** stranica. Ništa se ne objavljuje. Odluka o platformi: naručitelj (K4).
Prijedlog i usporedba: `../docs/ADR-007-platforma-prijedlog.md`.

| Mapa | Što dokazuje |
|---|---|
| `_podaci/` | 5 objava (`objave-5.json`) i stranica javne nabave s javnog WP REST API-ja; `analiza-sadrzaja.json` = vrsta zapisa svih 353 objave i 54 stranice |
| `A-wordpress/` | WordPress 7.2 + SQLite + Polylang 3.9.3, vlastita blok-tema `rea-sjever` (FSE, bez Elementora), tipovi `projekt` i `dokument`, ograničeni blokovi za urednike, Schema.org, uvoz 5 objava sa slikama i HR/EN parom |
| `B-astro/` | Astro 7.5 + Sveltia CMS 5.10: kolekcije `novosti` (HR/EN) i `dokumenti` (27 zapisa javne nabave), hreflang, sitemap, JSON-LD, optimizacija slika, 0 kB JavaScripta na stranicama |
| `C-headless/` | Astro čita objave iz lokalnog WordPressa (spike A) preko REST-a pri buildu |
| `alati/` | snimke zaslona, težina stranice, provjera urednikovih blokova (Playwright + Chrome) |
| `snimke/` | snimke zaslona provjere |

## Pokretanje

```bash
# A – WordPress (PHP 8.3, bez baze poslužitelja)
cd A-wordpress && ./postavi.sh
PHP_CLI_SERVER_WORKERS=4 php -S localhost:8881 -t wp router.php
# administracija: http://localhost:8881/wp-admin (korisnik urednik-admin, lozinka se generira u wp/.lozinka-admin; samo lokalno)

# B – Astro + Sveltia CMS
cd B-astro && npm install && npm run uvoz && npm run build && npm run preview   # http://localhost:4321, CMS na /admin/

# C – headless (traži pokrenut A)
cd C-headless && npm install && npm run build

# provjere
node alati/snimke.mjs snimke "naziv=http://localhost:4321/@mobilno"
node alati/tezina.mjs http://localhost:4321/vijesti/<slug>/
```
