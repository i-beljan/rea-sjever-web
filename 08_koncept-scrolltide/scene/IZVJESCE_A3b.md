# A3b · scene za 4 projekta i 6 usluga (17. 12. 2026.)

Napravljeno 10 parova `scene/<kljuc>.json` + `.js`; generator i ostale datoteke nisu mijenjani. Svaka scena ima 4 koraka, viewBox 640 × 520 (rasvjeta 640 × 545, SECAP 640 × 500) i `note`.
- **indigenum**: dokumenti javnih tijela s obje strane shematske granice SI | HR slijevaju se u AI rješenje, zatim pitanje građanina i odgovor s izvorom, službenici, akcijski plan.
- **baunow**: krovovi u tlocrtu dobivaju boju prema potencijalu (manji/veći, bez vrijednosti), zatim VIREAS, revolving fond i GJT Dashboard (pilot-regije u 7 zemalja).
- **i-proder**: kuća gubi toplinu, slijede energetski pregled, model tehničke pomoći (test: Varaždin, Dornava) i akcijski plan, nakon kojeg je kuća izolirana i topla.
- **procuramed**: Varaždin, Koprivnica i Virovitica, javna nabava, MSP ponude kroz zelene i inovativne kriterije, ugovor, platforma, Euro-MED koalicija (8 zemalja iz partnerstva).
- **ISGE**: mjerna mjesta za energiju i vodu, 12 mjesečnih stupaca (oznaka „ilustracija”; srpanj nedostaje i dopunjuje se pri provjeri), godišnje izvješće za APN.
- **rasvjeta**: zone rasvijetljenosti, ocjena stanja, stara tijela svijetle i prema nebu pa se jedno po jedno mijenjaju u tijela usmjerena prema tlu, nebo tamni i pojavljuju se zvijezde.
- **APEU**: 3 godine kao stupci s mjerama (zgrade, rasvjeta, vodoopskrba), savjetovanje ≥ 30 dana, odluka do 31. 12., izvješće svake godine.
- **SECAP**: početna godina i 2030. (najmanje −55 %, prema JSON-u), vremenska crta pristupanje → SECAP (do 2 god.) → izvješće (2 god.) → revizija (2 god.) s kontrolnim inventarom. Visina stupca inventara je shematska (piše u `note`).
- **klimatsko potvrđivanje**: emisije (ublažavanje), rizici iz JSON-a (toplinski valovi, požari, poplave, suše), mjere prilagodbe kao štit oko zgrade, DNSH.
- **zelena urbana obnova**: toplinski otok, neiskorištena zgrada, drvored i zeleni krovovi, kiša koja se upija, novi javni sadržaj.

Tehnika: svaka scena u svom SVG-u nosi `<style>` vezan na `[data-scene="…"]`. Oznake su 14 px na računalu, a na mobitelu se povećavaju na 22 jedinice (oko 12 px), uz obrub. Sporedne oznake (`.dsk`) na mobitelu su skrivene. Koriste se samo boje branda (#7FBE41, #02528A, #eef2f5, #4ea3d9, ink).
Provjera: 1440 × 900 i 390 × 844 na p = 0.05/0.3/0.55/0.8/0.97 te smanjeni pokret za svih 10 stranica, 0 grešaka u konzoli. Popravljeno nakon pregleda snimaka: nebo bez tvrdih rubova, oznake su se preklapale (I-PRODER, klimatsko), čip i kodovi zemalja bili su premali na mobitelu, faze kasnile (SECAP, drvored), napuštena zgrada nije bila prepoznatljiva.
Otvoreno: (1) ProcuraMED prikazuje tijek nabave bez koraka „savjetovanje s tržištem”, jer ga nema u JSON-u. (2) Bez JS-a crteži ostaju u početnom stanju, isto kao u postojećim primjerima. (3) SVG je generiran skriptom izvan projekta (`/tmp/a3b/gen.py`), pa se daljnje izmjene rade izravno u JSON-u.
