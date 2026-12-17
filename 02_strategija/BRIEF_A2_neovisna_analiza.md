# Brief A2 · neovisna analiza agencije i postojeće stranice · 17. 12. 2026.

Na zahtjev naručitelja A2 u ovoj fazi radi NEOVISNO od Agenta 1, da istraživanje trendova ne utječe na zaključke o agenciji.

**Ne čitaj ništa u `01_istrazivanje/`** (osim ako ti orkestrator to kasnije izričito ne zada). Ne čitaj ni `05_audit/` ni `04_razvoj/`.

Ulazi koje smiješ koristiti:
- https://rea-sjever.hr/ (curl iz shella radi; REST API je javan) i objedinjenanabava.hr (provjeri je li dostupna; ako nije, zabilježi)
- `ulazi/postojeca-stranica/` (inventar: inventar.csv, dokumenti.csv, struktura.md, SAZETAK.md)
- `ulazi/interni-materijali/navodi-narucitelja.md` (interne informacije; nepotvrđeno za javnu objavu)
- `ulazi/brand/`
- javno dostupne informacije o agenciji (društvene mreže, registri, vijesti) preko WebSearch/WebFetch, s izvorom
- `00_projekt/MASTER_PROMPT_v1.md` (§ 3 Agent 2: ciljne skupine i očekivanja)

Analiziraj: poslovni model (tko plaća koju uslugu, besplatno naspram komercijalnog), usluge i njihove nositelje, ciljne skupine (iz MASTER PROMPTA, s potrebama, problemima i ciljem posjeta), komunikacijske kanale, projektne materijale i reference koje stranica već ima, postojeću stranicu (sadržaj, struktura, putanje, CTA-ovi, jezici, slabosti, ono što vrijedi zadržati), buduće razvojne potrebe (npr. prodaja OJN-a, virtualni asistent kao usluga, vlastiti alati, EU projekti).

Izlazi u `02_strategija/neovisno/`:
1. `analiza-agencije.md` — poslovni model, usluge, nositelji, kanali, buduće potrebe
2. `analiza-postojece-stranice.md` — što radi, što ne radi, što zadržati, migracijski rizici
3. `ciljne-skupine.md` — po skupini: tko je, što traži, koji problem rješava, što treba moći napraviti na stranici, mjerilo uspjeha, trenutna prepreka na postojećoj stranici
4. `hipoteze-pozicioniranja.md` — 2–3 moguća pozicioniranja s argumentima za i protiv (još bez konačne odluke)
5. `SAZETAK.md` (≤ 500 riječi, zaglavlje iz `00_projekt/HANDOFF_PREDLOZAK.md`) + popis stavki `[PROVJERITI]` za naručitelja

Pravila: `00_projekt/PLAN.md` § 4. Nemoj izmišljati usluge, reference, rezultate ni pokazatelje.
