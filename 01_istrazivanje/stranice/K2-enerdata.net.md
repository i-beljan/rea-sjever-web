---
agent: A1
klaster: K2
url: https://www.enerdata.net/
datum: 2026-12-17
model: sonnet
razlog_odabira: Tehnološko-savjetodavna tvrtka u energetici (podaci, prognoze, alati); primjer povezivanja besplatnog alata, sadržaja i upita; različit model od klasičnog konzultanta
dubina: detaljno
---

# Enerdata — naslovnica i stranica Reference

Izvori: [naslovnica](https://www.enerdata.net/), [reference](https://www.enerdata.net/about-us/references.html); pristup 2026-12-17. Metoda: WebFetch (tekstualni izvadak); vizualni dojam i izvedba nisu provjereni.

## Činjenice
**IA.** Products & Solutions, Consulting & Expertise, Decarbonisation Pathways, Sectors, Resource Centre, About Us (mega-izbornici); prekidač s 7 jezika; prijava i klijentska platforma u zaglavlju.
**Ponuda.** Tri proizvoda (baze podataka, prognoze, tržišna inteligencija) uz podproizvode. Besplatna aplikacija „Yearbook" (60 zemalja/regija) kao ulazna točka za stručnu publiku.
**Studije slučaja.** Nisu na naslovnici; dostupne tek kroz About Us > References: popis ~10 stavki, tip „Case study" / „External publication", logo klijenta, naslov, „More". Rezultati nisu kvantificirani na popisu (detaljne stranice nisu pregledane).
**Autoritet.** „35 godina iskustva", 220+ klijenata (logo zid: ADEME, MMF, Svjetska banka…), Executive Briefs, dnevne vijesti.
**CTA.** „TALK TO AN EXPERT" (unaprijed ispunjen mailto, ne obrazac), „FREE TRIAL" (zasebna stranica).
**AI.** Nije prikazan kao značajka; samo tematski članak o potrošnji energije podatkovnih centara.
**Pristupačnost.** „Skip to main content", alt tekstovi uglavnom prisutni; nazivi ikona (npr. „mail", „arrow_upward") ispisani kao tekst što čitač zaslona može čitati naglas; tipfeleri u alt tekstu.
**Loša praksa.** Ponovljena navigacija i popis jezika, mega-izbornik s naizgled istim stavkama na dva mjesta, tipfeleri u tekstu, tag-manager URL kao vidljiv tekst, studije slučaja skrivene duboko u izborniku.

## Pretpostavke
- Besplatni alat/ažurni podaci djeluju kao „vrata" za upit; učinak na konverziju nije poznat.

## Preporuke
- Preuzeti: besplatan koristan alat ili podatak kao ulaz u uslugu (za REA Sjever npr. kalkulator/karta iz ISGE podataka, ako postoje podaci i odobrenje); tip sadržaja označen oznakom (studija slučaja / publikacija).
- Izbjeći: studije slučaja zakopane u „About"; mailto kao jedini CTA (nema praćenja ni prethodne kvalifikacije upita); ikone kao tekst.

## Subjektivne procjene
Snažan „proizvodni" položaj, ali slab prikaz dokaza; model proizvoda nije izravno prenosiv.

## Primjenjivost za REA Sjever
**Srednja.** Obrazac „besplatni alat → upit" i oznake tipova sadržaja primjenjivi; model prodaje podataka i prijave nije.

## Neprovjereno
Rezultati na pojedinim stranicama referenci, performanse, JSON-LD.

## Vizualna i mobilna provjera (dopuna)
_Metoda: preglednik u oblaku, 17. 12. 2026.; desktop 1440 px, "mobitel" = 500 px (najmanja širina koju preglednik dopušta, ne 390 px; svi testirani izgledi tada prelaze na mobilni raspored). Snimke su JPEG. Činjenice = viđeno na snimci; ocjene su subjektivne procjene; kontrast, brzina i CWV nisu mjereni (neprovjereno)._
Snimke: [desktop](../snimke/enerdata.net-desktop.jpg), [mobitel](../snimke/enerdata.net-mobile.jpg), [podstranica Consulting desktop](../snimke/enerdata.net-consulting-desktop.jpg), [mobitel](../snimke/enerdata.net-consulting-mobile.jpg).
- **Prvi dojam (činjenica):** zaglavlje s okruglim logotipom, velikim zaobljenim poljem za pretragu, jezik i "Log in"; ispod izbornik velikim slovima s padajućim strelicama. Hero fotografija (šuma i cesta) s bijelim naslovom i dva narančasta CTA: "TALK TO AN EXPERT", "FREE TRIAL". Na podstranici Consulting: hero s fotografijom i CTA "Discuss your project".
- **Tipografija i boja:** sažeti font za naslove, humanistički groteskni za tekst; naglasna narančasta (CTA, plutajući gumbi), teal i plava u identitetu. Bijeli tekst na narančastim gumbima djeluje slabijeg kontrasta (procjena, nije mjereno).
- **Plutajući elementi:** narančasti gumb s kuvertom (kontakt) i strelica prema vrhu, uz narančasto kolo za kolačiće lijevo dolje.
- **Kolačići (Axeptio):** pojavljuju se s odgodom; na mobitelu modal ima veliki narančasti "OK!" i manji bijeli "I want to choose", a mala podcrtana poveznica "Continue without consent" gore. Odbijanje nije jednako istaknuto kao prihvaćanje (slaba praksa).
- **Mobitel:** zaglavlje s ikonom računa i hamburgerom (pretraga nije vidljiva); hero slika se u trenutku snimke nije prikazala, hero je bio puna plava/narančasta ploha (vjerojatno odgođeno učitavanje slike, neprovjereno), što upućuje na provjeru LCP-a.
- **Uočeni problemi (procjena):** asimetrični gumbi pristanka; prazni hero do učitavanja slike.
- **Preporuka:** preuzeti dva CTA u heroju ("Razgovor sa stručnjakom" naspram besplatnog alata); izbjeći teške slike u heroju na mobitelu.
