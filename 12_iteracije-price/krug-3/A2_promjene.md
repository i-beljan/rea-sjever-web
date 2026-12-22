# A2 · Promjene sadržaja, krug 3 (22. 12. 2026.)

Svi JSON-i su valjani. Build nije pokrenut, prikaz nije provjeren. Web poziva: 5. Zbroj One Sun ponovno je izračunan iz mikrostranice: 29 elektrana, 882,04 kWp, 982.124 kWh.

## Priče
| Priča | Promjena |
|---|---|
| **Bolnica Koprivnica (nova)** | 80.000 € označeno kao projekcija, 44 % kao ostvareno, ali samo za tri ljetna mjeseca. U rezultatima piše da ostvarena godišnja ušteda nije objavljena. Bez polja `slika` i `izjava`. |
| 36 elektrana | Dodano 882 kWp i oko 982 MWh (projektirano), nova naslovna i dodatna slika, `galerija` (4), `video`. |
| Virovitica, sedam elektrana | „Oko 740 kW” i „oko 800.000 kWh” zamijenjeni sa 688 kWp i 735.501 kWh za pet elektrana. Dodani datumi za bolnicu i Virkom, `galerija` (3), `video`. |
| Loptica | Slika prije i poslije, `galerija` (2), vođenje projekta, oko 400.000 € (54 % / 46 %). |
| Putovnice | Obnova OŠ Vladimir Nazor završena u svibnju 2026.; ušteda označena kao predviđena; prijavitelji su Grad i Razvojna agencija VTA. Veza sa smjernicama ne tvrdi se. |
| SECAP, mapa | Sedam vijeća prihvatilo plan 2022.; nadogradnja u srpnju 2025. i 18 upita u 2025. |

Redoslijed: bolnica je peta. Nema sliku, pa ne smije biti istaknuta ni među prve četiri.

## Podstranice
- OJN: „od 2016.”; 212 i 124 naručitelja u 2025., uz objašnjenje da se ne zbrajaju. 230+ je svugdje „kojima smo proveli”, da se razlikuje od godišnjih brojki; definiciju treba potvrditi (pitanje 4).
- Klimatsko potvrđivanje, plan rasvjete, ISGE, SECAP i akcijski plan EnU: podaci za 2025. u napomeni uz reference.
- FACTORENO i SKILLSBOOST SEE: razdoblja i uloga. GeoBuilding, E-WATER, REDESIGN, OUR-CEE i BauNOW: po jedna činjenica.
- **Ispravljena trajanja prema izvješću za 2025.:** OUR-CEE do rujna 2026. (34 mj.), I-PRODER do lipnja 2026. (27 mj.). Stranice projekata na rea-sjever.hr i dalje navode ožujak 2026.
- Građani: kartica o elektrani vodi na video. Novosti: dodan Forum, uklonjen poziv na webinar koji je ponavljao vijest o održanom.

Izvješće citiramo s rea-sjever.hr (čitljiv PDF), ne sa skena na varazdin.hr; ondje su stranice pomaknute za jedan.

## Za A4: `10_koncept-price/build.py`
1. **`fetch`**: putanje `img/video/…` nisu URL. Čitati `HERE / url`. Funkcija sada vraća staru datoteku ako postoji, pa treba obrisati `img/prica-objedinjena-nabava-36-suncanih-elektrana.jpg` i `-2.jpg`, `img/prica-virovitica-sedam-suncanih-elektrana.jpg` i `-2.jpg`, `img/prica-vrtic-loptica-nabava-inovacija.jpg`. Inače uz novi alt ostaje stara slika. Iste datoteke čita i `11_koncept-price-csg`.
2. **`CROP`**: ukloniti unose za Lopticu i Viroviticu (stari izrezi). **`ALT`**: ukloniti unos za Lopticu.
3. **Priča bez slike**: `story_card` ispisuje prazan okvir, `teaser_for` puca, a JSON-LD dobiva `img/None`. Na kartici umjesto slike tipografski blok „10,5 → 3,5 MW”.
4. Prikazati `slika.potpis` (uz `autor`), `galerija[]` (`url`, `alt`, `potpis`, `autor`) i `video` kao poveznicu s trajanjem, bez ugrađenog playera. Dodatna slika: potpis iz `potpis`, a ne iz `alt`.
5. **`WHERE`**: `('Koprivnica', 'Obnova vrtića Loptica', …)` → `('Koprivnica', 'Dvije priče', …)`.
6. **`HOME['index-kkz.html']`**: četvrta `objedinjena-nabava-36-suncanih-elektrana` → `bolnica-koprivnica-nova-kotlovnica` (redak bez slike, županijska tema).

## Za A4: `08_koncept-scrolltide`
1. `izvor.html` (r. 614) i `izvor-kkz.html` (r. 605): „Već gotovo deset godina kao središnje tijelo” → „Od 2016. kao središnje tijelo”.
2. Obje datoteke, tablica projekata: FACTORENO „početni sastanak 20. i 21. 10. 2026.” → „10/2026 – 09/2029”; SKILLSBOOST SEE „početni sastanak 20. 10. 2026.” → „09/2026 – 08/2029”.
3. Obje datoteke, Novosti: karticu EUCF (zatvoreno) zamijeniti prvom stavkom iz `novosti.json` i staviti je na prvo mjesto.
4. `build_podstranice.py`, `service()`: prikazati novo polje `poveznice` (isti oblik kao u `projekt()`). Dotad je webinar vidljiv samo na stranicama za gradove i ustanove.

## Za A3
- Scena za bolnicu: 10,5 MW → tri bloka, 3,5 MW. Uz 80.000 € uvijek „projekcija”; 44 % vezati uz tri mjeseca, ne uz godinu.
- Scena putovnica prikazuje korake za OŠ Vladimir Nazor do 2050., a škola je već obnovljena. Napomenu „koraci iz smjernica za Glazbenu školu Jan Vlašimsky i OŠ Vladimir Nazor” dopuniti s „(2025.)”.

## [PROVJERITI] za naručitelja
1. Bolnica: ostvarena godišnja ušteda, fotografija kotlovnice, izjava.
2. Snage elektrana na DV Cvrčak i trećoj na palači Pejačević; ukupna snaga svih 36.
3. Trajanje projekata OUR-CEE i I-PRODER: vrijedi li izvješće ili stranica projekta?
4. 230+: ukupno od početka ili trenutačni broj naručitelja?
5. Video za građane: navodi li uvjete sufinanciranja koji više ne vrijede? Sadržaj nije pregledan.
6. Mapa: 120+ upita do lipnja 2022., a 18 u cijeloj 2025. Želite li prikazati oba broja?
