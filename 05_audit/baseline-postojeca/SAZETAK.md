---
agent: A5
zadatak: baseline postojeće stranice rea-sjever.hr
faza: F1
status: gotovo
datum: 2026-12-17
model: sonnet
ulazi: [.claude/agents/rea-a5-auditor.md, 00_projekt/PLAN.md, 00_projekt/EVALUACIJA_RUBRIKA.md, 00_projekt/HANDOFF_PREDLOZAK.md, 05_audit/baseline-postojeca/BRIEF.md, ulazi/postojeca-stranica/inventar.csv, ulazi/postojeca-stranica/struktura.md]
izlazi: [05_audit/baseline-postojeca/BASELINE.md, 05_audit/baseline-postojeca/SAZETAK.md, 05_audit/baseline-postojeca/raw/, 05_audit/baseline-postojeca/snimke/]
---

## Sažetak (≤ 300 riječi)

Izmjereno 8 stranica (naslovnica HR i EN, usluga OJN, SECAP, Kontakt, Novosti, novost, Projekti): Lighthouse 13.9.0 mobilno 3x (medijan), axe-core, pa11y, W3C Nu validator (lokalno), JSON-LD i meta ekstrakcija, Playwright 390/1440 px, ručni tipkovnički i zoom test na 3 stranice, provjera 92 poveznica. Sve brojke su laboratorijske; CPU stroja sporiji od očekivanog pa su TBT i LCP vjerojatno pesimistični.

Performanse: performance score 36–67; LCP 2,8–10,4 s (naslovnica 9,9 s, Projekti 10,4 s); TBT 805–1980 ms; CLS 0,131 (Novosti) i 0,146 (Projekti); naslovnica 4,7 MB.
Pristupačnost: axe critical (`aria-allowed-attr` u izborniku) na 7/8 stranica na desktopu, 1–3 serious po stranici (kontrast, poveznice bez teksta); nema izjave o pristupačnosti ni skip linka; fokus vidljiv, zoom 200 %/400 % bez bočnog pomicanja.
SEO: canonical, sitemap, robots, hreflang (dio) i JSON-LD (Organization, WebSite, Article, BreadcrumbList) postoje; nema meta opisa na 6/8, nema `h1` na 4/8, opisi usluga 1001 znak, nema Service/FAQPage.
Tehnika: greške u konzoli na svih 8 (chatbot widget), 11–65 W3C grešaka po stranici. Mobilno: bočno pomicanje samo SECAP (cookie banner), puno ciljeva < 24 px.

Vanjske domene bile su dostupne osim Cloudflare Turnstile (Kontakt) i 404 na chatbase.co (stvarna greška stranice).

Bodovi (referentna točka): SEO/GEO/AEO 5/10, Mobilno 3/5, Pristupačnost 1/5, Performanse 0/5, Tehnička kvaliteta 3/10; zbroj 12/35.

## Činjenice (svaka s izvorom: URL ili putanja + datum)

Sve u `BASELINE.md` i `raw/`, mjereno 2026-12-17 na https://rea-sjever.hr/.

## Pretpostavke

- Kontrast zelene `#7FBE41` na bijeloj vjerojatno ne prolazi AA za običan tekst (izračunati prije upotrebe).
- Opisi od 1001 znaka su automatski izvučeni tekst.

## Preporuke

Vidi tablicu nalaza u `BASELINE.md` § 5 (15 nalaza s ozbiljnošću i odgovornim agentom). Ciljne vrijednosti nove stranice: LCP ≤ 2,5 s, TBT ≤ 200 ms, CLS ≤ 0,1, naslovnica ≤ 1 MB, axe 0 critical/serious, jedan h1, jedinstven opis po stranici, izjava o pristupačnosti.

## Subjektivne procjene

Bodovi po kriterijima su moja primjena sidara rubrike na izmjerene podatke.

## Neprovjereno

Formalna Schema.org validacija; funkcionalnost kontakt-obrasca; ručna tipkovnica/kontrast na 5 od 8 stranica; potpuni crawl svih 469 URL-ova; terenski (CrUX) podaci; stvarna dostupnost sadržaja u AI odgovorima.

## Otvorena pitanja i blokade

Javni W3C validator vraća 429 kroz proxy (zamijenjen lokalnim vnu.jar). Chatbase widget: potvrditi s naručiteljem hoće li ostati.

## Za sljedećeg agenta

A4: poštuj ciljne vrijednosti iz Preporuka. A3: provjeri kontrast brand boja prije definiranja palete. A2: dostaviti opise 120–155 znakova i tekst izjave o pristupačnosti.
