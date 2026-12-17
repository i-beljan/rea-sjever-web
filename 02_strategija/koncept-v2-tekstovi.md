---
agent: A2
zadatak: BRIEF_A2_koncept-v2 (tekstovi i činjenice na konceptu v2)
predmet: 08_koncept-scrolltide/krug-1/izvor-v2.html (vidljivi tekstovi, aria-oznake, tekstovi u JS-u: panel karte, koraci OJN-a, primjeri PITAI-ja)
datum: 2026-12-17
status: prijedlog; kod nije mijenjan
---

# Koncept v2: provjera tekstova i činjenica

**Oznake statusa u stupcu „Problem”:** **P** potvrđeno izvorom (bez izmjene ili samo stilska) · **N** netočno ili zavaravajuće (ispravak) · **?** nepotvrđeno (sigurnija formulacija koja zadržava smisao) · **T** ton, jasnoća, terminologija.

**Kratice izvora** (pristup 17. 12. 2026.): **BRO** = brošura v3 (`ulazi/interni-materijali/`) · **POT** = `ulazi/interni-materijali/POTVRDENO_iz_materijala.md` · **NAV** = `navodi-naručitelja.md` (interno) · **WEB/[slug]** = https://rea-sjever.hr/[slug]/ (REST API) · **OJNWEB** = https://objedinjenanabava.hr · **VIJ** = vijest na rea-sjever.hr · **REG** = `02_strategija/sadrzaj/brojke-registar.md` · **TERM** = `pozicioniranje-i-poruke.md` § 5 · **GI2025** = godišnje izvješće za 2025. · **KARTA** = podaci karte u `08_koncept-scrolltide/index.html` (razine 3 / 2 / 1 / 0 = 8 / 5 / 7 / 5 gradova i općina, zbroj 25), uspoređeni s javnim popisima referenci.

---

## 1. Deset najvažnijih izmjena

1. **Karta, zadnji korak (SR tekst i panel): „Još 101 grad i općina te 8 županija. Ukupno 121 jedinica lokalne samouprave.”** Zbroj ne vrijedi: 121 = 20 (KKŽ) + 101, županije nisu JLS (REG § 3.1). Do potvrde tumačenja „8 županija” prikazati samo „Još 101 grad i općina diljem Hrvatske. Ukupno 121 grad i općina.” **N**
2. **Građani, oznaka „Do 600 €/kW za sunčanu elektranu (EnU-5/26)”.** Poziv vrijedi samo za elektrane **već ugrađene** (račun od 1. 9. 2025. do 21. 7. 2026.), najviše 50 % troška. Čitatelj koji tek planira elektranu bi zaključio da je 600 €/kW dostupno i njemu. Zamjena: „Poziv EnU-5/26: 600 €/kW za već ugrađenu sunčanu elektranu”. **N**
3. **OJN naslov „230+ naručitelja, jedan postupak.”** Sugerira da je svih 230+ u jednom postupku. Izvor kaže da je agencija dosad „omogućila povoljne uvjete za više od 230 naručitelja”, a postupci za struju i plin su odvojeni (u 2025.: 212 za struju, 124 za plin, GI2025). Zamjena: „Više od 230 naručitelja. Jedan postupak umjesto mnogih.” **N**
4. **Hero: „Građanima gradova osnivača savjetujemo besplatno.”** Izvor ograničava besplatno savjetovanje na **energetsku obnovu obiteljskih kuća** (WEB/gradani-…). Zamjena: „Građanima Koprivnice, Varaždina i Virovitice besplatno savjetujemo o obnovi obiteljskih kuća.” **N**
5. **Javne ustanove: „Škole, vrtići, domovi zdravlja i gradska poduzeća — većina od 230+ naručitelja”.** Nema izvora za „većina” ni za nabrojene vrste; javni popisi referenci imenuju gradove, općine i jednu županiju. Zamjena: „Javni i sektorski naručitelji mogu se uključiti u objedinjenu nabavu struje i plina.” **?** (OJNWEB, WEB/objedinjena-…)
6. **Alati, uvod: „Asistenti s oznakom AI odgovaraju samo iz provjerenih dokumenata i uvijek navode izvor.”** Za PITAI vrijedi (POT, letak), za VIREAS nije potvrđeno, a drugi primjer odgovora u prozoru razgovora nema izvora. Zamjena: „PITAI odgovara iz javnih dokumenata općine i navodi izvor. VIREAS je AI asistent i može pogriješiti.” **?**
7. **Alati, drugi primjer razgovora („Koji otpad se odvozi 11. 12. 2026.?”).** Datum je prošao, odgovor nema izvor, a podatak je moguće izmišljen ili testni. Ukloniti ili zamijeniti potvrđenim primjerom iz Legrada. Prvi primjer (potpora 500,00 eura) zadržati samo uz potvrdu općine Legrad. **?** `[PROVJERITI]`
8. **Solarna mapa: „Procjena pogodnosti krova za sunčanu elektranu — solarnamapa.hr.”** Mapa trenutačno pokriva Varaždin, Koprivnicu, Vinkovce, Legrad i Opatiju (solarnamapa.hr) i zove se „Mapa solarnog potencijala” (TERM). Zamjena navodi naziv i pokrivenost. **N/?**
9. **Brojke u hero statistici.** „121 jedinica lokalne samouprave” (JLS se ne piše u naslovima, TERM), „23 grada i općine obuhvaćena” (padež) i „javnih naručitelja u objedinjenoj nabavi” (zvuči kao trenutačno stanje, a 230+ je zbroj kroz postupke). Zamjene: „121 grad i općina s kojima surađujemo”, „23 grada i općine obuhvaćene SECAP-om”, „javnih naručitelja kojima smo proveli objedinjenu nabavu struje i plina”. **T/N**
10. **Generički naslovi sekcija:** „Odaberite tko ste — ostalo je kratko.”, „Sve na jednom mjestu.”, „Znanje koje radi umjesto vas.”, „Europski novac, lokalni rezultati.”, „Što se događa.”. Zamjene u § 2 (npr. „Počnite od toga tko ste.”, „Od nabave struje do pitanja mještana.”, „Alati koje smo razvili.”, „Projekti u provedbi: što radimo i s kim.”, „Novosti i rokovi koji teku.”). **T**

---

## 2. Tablica po lokaciji

Redoslijed prati stranicu. Izvor „bez izmjene” znači da je tvrdnja provjerena i ostaje.

### 2.1 Meta, navigacija, izbornik

| Lokacija | Trenutni tekst | Problem | Predložena zamjena | Izvor |
|---|---|---|---|---|
| `<title>` | REA Sjever · Stručni partner općina i gradova za energiju i klimu | **P** (poruka iz BRO) | bez izmjene | POT |
| meta description | „…javna, neprofitna agencija gradova Koprivnice, Varaždina i Virovitice. Nabava struje i plina, ISGE, planski dokumenti, klimatsko potvrđivanje i podrška mještanima.” | **T** „agencija gradova” nije pravni naziv, „ISGE” bez objašnjenja u opisu za tražilicu | „Regionalna energetska agencija Sjever: javna neprofitna ustanova koju su osnovali Koprivnica, Varaždin i Virovitica. Objedinjena nabava struje i plina, planski dokumenti, klimatsko potvrđivanje i savjet za mještane.” (≤ 160 znakova) | WEB/o-nama; WEB/upravno-vijece-i-osnivaci |
| Navigacija | Za koga radimo · Usluge · Nabava energije · Projekti · Novosti · Kontakt · EN | **T** „Nabava energije” nije naziv usluge i može se pročitati kao nabava za agenciju | „Objedinjena nabava” (u izborniku: „Objedinjena nabava struje i plina”) | TERM (OJN); WEB/javna-nabava (ta stranica je nabava same agencije) |
| Gumb u navigaciji | Pošaljite upit → | **P** vodi na kontakt | bez izmjene | WEB/kontakt |
| Izbornik, skupina „Za koga” | Gradovi i općine · Javne ustanove · Građani · Poduzeća (sve vode na `#za-koga`) | **T** četiri različite oznake, isto odredište: korisnik očekuje različite stranice | zadržati oznake, a u produkciji svaku povezati na vlastitu ulaznu stranicu ili sidro unutar `#za-koga` | IA |
| Izbornik, „Objedinjena nabava energije” | Objedinjena nabava energije | **T** terminologija | „Objedinjena nabava struje i plina” | TERM |
| aria „Izbornik” / gumb „Zatvori” | Izbornik / Zatvori | **P** | bez izmjene | — |

### 2.2 Hero i karta suradnje

| Lokacija | Trenutni tekst | Problem | Predložena zamjena | Izvor |
|---|---|---|---|---|
| Nadnaslov | Za općine, gradove i javne ustanove | **P** | bez izmjene | BRO; POT |
| H1 | Stručni partner općina i gradova za energiju i klimu. | **P** poruka je iz brošure. **T** „stručni partner” je opća fraza, ali je naručitelj potvrdio poruku, pa je zadržavamo; konkretnost nosi uvod | bez izmjene. Alternativa za test (TERM § 1.3, kandidat 2): „Pomažemo gradovima i općinama ispuniti energetske obveze i smanjiti troškove energije.” | POT; TERM |
| Uvod (lead), 1. rečenica | Javna, neprofitna agencija gradova Koprivnice, Varaždina i Virovitice. | **?** Točan opis na izvoru je „javna neprofitna ustanova osnovana 2009.”; osnivači su tri grada | „Javna neprofitna ustanova koju su 2009. osnovali Koprivnica, Varaždin i Virovitica.” `[PROVJERITI]` jesu li gradovi osnivači od 2009. ili je to godina osnivanja ustanove (izvor kaže samo „osnovana 2009.”). Sigurnija: „Javna neprofitna ustanova koju su osnovali Koprivnica, Varaždin i Virovitica.” | WEB/o-nama; WEB/upravno-vijece-i-osnivaci |
| Uvod, 2. rečenica | Od nabave struje i plina i vođenja ISGE-a do planova, klimatskog potvrđivanja i podrške mještanima — sve na jednom mjestu. | **P** (BRO podnaslov). **T** dugačka, „ISGE” bez objašnjenja | „Od objedinjene nabave struje i plina i ISGE-a (sustava za praćenje potrošnje energije) do planova, klimatskog potvrđivanja i podrške mještanima. Sve na jednom mjestu.” | POT; WEB/upravljanje-…-isge |
| Uvod, 3. rečenica | Građanima gradova osnivača savjetujemo besplatno. | **N** nepotpuno: besplatno je savjetovanje o energetskoj obnovi obiteljskih kuća | „Građanima Koprivnice, Varaždina i Virovitice besplatno savjetujemo o obnovi obiteljskih kuća.” | WEB/gradani-energetska-obnova-obiteljskih-kuca; NAV |
| Oznake ispod uvoda | Gradovi i općine → · Javne ustanove → · Građani → · Poduzeća → | **T** sve vode na isto sidro | zadržati; vidi 2.1 | — |
| Skrolaj-poziv (`.cue`) | Skrolajte: gdje već radimo | **T** anglicizam | „Pomaknite stranicu: gdje već radimo” | — |
| Panel karte, nadnaslov | S nama već rade · Koprivničko-križevačka županija | **P** (naziv karte u BRO) | bez izmjene | POT |
| Brojač | 0 … 20 / 25 | **P** 20 od 25; zbroj razina 8+5+7 = 20 | uz brojač dodati jedinicu: „/ 25 gradova i općina” | POT; KARTA |
| Panel, korak 1, naslov | Tri ili više usluga i projekata | **T** nedosljedno s legendom („usluga ili projekata”) | „Tri ili više usluga ili projekata” | BRO (1 / 2 / 3+) |
| Panel, korak 1, tekst | Osam gradova i općina, među njima Koprivnica, Križevci i Legrad. | **P** KARTA razina 3: 8 (Koprivnica, Križevci, Legrad, Đelekovec, Gola, Hlebine, Novigrad Podravski, Ferdinandovac) | bez izmjene | KARTA |
| Panel, korak 2, tekst | Još pet općina — od Koprivničkog Ivanca do Virja. | **T** „od … do” sugerira poredak ili geografski raspon kojeg nema. Razina 2: Koprivnički Ivanec, Peteranec, Koprivnički Bregi, Virje, Gornja Rijeka | „Dvije usluge ili projekta: pet općina, među njima Peteranec i Virje.” | KARTA |
| Panel, korak 3, tekst | Sedam općina, od Kalnika do Kloštra Podravskog. Ukupno 20 od 25. | **T** isto | „Jedna usluga ili projekt: sedam općina, među njima Kalnik i Drnje. Ukupno 20 od 25.” | KARTA (razina 1: Drnje, Rasinja, Novo Virje, Kalinovac, Kloštar Podravski, Kalnik, Sveti Petar Orehovec) |
| Panel, korak 4, naslov | Još 101 grad i općina te 8 županija | **N** miješa JLS i županije (vidi izmjenu 1) | „Još 101 grad i općina diljem Hrvatske” | BRO; REG § 3.1 |
| Panel, korak 4, tekst | Ukupno 121 jedinica lokalne samouprave. Na karti: gradovi osnivači Koprivnica, Varaždin i Virovitica. | **N** vidi gore; **T** „jedinica lokalne samouprave” | „Ukupno 121 grad i općina: 20 u Koprivničko-križevačkoj županiji i 101 izvan nje. Na karti su označeni gradovi osnivači: Koprivnica, Varaždin i Virovitica.” Podatak o 8 županija dodati tek uz potvrdu: „te 8 županija kao naručitelji” `[PROVJERITI]` | BRO; REG § 3.1 |
| Legenda | 3 ili više · 2 · 1 · još ne | **T** „još ne” obećava suradnju koja nije dogovorena; „2” i „1” bez jedinice | „3 ili više usluga ili projekata · 2 · 1 · bez suradnje” | BRO |
| Statistika 1 | **230+** javnih naručitelja u objedinjenoj nabavi struje i plina | **N** vidi izmjenu 9 (zbroj kroz postupke, definicija `[PROVJERITI]`) | „**230+** javnih naručitelja kojima smo proveli objedinjenu nabavu struje i plina” | WEB/objedinjena-…; REG `ojn-narucitelji` |
| Statistika 2 | **121** jedinica lokalne samouprave s kojima surađujemo | **T** JLS | „**121** grad i općina s kojima surađujemo” (tekst iz REG) | REG `jls-suradnja` |
| Statistika 3 | **50+** dokumenata klimatskog potvrđivanja | **P** | bez izmjene | BRO; WEB/klimatsko-potvrdivanje |
| Statistika 4 | **23** grada i općine obuhvaćena SECAP-om | **T** padež: iza 23 dolazi genitiv množine | „**23** grada i općine obuhvaćena SECAP-om” zamijeniti s „**23** grada i općina obuhvaćenih SECAP-om” | REG `secap-jls` |
| HUD | KKŽ 0 / 25 · Stanje: prosinac 2026. · Izvor: REA Sjever · granice geoBoundaries / © OpenStreetMap · Koprivnica 14:03 | **P** stanje i izvor. **T** „KKŽ” je kratica u sučelju; sat nema informacijsku vrijednost | „Županija 0 / 25” (ili „KKŽ” uz tooltip); ostatak bez izmjene. Sat zadržati samo kao ukras, nije tvrdnja | POT |
| SR tekst (naslov) | Suradnja s gradovima i općinama Koprivničko-križevačke županije (stanje: prosinac 2026.) | **P** | bez izmjene | POT |
| SR tekst (odlomak) | S agencijom surađuje 20 od 25 gradova i općina županije. Diljem Hrvatske još 101 grad i općina te 8 županija; ukupno 121 jedinica lokalne samouprave. | **N** vidi izmjenu 1 | „S agencijom surađuje 20 od 25 gradova i općina županije. Izvan županije surađujemo s još 101 gradom i općinom. Ukupno je to 121 grad i općina.” | REG § 3.1 |

### 2.3 Za koga radimo

| Lokacija | Trenutni tekst | Problem | Predložena zamjena | Izvor |
|---|---|---|---|---|
| Nadnaslov / H2 | Za koga radimo / Odaberite tko ste — ostalo je kratko. | **T** generički, „ostalo je kratko” ne govori što korisnik dobiva | **Počnite od toga tko ste.** (alternativa: „Što vam treba? Počnite od svoje uloge.”) | — |
| Uvod sekcije | Svaka skupina ima svoj ulaz, svoje najčešće zadatke i jedan jasan sljedeći korak. | **T** „ulaz” je interni žargon | „Za svaku skupinu pokazujemo najčešće zadatke i prvi korak.” | — |
| Red 01, naslov | Gradovi i općine | **P** | bez izmjene | — |
| Red 01, zadaci | Što općina mora po zakonu · Nabava struje i plina · Projekt za EU sredstva | **T** prvi je razgovorni i nejasan | „Zakonske obveze (ISGE, plan rasvjete, SECAP)” · „Nabava struje i plina” · „Priprema projekata za EU sredstva” | WEB/upravljanje-…-isge; WEB/plan-rasvjete-…; WEB/akcijski-plan-…-secap |
| Red 01, opis | Obveze, planski dokumenti, nabava energije i priprema projekata — za JLS u cijeloj Hrvatskoj. | **T** „JLS” u tekstu za korisnike (TERM). **P** doseg: reference iz više županija | „Zakonske obveze, planski dokumenti, nabava energije i priprema projekata za gradove i općine u cijeloj Hrvatskoj.” | TERM; WEB/objedinjena-… (reference) |
| Red 02, zadaci | Uključite ustanovu u objedinjenu nabavu · Praćenje potrošnje (ISGE) | **?** ISGE je zakonska obveza JL(R)S-a za zgrade, ne pojedinačne ustanove; nema izvora da ga agencija vodi ustanovama kao zasebnu uslugu | „Uključite se u objedinjenu nabavu struje i plina” · „Što dostavljate: ovlaštenje, ugovor, račun” (OJNWEB; `[PROVJERITI]` aktualnost popisa dokumenata) | OJNWEB; WEB/upravljanje-…-isge |
| Red 02, opis | Škole, vrtići, domovi zdravlja i gradska poduzeća — većina od 230+ naručitelja u objedinjenoj nabavi. | **?** vidi izmjenu 5 | „Javni i sektorski naručitelji mogu se uključiti u objedinjenu nabavu struje i plina.” | WEB/objedinjena-… („svim javnim i sektorskim naručiteljima”) |
| Red 03, zadaci | Do 600 €/kW za sunčanu elektranu (EnU-5/26) · Obnova kuće · Višestambene zgrade | **N** vidi izmjenu 2 | „Poziv EnU-5/26: 600 €/kW za već ugrađenu sunčanu elektranu” · „Obnova obiteljske kuće” · „Višestambene zgrade” | VIJ (8. 12. 2026.); javni-poziv-fzoeu-enu-5-26.md |
| Red 03, opis | Neovisan savjet o sufinanciranju — besplatan za građane Koprivnice, Varaždina i Virovitice. | **?** „neovisan” nije potvrđen (TERM P1, `[PROVJERITI]`); „savjet o sufinanciranju” sužava | „Besplatno savjetovanje o obnovi obiteljskih kuća i pozivima za sufinanciranje za građane Koprivnice, Varaždina i Virovitice.” | WEB/gradani-…; NAV |
| Red 03, poveznica | `rea-sjever.hr/gradani-energetska-obnova-obiteljskih-kuca/` | **P** stranica postoji | bez izmjene | WEB |
| Red 04, zadatak | Klimatsko potvrđivanje projekata | **P** | bez izmjene | WEB/klimatsko-potvrdivanje |
| Red 04, opis | Procjena otpornosti infrastrukturnih projekata na klimatske promjene, za prijave na EU sredstva. | **P** | „Procjena otpornosti projekta na klimatske promjene, obvezna za većinu infrastrukturnih projekata iz EU fondova 2021.–2027.” (preciznije, s izvora) | WEB/klimatsko-potvrdivanje |

### 2.4 Usluge

| Lokacija | Trenutni tekst | Problem | Predložena zamjena | Izvor |
|---|---|---|---|---|
| Nadnaslov / H2 | Usluge za općine i gradove / Sve na jednom mjestu. | **T** generički; ponavlja uvod u heroju | **Od nabave struje do pitanja mještana.** | — |
| Uvod | Stručna podrška u energetici, zaštiti klime i pripremi projekata. Recite nam što vaša općina planira — predložit ćemo kako to zajedno pripremiti. | **P** (BRO poziv). **T** poziv ponovljen i u kontaktu | „Stručna podrška u energetici, zaštiti klime i pripremi projekata. Usluge su podijeljene u četiri skupine.” (poziv ostaje u kontaktu) | POT |
| Skupina 01 | Nabava i potrošnja energije | **P** | bez izmjene | POT |
| OJN | Objedinjena javna nabava električne energije i prirodnog plina — Jedan postupak za više naručitelja — od dokumentacije do okvirnog sporazuma. | **P** | bez izmjene (dvije crtice zamijeniti dvotočkom: „Jedan postupak za više naručitelja: od dokumentacije do okvirnog sporazuma.”) | POT |
| ISGE | Upravljanje i održavanje ISGE-a — Praćenje i analiza potrošnje energije i vode u javnim zgradama. | **P** sadržaj; **T** ne kaže da je obvezan | „Upravljanje i održavanje ISGE-a: obveznog sustava za praćenje potrošnje energije i vode u javnim zgradama.” | WEB/upravljanje-…-isge |
| Skupina 02 | Planski dokumenti | **P** | bez izmjene | POT |
| Plan rasvjete | Plan rasvjete i akcijski plan vanjske rasvjete — Usklađivanje s propisima i plan modernizacije. | **P** (WEB), **T** nejasno koji propis | „Dokumenti koje gradovi i općine moraju donijeti prema Zakonu o zaštiti od svjetlosnog onečišćenja.” | WEB/plan-rasvjete-… |
| AP EnU | Akcijski plan energetske učinkovitosti i godišnja izvješća — Planiranje mjera i praćenje provedbe. | **?** zakonska obveza vrijedi za **županije i gradove s više od 35.000 stanovnika**; „gradovi i općine” je preširoko | „Trogodišnji plan i godišnja izvješća koje moraju izraditi županije i veliki gradovi (više od 35.000 stanovnika).” | WEB/akcijski-plan-energetske-ucinkovitosti |
| SECAP | SECAP — Izrada, izvješća o provedbi i revizije akcijskog plana energetski i klimatski održivog razvitka. | **T** puni naziv tek u opisu; nema koristi za čitatelja | „Akcijski plan energetski i klimatski održivog razvitka: izrada, izvješća o provedbi i revizija. Sve češće je preduvjet za prijavu na EUCF i pozive Fonda.” | WEB/akcijski-plan-…-secap |
| Skupina 03 | Priprema projekata | **P** | bez izmjene | POT |
| Klimatsko potvrđivanje | Procjena otpornosti infrastrukturnih projekata na klimatske promjene. | **P** | bez izmjene | WEB/klimatsko-potvrdivanje |
| Strategija ZUO | Strategija zelene urbane obnove — Zelena infrastruktura, otpornost i kružno gospodarenje prostorom. | **P** | bez izmjene | WEB/strategija-zelene-urbane-obnove |
| Priprema energetskih projekata | Stručne podloge za energetska ulaganja općine. | **P** (BRO, nova stavka). **T** nema poveznice; izgleda kao da nije kliknutljivo | tekst zadržati; u produkciji dodati odredišnu stranicu ili „Pošaljite upit” `[PROVJERITI]` voditelj usluge | POT |
| Skupina 04 | Podrška mještanima | **P** | bez izmjene | POT |
| Lokalni programi obnove | Financijski instrumenti općine za obnovu obiteljskih kuća. | **P** | bez izmjene | POT; NAV (Investicijski forum 15. 12. 2026.) |
| Energetsko savjetovanje | Organizacija savjetovanja u vašoj općini. | **P** | bez izmjene | POT |
| PITAI u popisu | PITAI — virtualni asistent općine [AI] — Odgovori mještanima 24/7/365, iz javnih dokumenata općine. | **P** (POT, letak) | „…Odgovara mještanima 24/7/365 iz javnih dokumenata općine, uz navedeni izvor.” | POT (PITAI letak) |

### 2.5 Objedinjena nabava (OJN trenutak)

| Lokacija | Trenutni tekst | Problem | Predložena zamjena | Izvor |
|---|---|---|---|---|
| Nadnaslov | Objedinjena javna nabava struje i plina | **T** puni naziv je „električne energije i prirodnog plina”; u nadnaslovu dopušteno | „Objedinjena javna nabava električne energije i prirodnog plina” (ako stane), inače bez izmjene | TERM |
| H2 | 230+ naručitelja, jedan postupak. | **N** vidi izmjenu 3 | **Više od 230 naručitelja. Jedan postupak umjesto mnogih.** | WEB/objedinjena-…; GI2025 § 8 |
| Uvod | Već gotovo deset godina REA Sjever kao središnje tijelo za javnu nabavu provodi zajedničke postupke za gradove, općine, županije i javne ustanove iz cijele Hrvatske — od savjetovanja do ugovora. | **P** („gotovo deset godina”, WEB). **T** zastarijeva; nezgrapna rečenica | „Od 2016. provodimo zajedničke postupke nabave kao središnje tijelo za javnu nabavu: za gradove, općine, županije i javne ustanove iz cijele Hrvatske, od savjetovanja do sklapanja ugovora.” (godina 2016. iz GI2025; `[PROVJERITI]` prvi postupak) | WEB/objedinjena-…; GI2025 § 8 |
| Korak 1, naslov | Ovlaštenje | **P** | „Ovlaštenje i dokumenti” | OJNWEB |
| Korak 1, tekst | Naručitelj ovlašćuje REA Sjever kao središnje tijelo za javnu nabavu i dostavlja postojeći ugovor i račun. | **P** (OJNWEB: ovlaštenje, ugovor s opskrbljivačem, račun za zadnje razdoblje, 1 mjesec). `[PROVJERITI]` aktualnost popisa | „Naručitelj ovlašćuje REA Sjever kao središnje tijelo za javnu nabavu i dostavlja ugovor s opskrbljivačem te račun za zadnje obračunsko razdoblje.” | OJNWEB |
| Korak 2, naslov i tekst | Analiza potrošnje — Za svakog naručitelja analiziramo potrošnju struje i plina i određujemo količinu koju treba ugovoriti. | **P** | bez izmjene | WEB/objedinjena-…; OJNWEB |
| Korak 3, naslov | Dokumentacija i postupak | **P** | bez izmjene | OJNWEB |
| Korak 3, tekst | Pripremamo dokumentaciju i provodimo postupak u ime svih naručitelja — uključujući komunikaciju s DKOM-om ako se netko žali. | **P**; **T** „DKOM” bez objašnjenja | „Pripremamo dokumentaciju, objavljujemo poziv u EOJN-u i provodimo postupak u ime svih naručitelja. Ako se netko žali, mi komuniciramo s DKOM-om (državnom komisijom za kontrolu postupaka javne nabave).” | OJNWEB |
| Korak 4, naslov | Okvirni sporazum | **P** | bez izmjene | OJNWEB |
| Korak 4, tekst | Okvirni sporazum sklapa se s ekonomski najpovoljnijim ponuditeljem. Jedan postupak umjesto stotinu. | **N** „umjesto stotinu” nije brojka iz izvora; 100 naručitelja u jednom postupku nije potvrđeno | „Biramo ekonomski najpovoljnijeg ponuditelja i sklapamo okvirni sporazum. Jedan postupak umjesto zasebnog postupka za svakog naručitelja.” | WEB/objedinjena-…; OJNWEB |
| Korak 5, naslov | Ugovori i stabilnija cijena | **N** „stabilnija cijena” je obećanje bez dokaza | „Ugovori” | OJNWEB |
| Korak 5, tekst | Slijede ugovori s odabranim opskrbljivačem. Zajednički nastup donosi povoljnije i stabilnije cijene i manji rizik nalaza revizije. | **?** izvor tvrdi „cilj je smanjiti rizik”, ne jamči cijenu | „Svaki naručitelj sklapa ugovor na temelju okvirnog sporazuma. Zajednička nabava smanjuje rizik skoka cijena i rizik negativnog nalaza revizije.” | OJNWEB („smanjenje rizika”, „smanjen rizik negativnog revizijskog izvještaja”) |
| Oznaka koraka | Korak 1 / 5 | **P** | bez izmjene | — |
| Brojač u SVG-u | 0 … 230 naručitelja | **N** isto kao H2: dodati „+” i jedinicu | „230+ naručitelja” | REG |
| CTA | Uključite se u nabavu → / OJN platforma | **T** | „Uključite se u objedinjenu nabavu →” / „OJN platforma” (opis u 2.7). Rok i datum nove nabave `[PROVJERITI]` javni rok (interni rokovi 15. 4. i 1. 6. 2027. nisu za javnu objavu, NAV) | NAV; REG |

### 2.6 Iz prakse: zajednički SECAP

| Lokacija | Trenutni tekst | Problem | Predložena zamjena | Izvor |
|---|---|---|---|---|
| Nadnaslov | Iz prakse · središnja Podravina | **P** | bez izmjene | POT |
| H2 | Sedam općina, jedan SECAP. | **P** (7 općina, zajednički SECAP) | bez izmjene | POT; WEB/akcijski-plan-…-secap |
| Tekst | Zajednički akcijski plan energetski i klimatski održivog razvitka za sedam općina — jedan postupak, jedan dokument, svaka općina sa svojim mjerama. SECAP je sve češće preduvjet za prijavu projekata. | **?** „svaka općina sa svojim mjerama” i „jedan postupak” nisu na izvoru; **T** | „Zajednički SECAP za sedam općina središnje Podravine: jedan dokument umjesto sedam. SECAP je sve češće preduvjet za prijavu projekata, npr. na EUCF.” (druga rečenica iz POT i WEB) | POT; WEB/akcijski-plan-…-secap |
| Popis općina | Legrad · Đelekovec · Hlebine · Gola · Novigrad Podravski · Peteranec · Koprivnički Ivanec | **P** | bez izmjene | POT; WEB |
| Velika brojka „7” | 7 (aria-hidden) | **P** | bez izmjene | — |
| aria karte | Karta Koprivničko-križevačke županije s istaknutih sedam općina zajedničkog SECAP-a | **T** gramatika | „Karta Koprivničko-križevačke županije. Istaknuto je sedam općina zajedničkog SECAP-a.” | — |

### 2.7 Alati

| Lokacija | Trenutni tekst | Problem | Predložena zamjena | Izvor |
|---|---|---|---|---|
| H2 | Znanje koje radi umjesto vas. | **T** preuveličano (alat ne zamjenjuje stručnjaka) | **Alati koje smo razvili.** | — |
| Uvod | Vlastiti digitalni alati agencije. Asistenti s oznakom AI odgovaraju samo iz provjerenih dokumenata i uvijek navode izvor. | **?** vidi izmjenu 6 | „Digitalni alati koje je razvila agencija. PITAI odgovara iz javnih dokumenata općine i navodi izvor. VIREAS je AI asistent i može pogriješiti.” | POT; TERM § 4 |
| Zaglavlje razgovora | PITAI · Općina 24/7/365 [AI] | **P** | bez izmjene | POT |
| Razgovor, pitanje 1 | Koliko iznosi potpora Općine za opremu za prvo dijete rođeno 2026.? | **?** nije potvrđeno da je odgovor stvaran i objavljiv | zadržati samo uz potvrdu općine Legrad `[PROVJERITI]`. Do tada: „Primjer upita (ilustracija)” | POT (PITAI Legrad) |
| Razgovor, odgovor 1 | Od 1. siječnja 2026. potpora … iznosi 500,00 eura jednokratno. Izvor: Odluka o potpori za nabavku opreme za djecu | **?** iznos i naziv odluke nisu provjereni na izvoru | isto kao gore; nijedan iznos ne ostaje bez potvrde | `[PROVJERITI]` |
| Razgovor, pitanje 2 i odgovor 2 | Koji otpad se odvozi 11. 12. 2026.? — Za petak 11. 12. 2026. predviđen je odvoz miješanog komunalnog otpada i papira. | **N/?** datum je prošao; odgovor nema izvor, što protivi tvrdnji u uvodu | ukloniti. Zamjena (ako postoji potvrđen primjer bez datuma): drugi stvarni upit s navedenim izvorom | — |
| Bilješka ispod | Primjeri upita — PITAI Legrad. Odgovara samo iz javnih dokumenata općine, ne čuva povijest razgovora, infrastruktura u EU. | **P** (letak) | „Primjer iz PITAI-ja Legrad. Odgovara iz javnih dokumenata općine, ne čuva povijest razgovora, infrastruktura je u EU.” | POT (PITAI letak) |
| Popis, PITAI | PITAI [za općine · AI] — Virtualni asistent općine na hrvatskom, mađarskom i engleskom. Općina ga sama ažurira. Uspostava u tri koraka… | **P**. **T** poveznica vodi na instancu Legrada, a oznaka glasi samo „PITAI” | oznaka „PITAI Legrad (primjer u radu)”, a opis: „Virtualni asistent općine na hrvatskom, mađarskom i engleskom. Općina ga sama ažurira. Uvođenje u tri koraka: odabir dokumenata, učitavanje i provjera, pokretanje i edukacija administratora.” Kontakt usluge: Denis Premec (POT) ili opći info@ prema preferenciji naručitelja | POT |
| Popis, VIREAS | VIREAS [za građane · AI] — Virtualni asistent agencije za pitanja o energetskoj obnovi i sufinanciranju. | **?** „sufinanciranju” i „virtualni asistent agencije” nisu potvrđeni; TERM traži „AI asistent za pitanja o energetskoj obnovi” | „AI asistent za pitanja o energetskoj obnovi. Može pogriješiti; za odluku razgovarajte s nama.” `[PROVJERITI]` točan opseg i izvori | TERM; GI2025 (BauNOW) |
| Popis, Solarna mapa | Solarna mapa [za građane] — Procjena pogodnosti krova za sunčanu elektranu — solarnamapa.hr. | **N/?** službeni naziv je „Mapa solarnog potencijala”, pokriva Varaždin, Koprivnicu, Vinkovce, Legrad i Opatiju; „pogodnost krova” nije na izvoru | „Mapa solarnog potencijala [za građane] — Interaktivna procjena potencijala za sunčanu elektranu na objektima u Varaždinu, Koprivnici, Vinkovcima, Legradu i Opatiji.” | solarnamapa.hr; TERM |
| Popis, OJN platforma | OJN platforma [za naručitelje] — Ulaz za naručitelje uključene u objedinjenu nabavu — objedinjenanabava.hr. | **?** nije potvrđeno što platforma radi za prijavljene naručitelje; adresa u opisu je suvišna | „Stranica objedinjene nabave: opis usluge, reference i kontakt. Za naručitelje u nabavi: OJN platforma.” `[PROVJERITI]` funkcija platforme | OJNWEB |

### 2.8 Projekti

| Lokacija | Trenutni tekst | Problem | Predložena zamjena | Izvor |
|---|---|---|---|---|
| Nadnaslov | EU projekti u provedbi | **P** (WEB/projekti: 10 aktualnih projekata) | bez izmjene | WEB/projekti |
| H2 | Europski novac, lokalni rezultati. | **T** generički; obećava rezultate koje tablica ne prikazuje | **Projekti u provedbi: što radimo i s kim.** | — |
| Uvod | Agencija vodi ili sudjeluje u projektima Interrega, LIFE-a i EUKI-ja s partnerima iz cijele Europe. Svi projekti → | **N** LIFE nije među aktualnim projektima na WEB/projekti (a LIFE prijave su u pripremi, nisu odobrene) | „Agencija vodi ili sudjeluje u 10 projekata (Interreg, EUKI i drugi programi) s partnerima iz Hrvatske, Mađarske, Slovenije i drugih zemalja. Ovdje je pet. Svi projekti →” (broj 10 s WEB/projekti, stanje 17. 12. 2026.) | WEB/projekti |
| Zaglavlja tablice | Projekt · Program · Trajanje · Uloga REA Sjever | **P** | bez izmjene | — |
| CROSS-EV | Prekogranična infrastruktura za punjenje električnih vozila u ruralnim područjima · Interreg Hrvatska – Mađarska · 05/2026 – 04/2028 · Vodeći partner | **P** (vodeći partner REA Sjever; svibanj 2026. – travanj 2028.) | bez izmjene. Dodati u opis da su punionice dio projekta, a ne usluga agencije (NAV): ne treba u tablici | WEB/projekti/aktualni-projekti/cross-ev |
| REDESIGN | Usklađena metodologija obnove javnih zgrada s najlošijim energetskim svojstvima · EUKI · 03/2025 – 12/2026 · Vodeći partner | **P**. **T** projekt završava za 14 dana, završna konferencija je održana 9. 12. 2026. | zadržati, uz oznaku „završava 12/2026”, ili zamijeniti drugim aktualnim projektom (ProcuraMED, BauNOW, RuralMED Mobility, I-PRODER, OUR-CEE) uz provjeru podataka | WEB/…/redesign; VIJ |
| E-WATER | Dizalice topline voda-voda i podzemne vode · Interreg Hrvatska – Mađarska · 05/2026 – 04/2028 · Partner | **P** (vodeći partner je Grad Mohač). **T** opis je nejasan | „Elektrifikacija zgrada javne namjene dizalicama topline voda-voda; pilot-investicije u Mohaču i Varaždinu” | WEB/…/e-water |
| INDIGENUM | Digitalna rješenja za energetsku učinkovitost na prekograničnom području · Interreg Slovenija – Hrvatska · 03/2026 – 02/2028 · Partner | **P** (vodeći partner MENEA) | „AI rješenja i digitalne usluge za lokalna javna tijela u energetskoj učinkovitosti” (sažetak na izvoru: razvoj i testiranje AI rješenja, AI chatbot) | WEB/…/indigenum |
| GeoBuilding | Plitka geotermalna energija u energetskoj obnovi zgrada · Interreg Mađarska – Hrvatska · 09/2025 – 08/2029 · Partner | **P** (vodeći partner Sveučilište u Pečuhu) | bez izmjene | WEB/…/geobuilding |
| Oznake uloge | Vodeći partner / Partner | **P** za svih pet | bez izmjene | WEB/projekti |
| Format trajanja | 05/2026 – 04/2028 | **T** nerazumljivo dijelu čitatelja | „svibanj 2026. – travanj 2028.” (kao na izvoru) | WEB/projekti |

### 2.9 Novosti

| Lokacija | Trenutni tekst | Problem | Predložena zamjena | Izvor |
|---|---|---|---|---|
| Nadnaslov / H2 | Novosti / Što se događa. | **T** generički; dvije od tri kartice su pozivi s rokom | **Novosti i rokovi koji teku.** | — |
| Poveznica | Sve novosti → | **P** (`/vijesti/` postoji) | bez izmjene | WEB |
| Kartica 1, naslov | Održana završna konferencija projekta REDESIGN | **P** | bez izmjene | VIJ |
| Kartica 1, tekst | U Zagrebu o ubrzavanju obnove javnih zgrada s najlošijim energetskim svojstvima i minimalnim standardima (MEPS). | **T** datum kartice je 11. 12., a konferencija je bila 9. 12. 2026.; MEPS bez objašnjenja | „Konferencija u Zagrebu, 9. 12. 2026.: kako ubrzati obnovu javnih zgrada s najlošijim energetskim svojstvima i uvesti minimalne standarde (MEPS).” | VIJ (11. 12. 2026.) |
| Kartica 2, naslov | Do 600 €/kW sufinanciranja za ugrađenu sunčanu elektranu | **P** (naslov kaže „ugrađenu”) | bez izmjene | VIJ (8. 12. 2026.) |
| Kartica 2, tekst | Fond za zaštitu okoliša i energetsku učinkovitost objavio je javni poziv EnU-5/26 za građane koji su elektranu već ugradili. | **P**, ali nema roka | „Javni poziv EnU-5/26 za građane koji su elektranu već ugradili. Prijave od 17. 12. 2026. u 9:00, dok ima sredstava. Osigurano 4,8 milijuna eura.” `[PROVJERITI na fzoeu.hr]` status i rok (vijest: „do kraja godine ili do iskorištenja sredstava”) | VIJ; javni-poziv-fzoeu-enu-5-26.md |
| Kartica 3, naslov | Do 60.000 eura bespovratno iz instrumenta EUCF | **T** nejasno za što se dobiva | „EUCF: 60.000 eura bespovratno za investicijski koncept” | VIJ (12. 11. 2026.) |
| Kartica 3, tekst | Prijave na 8. poziv Europskog instrumenta za gradove za investicijske koncepte energetskih projekata otvorene su do 21. prosinca 2026. | **P**; rok je 21. 12. 2026. u 17:00, za 4 dana. **T** | „Prijave na 8. poziv traju do 21. 12. 2026. u 17:00. Uvjet je usvojen strateški dokument, u pravilu SECAP.” Nakon roka karticu povući | VIJ |
| Oznake kartica | 11. 12. 2026. · Projekt REDESIGN / 8. 12. 2026. · Za građane / 12. 11. 2026. · Za gradove i općine | **P** | bez izmjene | VIJ |

### 2.10 Kontakt i podnožje

| Lokacija | Trenutni tekst | Problem | Predložena zamjena | Izvor |
|---|---|---|---|---|
| Nadnaslov / H2 | Kontakt / Recite nam što vaša općina planira. | **P** (BRO poziv) | „Recite nam što vaša općina ili grad planira.” | POT |
| Uvod | Predložit ćemo kako to zajedno pripremiti. Upit prosljeđujemo osobi koja vodi uslugu. | **P** (NAV: usmjeravanje unutar agencije) | bez izmjene. Rok odgovora ne obećavati dok ga naručitelj ne odredi `[PROVJERITI]` | NAV |
| Gumb | info@rea-sjever.hr → | **P** | bez izmjene | WEB/kontakt |
| Ured Koprivnica | Trg dr. Žarka Dolinara 1, 48000 Koprivnica · 048 289 245 · info@rea-sjever.hr | **P** | bez izmjene | WEB/kontakt; memorija naručitelja |
| Ured Varaždin | Trg bana Josipa Jelačića 17, 42000 Varaždin · 099 524 9816 | **P** objavljeno na WEB/kontakt. **?** isti je broj na stranici strategije zelene urbane obnove kao kontakt pojedinca | zadržati; `[PROVJERITI]` je li to broj ureda ili osobe | WEB/kontakt; WEB/strategija-zelene-urbane-obnove |
| „Lokalno vrijeme” | Lokalno vrijeme 14:03 | **T** ukras bez koristi; sugerira radno vrijeme | zamijeniti radnim vremenom ureda `[PROVJERITI]` (7:00–16:00 na izvoru vrijedi samo za zahtjeve za pristup informacijama) ili ukloniti | WEB/zastita-podataka |
| Za medije | Nikola Terzić · nikola.terzic@rea-sjever.hr | **P** (POT, potvrda naručitelja) | dodati ulogu: „Nikola Terzić, stručni suradnik za komunikaciju” (funkcija s WEB/tim) | POT; za-medije.md |
| Podnožje, tekst | © 2026. Regionalna energetska agencija Sjever · javna ustanova gradova Koprivnice, Varaždina i Virovitice | **?** pravni opis je „javna neprofitna ustanova” | „© 2026. Regionalna energetska agencija Sjever · javna neprofitna ustanova” | WEB/o-nama |
| Podnožje, poveznice | Pravo na pristup informacijama · Zaštita osobnih podataka · Javna nabava · Naš tim · Kolačići | **P** sve stranice postoje. **T** „Javna nabava” je stranica nabave same agencije (planovi, pravilnici, registar ugovora) i zbunjuje uz objedinjenu nabavu | „Javna nabava agencije” (ili „Planovi i registar nabave”) | WEB/javna-nabava |
| Aria (brand) | Regionalna energetska agencija Sjever, početna | **P** | bez izmjene | — |
| Aria (podnožje) | Podnožje | **P** | bez izmjene | — |

---

## 3. Provjereno bez izmjene (sažetak)

- Poruka i nadnaslov (BRO), 4 grupe usluga (BRO), PITAI letak (hrvatski, mađarski, engleski; općina ažurira; bez povijesti razgovora; infrastruktura u EU).
- Brojke 230+ (definicija vidi izmjenu 9), 50+, 23; 20 od 25 gradova i općina KKŽ; razine karte 8 / 5 / 7 / 5 provjerene prema javnim popisima referenci (sve općine s OJN-om, SECAP-om i rasvjetom imaju razinu ≥ 1).
- Zajednički SECAP: sedam općina točno navedeno.
- Projekti: programi, trajanja i uloge pet prikazanih projekata.
- Adrese ureda, telefoni, opća e-pošta, kontakt za medije.
- Vijesti: datumi, iznosi i rokovi.

## 4. Stavke `[PROVJERITI]` za naručitelja

1. Tumačenje „8 označenih županija” iz brošure (županije kao naručitelji ili suradnici?). Do odgovora broj 8 se ne prikazuje.
2. Definicija „230+ naručitelja”: ukupno kroz sve postupke ili u aktualnom postupku; godina prvog postupka (2016.).
3. Jesu li gradovi osnivači ustanovu osnovali 2009. ili ustanova ima godinu 2009. (za rečenicu u uvodu).
4. Smije li se u tablici projekata zadržati REDESIGN (završava 12/2026) ili ga zamijeniti drugim aktualnim projektom.
5. PITAI Legrad: je li primjer upita i odgovora stvaran, je li općina odobrila objavu i jesu li iznos (500,00 eura) i naziv odluke točni; je li instanca javna.
6. VIREAS: točan opseg (energetska obnova, sufinanciranje?) i izvori odgovora.
7. Mapa solarnog potencijala: tko je održava i hoće li se pokrivenost širiti (danas pet mjesta).
8. OJN platforma: što točno nudi naručiteljima u nabavi; aktualnost popisa dokumenata (ovlaštenje, ugovor, račun); javni rok za pristupanje novom postupku (interni rokovi 15. 4. i 1. 6. 2027. nisu za javnu objavu).
9. Radno vrijeme ureda i je li 099 524 9816 broj ureda ili osobe.
10. Je li EnU-5/26 otvoren i do kada na službenoj stranici fzoeu.hr (vijest agencije navodi samo „do kraja godine ili do iskorištenja sredstava”).
11. Je li besplatno savjetovanje za građane gradova osnivača ograničeno na obnovu obiteljskih kuća ili vrijedi i za druge teme (npr. sunčane elektrane, višestambene zgrade).
12. Smije li se uz savjet pisati „neovisan” (TERM P1).
