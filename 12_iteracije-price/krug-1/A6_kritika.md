# A6 · Neovisna kritika, krug 1

Pregledano: `10_koncept-price/dist/` (build 18. 12. 2026.), Chrome, 1440x900 i 390x844, naslovnica, popis priča, svih 6 priča po kadru, stranice iz scenarija. Izvorni JSON-ovi mijenjali su se 22. 12. tijekom pregleda; te izmjene nisu u `dist/` i nisu ocijenjene. Kritičnih pogrešaka nisam našao.

**Preporuka: nova iteracija. 58/80 provjerljivih bodova (72,5 %; prag 90 %).**

## Scenariji (klikovi od naslovnice)
| Tko | Klikovi 1440 / 390 | Gdje zapinje | Ishod |
|---|---|---|---|
| 1 Načelnik izvan KKŽ | 2 / 3 do priče o 36 elektrana | Prva priča je KKŽ; 3 od 4 na naslovnici su iz KKŽ. Put „Gradovi i općine” ne vodi ni na jednu priču. Popis 121 grada i općine skriven je (samo za čitače ekrana), pa svoju općinu ne može naći. | Djelomično |
| 2 Pročelnica, SECAP | 1 / 1 do usluge, 2 / 2 do priče | Poveznica je na 6,3. (7,4.) ekranu ako ne koristi izbornik. Grad Varaždin je u referencama i voditelj usluge je naveden, ali priča govori samo o malim općinama. | Riješeno |
| 3 Ravnatelj, struja | 2 / 2 do usluge i ojn@rea-sjever.hr | Gumb „Uključite se u objedinjenu nabavu” na stranici usluge vodi na staru stranicu iste usluge. Nema priče ni imenovane škole. | Riješeno, slab dokaz |
| 4 Građanin Virovitice | 2 / 2 do kontakta | „Obnova obiteljske kuće” izbacuje na sadašnji rea-sjever.hr. Mapa krovova ne pokriva Viroviticu, jedina povezana priča je varaždinska. | Djelomično |
| 5 Novinar | 2 / 3 do rezultata; kontakt za medije u podnožju | Poveznica na izvor postoji samo uz 2 izjave; 4 od 6 priča nemaju nijednu. Nema razdoblja projekta. | Djelomično |

Vrijeme pravih korisnika nije mjereno.

## Uvjerljivost priča
- **Test 10 sekundi: 0 od 6.** Prvi ekran ima naslov, naručitelja i sliku. Uloga agencije ne piše ni u jednoj, a brojke su samo u ponekom naslovu (36, 20, sedam, četiri). Prva istaknuta brojka je na 1,3.–1,4. ekranu (390: 1,6.–1,8.), prvi spomen agencije na 1,8.–2,0. (390: 2,1.–2,6.).
- **Vode li brojke:** na karticama da, u pričama ne. Najjače: Loptica (61 %, < 50 % cijene) i 36 elektrana. Najslabije: SECAP (samo „7”) i Virovitica („2050.” je cilj, ne rezultat).
- **Ponavljanje:** „Rezultati / REZULTATI” u svih 6; pločice s brojkama ponavljaju se kao prvi rezultati; „Još priča” uvijek nudi prve tri s popisa.

## Nalazi po važnosti
1. **Važno · sve priče, hero.** Ne vidi se što je REA Sjever napravila. Popravak: ispod naslova jedna rečenica „Što smo napravili: …” iz postojećeg teksta rješenja i 1–2 brojke u hero; pločice ispod izazova tada maknuti. (A3/A4, tekst A2)
2. **Važno · naslovnica i popis, istaknuta priča.** 49 punjenja u 95 dana na 4 punionice je oko jedno svaka dva dana ukupno; velika brojka djeluje slabo, a punionice su pilot županije, ne usluga. Popravak: istaknuti 36 elektrana (20 naručitelja, od Đakova do Hvara); punionice spustiti i voditi s „4 punionice u radu”. (A2)
3. **Važno · naslovnica, izbor.** Virovitica i Varaždin nemaju svoju priču na naslovnici iako su osnivači; nudi se 3 od 4 iz KKŽ. Popravak: 36 elektrana (istaknuto) + Loptica + Virovitica + Varaždin; SECAP ostaje na popisu, stranici usluge i KKŽ verziji. (A2)
4. **Važno · izvori i razdoblje.** Brojke nemaju vidljiv izvor, a podaci `izvori` i `razdoblje` već postoje u JSON-u i ne ispisuju se. Popravak: razdoblje uz „Naručitelj”, na kraju priče „Izvori” samo s javnim URL-ovima (ne ispisivati interne putanje iz istog polja). (A4)
5. **Važno · prica-objedinjena…, rezultat 1.** Piše „više od 1,6 MWp”, a interna napomena u JSON-u kaže da zbroj objavljenih vrijednosti daje 1,53–1,58 MW i traži provjeru. Popravak: maknuti snagu do potvrde. (A2)
6. **Važno · gumb „O usluzi”.** U 4 od 6 priča ne vodi na uslugu: punionice i Virovitica na projekt, Loptica na opći popis projekata, Varaždin na „Za građane”. Popravak: natpis prema odredištu („O projektu”, „Savjetovanje za građane”), za Lopticu maknuti ili naći točno odredište. (A4)
7. **Važno · gradovi-i-opcine.html, „Iz prakse”.** „Više” vodi na uslugu SECAP, ne na priču; `javne-ustanove.html` nema poveznicu na priče. Popravak: prva → priča o SECAP-u, druga → 36 elektrana (škole, vrtići, dvorane). (A4)
8. **Važno · slike.** Loptica pokazuje kolaž nagrada umjesto vrtića; snimka mape Varaždina odrezana je lijevo („ždin - mapa…”); u istoj priči velika fotografija prikazuje Općinu Legrad bez potpisa. Popravak: mapu poravnati lijevo (`object-position: left top`), potpis ispod svake fotografije, od Grada zatražiti fotografiju vrtića. (A3, naručitelj)
9. **Važno · prica-zajednicki-secap.** Najpraznija: sedmica u naslovu, pločici, podnaslovu i rezultatima, jedna pločica preko cijele širine, nema ishoda nakon 2022. Popravak: uz 7 dodati „23 grada i općine obuhvaćena SECAP-om”; ako nema prijavljenog projekta kao ishoda, skratiti. (A2)
10. **Važno · istekli rok EUCF.** Naslovnica i `gradovi-i-opcine.html` 22. 12. nude poziv zatvoren 21. 12. Popravak: maknuti s „Čestih zadataka”, u novostima označiti „zatvoreno”. (A2)
11. **Sitno · tekst i poveznice.** Predmet e-poruke reže se usred riječi („…dobilo SECAP jedn”, „…pola c”); staviti kratki naziv priče. Kartica Virovitice: „3 putovnice” uz „četiri javne zgrade” bez objašnjenja. „Koprivnička” i „središnja” Podravina za istih sedam općina. „Uključite se” na stranici usluge usmjeriti na `#kontakt`. (A2/A4)
12. **Sitno · prikaz.** „61 %” se lomi u dva reda na svakoj kartici (`white-space: nowrap`); na 390 px natpis „Varaždin · ured” prolazi ispod gumba „Građani”; „Još priča” birati srodne; alt karte SECAP-a u `dist/` opisuje staru ilustraciju (u JSON-u već ispravljeno, treba novi build). (A3/A4)

## Ocjena
| Kriterij | Bodovi | Dokaz |
|---|---:|---|
| Korisnost za ciljne skupine | 13/20 | 2 od 5 scenarija potpuno riješena |
| Korisničko iskustvo i navigacija | 11/15 | ≤ 3 klika svugdje; nalazi 6, 7; pretrage nema |
| Sadržaj | 10/15 | usluge potpune; nalazi 1, 2, 4, 5, 9, 10 |
| Vizualni identitet | 8/10 | dosljedno i prepoznatljivo; nalaz 8 |
| Tehnička kvaliteta | 8/10 | 0 grešaka u konzoli u scenarijima; nalaz 11; W3C nije rađen |
| Mobilno | 4/5 | nema bočnog pomicanja (naslovnica, popis, priče); nalaz 12 |
| Pristupačnost | 4/5 | axe 0 na 8 stranica × 2 širine; fokus vidljiv; zoom 200 % nije provjeren |
| SEO/GEO, performanse, održavanje | n/p | noindex koncept, lokalna datoteka, nema CMS-a |

**Dobro, ne dirati:** karta suradnje, stranice skupina s tablicom obveza, ista struktura priča, stvarne izjave s izvorom. Brojke o 36 elektrana, Loptici i punionicama uspoređene su s vijestima na rea-sjever.hr i slažu se (izvor za Lopticu ne kaže jesu li uštede izmjerene).
