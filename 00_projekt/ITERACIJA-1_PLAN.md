# Iteracija 1 · plan A0 · 17. 12. 2026.

Ulaz: `06_evaluacija/iteracija-0/IZVJESCE.md` (A6: 49,5/100 na statičnom prototipu; 3 kritična, 6 visokih, 6 srednjih nalaza).

## Analiza uzroka (A0)

| Nalaz | Uzrok | Odgovoran |
|---|---|---|
| K1 višestambene + događaj; K2 konverzija građana; V2 samo 1 usluga | **Opseg predložaka:** F3 je pokrio tipove stranica, ali ne i ključne instance koje scenariji trebaju | A3 (+ A2 sadržaj) |
| K3 mobilni izbornik bez usluga; S3 duga mobilna naslovnica; S1, S2, S5 poveznice | **Dizajn/izvedba prototipa** | A3 |
| V1 sadržaj nije prenesen; V4 brojke bez definicije; S6 EN uloge | **Sadržaj:** strategija je postavila pravila, ali sadržaj s postojeće stranice nije sustavno prenesen | A2 |
| V3 tim, mediji, EN | **Strategija:** IA nije predvidjela stranicu tima ni medija kao obavezne | A2 → A3 |
| V6 poduzeća | **Strateška odluka:** A2 uvjetovao ulaz s ≥ 2 usluge; postojeća javna stranica već navodi 3 (priprema prijava za energetsku obnovu poslovnih prostora, sunčane elektrane na poslovnim krovovima, klimatsko potvrđivanje) → uvjet je ispunjen javnim izvorom | A0 odluka (ADR-026), naručitelj može promijeniti |
| V5 fontovi, S4 SEO osnova | **Implementacija** — rješava se u gradnji | A4 (F4), nadzor A5 |

Ne mijenja se: ulaz po zadatku, predložak OJN, statusi, ostvareno/planirano, pristupačnost (A6: „temelj je dobar”).

## Zadaci

**I1-A2 (sadržaj, Opus):** `02_strategija/sadrzaj/` — (1) `brojke-registar.md`: svaka javna brojka s definicijom (što se broji), vrijednošću, stanjem, izvorom; pomirenje 121 JLS = 20 KKŽ + 101 izvan; 72 reference = popis s javnih stranica usluga (nije ukupan broj) → kako to pisati; (2) tekstovi s postojeće stranice prenijeti i uređeni za: SECAP, plan rasvjete, AP EnU, ISGE, klimatsko potvrđivanje, zelena urbana obnova (zakonska osnova, rokovi, što dobivate) — samo iz rea-sjever.hr i brošure; (3) višestambene zgrade (vodič/publika), radionica kao događaj (iz vijesti 1. 12. 2026.), poziv EnU-5/26 kao javni poziv (iz vijesti 8. 12. 2026.), tok savjetovanja građana (građani osnivača besplatno; ostali `[PROVJERITI]`); (4) poduzeća: 3 usluge s postojeće stranice; (5) tim i stručnost (iz „Naš tim” na rea-sjever.hr: imena i uloge koje su javne), za medije (kontakt `[PROVJERITI ime]`), EN partner stranice (About, Expertise, Team, Projects s ulogama). Format: jedna .md datoteka po stranici s poljima sadržajnog modela.

**I1-A3a (struktura, paralelno s A2, Opus):** mobilni izbornik s uslugama (4 grupe); stranica „Usluge” (sve usluge u 4 grupe + filtar publike); mobilna naslovnica kraća (karta na mobitelu sklopljena / sažetak + poveznica; uputa bez „mišem”); popravci poveznica (pretraga, „Za medije” = jedno odredište, „Studija slučaja”); ulaz „Poduzeća” vraćen u izbornik (8 stavki, dvije grupe); novi tipovi predložaka: događaj + prijava, javni poziv (detalj), tim/stručnost, za medije, publika poduzeća, EN projekt/EN about — s privremenim sadržajem `[u pripremi]` koji A3b zamjenjuje.

**I1-A3b (nakon A2, Sonnet):** popuniti predloške sadržajem iz `02_strategija/sadrzaj/`; drugi primjer predloška usluge (SECAP) + klimatsko potvrđivanje; višestambene zgrade; tok „Zakažite savjetovanje”; build svih, provjere (axe, H1, 320 px, dodir, JS, mrtve poveznice prema popisu dopuštenih `#`).

**Regresija i ponovna procjena:** A5 brza tehnička provjera svih predložaka + A6 ponovno samo za S2–S7 (čisti kontekst, bez uvida u ovaj plan).
