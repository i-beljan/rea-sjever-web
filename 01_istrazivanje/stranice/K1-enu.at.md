---
agent: A1 (istraživač)
klaster: K1
datum: 2026-12-17
model: sonnet
metoda: WebFetch (sažetak sadržaja) + curl izvornog HTML-a naslovnice (strukturirani podaci, alt, hreflang, canonical). Nije korišten preglednik: vizualni dojam, brzina, CWV i kontrast NEPROVJERENI.
url: https://www.enu.at/
dubina: detaljno
razlog odabira: državna agencija (Donja Austrija) s tri ulaza po publici, širokim tematskim opsegom i ugrađenim alatom za pristupačnost; primjer velike agencije pod pokroviteljstvom pokrajine.
---
# Energie- und Umweltagentur NÖ (eNu)

## Činjenice (izvor: WebFetch + curl, https://www.enu.at/, 17. 12. 2026.)
- **Navigacija:** Was wir tun; Unsere Themen (Energie, Natur & Klima, Umwelt & Nachhaltigkeit); Unser Angebot (Privatpersonen, Gemeinden & Regionen, Unternehmen); Aktuelles; Termine; Über uns; eNu Akademie; uslužne poveznice: pretraga, shop, English Summary, društvene mreže.
- **Naslovnica:** promo baner → hero "Gemeinsam Zukunft möglich machen" → tri ulaza po publici → tri usluge (Energieberatung NÖ, Wir leben nachhaltig, Klimafit NÖ; vode na zasebne vanjske stranice) → tematske pločice → izjava pokrovitelja (politički dužnosnik) → promocija akademije → vijesti → događanja → kontakt i newsletter.
- **Publike:** građani, općine i regije, poduzeća; svaka ima sub-stranicu; naslovnica ne nudi sadržaj specifičan za publiku osim poveznica.
- **Besplatno savjetovanje:** stranica to ne navodi izričito; savjetovanje vodi na vanjsku stranicu.
- **Brojke rezultata:** nema (samo "15 godina", osnutak 2011.).
- **Alati:** nema kalkulatora; jedini interaktivni element je alatna traka za pristupačnost (OneTap): profili (slabovidnost, epilepsija, ADHD, slijepi), veličina fonta, razmak, kontrast, pomoć pri čitanju, prekidač DE/EN.
- **Povjerenje:** status agencije pokrajine, izjava pokrovitelja, tim, partneri i mreže, stranice Barrierefreiheit i Hinweisgeberschutz u podnožju.
- **Strukturirani podaci (curl):** JSON-LD prisutan (Organization, Article, BreadcrumbList, Person, SearchAction/EntryPoint, ImageObject): najbogatiji skup među agencijama K1. Naslovnica ima skip-link (9 podudaranja), 19 slika, sve s atributom alt (5 s praznim alt-om, što je ispravno za dekorativne). Hreflang nema.
- **Višejezičnost:** DE + "English Summary" (sažetak, ne puna verzija) .
- **AI:** oznaka "KI generiert" nađena u HTML-u (kontekst nije potvrđen).

## Dobra praksa
1. Tri jasna ulaza po publici na naslovnici.
2. Ugrađena alatna traka za pristupačnost + zasebna stranica Barrierefreiheit u podnožju.
3. Bogat JSON-LD uz autore (Person) i breadcrumbove.
4. Akademija/edukacija kao zaseban proizvod.

## Loša praksa / slabosti
- Usluge vode na zasebne vanjske domene (rascjepkan brend i putanja).
- Nema brojki rezultata ni dokaza učinka; nema alata; naslovnicom dominira promo-kampanja.
- Putanje izbornika i ulaza na naslovnici razlikuju se (zbunjujuće).
- Nije jasno je li savjetovanje besplatno.

## Primjenjivost za REA Sjever: SREDNJA
Razlog (preporuka): vrijedi preuzeti ulaze po publici, alatnu traku pristupačnosti i strukturirane podatke; izbjeći rascjepkanost na više domena i izostanak brojki. Opseg tema je širi od REA Sjever.

## Vizualna i mobilna provjera (dopuna)
_Metoda: preglednik u oblaku, 17. 12. 2026.; desktop 1440 px, "mobitel" = 500 px (najmanja širina koju preglednik dopušta, ne 390 px; svi testirani izgledi tada prelaze na mobilni raspored). Snimke su JPEG. Činjenice = viđeno na snimci; ocjene su subjektivne procjene; kontrast, brzina i CWV nisu mjereni (neprovjereno)._
Snimke: [desktop](../snimke/enu.at-desktop.jpg), [mobitel](../snimke/enu.at-mobile.jpg), [podstranica Gemeinden & Regionen desktop](../snimke/enu.at-gemeinden-desktop.jpg), [mobitel](../snimke/enu.at-gemeinden-mobile.jpg).
- **Prvi dojam (činjenica):** žuta obavijest preko cijele širine (zatvara se), plava traka s pretragom i društvenim mrežama, žuti kvadrat s logotipom, crni podebljani izbornik s padajućim strelicama i istaknutim plavim gumbom "eNu Akademie". Hero: fotografija preko cijele širine, naslov u tri plave zaobljene oznake (bijeli tekst), desno.
- **Hijerarhija:** odmah ispod herojа tri velike plave stavke "Privatpersonen | Gemeinden & Regionen | Unternehmen" sa strelicom; najjasniji put po publici među svim snimljenim agencijama. Žuta kartica s naslovom u serifnom (slab-serif) pismu.
- **Tipografija i boja:** kombinacija serifnog naslova i groteskog teksta; paleta plava, žuta i bijela, snažan kontrast (procjena, nije mjereno). Na podstranici sivi uvodni okvir, plava kartica s kosim izrezom slike.
- **Gustoća:** srednja; podstranica za općine je duga, ali strukturirana u kartice s imenovanim uslugama i oznakom "kostenlos".
- **Mobitel:** izbornik u hamburgeru, pretraga uvijek vidljiva; tri ulaza po publici slažu se u velike retke za dodir (dobro). Hero se smanji na malu sliku s oznakama. Plutajući gumb pristupačnosti (OneTap) u donjem desnom kutu na mobitelu prekriva dio sadržaja.
- **Kolačići:** banner nije prikazan u ovoj sesiji (neprovjereno zašto).
- **Uočeni problemi (procjena):** gornja žuta obavijest i plava traka troše visinu na malom ekranu; plutajući gumb prekriva sadržaj.
- **Preporuka:** preuzeti obrazac "tri ulaza ispod herojа" i serifni naslov kao izdvojen identitet; plutajući alat pristupačnosti smjestiti u zaglavlje.
