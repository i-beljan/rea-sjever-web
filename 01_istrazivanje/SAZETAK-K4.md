# SAŽETAK K4 — Metodologija (17. 12. 2026.)

Detalji, izvori i oznake činjenica/pretpostavki/procjena: `metodologija/*.md`; izvori: `izvori-K4.csv`. Ovo nije pravni savjet.

## Ključni nalazi

1. **Pristupačnost je vjerojatno zakonska obveza.** ZPM (NN 17/19) obvezuje i „tijela javnog prava” (ZJN čl. 6(4)); REA Sjever je osnovana od triju gradova, pa je vjerojatan obveznik (procjena; pravni status [PROVJERITI]). Obvezni: izjava o pristupačnosti, mehanizam povratnih informacija, odgovor u 15 dana, poveznica na Povjerenika za informiranje; kazne 2.000–50.000 kn (tekst zakona). Nova stranica mora biti usklađena od objave. Na postojećoj stranici izjavu nisam našao. → `pristupacnost.md`
2. **Cilj WCAG 2.2 AA.** Zakonski je harmonizirana EN 301 549 v3.2.1 (WCAG 2.1); verzija 4.1.1 (WCAG 2.2) objavljena je rujna 2026. (sekundarni izvor). WCAG 2.2 dodaje 6 kriterija A/AA (npr. veličina mete 24 px, fokus nije prekriven, dragging). Automatski alati nisu dovoljni; plan testiranja uključuje ručni i čitače zaslona. Najveći rizik: novi PDF-ovi i sadržaj koji urednici dodaju nakon isporuke.
3. **Google kaže: za AI preglede nema posebnog „GEO-a”.** Uvjet je indeksiranost i prikladnost za isječak; llms.txt i posebne oznake se ne koriste (Google, 2. 12. 2026.). llms.txt nema mjerljiv učinak (SE Ranking, ~300.000 domena). GEO rad (KDD 2024.) i Microsoftove preporuke su eksperimentalni/dobavljački. → `seo-geo-aeo.md`
4. **FAQ rich results ukinuti (7. 5. 2026.)** prema sekundarnom izvoru; FAQPage ostaje valjan, ali ne donosi vidljiv rezultat. Graditi FAQ za korisnike, ne za Google.
5. **Kolačići:** ZEK NN 76/22 čl. 43(4): prethodna privola uz jasnu obavijest, osim tehnički nužnih. Postojeća stranica nema poveznicu na vlastitu politiku kolačića. GDPR: službenik za zaštitu podataka obvezan za tijela javne vlasti; AZOP ne može novčano kazniti tijelo javne vlasti (NN 42/18 čl. 47), ali ima ostale ovlasti. → `pravni-okvir.md`
6. **Objave:** ZPPI čl. 10 (proaktivne objave), čl. 11 (savjetovanja), čl. 13 (službenik); ZJN čl. 80(2) (popis sukoba interesa na vlastitoj stranici), plan nabave i registar u EOJN-u (novi Pravilnik NN 86/26). Na postojećoj stranici uočena pogrešna mailto poveznica (info@menea.hr).
7. **AI asistent: tek nakon evaluacije.** GOV.UK Chat: 76 % → 90 % točnosti u 18 mjeseci uz veliki tim; Air Canada je odgovarala za chatbot; obavijest o AI-ju (AI Act čl. 50(1)) vrijedi od 2. 8. 2026. (sekundarni izvor). Redoslijed: pretraga → kalkulatori → asistent s izvorima i predajom ljudima. → `ai-integracije.md`
8. **Performanse:** CWV p75: LCP ≤ 2,5 s, INP ≤ 200 ms, CLS ≤ 0,1; INP zamijenio FID. Mali promet = možda nema CrUX podataka, pa vlastiti RUM. WordPress 45 % prolaznosti CWV na mobitelu (Web Almanac 2025.); izvor kaže da presuđuje konfiguracija. → `performanse.md`

## Obrasci koje vrijedi preuzeti
Odgovor pri vrhu stranice usluge, tablice, imenovani autori, JSON-LD (GovernmentOrganization/Organization, BreadcrumbList, Article, Event), hreflang hr/en + x-default, lokalni SEO za dva ureda, HTML kao primarni oblik dokumenata, lokalni fontovi, proračun performansi u CI-ju, Lighthouse + axe + ručni test.

## Obrasci koje treba izbjegavati
PDF-geto, ključni odgovori samo u karticama/slikama, slideri na naslovnici, skripte trećih strana prije privole, FAQ radi rich resulta, javni chatbot za subvencije i pravne obveze u prvom izdanju, neprevedeni EN sadržaj.

## Otvorena pitanja za naručitelja
Pravni status agencije; odgovorna osoba za izjavu o pristupačnosti i 15-dnevni odgovor; službenik za zaštitu podataka; politika prema AI crawlerima (strateška odluka); AI asistent u prvom izdanju (preporuka: ne); pristup Search Consoleu i analitici (baseline).

## Ograničenja ovog prolaza
Službeni EUR-Lex tekstovi (Direktiva 2016/2102, GDPR, AI Act) nisu bili dohvatljivi; korišteni su zrcala i sekundarni izvori, označeni u datotekama. Stanje postojeće stranice samo promatrano (naslovnica, robots.txt); mjerenja radi A5.
