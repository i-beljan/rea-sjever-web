# A4 · Izrada, krug 2 (22. 12. 2026.)

Izgrađeno u `10_koncept-price/dist/` (39 stranica, 8 priča), s izmjenama A2.
**Provjera:** puna `provjera.js`: **PROLAZI**, 0 grešaka. Upozorenje: `datePublished` u 8 priča (datum objave ne postoji).

| Zahtjev | Izvedeno |
|---|---|
| A · A3/1 | Priče prije usluga, OJN kao tamna scena (300svh) i na stranici usluge; boje riješene i uz smanjeni pokret i bez JS-a. |
| A · A3/2 | `story_rows()`: popis bez fotografija na naslovnicama i u „Još priča”. |
| A · A3/6 | Golemi natpis samo na naslovnicama i Kontaktu; nadnaslovi, `.rel` s dvije kartice, navodnici. |
| A · A3/4 | „Iz prakse: …” u četiri kartice usluga; priče na 11 stranica usluga, projekata i skupina, ispred čestih pitanja ili kontakta. |
| A · A3/5 | Brojka ispod fotografije, mapa Varaždina prigušena. |
| A · A3/3 | Karta i popis mjesta u uvodu popisa priča; prelazak ili fokus ističe mjesta, klik vodi na karticu. |
| B · mobilne scene | Naslov, crtež, napomena, koraci. Zadani kadrovi u `MOB` (`build.py`): soba s paketom; izračun mape; SECAP sa sedam dokumenata i zajedničkim. Uz njih napomena i `aria-label` za taj kadar. Isto uz smanjeni pokret. |
| C · punionice | Scena staje na 49 crtica; 914 kWh u tekstu drugog koraka (dva koraka umjesto tri). |
| D · poveznice | „Naš tim” → `tim.html` svugdje; One Sun i Solar Roofs → priče. |
| E · kontakt | Teme bez osobe: „Opći kontakt agencije” i 048 289 245; nabava zadržava ojn@rea-sjever.hr. Uputa i na `tim.html`. |
| F · punionice | Kartica, popis i `index-kkz.html` vode s „4 javne punionice u radu”, zatim 49. |
| G · gradovi i općine | SECAP u pojasu „Iz prakse” i priča o 36 elektrana. |
| A2 | Naslovnice: „Sedam projekata u tijeku (Interreg, EUKI i LIFE)”, u tablicu dodani FACTORENO i SKILLSBOOST SEE. |

## Odstupanja i napomene
- „4 javne punionice u radu” nije zaseban podatak u JSON-u, nego slijedi iz „49 punjenja u 95 dana rada četiriju punionica”. Zadano je u `LEAD` u `build.py`; uvod same priče ostaje prema JSON-u (49 i 914 kWh).
- Bez JS-a mobilne scene i dalje pokazuju završni kadar, jer se kadar bira skriptom.
- Oznake „umjesto 7 zasebnih” i „1 zajednički” na mobilnoj SECAP sceni dodane su u `.js`; JSON scene nije diran.
- FACTORENO i SKILLSBOOST SEE umjesto razdoblja imaju datum početnog sastanka (A2: razdoblje nije objavljeno).

**Pregledano:** obje naslovnice cijele, popis, OJN, kontakt i projekti na 1440 i 390; svih 8 scena na 390, i uz smanjeni pokret; naslovnice i OJN uz smanjeni pokret na 1440, naslovnica A i na 390; naslovnica A bez JS-a. Nakon izmjena A2 ponovno su pregledane naslovnica A i projekti na 1440 te tri dorađene priče.
**Mjereno:** naslovnice 16,3 → 14,7 ekrana (mobitel 21,4 → 19,2); priče počinju nakon 5,1 (5,6) ekrana. Zadnji build (karta dopunjena sa sedam malih općina iz priče o 36 elektrana; osma, Ljubešćica, nema granicu u izvoru karte, što piše u potpisu) ponovno je prošao punu provjeru.
**Neprovjereno:** Safari, Firefox, čitač zaslona, stvarni uređaji.
