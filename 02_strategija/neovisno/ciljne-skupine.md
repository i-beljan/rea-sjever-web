---
agent: A2
zadatak: ciljne skupine — potrebe, problemi, zadaci na stranici, mjerila uspjeha, prepreke na postojećoj stranici
faza: F2 (neovisni dio)
status: gotovo
datum: 2026-12-17
model: opus
ulazi: [00_projekt/MASTER_PROMPT_v1.md § 3 (Agent 2, Agent 6), analiza-agencije.md, analiza-postojece-stranice.md, GI2025, ulazi/interni-materijali/navodi-narucitelja.md]
izlazi: [02_strategija/neovisno/ciljne-skupine.md]
---

# Ciljne skupine

Polazište je šest skupina iz MASTER PROMPTA (§ 3, Agent 2). Dvije sam razdvojio jer im se potrebe i model plaćanja bitno razlikuju (osnivači i ostale JLS; građani osnivača i ostali), a dodao sam sekundarne skupine iz scenarija za Agenta 6 (novinar, zaposlenik).

Oznake: [Č] činjenica · [P] pretpostavka (nije provjerena s korisnicima) · [R] preporuka. **Profili su hipoteze.** Nisu rađeni intervjui ni analiza prometa. Preporučujem da ih kontrolna točka K2 potvrdi s 2–3 djelatnika po liniji usluga `[PROVJERITI]`.

## 0. Prioritet skupina (prijedlog)

| Prioritet | Skupina | Zašto |
|---|---|---|
| 1 | **Ostale JLS i županije (kupci)**: načelnici, gradonačelnici, pročelnici, službenici | [Č] tržišni prihodi (28,7 %) dolaze uglavnom od JLS-ova; OJN je najveća tržišna usluga; strateški cilj je rast tržišnih prihoda (GI2025 § 1, § 8) |
| 1 | **Javne ustanove i poduzeća** (u OJN-u i ISGE-u) | [Č] OJN 212 naručitelja za struju, većinom ustanove; ugovaraju preko osnivača ili samostalno |
| 2 | **Gradovi osnivači** (vlasnici i financijeri) | [Č] 19 % prihoda i formalni nadzor (UV); stranica im mora pokazati vrijednost za uloženi novac |
| 2 | **Građani gradova osnivača** (obiteljske kuće, FNE) | [Č] javna misija koju financiraju osnivači; potražnja ovisi o pozivima FZOEU (GI2025) |
| 2 | **Suvlasnici i predstavnici višestambenih zgrada** | [Č] aktivna tema u 12/2026 (radionica s Gradom Varaždinom); poziv za sufinanciranje očekuje se `[PROVJERITI]` |
| 3 | **Nacionalni i međunarodni projektni partneri** | [Č] ~50 % prihoda iz EU projekata, ali partneri dolaze preko mreža, a ne preko weba [P]; Interreg nakon 2028. je neizvjestan |
| 3 | **Poslovni subjekti** | [Č] postoje privatne reference za klimatsko potvrđivanje; ostala ponuda je nerazrađena |
| 3 | **Stručna javnost** | gradi autoritet i ulaze s tražilica; nije izravan prihod |
| 4 | Novinari · građani izvan osnivača · kandidati za posao · podnositelji ZPPI zahtjeva · zaposlenici (urednici) | posebni zadaci; manji udio prometa [P] |

---

## 1. Ostale JLS i županije: načelnik, gradonačelnik, župan, pročelnik, službenik

**Tko je.** [P] U općini od 2.000 do 10.000 stanovnika odluku donosi **načelnik**, a posao vodi **pročelnik** ili jedan službenik koji pokriva i energetiku, i nabavu, i EU fondove. Županije i veliki gradovi imaju više kapaciteta, ali i više obveza (AP EnU, godišnja izvješća). [Č] Agencija ima JLS klijente u cijeloj Hrvatskoj (OJN popis od Međimurja do Dalmacije).

**Što traži.**
- Što zakon traži od moje općine i do kada (ISGE unos jednom mjesečno, plan rasvjete, AP EnU, SECAP izvješća, klimatsko potvrđivanje za prijavu) [Č: stranice usluga].
- Kako ući u objedinjenu nabavu, do kada i što trebam dostaviti [Č: OJNWEB: ovlaštenje, postojeći ugovor, račun].
- Tko je to već napravio s agencijom (susjedne općine), koliko traje i koliko košta.
- Kako doći do novca: javni pozivi FZOEU, EU, EUCF (vijest 12. 11. 2026.).

**Problem koji rješava.** Nedostatak kapaciteta i stručnosti; rizik propuštenog roka ili negativnog revizijskog nalaza; nestabilne cijene energenata; složenost EU prijava.

**Što treba moći napraviti na stranici.**
1. U ≤ 2 klika naći uslugu po **obvezi** („Što moram?”) ili po **cilju** („Želim smanjiti troškove energije / prijaviti projekt”).
2. Pročitati na jednoj stranici: za koga je usluga, zakonska osnova, što dobiva, proces i rok, što mora pripremiti, okvirni model cijene ili „na upit”, reference iz svoje županije.
3. Poslati **upit za ponudu ili iskaz interesa** koji automatski nosi naziv usluge, JLS i rok.
4. Za OJN: vidjeti kalendar sljedećeg postupka i rok za pristupanje te preuzeti predložak ovlaštenja `[PROVJERITI]` smije li biti javan.
5. Proslijediti stranicu načelniku ili vijeću: kratak sažetak usluge (PDF ili stranica za ispis).

**Mjerilo uspjeha.** Broj upita po usluzi (obrazac + e-mail s oznakom izvora); broj novih OJN naručitelja koji navode web kao izvor; vrijeme do pronalaska stranice usluge u testu (cilj ≤ 30 s).

**Prepreka na postojećoj stranici.** Obrazac nema izbor javne usluge (P1); OJN brojke se razlikuju (S5); reference su bez godine i opsega; nema kalendara OJN-a; stranice usluga nemaju informaciju o procesu, trajanju ni modelu cijene; nema ulaza „što moram po zakonu”.

**Scenariji A6:** *Općinski načelnik traži informacije o OJN-u.* *Pročelnik traži stručnu pomoć pri izradi energetskih i klimatskih dokumenata.*

---

## 2. Javne ustanove i poduzeća (škole, vrtići, domovi zdravlja, bolnice, komunalna i gradska poduzeća)

**Tko je.** [P] Ravnatelj ili voditelj računovodstva, odnosno nabave. Često nije stručnjak za energiju. Odluka o OJN-u često ovisi o osnivaču (grad ili županija).

**Što traži.** Mogu li se kao ustanova sam uključiti u OJN; što to znači za postojeći ugovor; tko odgovara u žalbenom postupku [Č: OJNWEB: agencija preuzima komunikaciju s DKOM-om]; kako pratiti potrošnju (ISGE); savjet o energetskoj obnovi zgrade.

**Problem.** Administrativno opterećenje; nesigurnost cijene; nadzor i revizija; malo internog znanja.

**Što treba moći napraviti.** Naći OJN stranicu koja se izravno obraća „ustanovama”; vidjeti FAQ (sektorski naručitelj, jednostavna nabava, potrošnja ispod praga); poslati iskaz interesa; naći kontakt za već uključene naručitelje (podrška tijekom ugovora `[PROVJERITI]` postoji li).

**Mjerilo uspjeha.** Iskazi interesa ustanova; manje ponovljenih upita e-poštom o istim pitanjima (FAQ).

**Prepreka.** Ustanove se nigdje ne spominju izravno osim u općoj rečenici („svi javni i sektorski naručitelji”); popis referenci prikazuje samo JLS-ove, iako većinu naručitelja čine ustanove [Č: 212 naručitelja prema 95 JLS na popisu].

---

## 3. Gradovi osnivači (Koprivnica, Varaždin, Virovitica)

**Tko je.** Gradonačelnik, pročelnici, gradske službe, članovi Upravnog vijeća, gradsko vijeće.

**Što traži.** Što agencija radi za grad (projekti, uštede, pomoć građanima); izvješća i planovi rada; kako građani grada dobivaju besplatnu pomoć.

**Problem.** Opravdati godišnje sufinanciranje pred vijećem i javnošću.

**Što treba moći napraviti.** Vidjeti stranicu „Za grad Koprivnicu / Varaždin / Viroviticu” s aktivnostima i rezultatima (iz godišnjih izvješća); jasno vidjeti besplatne usluge za građane svog grada; preuzeti izvješće o radu.

**Mjerilo uspjeha.** [P] Kvalitativno: povratna informacija UV-a; korištenje stranica po gradu.

**Prepreka.** Rezultati za osnivače postoje samo u PDF-u godišnjeg izvješća (56 stranica); Virovitica je na stranici UV-a pogrešno povezana; ured u Virovitici nije naveden `[PROVJERITI]` postoji li.

---

## 4. Građani: obiteljske kuće, FNE, energetska obnova

**Tko je.** [P] Vlasnik obiteljske kuće (često 40–70 godina, starija kuća, račun za grijanje kao okidač) ili mlađi vlasnik koji planira FNE. Dvije podskupine:
- **4a Građani gradova osnivača**: savjetovanje je besplatno [Č: NAV; WEB/gradani-…].
- **4b Građani izvan gradova osnivača**: personalizirana ponuda i plaćanje [Č: NAV] `[PROVJERITI]` smije li se ovo javno objaviti i u kojem obliku.

**Što traži.** Ima li sada otvoren javni poziv; koliko mogu dobiti (npr. „do 600 €/kW”, vijest 8. 12. 2026.); što trebam pripremiti; je li moja kuća prikladna za FNE (solarna mapa); kome se obratiti i je li to besplatno.

**Problem.** Nesnalaženje u natječajnoj dokumentaciji; strah od pogreške u prijavi; nepovjerenje prema izvođačima.

**Što treba moći napraviti.**
1. Na naslovnici odmah vidjeti **status poziva** (otvoren / najavljen / zatvoren, s datumom zadnje provjere).
2. Odabrati „Gdje živim” i saznati imam li pravo na besplatnu pomoć.
3. Proći **vodič korak po korak** (dokumenti, rokovi, česte pogreške) i postaviti pitanje VIREAS-u.
4. Ući u solarnu mapu ako je dostupna za moj grad.
5. Zakazati savjetovanje (obrazac, telefon, termin) ili se prijaviti na obavijest o sljedećem pozivu.

**Mjerilo uspjeha.** Broj zakazanih savjetovanja; prijave na obavijesti; razgovori s VIREAS-om koji završe upitom.

**Prepreka.** Zastarjele stranice (P4); nema statusa poziva; nema obavijesti; VIREAS nije predstavljen; građanin izvan osnivača ne zna što ga čeka (S3).

**Scenarij A6:** *Građanin traži informacije o sufinanciranju energetske obnove.* *Korisnik pristupa stranici isključivo mobilnim uređajem.* [P] Za ovu skupinu mobitel je primarni uređaj, a dolazak preko Facebooka ili Googlea vjerojatan.

---

## 5. Suvlasnici i predstavnici suvlasnika višestambenih zgrada (i upravitelji)

**Tko je.** Predstavnik suvlasnika (volonter, često stariji), upravitelj zgrade (profesionalac).

**Što traži.** Je li raspisan poziv; kako donijeti odluku suvlasnika (postotak suglasnosti); koja je dokumentacija potrebna (energetski pregled, projekt); koliko traje; kako financirati vlastiti udio.

**Problem.** Koordinacija mnogo vlasnika; dug proces; neizvjesnost poziva.

**Što treba moći napraviti.** Pronaći vodič za višestambene zgrade (faze od odluke do izvedbe); prijaviti zgradu na informativnu radionicu ili savjetovanje; preuzeti materijale za sastanak suvlasnika.

**Mjerilo uspjeha.** Prijave na radionice; upiti po zgradi.

**Prepreka.** Stranica iz 1/2024 kaže da se ne zna kad će biti novi poziv, a radionica 12/2026 postoji samo kao vijest.

**Scenarij A6:** *Predstavnik suvlasnika traži informacije o obnovi višestambene zgrade.*

---

## 6. Poslovni subjekti

**Tko je.** [Č] Investitori u infrastrukturne projekte s EU sredstvima (hoteli, turistički objekti, poslovne zgrade: reference klimatskog potvrđivanja); [P] mala i srednja poduzeća koja razmišljaju o FNE ili obnovi.

**Što traži.** Klimatsko potvrđivanje za prijavu (rok, cijena, trajanje); pomoć pri prijavi na pozive za poduzetnike; FNE na poslovnom objektu.

**Problem.** Rok prijave i nepoznata procedura DNSH i klimatske otpornosti.

**Što treba moći napraviti.** Naći klimatsko potvrđivanje i pod „poduzeća”, ne samo pod „javni sektor”; vidjeti privatne reference; poslati upit s rokom prijave.

**Mjerilo uspjeha.** Upiti poduzeća za klimatsko potvrđivanje.

**Prepreka.** Na naslovnici je klimatsko samo pod „Javni sektor”; ponuda za privatni sektor je obećanje bez sadržaja (S6).

[R] **Ne obećavati** uslugu za privatni sektor koja ne postoji `[PROVJERITI]` koje usluge agencija stvarno nudi poduzećima osim klimatskog potvrđivanja.

---

## 7. Nacionalni i međunarodni projektni partneri

**Tko je.** Energetske agencije, gradovi, sveučilišta i istraživačke organizacije iz EU i regije; nositelji projektnih prijava koji traže partnera; mreže (FEDARENE, Energy Cities).

**Što traži.** Kompetencije i tematska područja; uloge u ranijim projektima (vodeći partner ili partner, WP voditelj); rezultate; ključne ljude (CV, uloge); pravni status (javno tijelo); PIC broj `[PROVJERITI]`; kontakt za suradnju.

**Problem.** Brza procjena je li REA Sjever pouzdan partner za konkretan poziv.

**Što treba moći napraviti (na EN).** Pregled portfelja projekata filtriran po temi i programu; vidjeti ulogu REA Sjever i ostvarene rezultate; preuzeti „partner profile” (1 stranica); naći kontakt za projektnu suradnju.

**Mjerilo uspjeha.** Pozivi u konzorcije; posjete EN stranicama projekata.

**Prepreka.** EN verzija nema projekte ni usluge, a EN naslovnica prikazuje HR vijesti (S8); uloga REA Sjever nije opisana (S4).

**Scenarij A6:** *Međunarodni partner traži informacije o stručnosti i projektnim referencama agencije.*

---

## 8. Stručna javnost (projektanti, energetski certifikatori, izvođači, akademska zajednica, druge agencije, studenti)

**Što traži.** Stručne materijale (priručnici, smjernice, alati), edukacije i događaje, rezultate projekata (npr. OUR-CEE priručnik o odstupanju stvarnih od projektiranih svojstava), stav agencije o propisima.

**Što treba moći napraviti.** Pretražiti **bazu znanja** po temi i vrsti dokumenta; prijaviti se na događaj; citirati dokument (stabilan URL, autor, datum).

**Mjerilo uspjeha.** Preuzimanja; prijave na događaje; vanjske poveznice na materijale.

**Prepreka.** „Stručni dokumenti” ima 7 stavki; materijali su raspršeni po projektima i vijestima; nema kalendara događaja.

---

## 9. Sekundarne skupine

| Skupina | Što treba moći napraviti | Prepreka danas |
|---|---|---|
| **Novinari** (scenarij A6) | u 1 klik naći: tko je agencija (3 rečenice), osnovne činjenice s datumom, kontakt za medije, logo i fotografije, najnovija priopćenja | nema sekcije za medije; nedosljedne brojke |
| **Kandidati za posao** | vidjeti otvorene natječaje i kako je raditi u agenciji | „Rad u REA” nije mijenjana od 2022.; kategorije natječaja nedosljedne |
| **Podnositelji ZPPI zahtjeva i nadzorna tijela** | naći službenika za informiranje, obrasce, dokumente | sadržaj postoji, ali s greškom u e-mail poveznici |
| **Zaposlenici kao urednici** (scenarij A6) | objaviti vijest, ažurirati status poziva, dodati referencu ili projekt **bez developera i bez Elementora** | Elementor raspored; brojke ručno na više mjesta; slike s tekstom |
| **AI pretraživači i asistenti** (posrednička publika) | izvući točne činjenice: tko, što, za koga, gdje, kontakt, reference s datumom | nema H1 ni opisa; kontakti u slikama; nedosljedne brojke |

## 10. Zajednički zaključci za strategiju

1. [P] Najmanje četiri različita „ulaza” imaju smisla: **po ulozi** (JLS, ustanova, građanin, poduzeće, partner), **po obvezi ili roku**, **po temi** (nabava energije, planiranje, obnova zgrada, OIE, klima) i **po alatu** (VIREAS, solarna mapa). Danas postoji samo prvi, i to nepotpun.
2. [R] Svaka ciljna skupina mora imati **jedan glavni zadatak** na stranici, mjerljiv kao konverzija: JLS → upit za ponudu / OJN iskaz interesa; građanin → savjetovanje / obavijest o pozivu; partner → kontakt za suradnju; novinar → kontakt za medije.
3. [R] „Besplatno ili plaćeno” treba biti **vidljivo atribut** svake usluge (za koga, tko plaća).
