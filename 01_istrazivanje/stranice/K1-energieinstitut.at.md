---
agent: A1 (istraživač)
klaster: K1
datum: 2026-12-17
model: sonnet
metoda: WebFetch (sažetak sadržaja) + curl izvornog HTML-a naslovnice (strukturirani podaci, alt, hreflang, canonical). Nije korišten preglednik: vizualni dojam, brzina, CWV i kontrast NEPROVJERENI.
url: https://www.energieinstitut.at/
dubina: detaljno
razlog odabira: regionalna agencija (Vorarlberg) s jasnom podjelom publike (građani / poduzeća / općine / škole) i nizom brojki; usporedivo područje usluga (savjetovanje, općinski program e5). Prepoznatost u struci: pretpostavka, nagrade nisu provjeravane.
---
# Energieinstitut Vorarlberg

## Činjenice (izvor: WebFetch + curl, https://www.energieinstitut.at/, 17. 12. 2026.)
- **IA/navigacija:** gornja traka s četiri publike: Privatpersonen, Unternehmen, Gemeinden, KIGA & SCHULE; uz to pretraga i "Über uns". Podnožje: Impressum, Datenschutz, obrazac za prijavu nepravilnosti (HSchG), YouTube, LinkedIn.
- **Naslovnica:** hero kampanje (baterijski spremnici uz FNE) → pločice tema za građane (zamjena kotla, savjetovanje, predavanja, poticaji, online alati) → kalendar događanja (5) → 3 vijesti → brojčani blokovi → tematske pločice → prijava na newsletter s odvojenim opcijama "Allgemein" i "Unternehmen".
- **Općine vs. građani:** građani dobivaju većinu naslovnice; općine imaju vlastiti odjeljak (https://www.energieinstitut.at/gemeinden) s četiri bloka: e5-Landesprogramm, Services/Beratung/Förderungen, Maßnahmen und Projekte, KEM- i KLAR!-regije; zasebna stranica tima koji skrbi o općinama; kriterijski katalog e5 i popis e5 općina kao alati/dokumenti.
- **Besplatno savjetovanje:** opisano kao "produktneutral" i "fast immer kostenlos"; CTA "Ich möchte zurückgerufen werden" (zahtjev za povratni poziv) i "Zur Energieberatung anmelden" (vanjski sustav rezervacije).
- **Brojke:** 150 općinskih programa poticaja; 94 % korisnika savjetovanja kaže da su očekivanja u potpunosti ispunjena; oko 50 e5 općina; osnovan 1985. (izvor brojki je stranica; metodologija ankete nije navedena).
- **Alati:** Förderkompass (pretraživač poticaja), kalkulator e-mobilnosti EMIL, "Werkzeugkasten" online alata. Karte nisu uočene.
- **Povjerenje:** godina osnutka, adresa, logotipi članova/financijera (energie autonomie vorarlberg, illwerke vkw, vorarlbergnetz, Raiffeisen).
- **FAQ:** nema na naslovnici.
- **AI:** nema chatbota; uz uvodni naslov oznaka "KI generiert" (označavanje AI-generiranog teksta; potvrđeno i u HTML-u).
- **Višejezičnost:** njemački; "English Version" vodi na zaseban engleski dio.
- **Strukturirani podaci (curl):** na naslovnici nije pronađen JSON-LD. canonical i og:title postoje; hreflang nema.
- **Tehnički indikatori (curl, približno):** 1 × h1, viewport meta postoji, 54 img od kojih 14 bez atributa alt i 5 s praznim alt-om; skip-link nije pronađen.

## Dobra praksa
1. Četiri ulaza po publici u glavnoj navigaciji; općine imaju kompletan, zaseban "paket" (program, savjetovanje, projekti, regije, tim).
2. Brojke povjerenja (94 %, 150 programa) blizu savjetovanja.
3. Poruka "neutralno i gotovo uvijek besplatno" + dvije vrste CTA (povratni poziv / prijava).
4. Odvojene newsletter liste za građane i poduzeća.
5. Transparentno označavanje AI teksta.

## Loša praksa / slabosti
- Naslovnica gotovo potpuno okrenuta građanima; općine se nalaze tek jednim klikom.
- Nema FAQ-a ni strukturiranih podataka; alt-tekstovi izostaju na dijelu slika (curl brojanje, treba potvrditi u pregledniku).
- Savjetovanje vodi na vanjski sustav rezervacije (prekid putanje).

## SEO/GEO/AEO, pristupačnost, brzina
- Vidi indikatore gore. Pristupačnost (kontrast, tipkovnica) i brzina: **neprovjereno**.

## Primjenjivost za REA Sjever: VISOKA
Razlog (preporuka): ista logika "ulaz po publici" prirodno pokriva REA Sjever (JLS-ovi, građani/suvlasnici, poduzeća); poseban općinski paket s timom i programom odgovara usluzi SECAP/ISGE/OJN. Izbjeći: naslovnicu pretežno za jednu publiku ako je glavni klijent JLS.
