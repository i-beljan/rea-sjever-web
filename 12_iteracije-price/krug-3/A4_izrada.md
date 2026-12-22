# A4 · Izrada, krug 3 (22. 12. 2026.)

Izgrađeno u `10_koncept-price/dist/`: 40 stranica, 9 priča, 157 datoteka, 13 MB.
**Provjera:** puna `provjera.js` nad završnim buildom: **PROLAZI**, 0 grešaka. Upozorenje: `datePublished` u 9 priča.

**Objava:** uz `*.html` i `img/` sada idu i `zajednicko.css`, `stranice.css`, `zajednicko.js`. Bez njih stranice nemaju izgled. Slike su WebP; provjeriti da ih artefakt poslužuje, jer preglednik ne prelazi na JPEG ako WebP datoteka nedostaje.

## Ugrađeno
| Izvor | Što |
|---|---|
| A2 | Sve iz „Za A4”, uključujući poveznice na stranicama usluga i napomenu scene putovnica „(2025.)”. |
| A3 t. 2 | Naslovne fotografije s izrezima za desktop i mobitel, galerije, poveznica na video, prije/poslije, velika slika na naslovnici Hrvatska, fotografije ljudi uz izjavu. |
| A3 t. 3 | `MOB` i crtež za bolnicu. |
| A3 tablica | Svih 24. Nalaz 11 potvrđen brojanjem: 95 + 30 stavki, 96 različitih; piše „96 naručitelja na objavljenom popisu”. |
| A3 C, B, A | Priča odmah iza scene projekta i u tablicama; „Gdje je projekt sada” na 10 stranica projekata; izbornik „Što radimo u vašoj općini?” na KKŽ. |
| A5 | `nav`, brojke karte dostupne čitaču, ime kartice = naslov, ispravno ugnježđivanje, WebP 480/720/puna, zajedničke datoteke. |

Izbornik općina slaže se s kartom suradnje (20 od 25); build to provjerava i staje ako se razlikuje.

## Zajedničke datoteke
Rade s diska (fontovi su `data:` u CSS-u). CSS je u `<head>` i zadržava prvi prikaz, pa bljesak nije očekivan; snimkom učitavanja nije posebno provjeren. Kao objavljeni artefakt nije isprobano.

| Lab, 390 px, prvo otvaranje bez cachea | krug 2 | sada |
|---|---|---|
| HTML priče | 99 KB | 30 KB |
| Naslovnica, LCP | 0,9 s | 1,2 s |
| Popis, LCP | 0,7 s | 1,2 s |
| 36 elektrana, LCP | 1,1 s | 1,4 s |

Prvi prikaz je oko pola sekunde sporiji zbog dodatnog zahtjeva za CSS; svaka sljedeća stranica preuzima oko 70 KB manje. Ako je prvi dojam važniji, izdvajanje se vraća brisanjem jednog bloka u `build.py`.

## Odstupanja
- **Stare slike u `img/` nisu obrisane.** Novi build više ne ovisi o njima, tri se koriste uz izjave, a čita ih i `11_`.
- Potpisi galerije uključuju kWp (A2), a ne samo mjesto i zgradu (A3).
- Izbornik općina uz popise usluga navodi i elektrane, punionice te BauNOW u Legradu, jer su objavljeni u pričama i na stranicama projekata. Bez toga Kalnik ne bi imao nijednu stavku.
- Uz izjavu T. Roba stoji fotografija sa završne konferencije, ne potpisivanje u Virovitici, da se ne pomisli da je on na slici.
- „Danas” na vremenskoj crti je 22. 12. 2026. (`DANAS` u `build_podstranice.py`), ne stvarni datum.
- JSON karte na naslovnici nije zaokružen: pri uvećanju bi se vidjeli lomovi granica.

## Pregledano
Obje naslovnice, popis i svih 9 priča (1440 i 390); projekti, 2 usluge i 3 skupine (1440 i 390); projekti BauNOW, GeoBuilding, REDESIGN na 1440 te BauNOW, CROSS-EV, RuralMED na 390; naslovnice i 3 priče na 1280×720; bolnica i Loptica uz smanjeni pokret i bez JS-a.
**Neprovjereno:** Safari, Firefox, čitač zaslona, stvarni uređaji, Lighthouse. `11_` nije građen; čita isti sadržaj, a nova priča nema polje `slika`.
