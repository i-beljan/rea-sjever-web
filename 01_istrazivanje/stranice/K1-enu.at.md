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
