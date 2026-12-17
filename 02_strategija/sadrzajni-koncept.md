---
agent: A2
zadatak: sadržajni koncept — naslovnica, predlošci (usluga, referenca, projekt, vodič), povezivanje informativnog i komercijalnog, pravila za brojke i datume, plan sadržaja v1
faza: F2 (faza 2)
status: gotovo, prijedlog za K2
datum: 2026-12-17
model: opus
ulazi: [02_strategija/USPOREDBA_A1_A2.md, 02_strategija/neovisno/*, 02_strategija/{pozicioniranje-i-poruke.md,informacijska-arhitektura.md,funkcionalnosti.md}, 01_istrazivanje/SAZETAK.md, ulazi/interni-materijali/navodi-narucitelja.md, ulazi/postojeca-stranica/*]
izlazi: [02_strategija/sadrzajni-koncept.md]
---

# Sadržajni koncept

Ovdje opisujem **što** je na stranici i **zašto**, ne kako izgleda (to je A3). Oznake: [Č] · [P] · [R] · [S] · `[PROVJERITI]`.

## 1. Hijerarhija sadržaja

Redoslijed važnosti (određuje prostor na naslovnici, u izborniku i u pretrazi):

1. **Što radimo i za koga:** publike, usluge, besplatno ili plaćeno.
2. **Dokaz:** reference, brojke, rezultati projekata.
3. **Pomoć za odluku:** vodiči, status poziva, alati.
4. **Tko smo:** javni status, osnivači, tim, transparentnost.
5. **Što je novo:** vijesti i događaji.

[S] Postojeća stranica ima obrnut redoslijed: najviše prostora dobivaju projekti i vijesti (S1, S2).

## 2. Naslovnica (blokovi redom)

| # | Blok | Sadržaj | Namjena | Izvor odluke |
|---|---|---|---|---|
| 1 | Zaglavlje | logo, glavni izbornik, Novosti, Kontakt, Pretraga, EN | orijentacija | IA § 2 |
| 2 | **Uvod** | jedan H1 (tko smo i za koga; kandidati u pozicioniranje-i-poruke.md § 1.3), 1–2 rečenice (javna, neprofitna, osnivači; doseg prema odluci N5) | u 5 sekundi odgovoriti tko je agencija i kome pomaže | A1 nalaz 12; S1; BL 4 (nema H1) |
| 3 | **Ulazi po publici** | Gradovi i općine · Javne ustanove · Građani · (Poduzeća); svaki s jednom rečenicom i 2–3 najčešća zadatka kao poveznice | glavni put za većinu posjetitelja; mora biti vidljiv na prvom ili drugom ekranu mobitela | USP Z1, N1 |
| 4 | **Aktualno** | najviše 3 zadatka s rokom, npr. rok za pristupanje OJN-u, status poziva za građane, nadolazeća radionica; svaki ima datum isteka i sam nestaje | ono što je danas važno, bez kampanje u heroju | USP N1; A1 „izbjeći: kampanja umjesto usluga u heroju” |
| 5 | **Usluge za javni sektor** | kratak popis grupiran po potrebi: nabava energije · planovi i izvješća · klima i EU sredstva; uz svaku jedna rečenica; poveznica „Sve usluge” | pokazati komercijalnu jezgru | USP § 4 (H1 jezgra) |
| 6 | **Dokaz** | 3–4 potvrđene brojke s datumom stanja + 1–2 reference ili studije slučaja iz različitih županija | povjerenje kroz provjerljive podatke | USP Z2; F13 |
| 7 | **Alati** | VIREAS (oznaka AI), Mapa solarnog potencijala, OJN platforma: za koga, što radi | razlikovna prednost | USP Z5, N2 |
| 8 | **Projekti** | 2–3 istaknuta projekta s ulogom REA Sjever i rezultatom; poveznica na sve projekte i na EN za partnere | europska suradnja kao dokaz stručnosti | USP Z6; S4 |
| 9 | **Novosti** | 3 vijesti označene „istaknuto za javnost” | aktualnost; ne izvještaji sa sastanaka | S2; IA § 6.4 |
| 10 | **Povjerenje** | gradovi osnivači, javna neprofitna ustanova, članstva; poveznice na Rezultate i Transparentnost | legitimitet | USP Z7; A1 „osnivači kao legitimitet” |
| 11 | **Kontakt** | opći telefon i e-mail, dva ureda, poveznica na obrazac | izlaz za one koji ne nađu put | A1 „kanali kontakta uz bok” |
| 12 | Podnožje | vidi IA § 4 | obvezne objave | ZPPI, ZPM, ZEK |

**Uklanja se s današnje naslovnice** [R]: slogan kao glavna poruka; dvostruke kartice publika (P7); popis 10 projekata s dugim sažecima; Living Lab kao zaseban blok (premjestiti u projekte ili alate `[PROVJERITI]` je li aktivan).

**Scroll animacija** (USP § 5, ADR-014): ne u bloku 2. Kandidat je blok 6 (Dokaz), samo ako A3 pokaže da pomaže razumijevanju brojki i uz prigušenu verziju za `prefers-reduced-motion`.

## 3. Predložak: stranica publike

1. H1 („Za gradove i općine”) i jedna rečenica: što agencija radi za tu publiku i tko plaća.
2. 3–5 zadataka, svaki s jednom rečenicom i poveznicom (na uslugu, vodič ili alat).
3. Aktualno za tu publiku (rokovi, pozivi).
4. Dokaz za tu publiku (reference, brojke).
5. Kontakt za tu publiku.

Zadaci v1 [R]:
- **Gradovi i općine:** Što moram po zakonu? · Nabava struje i plina · Pripremam projekt za EU ili nacionalna sredstva · Reference u mojoj županiji · (županije: AP EnU i godišnja izvješća).
- **Javne ustanove:** Uključite ustanovu u objedinjenu nabavu · Česta pitanja ustanova · Kontakt.
- **Građani:** Status poziva · Imam li pravo na besplatan savjet? · Obnova kuće · Sunčana elektrana na kući · Obnova višestambene zgrade.
- **Poduzeća** (uvjetno): Klimatsko potvrđivanje za projekt s EU sredstvima.

## 4. Predložak: usluga

| # | Odjeljak | Sadržaj | Obavezno |
|---|---|---|---|
| 1 | H1 i uvod | naziv usluge riječima korisnika; 1–2 rečenice: za koga i što dobiva | da |
| 2 | Ključne informacije | za koga · **model plaćanja** · okvirno trajanje · sljedeći rok (ako postoji) · primarni CTA | da |
| 3 | Zašto je to potrebno | zakonska osnova ili korist, kratko, s izvorom i datumom provjere | ako postoji |
| 4 | Što dobivate | popis isporuka | da |
| 5 | Kako teče | koraci s okvirnim trajanjem | da |
| 6 | Što trebate pripremiti | popis | ako postoji |
| 7 | Reference | brojka (iz Brojke), popis s filtrom po županiji, jedna studija slučaja | da, ako postoje |
| 8 | Česta pitanja | 3–6 pitanja | preporučeno |
| 9 | Povezano | vodiči, alati, projekti | preporučeno |
| 10 | Kontakt i CTA | ista radnja kao u bloku 2; kanali kontakta uz bok | da |
| 11 | Zadnja provjera | datum | da |

Pravila [R]: jedan primarni CTA (može se ponoviti); nikad „Saznajte više” kao jedini tekst poveznice; nikakav sadržaj s druge usluge (danas na SECAP stranici stoji rečenica s klimatskog potvrđivanja, § 3.3 analize).

**Dodatno za OJN:** rokovi (F08); potrebni dokumenti (danas na objedinjenanabava.hr: ovlaštenje, postojeći ugovor, račun) `[PROVJERITI]` jesu li aktualni i smije li predložak ovlaštenja biti javan; poseban odjeljak za ustanove; uloga agencije u žalbenom postupku; poveznica na OJN platformu za postojeće naručitelje.

## 5. Predložak: referenca i studija slučaja

**Kratka referenca** (red u popisu): naručitelj · županija · usluga · godina.

**Studija slučaja** (stranica):
1. H1: što je napravljeno i za koga („Plan rasvjete za Općinu X”).
2. Sažetak u tri retka: polazište, što je napravljeno, rezultat.
3. Ključni podaci: naručitelj, županija, godina, usluga, opseg.
4. Uloga REA Sjever.
5. Rezultat, uz metodu ili izvor; ako je procjena, piše „procjena”.
6. Javni dokument (ako postoji).
7. Izjava naručitelja, samo uz pisanu suglasnost.
8. CTA: „Trebate isto za svoju općinu?” → upit za tu uslugu.
9. Povezane reference (ista usluga, ista županija).

[R] U v1 3–5 studija slučaja, po jedna za OJN, planske dokumente i klimatsko potvrđivanje. Izbor i suglasnost: nositelji usluga `[PROVJERITI]`.

## 6. Predložak: projekt

1. H1: akronim i puni naziv.
2. Ključni podaci: program, trajanje, status (izračunat), **uloga REA Sjever**, broj partnera.
3. Problem i cilj (kratko).
4. **Što REA Sjever radi u projektu.**
5. **Ostvareni rezultati** s datumom i izvorom. Dok ih nema, odjeljak se zove „Planirani rezultati”, da se ciljevi ne predstavljaju kao rezultati (S4).
6. Ishodi: dokumenti, alati, priručnici.
7. Veza na uslugu ili temu agencije.
8. Vijesti i događaji projekta (automatski).
9. Partneri.
10. Financiranje: oznaka EU i obavezna izjava prema pravilima programa `[PROVJERITI]`.
11. Web projekta, kontakt voditelja.

Napomena [Č]: punionice za električna vozila prikazuju se kao rezultat projekta, nikad kao usluga (NAV).

## 7. Predložak: vodič

1. H1 u obliku pitanja ili zadatka.
2. **Kratki odgovor** u 2–3 rečenice na vrhu.
3. Za koga vrijedi (i za koga ne).
4. Koraci.
5. Dokumenti koje trebate; česte pogreške.
6. Status povezanog poziva (ako postoji).
7. „Želite pomoć?”: povezana usluga i za koga je besplatna.
8. Izvori (propis, službeni poziv), s datumom.
9. Zadnja provjera i odgovorna osoba (uloga).

## 8. Povezivanje informativnog i komercijalnog sadržaja

Model: **pitanje → odgovor → alat → usluga** (USP § 4, okvir H3).

| Pravilo | Kako se provodi |
|---|---|
| Svaki vodič ima povezanu uslugu i završava pozivom na nju | obavezno polje (IA § 6.5) |
| Svaka usluga upućuje na 1–2 vodiča („Pročitajte prije”) i ima česta pitanja | relacija Usluga ↔ Vodič |
| Svaki projekt pokazuje vezu na temu ili uslugu agencije | polje „povezane usluge” |
| Vijest označena uslugom ima poveznicu na tu uslugu | relacija Vijest → Usluga |
| Status poziva uvijek ima „Kako pomažemo” | relacija Javni poziv → Usluga |
| Alat ima „Što dalje?” (savjet ili usluga) | relacija Alat → Usluga |
| Poziv na uslugu dolazi na kraju informativnog sadržaja, ne u sredini | pravilo pisanja |

[P] Javna ustanova možda ima ograničenja u oglašavanju tržišnih usluga `[PROVJERITI]`. Zato je ton informativan i bez prodajnih fraza; CTA opisuje radnju („Pošaljite upit”), a ne obećanje.

## 9. Pravila za brojke i datume

1. Brojka se prikazuje **samo iz tipa Brojka** sa statusom „potvrđeno” (IA § 6.10).
2. Uz svaku brojku stoji **datum stanja**; izvor je jedan klik dalje.
3. „Više od” samo ako izvor nema točan broj. Nikad zaokruživanje naviše.
4. Ista oznaka ima jednu definiciju. „Naručitelji u OJN-u za struju” (svi naručitelji) nije isto što i „JLS u OJN-u” (samo jedinice samouprave); obje mogu postojati kao zasebne brojke [Č: 212 naručitelja prema 95 JLS na popisu; neovisno/ciljne-skupine.md § 2].
5. Godišnji podaci nose godinu („u 2025.”); kumulativni nose početak („od 2016.”).
6. Rezultati projekata: ostvareno i planirano odvojeno; procjene označene kao procjene s metodom (npr. procijenjena godišnja proizvodnja elektrane).
7. Datumi: „15. 4. 2027.”; bez relativnih izraza („uskoro”, „prošle godine”); rok uvijek s godinom.
8. Iznosi u eurima; kune samo u povijesnim dokumentima, bez preračunavanja.
9. Kad se brojka promijeni, stara vrijednost ostaje u povijesti (godišnja izvješća), a na stranici se prikazuje nova.

## 10. Pravila pisanja (za sve tipove)

- Jedan H1 po stranici; naslovi odjeljaka opisni (BL 4).
- Sažetak 120–155 znakova, ujedno meta opis (BL 5).
- Tekst poveznice kaže kamo vodi.
- Kratica punim nazivom pri prvom spominjanju (pozicioniranje-i-poruke.md § 5).
- Alternativni tekst opisuje sadržaj slike; ukrasne slike imaju prazan alt.
- Sadržaj se ne objavljuje samo kao PDF.
- Svaki tekst o usluzi, brojci ili referenci prije objave potvrđuje nositelj usluge (MASTER_PROMPT_DOPUNE t. 5).
- [R] Slike generirane AI-jem označavaju se; tekst koji je čovjek provjerio i odobrio ne treba oznaku.

## 11. Plan sadržaja za v1

**Tko piše:** A2 izrađuje nacrte iz navedenih izvora nakon K2; vlasnik (uloga) provjerava i odobrava. Nijedan tekst ne ide na stranicu bez potvrde vlasnika.

| Stranica ili skup | Tip | Nacrt | Potvrđuje | Izvor | Prioritet |
|---|---|---|---|---|---|
| Naslovnica | stranica | A2 | ravnateljstvo + komunikacija | ovaj dokument; pozicioniranje | 1 |
| Gradovi i općine, Javne ustanove, Građani | publika | A2 | komunikacija + nositelji | CS; stranice usluga | 1 |
| Poduzeća | publika | A2 | nositelj klimatskog | WEB/klimatsko-potvrdivanje | uvjetno (K2) |
| OJN | usluga | A2 iz postojeće stranice i objedinjenanabava.hr | nositelj OJN | WEB; OJNWEB; GI2025 § 8 | 1 (rok 15. 4. 2027.) |
| ISGE, AP EnU, SECAP, plan rasvjete | usluga | A2 iz postojećih stranica | nositelj linije (1) | WEB; GI2025 § 8 | 1 |
| Klimatsko potvrđivanje, strategija ZUO | usluga | A2 iz postojećih stranica | nositelj linije (3) | WEB; GI2025 § 8 | 1 |
| Savjetovanje građana | usluga | A2 | savjetnici za građane | WEB/gradani-…; NAV | 1 |
| PITAI | usluga | A2 | nositelj linije (4) | NAV | uvjetno (K2) |
| Reference (svi popisi) | referenca | migracija + dopuna godine | nositelji | popisi na stranicama usluga | 1 |
| Studije slučaja (3–5) | referenca | A2 iz podataka nositelja | nositelji + suglasnost naručitelja | podaci nositelja | 2 |
| Aktualni projekti (10) | projekt | A2 iz postojećih stranica + uloga i rezultati od voditelja | voditelji projekata | WEB/projekti; vijesti | 1 |
| Provedeni projekti (17) | projekt | migracija; uloga i rezultati gdje postoje | voditelji projekata | WEB/projekti | 2 |
| Vodiči (9, vidi § 11.1) | vodič | A2 | vlasnici iz § 11.1 | postojeće stranice i članci | 1–2 |
| Javni pozivi (početni zapisi) | javni poziv | savjetnici | savjetnici | službene objave davatelja | 1 |
| Alati (3) | alat | A2 | vlasnici alata | GI2025 § 10; solarnamapa.hr | 1 |
| O nama, Rezultati, Gradovi osnivači | stranica | A2 | ravnateljstvo | GI2025 | 1 |
| Tim | osoba | migracija iz slika u tekst | opći poslovi | WEB/tim | 1 |
| Za medije | stranica | A2 | komunikacija | GI2025; brand | 2 |
| Transparentnost (središnja), Pravo na pristup informacijama, Službeni dokumenti, Javna nabava | stranica | migracija + ispravci | službenik za informiranje; pravnik | WEB; pravni-okvir.md | 1 |
| Izjava o pristupačnosti | stranica | A2 nacrt (struktura propisana) + rezultati A5 | pravnik + komunikacija | ZPM NN 17/19; audit A5 | 1 |
| Politika kolačića, Zaštita osobnih podataka | stranica | ažuriranje prema stvarnim kolačićima nove stranice | pravnik / službenik za zaštitu podataka | A4 popis kolačića | 1 |
| Rad u REA Sjever, Kontakt, 404 | stranica | A2 | opći poslovi / komunikacija | WEB | 1 |
| EN (8 stranica) | stranica | A2 | voditelji projekata | WEB; GI2025 | 1 |
| Brojke (početni skup, § 11.2) | brojka | A2 popis | nositelji + ravnateljstvo | GI2025; WEB | 1 |
| Vijesti (353), PDF-ovi (263) | vijest, dokument | migracija bez prepisivanja; dodjela tema | komunikacija | inventar.csv; dokumenti.csv | 1 |

### 11.1 Vodiči v1 (9, ispod granice od 8–10 iz USP N3)

| # | Vodič | Publika | Vlasnik (uloga) | Polazni izvor |
|---|---|---|---|---|
| V1 | Kako se općina ili ustanova uključuje u objedinjenu nabavu struje i plina | JLS, ustanove | nositelj OJN | WEB OJN; objedinjenanabava.hr; članak „OJN: ključne prednosti” (inventar.csv) |
| V2 | ISGE: što gradovi i općine moraju unositi i kako | JLS | nositelj linije (1) | članak „ISGE obveza za gradove i općine” (2026.) |
| V3 | Plan rasvjete: obveza općine i rokovi | JLS | nositelj linije (1) | WEB/plan-rasvjete-… |
| V4 | SECAP: od pristupanja Sporazumu gradonačelnika do izvješća | JLS | nositelj linije (1) | WEB SECAP |
| V5 | Akcijski plan energetske učinkovitosti i godišnja izvješća: tko mora i do kada | županije, veliki gradovi | nositelj linije (1) | WEB/akcijski-plan-energetske-ucinkovitosti |
| V6 | Klimatsko potvrđivanje: kada ga projekt treba | JLS, poduzeća | nositelj linije (3) | članak „Od biciklističkih staza do hotela” (2026.) |
| V7 | Energetska obnova obiteljske kuće korak po korak | građani | savjetnici za građane | WEB/gradani-energetska-obnova-obiteljskih-kuca; službeni pozivi |
| V8 | Sunčana elektrana na kući: od ideje do priključka | građani | savjetnici za građane | WEB/solarna-elektrana-na-krovu-vase-kuce; solarnamapa.hr |
| V9 | Obnova višestambene zgrade: od odluke suvlasnika do izvedbe | suvlasnici | savjetnici za građane | WEB/energetska-obnova-visestambenih-zgrada; radionica 12/2026 |

Rezerva (deseti, samo ako ima vlasnika): strategija zelene urbane obnove.

### 11.2 Početni skup brojki (sve „čeka potvrdu”)

| Oznaka | Vrijednost u izvoru | Datum ili razdoblje | Izvor | Problem |
|---|---|---|---|---|
| OJN naručitelji, struja | 212 | 2025. | GI2025 § 8 | na webu 110+ / 150+ / 230+ |
| OJN naručitelji, plin | 124 | 2025. | GI2025 § 8 | — |
| OJN od | 2016. | — | GI2025 | — |
| Plan rasvjete, reference | 19 | stanje na webu 12/2026 | WEB | godina pojedinih referenci nepoznata |
| SECAP, reference | 16 pojedinačnih + 1 zajednički | stanje na webu | WEB SECAP | O nama: 14; drugdje 20+ |
| ISGE, reference | 15 | stanje na webu | WEB ISGE | — |
| AP EnU, reference | 9 | stanje na webu | WEB AP EnU | — |
| Klimatsko potvrđivanje, dokumenti | „50+”; u 2025. 15 dokumenata za 6 naručitelja | — / 2025. | WEB; GI2025 § 8 | „50+” bez datuma |
| EU projekti | 10 aktualnih, 17 provedenih (web); 7 u provedbi (2025.) | 12/2026; 2025. | WEB/projekti; GI2025 § 1 | različite definicije i datumi |
| Zaposleni | 11 | 31. 12. 2025. | GI2025 § 2.3 | O nama (2022.): „jedanaest stručnjaka” |
| Godina osnivanja | 2009. | — | GI2025 § 2.1 | — |

## 12. `[PROVJERITI]` iz ovog dokumenta

1. Je li Living Lab Koprivnica aktivan i gdje mu je mjesto.
2. Potrebni dokumenti za OJN i smije li predložak ovlaštenja biti javan.
3. Izbor 3–5 studija slučaja i suglasnost naručitelja.
4. Obavezne izjave o EU financiranju po programu.
5. Ima li agencija kao javna ustanova ograničenja u oglašavanju tržišnih usluga.
6. Vlasnici vodiča i statusa poziva po imenu, i koliko sati mjesečno imaju.
7. Svih 11 brojki iz § 11.2.
