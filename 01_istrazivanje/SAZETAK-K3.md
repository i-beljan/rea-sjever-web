# Sažetak K3 — javne institucije, istraživačke organizacije, edukacija korisnika
Agent A1, 2026-12-17. Analizirano 6 stranica (+1 poddio): 2 detaljno, 4 kratko. Brief traži 6 stranica za K3; ukupni cilj ≥ 20 preko klastera.

## Ključni nalazi
1. Javne stranice organiziraju se po internoj strukturi, ne po korisniku — [FZOEU](stranice/K3-fzoeu.hr.md), [EIHP](stranice/K3-eihp.hr.md). Najviše korisnih rezultata daju portali sa 6-koračnim putem ([France Rénov'](stranice/K3-france-renov.gouv.fr.md)).
2. FZOEU blokira zumiranje (`user-scalable=no`, potvrđeno curlom) i nema `lang` na `<html>`; strukturiranih podataka nema ni na jednoj od provjerenih naslovnica (FZOEU, EIHP, France Rénov').
3. Generički CTA ("Saznajte više", "more info", "Pročitaj više") ponavlja se na EIHP, Fraunhofer i FZOEU.
4. [GOV.UK](stranice/K3-gov.uk.md): jedan primarni CTA, telefonska alternativa, vidljivi datumi, jasno navedeno tko se uslugom ne može služiti.
5. [Verbraucherzentrale](stranice/K3-verbraucherzentrale-energieberatung.de.md): formati savjetovanja (ured, telefon, online, kuća, povratni poziv) prikazani zajedno; upozorenje: cijena nejasna.
6. [Fraunhofer ISE](stranice/K3-ise.fraunhofer.de.md): javni podatkovni alat kao dokaz stručnosti; prekompleksna navigacija.

## Obrasci za preuzimanje
- Putovi po korisniku (JLS, građani, poduzetnici) + jedan primarni CTA po stranici.
- Linearni "korak po korak" (savjetnik > mogućnosti > potpore > provedba).
- Besplatno savjetovanje s izborom kanala i jasnom cijenom/uvjetima.
- Brojke uz izvor i datum; datum zadnje izmjene; transparentnost (zapisnici, dokumenti).
- Upozorenje na prijevare (kao France Rénov').

## Obrasci za izbjegavanje
- Usluge unutar "O nama"; "#" roditelji u izborniku; generički CTA; blokada zuma; PDF umjesto landing stranice; stari copyright; miješanje HR/EN; dvije paralelne taksonomije; duplirani URL-ovi.

## Primjenjivost za REA Sjever
Visoka: France Rénov', GOV.UK, Verbraucherzentrale (modeli puta i savjetovanja). Srednja: EIHP, Fraunhofer (podaci, razdioba projekata). FZOEU: kontekst, ne uzor.
Postojeća REA stranica ima JSON-LD (WebPage, Organization, SearchAction), što je više od svih provjerenih K3 stranica, ali bez FAQ ili Service sheme.

## Ograničenja
Brzina, kontrast i tipkovnička navigacija nisu mjereni; snimke nisu rađene; većina analiza temelji se na WebFetch sažecima, a ne na izravnoj provjeri HTML-a (curl radio samo na FZOEU, France Rénov', EIHP).

## Dopuna (preglednik, 17. 12. 2026.)
Vizualno provjeren [FZOEU](stranice/K3-fzoeu.hr.md): vremenska crta poziva s datumima je dobar obrazac; tekst plakata u slici postaje nečitak na mobitelu; stranice usluga su guste, bez sažetka i CTA-a. Dodan [BBG](stranice/K3-bbg.gv.at.md): "Neu hier?" put kupac/dobavljač, kartica za općine, pokazatelji s definicijama i protumito oznaka; energija na naslovnici nije potvrđena. EIHP vidi K2.
