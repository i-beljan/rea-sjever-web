# A5 · Mjerenja, krug 3 (laboratorij, 22. 12. 2026.)
`dist/` od 22. 12. 17:11, 39 str. Chrome 158, Firefox 155, WebKit 26.6 (Playwright, Linux; nije Safari), vnu-jar, html-validate, Lighthouse 12.8.2. Kod nije mijenjan.

**Prolazi:** 3 preglednika daju isti prikaz (naslovnica, popis, priče 36 elektrana, punionice, SECAP; 1440 i 390, po kadru), bez JS grešaka i prelijevanja; izbornik u FF/WK drži fokus. Jedina vidljiva razlika: FF na 390 lomi H1 priče o punionicama u 4 retka umjesto 3. `lang="hr"` (EN poveznice `lang="en"`), 0 preskočenih razina naslova, scene na pričama čitač dobiva cijele (naslov, koraci, opis SVG-a) neovisno o skrolu. Kritičnih nalaza nema.

## Važno
1. **Glavni izbornik nije `nav` orijentir** (sve stranice): `<header class="nav" aria-label="Glavna navigacija">`, popis poveznica bez `<nav>`. Popravak (`08_koncept-scrolltide/izvor.html:434`, `izvor-kkz.html:428`, `build_podstranice.py:162`): popis omotati u `<nav aria-label="Glavna navigacija">`, `aria-label` maknuti s `header`.
2. **Naslovnice, scena karte: čitač ne čuje brojke dok se ne skrola.** `show()` (`izvor.html:923`, `izvor-kkz.html:933`) stavlja `aria-hidden=true` na `.stats` i `.panel`; „50+ dokumenata klimatskog potvrđivanja” na vrhu ne postoji u stablu. Popravak: za `.stats` ne postavljati `aria-hidden` (opacity ga ne skriva od čitača).
3. **Kartice priča: cijela kartica je ime poveznice** (alt + brojka + naslov + opis + „Pročitajte priču”, 250–400 znakova). Popravak (`build.py:252, 359, 383`): na `<a>` dodati `aria-labelledby` na id od `h3`, `aria-describedby` na opis; u karticama `alt=""`.
4. **Zajednički resursi ugrađeni u svaku stranicu** (10 MB HTML-a): 2 fonta (latin + latin-ext; 72 KB base64, 56 KB gzip), CSS oko 75 KB, Lenis 22 KB; po stranici oko 75 od 100 KB gzipa ponavlja se. Unutar stranice duplikata nema. Popravak (`build.py`): `assets/site.css`, `site.js`, `*.woff2` s dugim cacheom. `index.html` 546 KB (201 gzip): JSON karte 261 KB, zaokružiti koordinate na cijele brojeve ili učitati zasebno. Neiskorišten CSS 31–51 KB.
5. **Slike na popisu i pričama:** LH ušteda na mobitelu: popis 208 KB, priče 77–80 KB. Popravak: WebP (uz JPEG) i varijanta 480w u `pic()` (`build.py:67`).

## Sitno
- Neispravan HTML: `h3`/`div`/`p` unutar `span` u karticama (15 str.; `build.py:252, 359, 383`): omotač promijeniti u `div`, prilagoditi CSS selektore. `class=half` bez navodnika → `class="half"` (`build.py:252`).
- Ostale vnu „greške” nisu stvarne: SVG CSS svojstva (`vector-effect`, `paint-order`, `y`) i `pathLength` (SVG 2).
- Druge fotografije u pričama imaju `alt=""` uz opisni `figcaption`: prihvatljivo. Ostali alt tekstovi su smisleni.
- Produkcija: `https://rea-sjever.hr/gradani/` danas preusmjerava na PNG (privitak `gradani.png`); taj slug treba osloboditi.

## Lighthouse (medijan 3, lokalno, gzip) · Perf/A11y/BP = mobilno; desktop 100/100/100 na svih 6
| Stranica | Perf (krug 1) | LCP s (k.1) | CLS mob/desk | TBT ms (k.1) | KB |
|---|---|---|---|---|---|
| naslovnica | 96 (86) | 1,9 (2,0) | 0 / 0,022 | 184 (516) | 196 |
| popis priča | 97 (85) | 2,3 (3,8) | 0,030 / 0,037 | 108 (205) | 426 |
| 36 elektrana | 99 (80) | 1,8 (3,2) | 0 / 0,025 | 108 (523) | 215 |
| Virovitica putovnice | 100 (96) | 1,6 (1,9) | 0 / 0,016 | 39 (211) | 206 |
| OJN | 100 | 1,3 | 0,001 / 0,009 | 32 | 99 |
| projekti | 100 | 1,2 | 0,015 / 0,022 | 66 | 97 |

A11y 100, BP 100; SEO 66 samo zbog noindexa. Desktop LCP 0,35–0,52 s, TBT 0.

## Skrol u scenama (CPU 4×, 1200 px/s, headless, 2 jezgre)
0 dugih zadataka. Medijan kadra 17 ms, p95 17–33 ms, najgori 67 ms (karta na 1440, 4 % kadrova > 34 ms). Posao po kadru 9–17 ms. Na 390 priče nemaju pinane scene. Nema potrebe za popravkom.

## Vanjske poveznice
131 jedinstvena: 117 vraća 200 (sve `<a>` poveznice rade). 14 vraća 404: isključivo `canonical`/`og:url` budućih adresa (skupine, popis i 8 priča, `pitai`, `naslovnica-kkz`), očekivano za koncept.

**Neprovjereno:** pravi Safari/iOS, stvarni čitač zaslona (samo stablo pristupačnosti), stvarni uređaji, terenski podaci. Sirovi izlazi: `/tmp/a5k3/out/`.
