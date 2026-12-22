# A2 · Promjene u pričama (krug 1, 22. 12. 2026.)

Mijenjano samo `10_koncept-price/sadrzaj/`. Osam priča, svi JSON-i valjani, sve `usluga` i `povezane` postoje. Web poziva: 13. Build nije pokrenut.

## Ispravci prema A1
| Priča | Promjena |
|---|---|
| Virovitica, putovnice | Odvojeno: 3 putovnice, 2 zgrade sa smjernicama, ukupno 4 (Glazbena škola ima oboje). Polje „naručitelj” više ne tvrdi da je Grad naručio izradu. |
| Punionice | Uklonjene obje rečenice bez izvora; „Izazov” sada počiva na cilju projekta i pilot-ulaganja. „Trebaju se povezati” označeno kao najava iz ožujka 2026.; „u 95 dana rada”; Badajoz je „šesti transnacionalni forum”. |
| Varaždin, mapa | Naslov: „… prvu nagradu Green Prix 2022”. Sufinanciranje od 40 % vezano uz 2022. |
| One Sun | Uklonjeno tumačenje o osnivačima. **Uklonjeno „više od 1,6 MWp”**: objavljeno je jednom (5. 7. 2023.), ali se ne slaže sa zbrojem ostalih vrijednosti (1,53 do 1,58 MW). |
| Loptica | 61 % i 66 % označeni kao „objavljeni dugoročni učinak”. |
| SECAP | Uklonjeno „sedam od 23” (popis ne sadrži Bakar). Alt sada opisuje kartu koja se stvarno prikazuje. |

## Nove priče
- `virovitica-sedam-suncanih-elektrana`: izjava I. Kirina doslovna. Tekst izričito kaže da je tih sedam **dio** 36 elektrana (29 + 7, izvori 7. 6. i 23. 10. 2023.). Snaga i ušteda navedene su kao procjena.
- `varazdin-50-energetskih-pregleda-kucanstava`: bez izjave i bez uštede, jer nisu objavljene.

## Redoslijed
1. Virovitica, elektrane · 2. Koprivnica, Loptica · 3. Varaždin, mapa · 4. KKŽ, punionice · 5. One Sun · 6. Varaždin, pregledi · 7. Virovitica, putovnice · 8. SECAP.
Virovitica je prva jer ima fotografiju s vidljivim elektranama i izjavu. One Sun je peti jer se s njom preklapa.

## Jezik
Naslovi više ne počinju s „Kako je…”. Brojka iz naslova ili istaknutih brojki uglavnom se ne ponavlja u kratkom opisu i rezultatima.

## Za A3 (build)
1. `povezane` se u `10_koncept-price/build.py` ne koristi: svaka priča nudi prve tri iz redoslijeda. Prijedlog: najprije `povezane`, pa dopuna.
2. Fotografija dvorca: na dnu su sjene fotografa, rezati prema gore (`object-position: 50% 20%`).
3. Kartu `img/prica-zajednicki-secap-sedam-opcina.jpg` ne brisati: URL u JSON-u vodi na drugu sliku.
4. `11_koncept-price-csg/build.py` čita isti sadržaj: pri sljedećem buildu dobit će svih osam priča, a u mapi `USLUGA` nedostaju `javne-ustanove` i `projekt-i-proder`.
5. Oznaka „Naručitelj” ne odgovara pričama iz EU projekata; bolje „Za koga / s kim”.

## [PROVJERITI] za naručitelja
1. Izvedena ukupna snaga 36 elektrana te izvedena snaga i proizvodnja sedam virovitičkih.
2. Je li na fotografiji (vijest 7. 2. 2024.) dvorac, a ne palača Pejačević? Vijest ju ne potpisuje.
3. Postoji li podatak o uštedi u 50 kućanstava? Smeta li vidljiva ambalaža robnih marki?
4. Ima li Grad Bakar SECAP koji je izradila agencija? Vijest ga navodi, popis referenci ne.
