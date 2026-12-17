---
agent: A1
zadatak: K4 — pristupačnost (WCAG 2.2 AA, ZPM NN 17/19, Direktiva 2016/2102)
faza: F1
status: gotovo
datum: 2026-12-17
model: sonnet
ulazi: [BRIEF_F1_val1.md (K4), PLAN.md § 4]
izlazi: [metodologija/pristupacnost.md, izvori-K4.csv]
---

## Sažetak

Hrvatski zakon (NN 17/19) obvezuje „tijela javnog sektora”, a u njih ulaze i „tijela javnog prava” iz Zakona o javnoj nabavi. REA Sjever je osnovana od triju gradova pa je **vjerojatno** obveznik (procjena, ne činjenica; vidi niže). Zakon traži pristupačnost, izjavu o pristupačnosti, mehanizam povratnih informacija i odgovor u 15 dana; nadzor vodi Povjerenik za informiranje. Zakonski mjerodavna norma je EN 301 549 (trenutačno harmonizirana verzija 3.2.1 = WCAG 2.1 AA). Preporuka: graditi na **WCAG 2.2 AA**, jer je stroži nadskup i nema poznatih prepreka. Automatski alati nisu dovoljni; plan testiranja je u odjeljku Preporuke. Na postojećoj stranici nisam pronašao izjavu o pristupačnosti.

## Činjenice (izvor + datum pristupa 2026-12-17)

**Zakon o pristupačnosti mrežnih stranica i programskih rješenja za pokretne uređaje tijela javnog sektora, NN 17/2019** (https://narodne-novine.nn.hr/clanci/sluzbeni/full/2019_02_17_358.html), prenosi Direktivu (EU) 2016/2102 (čl. 2).
- Čl. 5(1)(a): „tijelo javnog sektora” = (1) tijela državne uprave i druga državna tijela, (2) jedinice lokalne i područne (regionalne) samouprave, (3) tijela javnog prava kako su definirana zakonom o javnoj nabavi, (4) udruženja koja je osnovalo jedno ili više tih tijela radi potreba od općeg interesa bez industrijskog ili trgovačkog značenja.
- Čl. 3(1): izuzeti su javna radiotelevizija, organizacije civilnog društva bez ključnih usluga i vrtići/škole/učenički domovi (osim ključnih administrativnih funkcija).
- Čl. 3(2): izuzeti sadržaji: uredske datoteke (PDF, DOC...) objavljene prije 23. 9. 2018. (osim ako su potrebne za postupke u tijeku), prethodno snimljeni mediji prije 23. 9. 2020., prijenosi uživo, internetske karte (ako su ključne informacije za navigaciju dane pristupačno), sadržaji trećih strana koje tijelo ne financira niti razvija, arhivirani sadržaji.
- Čl. 6: zahtjev „opažljivo, operabilno, razumljivo, stabilno” (POUR).
- Čl. 7: sukladnost se pretpostavlja ako se ispunjava usklađena norma, a dok nema objavljenih upućivanja, relevantni zahtjevi EN 301 549 V1.1.2 (tekst zakona navodi tu verziju).
- Čl. 8: procjena „nerazmjernog opterećenja” obvezna; ako se na nju poziva, mora se obrazložiti u izjavi.
- Čl. 9: obvezna, redovito ažurirana izjava o pristupačnosti (u pristupačnom obliku) s: nepristupačnim dijelovima i razlozima, opisom mehanizma povratnih informacija s poveznicom, poveznicom na tijelo koje provodi nadzor. Predložak: Provedbena odluka (EU) 2018/1523. Odgovor na zahtjev korisnika u **15 dana** (ili obrazloženi naknadni rok).
- Čl. 11–13: praćenje i nadzor: **Povjerenik za informiranje** (inspekcijski nadzor provode inspektori Ureda povjerenika); izvješćivanje Komisije svake tri godine.
- Čl. 14: prekršajne kazne za tijelo javnog sektora **2.000,00–50.000,00 kuna**, za odgovornu osobu 500,00–5.000,00 kuna (iznosi u kunama onako kako ih tekst navodi; moj preračun po tečaju 7,5345: približno 265–6.636 EUR, odnosno 66–664 EUR; preračun je aritmetika, ne izvor). Čl. 14(1) kažnjava i izostanak izjave, poveznice za povratne informacije, poveznice na nadzor te neodgovaranje u roku.
- Čl. 16: rokovi: stranice objavljene prije 23. 9. 2018. do 23. 9. 2020.; mobilne aplikacije do 23. 9. 2021. Zakon na snazi od 23. 9. 2019. (čl. 17). **Nova stranica mora biti sukladna od objave** (zaključak iz čl. 16(2); stranice objavljene nakon 23. 9. 2018. nemaju prijelazno razdoblje).
- Nisam pronašao izmjene zakona; sam tekst koji sam pročitao je izvorna verzija. [PROVJERITI] u pročišćenom tekstu prije isporuke.

**Direktiva (EU) 2016/2102**, čl. 3: „tijelo javnog sektora” = država, regionalna ili lokalna tijela, tijela javnog prava i udruženja koja su osnovali takva tijela radi općeg interesa bez industrijskog/trgovačkog karaktera (https://www.legislation.gov.uk/eudr/2016/2102/article/3/data.htm?view=plain; službeni EUR-Lex https://eur-lex.europa.eu/eli/dir/2016/2102 nije bilo moguće dohvatiti WebFetchom, naslovnica je upisana kao izvor).

**Tijelo javnog prava u hrvatskom ZJN (NN 120/16, 114/22, 48/26), čl. 6(4)** (https://www.zakon.hr/z/223/zakon-o-javnoj-nabavi): pravna osoba osnovana s posebnom svrhom zadovoljavanja potreba općeg interesa koje nemaju industrijski ili trgovački karakter, i barem jedno od: javni naručitelj je financira više od 50 %, nadzire njezino upravljanje, ili imenuje više od polovice članova upravnog/nadzornog tijela.

**Norma:** EN 301 549 v3.2.1 trenutačno je harmonizirana (kolovoz 2021.), temelji se na WCAG 2.1 i sadrži i zahtjeve izvan WCAG-a; WCAG 2.2 još nije bio u harmoniziranoj verziji, a države članice smiju primjenjivati WCAG 2.2 (https://digital-strategy.ec.europa.eu/en/policies/web-accessibility-directive-standards-and-harmonisation, stranica dohvaćena iz pohrane 2026-11-30). Sekundarni izvor navodi da je **EN 301 549 V4.1.1 objavljen 2. 9. 2026.** i upućuje na WCAG 2.2 A i AA; je li citiran u Službenom listu EU, taj izvor ne navodi (https://www.dwt.com/insights/2026/09/european-accessibility-act-ict-standards-update).

**Što je novo u WCAG 2.2** (preporuka W3C od 5. 10. 2023.; https://www.w3.org/WAI/standards-guidelines/wcag/new-in-22/): devet novih kriterija, od toga u razini A/AA: 2.4.11 Focus Not Obscured (Minimum) AA; 2.5.7 Dragging Movements AA; 2.5.8 Target Size (Minimum) AA, 24×24 CSS px ili dovoljan razmak; 3.2.6 Consistent Help A; 3.3.7 Redundant Entry A; 3.3.8 Accessible Authentication (Minimum) AA. Razina AAA: 2.4.12, 2.4.13, 3.3.9. Kriterij 4.1.1 Parsing je uklonjen.

**Stanje na webu općenito:** WebAIM Million 2026: 95,9 % naslovnica ima barem jedan otkriven WCAG 2 propust, prosječno 56,1 greška po stranici; najčešće: nizak kontrast (83,9 %), nedostaje alt tekst (53,1 %), polja bez oznaka (51 %), prazne poveznice (46,3 %), prazni gumbi (30,6 %), nedostaje jezik dokumenta (13,5 %). WordPress prosječno 52,8 grešaka; Astro 9,0 (korelacija, ne uzročnost; stranice na Astru su samoodabrani uzorak) (https://webaim.org/projects/million/).

**Ograničenja automatskih alata:** Deque (proizvođač alata axe) navodi da su automatski testovi pokrili 57 % problema po broju pojavljivanja u 2.000+ revizija (13.000+ stranica) iz 2021.; mjera je količina, ne udio kriterija; studija nije neovisna (https://www.deque.com/blog/automated-testing-study-identifies-57-percent-of-digital-accessibility-issues).

**Stanje postojeće stranice** (promatrano 2026-12-17): naslovnica ima `<html lang="hr">`; na naslovnici nema poveznice na izjavu o pristupačnosti (WebFetch), a probni URL-ovi `/izjava-o-pristupacnosti/` i `/pristupacnost/` vraćaju 404 (to ne dokazuje da izjava ne postoji na drugom URL-u). Dodatak pojo-accessibility je prema PLAN § 7 instaliran. Povjerenik za informiranje navodi da se u izjavi mora dati poveznica na nadzorno tijelo (prezentacija 24. 9. 2025., https://pristupinfo.hr/wp-content/uploads/2025/10/06-Marko-Kovacic-Digitalna-pristupacnost.pdf; ista prezentacija ne navodi rezultate praćenja).

## Pretpostavke

1. REA Sjever ima pravnu osobnost (ustanova ili sl.) i da su gradovi osnivači. Činjenica je da stranica „Upravno vijeće i osnivači” navodi tri grada kao osnivače (https://rea-sjever.hr/upravno-vijece-i-osnivaci/); pravni oblik na toj stranici nije naveden, a na stranici o pravu na pristup informacijama navode se Zakon o ustanovama i Zakon o radu, što upućuje na ustanovu [PROVJERITI u sudskom registru i statutu].
2. Da nije prisutan nijedan izuzetak iz čl. 3(1) (nije OCD ni škola).

## Procjena obveze (subjektivna procjena, ne pravni savjet)

Kriteriji iz ZJN čl. 6(4) za REA Sjever: (a) pravna osoba: vjerojatno da; (b) osnovana radi općeg interesa bez trgovačkog karaktera: **najneizvjesnije** — agencija pruža usluge energetskog savjetovanja gradovima (javna svrha), ali nudi i plaćene usluge izvan osnivača; (c) financiranje > 50 % od javnih naručitelja ili imenovanje većine upravnog vijeća: osnivači su tri grada, stranica navodi sedam članova upravnog vijeća, raspoređenih po gradovima osnivačima (3 + 2 + 2); tko ih imenuje, stranica ne navodi. Prema usmenom navodu naručitelja (nije dokument) gradovi osnivači financiraju agenciju za usluge svojim građanima; udio u ukupnom financiranju nije poznat [PROVJERITI]. Ukupna ocjena: **vjerojatno obveznik (visoka vjerojatnost)**. Preporuka je postupati kao da jest obveznik: trošak je malen, a izostanak izjave je sam po sebi prekršaj.

## Preporuke

**Cilj:** WCAG 2.2 AA za sve predloške, uz poznate dodatke EN 301 549 (dokumenti, video, obrasci).

**Ugraditi u dizajn i kod (A3/A4):**
- kontrast teksta ≥ 4,5:1 (3:1 za veliki tekst i UI komponente) za paletu #02528A / #7FBE41: zelena #7FBE41 na bijeloj podlozi ima nizak kontrast kao tekst; koristiti je kao ukras ili na tamnoj podlozi; plavu za tekst. Izračun kontrasta provjeriti alatom [neprovjereno, rade A3/A5];
- sticky zaglavlje, kolačićni banner i chat widget ne smiju prekrivati fokusirani element (2.4.11); koristiti `scroll-padding-top`;
- mete dodira ≥ 24×24 px (2.5.8), poželjno 44 px na mobitelu;
- sve što se radi povlačenjem (klizači na kartama, sortiranje) mora imati alternativu klikom (2.5.7);
- pomoć/kontakt na istom mjestu na svim stranicama (3.2.6); ne tražiti isti podatak dvaput u obrascima (3.3.7); CAPTCHA/Turnstile i prijava ne smiju tražiti kognitivni test bez alternative (3.3.8) — testirati stvarno ponašanje Turnstilea;
- semantički HTML prije ARIA-e (WebAIM: stranice s ARIA-om imaju više grešaka, korelacija); jezik dokumenta na svakoj stranici i `lang` na dijelovima na drugom jeziku;
- vidljiv fokus, rad tipkovnicom, preskakanje na sadržaj, reflow pri 400 % zumu, `prefers-reduced-motion` za animacije;
- bez sadržaja kritičnog samo u slici ili PDF-u.

**Dokumenti (kritično za agenciju koja objavljuje studije, planove i izvješća):** svi novi PDF-ovi nakon 23. 9. 2018. spadaju pod zakon (čl. 3(2)(a) izuzima samo starije). Pravilo: svaki dokument objavljen u HTML-u kao primarni oblik, PDF kao dodatak i označen (tagged) PDF s naslovima, alt-tekstom, jezikom i čitljivim tablicama. Stari PDF-ovi: izuzeti osim ako su potrebni za postupke u tijeku.

**Video:** novi video s titlovima i transkriptom; prijenosi uživo izuzeti (čl. 3(2)(c)). **Karte/kalkulatori:** online karte izuzete uz uvjet pristupačnog načina za ključne informacije (čl. 3(2)(d)), pa za REA-ine karte i alate predvidjeti tablični ili tekstualni ekvivalent. **Ugrađeni sadržaj trećih strana** koji agencija ne financira i ne razvija izuzet je (čl. 3(2)(e)), ali sadržaj koji agencija naruči (npr. vlastiti chatbot) nije.

**Izjava o pristupačnosti:** stranica `/izjava-o-pristupacnosti/` (HR i EN), po predlošku Provedbene odluke (EU) 2018/1523: status usklađenosti, nepristupačni dijelovi s razlozima, datum izrade i zadnje preispitivanje, metoda procjene, mehanizam povratnih informacija (obrazac + e-adresa), poveznica na nadzorno tijelo (Povjerenik za informiranje). Poveznica u podnožju svake stranice. Odgovor korisniku u 15 dana: odrediti odgovornu osobu i interni postupak. Početna procjena „nerazmjernog opterećenja” zapisana u dokumentu čak i ako se na nju ne poziva.

**Testiranje (za A4 tijekom razvoja, A5 kao audit):**
1. Automatski u CI-ju: axe-core CLI, pa11y, Lighthouse Accessibility. Pokrivaju samo dio problema (vidi Deque), bodovi alata nisu dokaz usklađenosti.
2. Ručno po predlošku: samo tipkovnicom (Tab, Shift+Tab, Esc, Enter, razmaknica), vidljiv i neprekriven fokus; zum 200 % i 400 %; razmak teksta; kontrast; veličina meta.
3. Čitači zaslona: NVDA + Firefox/Chrome (Windows) i VoiceOver + Safari (iOS) na ključnim putanjama (kontakt obrazac, pretraga, navigacija, chat).
4. Uzorak po metodologiji W3C WCAG-EM (reprezentativni uzorak predložaka i procesa) [metodologija poznata, izvor u ovom prolazu nije dohvaćen; neprovjereno].
5. Idealno: pregled osobe koja koristi pomoćne tehnologije prije isporuke [preporuka; trošak i dostupnost nepoznati].
6. Ponavljati na svako izdanje; u izjavi navesti datum i metodu.

## Subjektivne procjene

- Najveći stvarni rizik nije obrazac ili navigacija nego **PDF-ovi i novi sadržaj koji urednici dodaju nakon isporuke**; potrebna je kratka lista za urednike i obuka.
- WCAG 2.2 AA je realan cilj; AAA kriterije ne ciljati, osim čitljivosti jezika kao dobre prakse (jednostavan jezik za općine i građane).

## Neprovjereno

- Pročišćeni tekst ZPM-a i postoji li izmjena; odgovor na pitanje je li agencija tijelo javnog prava (sudski registar, statut, struktura financiranja).
- Je li EN 301 549 V4.1.1 već citiran u Službenom listu EU i ima li HR smjernice za prijelaz.
- WCAG-EM i CARNET smjernice (2019.) nisu pročitani u ovom prolazu.
- Pristupačnost postojećeg Complianz bannera, Turnstilea i Elementor predložaka nije testirana (zadatak za A5 baseline).

## Otvorena pitanja i blokade

1. Naručitelj/pravnik agencije: potvrditi pravni status (ustanova? tijelo javnog prava?).
2. Tko u agenciji preuzima izjavu o pristupačnosti i odgovor u 15 dana?
3. Koliko je PDF-ova planirano objavljivati i tko ih priprema pristupačno?

## Za sljedećeg agenta

A2: u sadržajni koncept uključiti izjavu o pristupačnosti i povratne informacije kao stranice prve razine u podnožju; jednostavan jezik. A3: provjeriti kontrast boja iz brand uputa (#02528A, #7FBE41) prije potvrde palete; fokus-stil i mete ≥ 24 px. A4: CI s axe/pa11y/Lighthouse. A5: ručni test prema odjeljku Testiranje i baseline postojeće stranice.
