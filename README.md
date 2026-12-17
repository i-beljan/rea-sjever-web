# REA Sjever — nova web stranica (projektni prostor)

## Trenutni koncept (v5, 17. 12. 2026.)

Koncept za interni pregled, **nije objavljen na internetu**. Sve je u `08_koncept-scrolltide/`:

- **`stranice/`** — gotove stranice (32 datoteke). Preuzmite mapu i otvorite `index.html` u pregledniku.
  - `index.html` — naslovnica **A**: gradovi osnivači i suradnja po cijeloj Hrvatskoj
  - `index-kkz.html` — naslovnica **B**: fokus Koprivničko-križevačka županija
  - usluge, 7 stranica usluga, PITAI, 4 stranice „Za koga radimo”, projekti i 10 projekata (svaki s vlastitom scenom), novosti, o nama, tim, kontakt
- **`isporuka/REA Sjever koncept stranice.zip`** — ista mapa kao jedan zip, za slanje kolegama
- Izvori: `izvor.html` (A) i `izvor-kkz.html` (B), sadržaj u `podstranice/sadrzaj/*.json`, karta u `podaci/`
- Ponovna izrada: `python3 build_podstranice.py` (gradi i naslovnice), karta: `python3 prep_karta_hr.py`
- Odluke i povijest promjena: `00_projekt/DECISION_LOG.md`

Zajednička projektna dokumentacija svih agenata. Agenti razmjenjuju rezultate **isključivo kroz datoteke u ovoj mapi**, a ne kroz razgovor.

| Mapa | Vlasnik (piše) | Sadržaj |
|---|---|---|
| `00_projekt/` | A0 Orkestrator | Projektni zadatak, plan, status, odluke (ADR), rizici, iteracije, rubrika, predložak predaje |
| `ulazi/` | Naručitelj + A0 | Brand (logo, boje, font), inventar postojeće stranice, interni materijali |
| `01_istrazivanje/` | A1 | Benchmark: jedna datoteka po stranici u `stranice/`, snimke, `izvori.csv`, `SAZETAK.md` |
| `02_strategija/` | A2 | Ciljne skupine, poruke, sitemap, korisničke putanje, sadržajni koncept, zahtjevi za dizajn |
| `03_dizajn/` | A3 | Tri smjera, odabrani smjer, wireframe, design system, prototipi |
| `04_razvoj/` | A4 | Izvorni kod (`src/`), tehnička dokumentacija i upute za održavanje (`docs/`) |
| `05_audit/` | A5 | Baseline postojeće stranice, audit po iteraciji (Lighthouse, axe, pa11y, validacija, Schema) |
| `06_evaluacija/` | A6 | Neovisne evaluacije, ocjene po rubrici |
| `07_isporuka/` | A0 | Završni paket |

Pravila za sve agente: vidi `00_projekt/PLAN.md` § Pravila rada i `00_projekt/HANDOFF_PREDLOZAK.md`.
