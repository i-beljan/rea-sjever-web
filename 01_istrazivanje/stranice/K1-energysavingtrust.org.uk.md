---
agent: A1 (istraživač)
klaster: K1
datum: 2026-12-17
model: sonnet
metoda: WebFetch (sažetak sadržaja) + curl izvornog HTML-a naslovnice (strukturirani podaci, alt, hreflang, canonical). Nije korišten preglednik: vizualni dojam, brzina, CWV i kontrast NEPROVJERENI.
url: https://energysavingtrust.org.uk/
dubina: detaljno
razlog odabira: vodeća britanska organizacija za savjetovanje o energiji, jasno razdvojeni "dom" i "poslovne usluge", posebna stranica za lokalne vlasti sa studijama slučaja i obrascem upita. Curl je blokiran (HTTP 403), pa se analiza temelji na WebFetch sažetku.
---
# Energy Saving Trust (UK)

## Činjenice (izvori: WebFetch https://energysavingtrust.org.uk/ i https://energysavingtrust.org.uk/business-services/local-authorities/, 17. 12. 2026.)
- **Navigacija:** Who we are; Business services (po sektoru: Local authorities, Finance, Energy and utility providers; i po vrsti usluge); Energy at home; Low carbon travel; Blog; News and events; Policy; Contact. Odabir regije (England, NI, Scotland, Wales, International); sadržaj po regiji traži kolačiće za postavke.
- **Naslovnica:** hero "Turning climate ambition into action" s dva CTA (Business services / Save energy at home) → tri članka za kućanstva → whitepaper → partnerske publike → brojke: 104.000 ljudi savjetovano, 152 mil. GBP zajmova i potpora, 1.145 izvješća za poduzeća → blogovi → podnožje s politikama (uvjeti, privatnost, kolačići, izjava o pristupačnosti).
- **Stranica za lokalne vlasti:** hero "Trusted net zero solutions for your local authority" + CTA "Get in touch today"; mreža usluga (analiza stambenog fonda, modeliranje, administriranje poticaja, uključivanje zajednica, mapiranje podataka...); pet blokova (Warm Homes, Local Energy Delivery Assessment označen kao besplatan, one-stop shop, alat Homewise, mobilnost); tri studije slučaja (Dorset, Leicester, Waltham Forest) s jednom rečenicom rezultata; jedini tvrdi broj: 455 GBP godišnje uštede stanara (Waltham Forest); odjeljak "Begin with a free consultation"; obrazac: ime, poslovni e-mail, naziv lokalne vlasti, obvezan izbornik usluga (8 opcija), slobodan tekst, pristanak s rokom čuvanja podataka 7 godina. Stranica ažurirana 11. 11. 2026.
- **Alati:** poveznica na "calculators and tools" za dom; digitalni alat Homewise u studijama slučaja.
- **Povjerenje:** "30+ godina", imenovani klijenti, FCA napomena i broj tvrtke u podnožju. Nema svjedočanstava ni certifikata.
- **Pristupačnost:** "Skip to main content", izjava o pristupačnosti u podnožju. Ostalo neprovjereno.
- **AI:** nema. **FAQ:** nema na naslovnici.

## Dobra praksa
1. Stranica za lokalne vlasti kao "landing page": problem → usluge → dokazi (3 imenovane studije) → besplatni prvi razgovor → obrazac s izbornikom usluge.
2. Brojke utjecaja na naslovnici.
3. Izričito okvirenje "besplatna prva konzultacija" smanjuje prag kontakta.
4. Obrazac prikuplja kontekst (lokalna vlast, vrsta usluge) i otvoreno navodi rok čuvanja podataka.

## Loša praksa / slabosti
- Naslov "Our national impact" bez sadržaja; Infogram ugrađen bez tekstualne alternative (iz sažetka).
- Odabir regije vezan uz kolačiće.
- Usluge u obliku neveznih popisa bez poveznica.

## Primjenjivost za REA Sjever: VISOKA (za stranicu usluge za JLS)
Razlog (preporuka): obrazac stranice za lokalne vlasti i obrazac upita izravno su prenosivi; agencija ima više dokumentiranih referenci (projekti, SECAP, ISGE) koje treba pretvoriti u studije slučaja s brojkama [PROVJERITI brojke prije objave].

## Vizualna i mobilna provjera (dopuna)
_Metoda: preglednik u oblaku, 17. 12. 2026.; desktop 1440 px, "mobitel" = 500 px (najmanja širina koju preglednik dopušta, ne 390 px; svi testirani izgledi tada prelaze na mobilni raspored). Snimke su JPEG. Činjenice = viđeno na snimci; ocjene su subjektivne procjene; kontrast, brzina i CWV nisu mjereni (neprovjereno)._
Snimke: [desktop](../snimke/energysavingtrust.org.uk-desktop.jpg), [mobitel](../snimke/energysavingtrust.org.uk-mobile.jpg), [podstranica Energy at home desktop](../snimke/energysavingtrust.org.uk-energy-at-home-desktop.jpg), [mobitel](../snimke/energysavingtrust.org.uk-energy-at-home-mobile.jpg). Podstranica je "Energy at home" (ne stranica za lokalne vlasti iz analize).
- **Prvi dojam (činjenica):** bijelo zaglavlje s riječnim znakom, osam stavki izbornika i jedini obojeni gumb "Subscribe to newsletter" (grimizni). Hero: tamna fotografija s bijelim naslovom, desno dvije bijele kartice sa strelicom ("Business services", "Save energy at home"), dakle dva ulaza po publici u prvom ekranu.
- **Tipografija i boja:** geometrijski groteskni font, krupni naslovi; paleta crna, bijela, zelena (podstranica) i grimizna za CTA. Bijeli tekst na tamnom pokrivaču fotografije je čitljiv (procjena).
- **Podstranica:** svijetlozelena sekundarna traka ("I'm looking for...", "Home energy advice", "Heat pumps", "Financial support...", "Energy saving calculators and tools"), zeleni hero s tamnim tekstom, blok "At a glance" iznad pregiba. Alati su dakle istaknuti u sekundarnoj navigaciji.
- **Kolačići:** banner se pojavljuje s odgodom (nakon učitavanja); na prvoj razini samo "Allow all cookies" (crno, naglašeno) i "Cookie settings" (tamno sivo), bez gumba "odbij". Na desktopu je kartica desno preko sadržaja, na mobitelu zauzima oko trećine ekrana. Slabija praksa od Energieinstituta.
- **Mobitel:** zaglavlje s ikonama "Search" i "Menu" s tekstualnim oznakama (dobro); hero naslov i kartice u jednom stupcu; prva kartica vidljiva iznad pregiba.
- **Uočeni problemi (procjena):** nema "odbij kolačiće" na prvoj razini; odgođena pojava bannera može pomaknuti sadržaj (CLS nije mjeren).
- **Preporuka:** za REA Sjever preuzeti dva ulaza u heroju i sekundarnu traku s alatima; kolačiće riješiti s jednako istaknutim "Odbij".
