# A3 (a) · scene za 4 projekta · 17. 12. 2026.

- **GeoBuilding**: pin „Lokacija s potencijalom” i bušenje u dubinu, zatim ploča vOSS (tehničke, pravne, financijske informacije), pa 16 zgrada na obzoru (8 HR, 8 HU). Na kraju sonda zatvorene petlje vodi toplinu do dizalice topline, a zgrada se zagrijava. Bez dubina i temperatura.
- **E-WATER**: podzemne vode Drave i Dunava, zatim crpni i upojni zdenac. Nakon toga voda teče kroz dizalicu topline, uključuje se sunčana elektrana na krovu i pojavljuje se oznaka pilota Dječji vrtić Aleja, Varaždin. Na kraju se dodaje pilot u bivšoj tvornici svile u Mohaču.
- **REDESIGN**: ljestvica razreda kao trake bez slova (zeleno = bolje, plavo = lošije) i crtkani prag MEPS. Oznaka zgrade kreće s najlošije trake. Uz alate (lokalni plan obnove, putovnica za obnovu) i obnovu (ovojnica, prozori) diže se iznad praga, a zatim strelica pokazuje „prema boljem razredu”, bez konačnog razreda.
- **OUR-CEE**: potrošnja prije i nakon obnove. Projektirana i stvarna potrošnja se razilaze, a jaz „do 30 %” nacrtan je u stvarnom omjeru (1,3 : 1, od nulte linije). Zatim se pojavljuju 4 uzroka i strelica „Smjernice”.
- Koraci su skraćeni iz `aktivnosti` i `rezultati`. Svaka scena ima napomenu „Ilustracija … shematski”.
- Boje su samo iz README-a. Klase su iste kao u `SCENE_CSS`, a ostali stilovi su atributi u SVG-u. Generator nije mijenjan.
- Čitljivost na mobitelu: svaki JS skalira oznake `[data-fs]` tako da na zaslonu imaju najmanje ~12,5 px (i na 390 px). Raspored je složen za tu veličinu.
- Provjera: `build_podstranice.py`, Playwright snimke 1440×900 i 390×844 na p = 0.05/0.3/0.55/0.8/0.97. Konzola je bez grešaka na svih 6 stranica projekata sa scenama.
- Otvoreno: kod E-WATER-a ista zgrada shematski predstavlja oba pilota.
