---
agent: A1 (istraživač)
klaster: K1
datum: 2026-12-17
model: sonnet
metoda: WebFetch (sažetak sadržaja) + curl izvornog HTML-a naslovnice (strukturirani podaci, alt, hreflang, canonical). Nije korišten preglednik: vizualni dojam, brzina, CWV i kontrast NEPROVJERENI.
url: https://www.kssena.si/
dubina: kratko
razlog odabira: slovenska agencija (Velenje) s kratkim popisom usluga; uključena jer ilustrira tipične propuste (predložak, nepopunjeni brojači).
---
# KSSENA (Zavod energetska agencija, Velenje)

## Činjenice (izvor: WebFetch + curl, https://www.kssena.si/, 17. 12. 2026.)
- **IA:** O nas, Storitve (energetski pregledi, energetske izkaznice, energetsko knjigovodstvo, priprava investicij), Projektno delo, Objave in dogodki, Kontakt.
- **Naslovnica:** hero "S pravimi rešitvami do energetske in stroškovne učinkovitosti" + jedan CTA "Kontakt z nami"; objava o 20. obljetnici; pregled usluga; brojači "EU projekti u tijeku" i "Završeni projekti" oba pokazuju 0; tri vijesti.
- **Publike/besplatno savjetovanje:** nema podjele; ENSVET nije spomenut.
- **Tehnički (curl):** canonical i naslov upućuju na predložak teme (xstore.8theme.com/elementor2/seo-agency/), ne na vlastitu domenu; 0 × h1; JSON-LD prisutan (Organization, WebSite/SearchAction, BreadcrumbList); 11 praznih alt-ova od 14 slika.

## Dobra praksa
Kratak popis usluga s jasnim nazivima; izjava o pristupačnosti i plan rodne ravnopravnosti u podnožju.

## Loša praksa
Brojači na 0 ruše vjerodostojnost; pogrešan canonical (SEO rizik); nema h1; jedini CTA je opći kontakt; nema studija slučaja ni procesa.

## Primjenjivost za REA Sjever: NISKA (negativan primjer)
Provjeriti u fazi izrade: canonical, brojači, h1 i demo-sadržaj iz predložaka.
