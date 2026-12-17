# Brief F1 · prvi val istraživanja · 17. 12. 2026.

Zajedničko za sve klastere (K1–K3):

- Cilj: benchmark za novu web stranicu REA Sjever (regionalna energetska agencija; korisnici: JLS-ovi — gradonačelnici, načelnici, pročelnici —, javne ustanove i poduzeća, građani i suvlasnici višestambenih zgrada, poduzetnici, međunarodni projektni partneri, stručna javnost). Usluge agencije: vidi `ulazi/` i rea-sjever.hr.
- Ukupno ≥ 20 stranica preko tri klastera; 8 detaljno (sve točke analize iz definicije uloge), ostale kraće (naslovnica, IA, usluge, povjerenje, CTA, jedna dobra i jedna loša praksa).
- Kriteriji odabira: (1) relevantnost za energetsku agenciju ili javnu stručnu organizaciju, (2) prepoznato kvalitetno rješenje (nagrade, uzor u struci, ili jasno vidljiva kvaliteta — navedi koji razlog), (3) raznolikost (ne pet sličnih). Uz svaku stranicu napiši zašto je odabrana.
- Format datoteke po stranici: `01_istrazivanje/stranice/<klaster>-<domena>.md` sa zaglavljem iz `00_projekt/HANDOFF_PREDLOZAK.md` (skraćenim: agent, klaster, url, datum, razlog odabira, dubina detaljno/kratko).
- Izvori: dodaj redak u `01_istrazivanje/izvori-<klaster>.csv` (url;naslov;datum_pristupa;klaster).
- Snimke zaslona: samo ako imaš preglednik i samo ako bitno pomažu; najviše 2 po stranici, u `01_istrazivanje/snimke/`. Inače opiši vizualne nalaze riječima.
- Na kraju napiši `01_istrazivanje/SAZETAK-<klaster>.md` (≤ 600 riječi): 5–8 ključnih nalaza s poveznicama na datoteke stranica, obrasci koje vrijedi preuzeti, obrasci koje treba izbjegavati, primjenjivost za REA Sjever.
- Vrijeme: drži se opsega; ne širi istraživanje izvan klastera.

## K1 — Energetske agencije i javne energetske institucije (8 stranica, 4 detaljno)

Obvezno: barem 2 regionalne energetske agencije iz Hrvatske i barem 2 iz Slovenije ili Austrije (male agencije s usporedivim uslugama za lokalnu samoupravu i građane), plus vodeće europske nacionalne ili regionalne agencije poznate po dobrom savjetovanju građana i podršci općinama (npr. Energy Saving Trust, dena, Energieinstitut Vorarlberg, eNu, Energieagentur Steiermark — provjeri i odaberi sam). Posebno: kako predstavljaju usluge za općine naspram usluga za građane, besplatno savjetovanje, javnu nabavu, projekte i rezultate (brojke), alate (kalkulatori, karte).

## K2 — Konzultantske, inženjerske i tehnološke organizacije (6 stranica, 2 detaljno)

Organizacije koje složene stručne usluge predstavljaju jasno i uvjerljivo (inženjerski konzultanti u energetici i održivosti, tehnološke tvrtke u energetici). Posebno: struktura stranice usluge, studije slučaja s rezultatima, izgradnja stručnog autoriteta (autori, publikacije), put od sadržaja do upita (CTA, obrasci), integracija AI alata.

## K3 — Javne institucije, istraživačke organizacije i edukacija korisnika (6 stranica, 2 detaljno)

Javne institucije i istraživačke organizacije koje dobro povezuju stručnost i edukaciju korisnika (npr. dizajnerski sustavi javne uprave, istraživački instituti za energiju, nacionalni fondovi za energetsku učinkovitost — uključi FZOEU kao hrvatski kontekst koji korisnici već poznaju). Posebno: pristupačnost, jednostavnost jezika, vodiči korak po korak, FAQ, strukturirani podaci, pretraga, višejezičnost, zastarjela i loša praksa.

## K4 — Metodologija (bez benchmarka stranica)

Izlazi u `01_istrazivanje/metodologija/`: `seo-geo-aeo.md`, `pristupacnost.md`, `pravni-okvir.md`, `ai-integracije.md`, `performanse.md`, te `SAZETAK-K4.md` (≤ 600 riječi).
- SEO/GEO/AEO: što je dokazano (službena dokumentacija tražilica, Schema.org, istraživanja s metodologijom) naspram eksperimentalnog; što se konkretno preporučuje za organizaciju poput REA Sjever (vrste Schema, struktura odgovora, autorstvo, lokalni SEO, višejezičnost/hreflang).
- Pristupačnost: WCAG 2.2 AA — što je novo u 2.2 i kako testirati; hrvatski Zakon o pristupačnosti mrežnih stranica i programskih rješenja za pokretne uređaje tijela javnog sektora (NN 17/19) i Direktiva (EU) 2016/2102: na koga se odnosi (utvrdi kriterije za „tijelo javnog sektora” i je li vjerojatno da se odnosi na agenciju koju su osnovali gradovi — označi kao procjenu), izjava o pristupačnosti, nadzorno tijelo.
- Pravni okvir: GDPR i kolačići u Hrvatskoj (AZOP), pravo na pristup informacijama (obvezne objave), objave vezane uz javnu nabavu.
- AI integracije na stranicama javnih i stručnih organizacija: chatbotovi (RAG nad vlastitim sadržajem), pretraga, kalkulatori; rizici (netočni odgovori, GDPR, trošak) i dobre prakse.
- Performanse: aktualni Core Web Vitals pragovi i metrike (INP), kako mjeriti laboratorijski i terenski.
Svaka tvrdnja s izvorom; zakone citiraj s brojem NN i poveznicom na službeni izvor.
