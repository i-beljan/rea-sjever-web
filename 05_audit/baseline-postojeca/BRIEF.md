# Brief A5 · baseline postojeće stranice · 17. 12. 2026.

Cilj: izmjeriti polazno stanje rea-sjever.hr stvarnim alatima da nova stranica ima s čime se usporediti. Ne mijenjaj ništa na stranici.

Uzorak stranica (uzmi stvarne URL-ove iz `ulazi/postojeca-stranica/inventar.csv`): naslovnica HR, naslovnica EN, jedna usluga (objedinjena javna nabava), SECAP, Kontakt, popis novosti, jedna novija novost, Projekti. Ukupno 8.

Alati (instaliraj u /tmp/a5 preko npm; Chrome: /usr/bin/google-chrome):
- Lighthouse 13, mobilni profil, 3 pokretanja po stranici, medijan (LCP, CLS, TBT, FCP, Speed Index, težina stranice, broj zahtjeva) + kategorije Accessibility, Best Practices, SEO.
- axe-core (npr. @axe-core/cli ili Playwright + axe-core): broj i popis kršenja po ozbiljnosti.
- pa11y (WCAG2AA) kao druga provjera.
- JSON-LD: izvuci i popiši tipove po stranici; provjeri sintaksu.
- Meta: title, description, canonical, hreflang, h1 broj, struktura naslova, lang, viewport.
- Playwright: snimke 390 i 1440 px naslovnice i stranice usluge; provjera bočnog pomicanja.

VAŽNO: mreža iz shella doseže samo dopuštene domene. Resursi s drugih domena (Google fontovi, analitika, CDN) mogu biti blokirani, što mijenja rezultate brzine. Zapiši koje su vanjske domene blokirane i jasno označi utjecaj na brojke.

Izlazi u `05_audit/baseline-postojeca/`: `raw/` (JSON izvješća), `snimke/`, `BASELINE.md` (tablice po stranici + nalazi po ozbiljnosti), `SAZETAK.md` (≤ 400 riječi, zaglavlje iz HANDOFF_PREDLOZAK). Boduj samo kriterije Performanse, Pristupačnost, SEO/GEO/AEO, Mobilno i Tehnička kvaliteta prema `00_projekt/EVALUACIJA_RUBRIKA.md`, kao referentnu točku.
