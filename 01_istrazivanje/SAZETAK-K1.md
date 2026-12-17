# Sažetak K1: energetske agencije i javne energetske institucije
Agent A1, 17. 12. 2026. Osam stranica (4 detaljno, 4 kratko). Metoda: WebFetch + curl HTML naslovnice; preglednik nije korišten, pa su vizualni dojam, brzina, CWV i kontrast **neprovjereni**. Nagrade i "prepoznatost" nisu provjeravane; odabir se temelji na relevantnosti i vidljivoj kvaliteti. Ne dosežu 20 stranica sam klaster (K1 = 8 po briefu). Odbačeno zbog zastarjelih ili krivih podataka: dena.de i energieagentur.nrw (stari cache), reakvarner.hr (redirect), mea.com.hr (robots), energie-agentur.at (druga organizacija, Weststeiermark). Nedostaje Energieagentur Steiermark.

## Ključni nalazi
1. **Ulazi po publici su standard** kod uspješnijih agencija: [Energieinstitut](stranice/K1-energieinstitut.at.md) (4 ulaza, općine kao cjeloviti paket: program, savjetovanje, projekti, tim) i [eNu](stranice/K1-enu.at.md) (3 ulaza). Obje hrvatske agencije ([REGEA](stranice/K1-regea.org.md), [IRENA](stranice/K1-irena-istra.hr.md)) nemaju ni ulaze po publici ni opis usluga za JLS: tu je prostor za razlikovanje.
2. **Dokazi učinka**: najjači su Energy Saving Trust (104.000 savjetovanih, 152 mil. GBP) i Energieinstitut (94 % zadovoljnih); REGEA koristi iznose ulaganja po projektu. Većina drugih agencija nema brojki; KSSENA ima brojače na 0 ([KSSENA](stranice/K1-kssena.si.md)).
3. **Stranica usluge za lokalne vlasti** kod [Energy Saving Trust](stranice/K1-energysavingtrust.org.uk.md): problem → usluge → 3 imenovane studije → besplatna prva konzultacija → obrazac s izbornikom usluge. Najprenosiviji obrazac za JLS.
4. **Besplatnost** savjetovanja izričito navodi samo Energieinstitut ("fast immer kostenlos"); ostali ne navode ili skrivaju.
5. **Alati**: [KEA-BW](stranice/K1-kea-bw.de.md) (karta s 700+ unosa, pretraživač poticaja, kalkulator topline) i Förderkompass kod Energieinstituta; hrvatske i slovenske agencije bez alata.
6. **Pristupačnost**: eNu ima ugrađenu alatnu traku, KEA-BW poveznice za laganu i znakovnu jezik u zaglavlju; ostali izjavu u podnožju. Alt-atributi nedostaju na dijelu slika kod Energieinstituta i IRENE (curl).
7. **Strukturirani podaci**: bogat JSON-LD samo eNu (Organization, Article, Person, Breadcrumb, SearchAction); REGEA koristi GovernmentOrganization + hreflang; Energieinstitut i Energap bez JSON-LD-a. Nigdje nije uočen FAQ na naslovnici ni FAQPage markup (provjereno samo naslovnice).
8. **AI**: nitko nema chatbota; Energieinstitut i eNu označavaju "KI generiert"; REGEA je objavio AI politiku (vijest). Izvor za REA Sjever: transparentnost umjesto chatbota.

## Obrasci za preuzimanje
Ulazi po publici; zasebni općinski paket s imenovanim timom; brojke s godinom i izvorom; "besplatna prva konzultacija"; obrazac s izborom usluge; karta/pretraživač kao proizvod; pristupačnost u zaglavlju; oznaka AI sadržaja; osnivači istaknuti kao legitimitet.

## Obrasci za izbjegavanje
Usluge bez opisa (IRENA); duplicirani izbornici (REGEA, IRENA); prazne poveznice i zastarjeli copyright; rascjepkanost na više domena (eNu); brojači na 0 i canonical na predložak (KSSENA); Outlook SafeLinks u poveznicama (Energap); promo-kampanja umjesto usluga u hero-u.

## Primjenjivost za REA Sjever (preporuka)
Visoka: Energieinstitut (IA po publici), Energy Saving Trust (stranica usluge za JLS). Srednja do visoka: REGEA, KEA-BW. Srednja: eNu, Energap. Niska/upozorenje: IRENA, KSSENA. Brojke referenci REA Sjever treba preuzeti iz ulazi/ ili s rea-sjever.hr, inače [PROVJERITI].

## Dopuna (preglednik, 17. 12. 2026.)
Provjereni vizualni dojam i mobilni prikaz (500 px, najmanja dopuštena širina) za Energieinstitut, eNu, Energy Saving Trust i REGEA; dodani [Energie Agentur Steiermark](stranice/K1-ea-stmk.at.md) i [SEAI](stranice/K1-seai.ie.md). Novo: (1) najčišći put po publici je eNu (tri velike stavke ispod herojа, na mobitelu veliki retci); (2) kolačići: REGEA ima tri jednaka gumba, Energieinstitut "Alle ablehnen" odmah, Energy Saving Trust nema "odbij" na prvoj razini; (3) REGEA ima stalni CTA "Pošalji upit", ali hero zauzima cijeli ekran, a izbornik je tanak preko fotografije; (4) Energieinstitut na mobitelu ima dvostruki izbornik (traka koja se skrola + MENÜ) i prekinut telefonski broj; (5) Steiermark ima zaseban općinski izbornik, ali nema dokaza učinka i ima neispunjene predloške u banneru. Preostaje neprovjereno: kontrast (mjerenje), brzina i CWV.
