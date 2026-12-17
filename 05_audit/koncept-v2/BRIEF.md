# Brief A5 · audit koncepta v2 · 17. 12. 2026.

Predmet: `08_koncept-scrolltide/krug-1/index-v2.html`. Mjeri stvarnim alatima (alati već postoje u /tmp/a5; Chrome /usr/bin/google-chrome; Playwright NODE_PATH=/opt/npm-tools/node_modules):
- Lighthouse mobilno i desktop, 3 pokretanja, medijan (posluži datoteku lokalnim HTTP poslužiteljem, ne file://).
- axe-core i pa11y na 1440 i 390 px, i u stanju sredine obaju trenutaka skrolanja (skrolaj na 40 % svake pinned sekcije prije provjere).
- W3C Nu (vnu.jar u /tmp/a5).
- Provjera poveznica: sve vanjske poveznice prema rea-sjever.hr dohvati curlom (HEAD/GET) i zabilježi status; ostale domene samo popiši.
- Performanse skrolanja: Playwright tracing ili mjerenje vremena okvira tijekom programskog skrolanja kroz oba trenutka (prosjek i 95. percentil ms po okviru) na 1440 px i 390 px uz CPU throttling 4×.
- SEO osnova: title, description, h1, struktura naslova, lang, JSON-LD (nema ga — predloži minimalni Organization/GovernmentOrganization), og: oznake.
Izlaz u `05_audit/koncept-v2/`: `AUDIT.md` (tablice, nalazi po ozbiljnosti s konkretnim popravkom) i `raw/`. Ne mijenjaj kod.
