---
agent: A1
klaster: K2
url: https://www.ramboll.com/management-consulting/energy-and-infrastructure
datum: 2026-12-17
model: sonnet
razlog_odabira: Vodeći nordijski inženjerski konzultant u energetici; sektorska stranica + studija slučaja s kvantificiranim rezultatima; uzor u struci i lokalna samouprava kao klijent (toplinarstvo)
dubina: detaljno
---

# Ramboll — sektorska stranica Energy & Infrastructure i studija slučaja Taarnby

Izvori: [sektorska stranica](https://www.ramboll.com/management-consulting/energy-and-infrastructure), [studija slučaja](https://www.ramboll.com/projects/energy/taarnby-city-of-smart-solutions); pristup 2026-12-17. Metoda: WebFetch (tekstualni izvadak); vizualni dojam, izvedba i JSON-LD **nisu provjereni**.

## Činjenice
**Informacijska arhitektura.** Glavni izbornik: četiri tematska ulaza (dekarbonizacija, otpornost i življivost, resursi i kružno gospodarstvo, bioraznolikost), zatim Insights, Sectors, Expertise, Careers, About us, Contact; prekidač regija/država (Global, Americas, APAC, DK, FI, DE, NO, SE, UK&IE). Taksonomija se preklapa (Sectors / Industries / Services).
**Struktura stranice usluge.** H1 + jedna rečenica + gumb „Engage with us"; uvodni odlomak; pet blokova usluga (strategija, proizvodnja i OIE, zelena goriva, infrastruktura/pohrana, CCUS); „Fact" okvir s brojkama (2.500+ tehničkih stručnjaka); kartice Industries/Services; kontakt s jednom imenovanom osobom (Market Director) i prijava na newsletter. Na sektorskoj stranici nema studija slučaja, samo poveznica na Projects.
**Studija slučaja (Taarnby).** Struktura: sažetak → „Project details" → narativ s citatom naručitelja → popis koristi → „Fact" okviri → povezani projekti → kontakt (ime, funkcija, telefon) → newsletter. Kvantificirani rezultati: ~80 mil. DKK uštede u odnosu na alternativu (bez metode), 25 % niži investicijski trošak, 60 % potražnje za toplinom velikih zgrada u općini, snage dizalica topline 6,2 MW grijanje / 4,5 MW hlađenje, završeno 2020. Povjerenje: imenovani naručitelj i citirani direktor, nagrada European Heat Pump Association 2020.
**AI.** Nema AI proizvoda; AI samo kao tema usluge digitalne transformacije.
**SEO.** Canonical, meta opis, OG/Twitter; og:type „article" na stranici usluge (vjerojatna greška); JSON-LD u izvadku nije vidljiv (neprovjereno).
**Pristupačnost.** „Skip to content", alt tekstovi opisni; preskakanje razina naslova (H1→H4→H5); ponavljajući linkovi „Learn more about…"; podebljani tekst umjesto naslova.
**Loša praksa.** Duplicirana navigacija, generički CTA („Click to explore"), nasumični artefakti („Continue", tag-manager URL kao tekst), nema obrasca za upit (samo mailto/telefon/kontakt stranica), rezultati bez metodologije.

## Pretpostavke
- Dvije razine (sektor → projekt) i „Fact" okviri uz izvor rade jer čitatelj iz sažetka dobiva brojku prije narativa.

## Preporuke
- Preuzeti: predložak studije slučaja (sažetak, brojke, citat naručitelja, imenovani kontakt, povezani projekti). Za REA Sjever: JLS kao naručitelj uz njegovo odobrenje, rezultat izražen u kWh/€/CO₂ uz metodu i godinu.
- Izbjeći: duplicirani izbornici, preklapajuća taksonomija, rezultati bez metode, preskakanje naslova.

## Subjektivne procjene
- Sektorska stranica je „korporativna" i generička; studija slučaja je znatno jača od sektorske stranice.

## Primjenjivost za REA Sjever
**Srednja do visoka (obrazac studije slučaja); niska za globalnu navigaciju.** Razlog: agencija ima manje usluga i drugačiju publiku, ali kvantificirana studija slučaja s imenovanim naručiteljem izravno jača povjerenje JLS-ova.

## Neprovjereno
Brzina, mobilno iskustvo, JSON-LD, stvarna vidljivost u AI odgovorima.

## Vizualna i mobilna provjera (dopuna)
_Metoda: preglednik u oblaku, 17. 12. 2026.; desktop 1440 px, "mobitel" = 500 px (najmanja širina koju preglednik dopušta, ne 390 px; svi testirani izgledi tada prelaze na mobilni raspored). Snimke su JPEG. Činjenice = viđeno na snimci; ocjene su subjektivne procjene; kontrast, brzina i CWV nisu mjereni (neprovjereno)._
Snimke: [desktop](../snimke/ramboll.com-desktop.jpg), [mobitel](../snimke/ramboll.com-mobile.jpg), [podstranica Energy desktop](../snimke/ramboll.com-energy-desktop.jpg), [mobitel](../snimke/ramboll.com-energy-mobile.jpg).
- **Prvi dojam (činjenica):** hero-karusel preko cijelog ekrana, tamna slika čiste sobe, naslov vrlo tankim bijelim slovima, plavi CTA "Get the guide"; kontrola "Pause" u kutu (usklađeno sa zahtjevom WCAG 2.2.2 za pomične sadržaje). Prvo se prikazuje središnji Cookiebot modal koji zatamnjuje stranicu: "Use necessary cookies only" (obris) i "Allow all cookies" (ispunjeno), uz prekidače po kategorijama.
- **Hijerarhija:** bijela traka s izbornikom (Sustainable change, Insights, Sectors, Expertise, Careers) i sekundarnim (About us, Contact, Global, pretraga); logotip kao bijela pločica. Podstranica Energy: breadcrumb "Homepage", tanki H1, uvod, plavi CTA "Engage with us".
- **Tipografija i boja:** vrlo tanka težina naslova na fotografijama; na svijetlim slikama (podstranica na mobitelu) čitljivost je oslabljena (procjena). Paleta: siva/bijela s jednom plavom.
- **Stalni CTA:** plutajući plavi gumb "Contact us" (desktop) odnosno ikona razgovora (mobitel) na obje stranice; na mobitelu prekriva dio teksta u donjem desnom kutu.
- **Mobitel:** hamburger i pretraga u zaglavlju; hero slika izgleda blago mutno (niža razlučivost, procjena); okrugli gumb postavki kolačića lijevo dolje.
- **Uočeni problemi (procjena):** tanki tekst na fotografiji; modal blokira cijelu stranicu pri prvom posjetu; hero ne govori što se radi dok se ne dođe do H1 ispod.
- **Preporuka:** zadržati stalni "Contact us" i kontrolu pauze; za naslove na slikama koristiti punu težinu fonta i tamni pokrivač.
