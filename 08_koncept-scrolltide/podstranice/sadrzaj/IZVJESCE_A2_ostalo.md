# Izvješće A2 · ostale stranice (sadržaj JSON) · 17. 12. 2026.

Izlaz: `projekti.json`, 10 × `projekt-<slug>.json`, `novosti.json`, `o-nama.json`, `tim.json`, `kontakt.json`. UTF-8, valjan JSON, bez oznaka [PROVJERITI]. Skripta je izvan projekta. Dodana polja: `status` (U tijeku / Završen) i `aktualni_napomena` u popisu projekata; `vodeci: true` uz vodećeg partnera; `url_postojeca`; `brojke_stanje` (o-nama). Partneri ne uključuju REA Sjever, jer je njezina uloga u `meta`.

## Provjereno (izvor)
- Svih 10 stranica projekata (rea-sjever.hr, danas). Postignuti rezultati su preuzeti iz vijesti agencije (WP REST, s datumom): BauNOW (VIREAS, mapa solarnog potencijala Legrada, mikrofinanciranje), RuralMED (punionice Gola, Kalnik, Ferdinandovac, Gornja Rijeka), I-PRODER (tri dokumenta), OUR-CEE (nalaz „do 30 %”, priručnik), REDESIGN (planovi obnove, putovnice), ProcuraMED, INDIGENUM, GeoBuilding.
- ProcuraMED: stranica projekta ne navodi REA Sjever među partnerima. Keep.eu (29231) potvrđuje da je REA Sjever partner (zamjenski partner PP10). Zemlje partnera preuzete su s keep.eu.
- BOOSTEE-CE: postojeća stranica navodi Horizon 2020 i trajanje 2018. – 2021. (greška kopiranja). Na službenoj stranici programa piše Interreg Central Europe, 1. 6. 2017. – 31. 5. 2020. Ispravljeno.
- Novosti: 12 najnovijih, datumi i tekstovi iz WP REST. Ured, telefoni i obrazac provjereni su na /kontakt/ (radno vrijeme nije objavljeno). Tim je preuzet iz `tim.md` (pročitano iz slika na /tim/).

## Ispravci i usklađivanja
- Status je izračunat iz objavljenog trajanja. U tijeku: CROSS-EV, REDESIGN, E-WATER, INDIGENUM i GeoBuilding. Završeni u 2026.: BauNOW, RuralMED, OUR-CEE, I-PRODER i ProcuraMED. **A0:** naslovnica piše „Agencija vodi ili sudjeluje u 10 projekata … Projekti u provedbi”. Predlažem „Pet projekata u tijeku” i „Svi projekti →”.
- Program je ujednačen kao „Interreg Mađarska – Hrvatska” (tako ga navode vijesti i program). Naslovnica za CROSS-EV i E-WATER piše „Hrvatska – Mađarska” i treba ju uskladiti.
- CROSS-EV: rečenica s izvora je pokvarena („Povećanje interaSmjernice…”), pa je rekonstruirana kao „smjernice (3) i preporuke (1)”. GeoBuilding: sažetak navodi 20 zgrada, a rezultati 16 zgrada i 4 studije. Uzeti su rezultati.
- Upravno vijeće: Virovitica na izvoru vodi na varazdin.hr, ispravljeno u virovitica.hr. Uloge su upisane kao „član, Grad X”, jer predsjednik nije naveden, a zapisnici su skenirani.

## Izostavljeno
Proračuni projekata osim ProcuraMED-a (nisu objavljeni). FACTORENO i SKILLSBOOST SEE nisu na popisu jer nemaju stranicu projekta (spominju se samo u novostima). Izostavljene su i brojke iz 2022. („jedanaest stručnjaka”, 200+ zgrada, 110+), te radno vrijeme. Kontakt usluga ide preko info@rea-sjever.hr (prema želji naručitelja), osim OJN-a (ojn@) i PITAI-ja (D. Premec). Područja rada su upisana samo za osobe koje javni izvori povezuju s uslugom ili projektom.

## Otvoreno (3)
1. Jesu li OUR-CEE i ProcuraMED produljeni? OUR-CEE ima završnu konferenciju u studenom 2026., a keep.eu za ProcuraMED navodi kraj 30. 9. 2026. Zasad su ostavljeni datumi sa stranice.
2. Treba li FACTORENO i SKILLSBOOST SEE (LIFE) dodati na popis projekata, s ulogom i trajanjem?
3. Koje je radno vrijeme ureda i ima li ured u Varaždinu svoju e-adresu?
