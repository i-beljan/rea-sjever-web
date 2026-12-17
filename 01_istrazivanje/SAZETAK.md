---
agent: A1
zadatak: sinteza istraživanja K1–K4
faza: F1
status: gotovo
datum: 2026-12-17
model: sonnet
ulazi: [SAZETAK-K1..K4.md, stranice/, metodologija/]
izlazi: [SAZETAK.md, benchmark.csv]
---

# Sinteza istraživanja F1

22 jedinstvene stranice (EIHP jednom). Pouzdanost: **D** dokazano (izravno viđeno u HTML-u/snimci ili službeni izvor), **O** opaženo na više stranica, **P** pojedinačni dojam. Tablica: [benchmark.csv](benchmark.csv).

## (a) Analizirane stranice

| Domena | Kl. | Dubina | Primjenj. | Ključni nalaz |
|---|---|---|---|---|
| [energieinstitut.at](stranice/K1-energieinstitut.at.md) | K1 | detaljno | visoka | Četiri ulaza po publici, cjelovit paket za općine |
| [energysavingtrust.org.uk](stranice/K1-energysavingtrust.org.uk.md) | K1 | detaljno | visoka | Stranica za lokalne vlasti: problem, studije, besplatni razgovor, obrazac |
| [enu.at](stranice/K1-enu.at.md) | K1 | detaljno | srednja | Tri velika ulaza ispod heroja; bogat JSON-LD; bez brojki |
| [regea.org](stranice/K1-regea.org.md) | K1 | detaljno | srednja-visoka | Projekti s iznosima, istaknuti osnivači; bez ulaza po publici |
| [ea-stmk.at](stranice/K1-ea-stmk.at.md) | K1 | kratko | srednja | Zaseban općinski izbornik; bez dokaza učinka |
| [energap.si](stranice/K1-energap.si.md) | K1 | kratko | srednja | Tri popisa usluga po publici; bez brojki |
| [irena-istra.hr](stranice/K1-irena-istra.hr.md) | K1 | kratko | niska (upozorenje) | Usluge neopisane; dobar blok transparentnosti |
| [kea-bw.de](stranice/K1-kea-bw.de.md) | K1 | kratko | srednja-visoka | Karta i pretraživač poticaja; pristupačnost u zaglavlju |
| [kssena.si](stranice/K1-kssena.si.md) | K1 | kratko | niska | Canonical na predložak teme, brojači na 0 |
| [seai.ie](stranice/K1-seai.ie.md) | K1 | kratko | srednja | Javna tijela zakopana; putanja po fazama za zajednice |
| [ramboll.com](stranice/K2-ramboll.com.md) | K2 | detaljno | srednja-visoka | Studija slučaja: brojke, citat naručitelja, imenovani kontakt |
| [enerdata.net](stranice/K2-enerdata.net.md) | K2 | detaljno | srednja | Besplatni alat kao ulaz u upit |
| [arup.com](stranice/K2-arup.com.md) | K2 | kratko | srednja | Stručnjaci s licem uz CTA |
| [element-energy.co.uk](stranice/K2-element-energy.co.uk.md) | K2 | kratko | niska | CTA „nazovite” bez broja |
| [sweco.se](stranice/K2-sweco.se.md) | K2 | kratko | srednja | CTA „zahtjev za ponudu” za javne naručitelje; EN djelomičan |
| [eihp.hr](stranice/K2-eihp.hr.md) ([K3](stranice/K3-eihp.hr.md)) | K2+K3 | detaljno | srednja | Snažan blok brojki; usluge pod „O nama” |
| [fzoeu.hr](stranice/K3-fzoeu.hr.md) | K3 | detaljno | visoka kao kontekst, niska kao uzor | Blokira zumiranje; dobra vremenska crta poziva |
| [france-renov.gouv.fr](stranice/K3-france-renov.gouv.fr.md) | K3 | kratko | visoka | Put u 6 koraka, upozorenje na prijevare |
| [design-system.service.gov.uk](stranice/K3-gov.uk.md) | K3 | kratko | visoka | Jedan primarni CTA, jasno naveden opseg |
| [verbraucherzentrale-energieberatung.de](stranice/K3-verbraucherzentrale-energieberatung.de.md) | K3 | kratko | visoka | Kanali savjetovanja uz bok; cijena nejasna |
| [ise.fraunhofer.de](stranice/K3-ise.fraunhofer.de.md) | K3 | kratko | srednja | Javni podatkovni alat kao dokaz; prekompleksna navigacija |
| [bbg.gv.at](stranice/K3-bbg.gv.at.md) | K3 | kratko | srednja | Put „Neu hier?”, kartica za općine, pokazatelji s definicijama |

## (b) Nalazi koji se ponavljaju

1. **Ulazi po publici** čine najjasniji put: Energieinstitut, eNu, Energap, Energy Saving Trust, France Rénov', BBG. Nemaju ih REGEA, IRENA, EIHP, FZOEU. **O**
2. **JLS se lako zakopa ili zanemari:** SEAI (druga razina, bez CTA-a), KEA-BW (građanski put nejasan), Steiermark (samo općine). Općine trebaju vlastiti paket s timom. **O**
3. **Dokaz učinka je slabost sektora:** bez brojki rezultata su eNu, KEA-BW, Energap, Steiermark, IRENA, KSSENA, Arup, Element, Sweco; brojke bez metode (Ramboll, BBG, EIHP bez izvora). Najbolji: Energy Saving Trust, Energieinstitut, REGEA. **O**
4. **Predložak studije slučaja** (sažetak, brojke, citat, kontakt, povezano): Ramboll, Energy Saving Trust (tri imenovane studije). **O** (dvije stranice)
5. **Uvjeti savjetovanja:** jasno besplatno samo Energieinstitut, Energy Saving Trust, France Rénov'; Verbraucherzentrale ima nejasnu cijenu; većina šuti. **O**
6. **CTA:** generički („Saznajte više”) na EIHP, FZOEU, Fraunhofer, Ramboll, BBG; CTA bez kontakta (Element); jedan primarni CTA i telefon (GOV.UK). **D** (pojedine stranice) / **O**
7. **Duplicirani izbornici i dvije taksonomije** na oko deset stranica (REGEA, IRENA, Ramboll, Arup, Enerdata, Sweco, FZOEU, Fraunhofer, BBG, Verbraucherzentrale). **O**
8. **Alat kao proizvod:** karta/pretraživač/kalkulator (KEA-BW, Energieinstitut, Fraunhofer, Enerdata, France Rénov', SEAI); HR i SI agencije ih nemaju. Utjecaj na konverziju nije poznat. **O**
9. **Pristupačnost:** FZOEU blokira zum (**D**, curl), plutajući gumbi prekrivaju sadržaj (EIHP, eNu, Ramboll), Steiermark bez izjave; KEA-BW ima lagani jezik i znakovni jezik u zaglavlju. **O**
10. **Higijena i zastarjelost:** © 2022 (EIHP), © 2025 (REGEA), staging poveznice, predlošci u bannerima, SafeLinks, canonical na predložak, FZOEU bez `lang`. **D** (curl, pojedinačno), uzorak **O**
11. **Kolačići:** jednak „Odbij” imaju REGEA i Energieinstitut; Energy Saving Trust i EIHP ga nemaju; Enerdata i Ramboll asimetrično. **D** (snimke)
12. **Prvi ekran i mobitel (500 px):** hero bez opisa usluge (REGEA), dvostruki izbornik (Energieinstitut), tanki naslovi na slikama (Ramboll); najbolje eNu (veliki retci). **P**

## (c) Preuzeti / izbjeći

**Preuzeti:** ulazi po publici s općinskim paketom i timom; stranica usluge za JLS s besplatnim prvim razgovorom i obrascem; studija slučaja s metodom, godinom i naručiteljem; kanali kontakta uz bok; put u koracima; upozorenje na prijevare; jedan primarni CTA; datum izmjene; osnivači kao legitimitet; jednaki „Odbij”; blok transparentnosti.

**Izbjeći:** usluge u „O nama”, „#” roditelji, duplicirani izbornici, generički CTA, rezultati bez metode, brojači na 0, kampanja umjesto usluga u heroju, pristanak za kolačiće bez „Odbij”, blokada zuma, plutajući widgeti preko sadržaja, miješanje HR/EN, PDF umjesto stranice.

## (d) Trendovi „ere AI-ja”

- **Dokazani:** Google za AI preglede ne traži posebnu optimizaciju, llms.txt se ne koristi (Google, 2. 12. 2026.); FAQ rich results ukinuti 7. 5. 2026. (sekundarni izvor); CWV p75 (LCP ≤ 2,5 s, INP ≤ 200 ms, CLS ≤ 0,1); GOV.UK Chat točnost 76 % → 90 % uz velik tim; Moffatt v. Air Canada (organizacija odgovara za chatbot; kanadska odluka).
- **Opaženi:** oznaka „KI generiert” (Energieinstitut, eNu); AI politika (REGEA); pretraga i alati umjesto chatbota; nijedna od 22 stranica nema AI asistenta; Pew (SAD): klik na poveznicu 8 % uz AI sažetak, 15 % bez.
- **Eksperimentalni/hype:** llms.txt (bez mjerljivog učinka, SE Ranking); GEO „do 40 %” (KDD 2024., laboratorij); Microsoftove preporuke (dobavljač); javni AI asistent za subvencije i pravne obveze u prvom izdanju.

## (e) Obvezni zahtjevi (iz K4; nije pravni savjet)

| Vrsta | Zahtjev |
|---|---|
| Zakon | ZPM NN 17/19: izjava o pristupačnosti, povratne informacije, odgovor u 15 dana, kazne 2.000–50.000 kn; REA Sjever vjerojatan obveznik (ZJN čl. 6(4)) **[PROVJERITI]**; nova stranica sukladna od objave |
| Zakon | ZEK NN 76/22 čl. 43(4): prethodna privola za nenužne kolačiće; GDPR: obavijest o obradi uz obrasce, službenik za zaštitu podataka |
| Zakon | ZPPI čl. 10, 11, 13: proaktivne objave, savjetovanja, službenik za informiranje; ZJN čl. 80(2) popis sukoba interesa, plan nabave i registar (EOJN, NN 86/26) |
| Zakon | AI Act čl. 50(1): obavijest o AI interakciji od 2. 8. 2026. (sekundarni izvor), ako asistent postoji |
| Norma | EN 301 549 v3.2.1 (WCAG 2.1) harmonizirana; zakon navodi V1.1.2 |
| Preporuka | Cilj WCAG 2.2 AA; ručni test i čitač zaslona; HTML kao primarni oblik dokumenata |
| Preporuka | JSON-LD (Organization/GovernmentOrganization, BreadcrumbList), hreflang hr/en + x-default, lokalni fontovi (licenca HK Grotesk **[PROVJERITI]**), RUM, proračun performansi |
| Preporuka | AI asistent tek nakon pretrage, kalkulatora i evaluacije; FAQ za korisnike, ne za Google |

## (f) Ograničenja

Kontrast, brzina i CWV konkurenata, tipkovnica i čitač zaslona nisu mjereni. „Mobitel” je 500 px, ne 390 px. Vizualno je provjereno samo osam stranica; ostale su tekstualni izvadci (WebFetch), pa JSON-LD i alt-ovi nisu provjereni za većinu K2/K3. Nagrade i poslovni uspjeh nisu provjeravani. Malo hrvatskih i malih tvrtki u uzorku; dena i NRW odbačeni (zastarjeli cache). GOV.UK je design system, ne energetska usluga. EUR-Lex tekstovi nisu dohvaćeni; AI Act i FAQ datumi su iz sekundarnih izvora. Pravni status agencije nepotvrđen.
