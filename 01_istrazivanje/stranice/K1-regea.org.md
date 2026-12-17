---
agent: A1 (istraživač)
klaster: K1
datum: 2026-12-17
model: sonnet
metoda: WebFetch (sažetak sadržaja) + curl izvornog HTML-a naslovnice (strukturirani podaci, alt, hreflang, canonical). Nije korišten preglednik: vizualni dojam, brzina, CWV i kontrast NEPROVJERENI.
url: https://www.regea.org/
dubina: detaljno
razlog odabira: hrvatska regionalna energetska agencija (Sjeverozapadna Hrvatska), osnivači županije i grad: najbliži organizacijski pandan REA Sjever u HR; poznata korisnicima.
---
# REGEA (Regionalna energetska agencija Sjeverozapadne Hrvatske)

## Činjenice (izvor: WebFetch + curl, https://www.regea.org/, 17. 12. 2026.)
- **Navigacija:** Home, O nama, EU projekti, Dokumenti, Knjižnica, Kontakt + gumb "Pošalji upit". Izbornik se dvaput ponavlja u HTML-u.
- **Naslovnica:** hero "Rethinking energy" → "Što radimo?": četiri područja (Energija, Zgrade, Klima, Financije) → novosti → citat osnivača (blok se ponavlja) → šest istaknutih projekata s godinom i brojkama → kontakti (Zagreb, ured Bračak, medijski kontakt) → osnivači (četiri županije/grad) → podnožje (OIB, IBAN, SWIFT, privatnost).
- **Brojke:** PVMax/ELENA (EIB, preko 50 mil. EUR, oko 70 MW); D2Heat/LIFE (preko 150 mil. EUR planiranih ulaganja); SmartEPC rasvjeta Karlovac (oko 7 mil. EUR); energetski centar Bračak (3,2 mil. EUR, 2017.).
- **Publike:** nema podjele po publici; usluge su okrenute javnom sektoru i investicijama; građani nisu adresirani.
- **Resursi:** Dokumenti, Knjižnica, priručnik za obnovu zgrada javnog sektora (2024.). Alata/kalkulatora nema.
- **Povjerenje:** osnivači, citat imenovane osobe, EIB/EU programi, imenovan medijski kontakt.
- **AI:** vijest o usvajanju AI politike, strategije i smjernica (4. 12. 2026.); chatbota nema.
- **Strukturirani podaci (curl):** JSON-LD: GovernmentOrganization (+ ContactPoint, PostalAddress) i WebSite. hreflang prisutan (3 zapisa); canonical ispravan; HR + EN (/en/), tooltip prekidača je na hrvatskom ("Engleski").
- **Tehnički indikatori:** 1 × h1, 28 slika svih s alt atributom (5 praznih), skip-link vjerojatno prisutan (3 podudaranja).
- Slabosti iz sažetka: prazne ciljne poveznice na nekim karticama vijesti/projekata, copyright 2025 uz sadržaj iz 2026., logotipi bez alt teksta.

## Dobra praksa
1. Projekti predstavljeni brojkama i iznosima ulaganja (svaki s godinom).
2. Četiri jasna područja usluga na naslovnici.
3. Osnivači istaknuti kao dokaz legitimiteta (relevantno za REA Sjever: gradovi osnivači).
4. Gumb "Pošalji upit" stalno vidljiv.
5. Schema.org tip GovernmentOrganization + hreflang.

## Loša praksa / slabosti
- Nema ulaza po publici (općine / građani); duplicirani izbornik i blok "O nama".
- Prazne poveznice, zastarjeli copyright, nedosljedan jezik prekidača.
- Ne objašnjava što agencija nudi pojedinom JLS-u ni cijenu/besplatnost.

## Primjenjivost za REA Sjever: SREDNJA do VISOKA
Razlog (preporuka): dobar uzor za brojčano predstavljanje projekata i istaknute osnivače; ne preuzeti izostanak ulaza po publici. Usporedba važna jer korisnici JLS poznaju REGEA.

## Vizualna i mobilna provjera (dopuna)
_Metoda: preglednik u oblaku, 17. 12. 2026.; desktop 1440 px, "mobitel" = 500 px (najmanja širina koju preglednik dopušta, ne 390 px; svi testirani izgledi tada prelaze na mobilni raspored). Snimke su JPEG. Činjenice = viđeno na snimci; ocjene su subjektivne procjene; kontrast, brzina i CWV nisu mjereni (neprovjereno)._
Snimke: [desktop](../snimke/regea.org-desktop.jpg), [mobitel](../snimke/regea.org-mobile.jpg), [podstranica Energija desktop](../snimke/regea.org-energija-desktop.jpg), [mobitel](../snimke/regea.org-energija-mobile.jpg).
- **Prvi dojam (činjenica):** hero preko cijelog ekrana: lijeva polovica zasićeno plava s ogromnim bijelim sažetim naslovom "Rethinking energy", desna polovica zračna fotografija solarnog polja. Izbornik tankim svijetlim slovima preko fotografije, bijela "pilula" "Pošalji upit" kao stalni CTA u zaglavlju.
- **Hijerarhija i tipografija:** snažan vizualni identitet, ali hero (cijeli prvi ekran) kaže samo englesku krilaticu i jednu rečenicu; "Što radimo?" počinje tek ispod pregiba. Tanki izbornik preko fotografije teže se čita na svijetlim dijelovima slike (procjena).
- **Boja:** monokromna plava s bijelim tekstom, fotografija zelena; dosljedno na podstranici (isti plavi/fotografija hero).
- **Kolačići:** kartica lijevo dolje s tri jednaka gumba: "Postavke", "Odbij sve", "Prihvati sve". Najbolja praksa među snimljenima.
- **Pristupačnost:** plutajući tamni gumb "Pristupačnost" s desne strane.
- **Mobitel:** plavi hero s naslovom i hamburger ikonom (svijetloplava na plavom, mala), fotografija ispod; prvi ekran ne sadrži CTA (CTA "Pošalji upit" nije vidljiv u zaglavlju na mobitelu; sadržaj hamburgera nije otvaran, neprovjereno). Podstranica: naslov "Energija" je blago uvučen u odnosu na tekst ispod (nepodudarni rub).
- **Uočeni problemi (procjena):** puni hero troši cijeli prvi ekran; izbornik slabog kontrasta preko slike; nema vidljivog CTA na mobitelu.
- **Preporuka:** preuzeti stalni CTA u zaglavlju i jednako vrijedne gumbe kolačića; hero ograničiti na oko 60 % visine i dodati opis usluga ispod naslova.
