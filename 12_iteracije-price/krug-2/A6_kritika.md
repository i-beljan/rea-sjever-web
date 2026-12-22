# A6 · Neovisna kritika, krug 2

Pregledano 22. 12. 2026.: `10_koncept-price/dist/` (39 stranica), Chrome, 1440x900 i 390x844. Svih 8 priča po kadru, svaka scena na desktopu u 11 položaja skrola, naslovnica, popis, usluge, projekti, o-nama, tim, novosti, kontakt. Tvrdnje u pričama uspoređene su s navedenim vijestima na rea-sjever.hr.

**Preporuka: prihvatiti nakon ciljanih popravaka 1–5; puni treći krug se ne isplati. 64/80 provjerljivih bodova (80 %; krug 1: 58/80). Prag rubrike (90 %, svaki kriterij barem 80 %) nije dosegnut; ispod 80 % je samo mobitel.** Automatski kritične pogreške nisam našao; nalaz 1 treba riješiti prije pokazivanja.

## 1. Stari nalazi: 9 riješeno, 3 djelomično
| # | Status | Dokaz |
|---|---|---|
| 1 Uloga u hero | Riješeno | „Što smo napravili” na prvom ekranu u 8/8, obje širine |
| 2 Punionice istaknute | Djelomično | Na naslovnici ističe se 36 elektrana, na popisu punionice su 4. kartica. `index-kkz.html` i dalje ističe „49”, a tako vodi i kartica priče |
| 3 Osnivači na naslovnici | Riješeno | 36 elektrana, Loptica, Varaždin, Virovitica |
| 4 Izvori i razdoblje | Riješeno | 8/8 priča |
| 5 „1,6 MWp” | Riješeno | Tvrdnja uklonjena |
| 6 „O usluzi” | Riješeno | Natpis odgovara odredištu; kod Loptice poveznice nema |
| 7 Skupine → priče | Riješeno | Općine → SECAP, ustanove → 36 elektrana, građani → mapa |
| 8 Slike | Djelomično | Mapa cijela, potpisi dodani; Loptica i dalje pokazuje ljude s nagradom, ne vrtić |
| 9 SECAP prazan | Djelomično | Dodano „23 grada i općine”; ishoda nakon 2022. nema, vidi nalaz 1 |
| 10 Istekli EUCF | Riješeno | Označeno „zatvoreno” |
| 11 Tekst i poveznice | Riješeno | Predmeti e-pošte čitavi, 3 + 2 zgrade objašnjene, gumb vodi na `#kontakt` |
| 12 Prikaz | Riješeno | „61 %” u jednom retku, natpis Varaždina ne ide pod gumb, „Još priča” se mijenja, alt karte točan |

## 2. Scenariji i test 10 sekundi
| Tko | Klikovi 1440 / 390 | Ishod |
|---|---|---|
| Načelnik izvan KKŽ | 2 / 3 do 36 elektrana | Riješeno. Put „Gradovi i općine” vodi samo na priču iz KKŽ, a popis 121 grada i općine i dalje čuju samo čitači ekrana |
| Pročelnica, SECAP | 2 / 3 do usluge, 3 / 4 do priče | Riješeno |
| Ravnatelj, struja | 2 / 2 do usluge, kontakt na istoj stranici | Riješeno |
| Građanin Virovitice | 2 / 2 do kontakta | Djelomično: „Obnova obiteljske kuće” izlazi na staru stranicu; jedina ponuđena priča je mapa koja ne pokriva Viroviticu |
| Novinar | 2 / 3 do priče s izvorima | Riješeno; dva podatka si proturječe (nalaz 2) |

**Test 10 sekundi:** 1440: 8/8 (naslov, uloga, brojka). 390: uloga 8/8, ali istaknuta brojka stane na prvi ekran samo kod punionica i Loptice; u većini ostalih brojku nosi naslov. Vrijeme pravih korisnika nije mjereno.

## 3. Nalazi po važnosti
1. **Važno · prica-zajednicki-secap, tvrdnja bez izvora.** „…dijele trošak i posao” (scena, korak 2) i „Trošak i posao se dijele” (podnaslov) ne stoje ni u jednom od četiri navedena izvora. Vijest kaže da je SECAP izrađen uz podršku projekta Climate Action Zlatibor, što upućuje da općine možda nisu dijelile trošak. Popravak: „Jedan dokument umjesto sedam, izrađen uz podršku EUKI projekta”, ili potvrda naručitelja. (A2)
2. **Važno · podaci se ne slažu među stranicama.** (a) Virovitica: „oko 740 kW” u priči, „700 kW” na `projekti.html`. (b) `projekti.html`: „5 projekata u tijeku”, bez ograde; `novosti.html`: u listopadu 2026. održani su početni sastanci projekata FACTORENO i SKILLSBOOST SEE (LIFE), kojih na popisu nema. (c) Forum u Virovitici: 30. 6. u priči, 7. 7. (datum vijesti) u potpisu na `projekt-redesign.html`. Popravak: planirano 700 / postavljeno oko 740; dodati dva projekta ili, kao na naslovnici, napisati „Interreg i EUKI”; ispraviti datum. (A2)
3. **Važno · mobitel, scene.** Na 390 px prikazan je samo završni kadar, iznad svojeg naslova, a koraci opisuju ono što se ne vidi: kod kućanstava nema doma ni paketa, kod mape pločica „120+” prekriva izračun, kod SECAP-a nema sedam dokumenata. Kod punionica piše „jedna crtica = jedno punjenje”, a vidi se puna traka bez crtica. Popravak: naslov iznad slike; za mobitel odabrati kadar koji objašnjava (kućanstva: soba s paketom; mapa: izračun; punionice: 49 crtica). (A3/A4)
4. **Važno · isti sadržaj dvaput.** U 6 od 8 priča „Naše rješenje” ponavlja korake scene: tri koraka do 2050., četiri razloga za lokacije, sadržaj paketa, izračun mape, podjela 29 + 7, raspored sedam elektrana. Popis gradova u priči o 36 elektrana dvaput je isti. Popravak: obrisati ponovljene natuknice; ostaviti samo ono čega u sceni nema. (A2)
5. **Važno · prica-virovitica-putovnice: izostavljen najjači podatak.** Priča kaže samo „plan”, a u njezinu prvom izvoru piše da je Grad na Forumu predstavio energetsku obnovu OŠ Vladimir Nazor, vrijednu gotovo 3 milijuna eura. To je jedna od četiri zgrade iz priče. Čitatelj koji otvori izvor pomislit će da priča kasni. Popravak: dodati podatak u rezultate, bez tvrdnje da je obnova nastala iz smjernica; status radova provjeriti kod Grada. Uz to objasniti zašto izvor navodi tri zgrade, a priča dvije (treća je vrtić u Varaždinu). (A2)
6. **Važno · scena punionica.** 49 crtica stopi se u traku iste duljine s natpisom „914 kWh”: ista slika znači dvije veličine, bez mjerila. Popravak: stati na 49 crtica, a 914 kWh ostaviti u tekstu. (A3)
7. **Sitno · poveznice na staru stranicu.** „Naš tim” u podnožju 8 priča i popisa vodi na rea-sjever.hr/tim iako postoji `tim.html`. One Sun i Solar Roofs na `projekti.html` vode na staru stranicu iako imaju priče. (A4)
8. **Sitno · kontakt i tim.** Na 390 px u tri od četiri retka stoji oznaka „Osoba” bez imena. „Nađite osobu za svoje pitanje” ne vrijedi za objedinjenu nabavu ni građane: uz te teme na `tim.html` nema nikoga. SECAP, ISGE i klimatsko potvrđivanje imaju osobu u timu, ali ne i na kontaktu. (A4, imena potvrđuje naručitelj)
9. **Sitno · novosti.** Poziv na radionicu 16. 12. i webinar 3. 11. nemaju oznaku da su prošli, a EUCF ima „zatvoreno”. (A2)
10. **Ukus · duljina i scena mape.** Scena traje 3,1–3,8 ekrana, 32–39 % priče. Kraće bi bilo bolje za SECAP i mapu, gdje su krovovi izmišljena ilustracija premda postoji stvarna mapa. „Virovitica, sedam elektrana” nudi se u „Još priča” na svih 7 ostalih priča.

**Scene koje rade:** 36 elektrana, sedam elektrana, Loptica, koraci do 2050. Tekst korak po korak prati crtež; preklapanja teksta u scenama nema. Brojke za Lopticu, punionice, mapu, kućanstva i 36 elektrana slažu se s izvorima.

**Nove stranice:** usluge su pregledne i bez zamjerke. O-nama je uredna; „Uporni, Dosljedni, Pouzdani” bez objašnjenja ne govore ništa (ukus). Projekti, tim, novosti i kontakt: nalazi 2, 7, 8, 9.

## 4. Ocjena
| Kriterij | Krug 1 | Krug 2 | Dokaz |
|---|---:|---:|---|
| Korisnost za ciljne skupine | 13/20 | 16/20 | 4 od 5 scenarija riješena |
| Korisničko iskustvo i navigacija | 11/15 | 12/15 | nalazi 7, 8; pretrage nema |
| Sadržaj | 10/15 | 12/15 | nalazi 1, 2, 4, 5 |
| Vizualni identitet | 8/10 | 8/10 | scene su dobitak; nalazi 3, 6, slika Loptice |
| Tehnička kvaliteta | 8/10 | 9/10 | 39 stranica × 2 širine: 0 grešaka u konzoli, 0 nepostojećih lokalnih stranica; W3C nije rađen |
| Mobilno | 4/5 | 3/5 | bez bočnog pomicanja; nalazi 3 i 8 |
| Pristupačnost | 4/5 | 4/5 | axe 0 na 10 stranica × 2 širine; zoom 200 % nije provjeren |
| SEO/GEO, performanse, održavanje | n/p | n/p | noindex koncept, lokalna datoteka, nema CMS-a |

## 5. Isplati li se treći krug
**Puni krug ne.** Ostali su ispravci teksta i podataka, dvije poveznice i tri mobilna kadra. Popraviti 1–5 i provjeriti samo njih. Ono što bi priče stvarno podiglo ne može dati još jedan krug agenata: fotografija vrtića Loptica, barem jedan projekt prijavljen na temelju zajedničkog SECAP-a, status OŠ Vladimir Nazor i test s nekoliko stvarnih korisnika. To traži naručitelja.
