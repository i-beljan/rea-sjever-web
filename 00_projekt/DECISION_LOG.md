# Zapisnik odluka (ADR)

Format: ID · datum · odluka · razlog · alternativa · tko odobrava · status

**ADR-001** · 17. 12. 2026. · Stvarni podagenti s odvojenim kontekstom, razmjena samo kroz datoteke u `rea-sjever-web/`. · Odvojeni kontekst smanjuje međusobno „zarazno” slaganje i štedi kontekst orkestratora. · Simulirane uloge u jednom razgovoru (jeftinije, ali bez neovisnosti). · A0 · prihvaćeno

**ADR-002** · 17. 12. 2026. · Raspodjela modela prema PLAN.md § 1 (Haiku mehanički, Sonnet istraživanje/audit, Opus prosudba/dizajn/arhitektura/kritika). · Omjer kvalitete i troška po vrsti zadatka. · Opus za sve (skuplje, malo bolje u istraživanju); Fable za A6 (skuplje). · naručitelj (K0) · predloženo

**ADR-003** · 17. 12. 2026. · Postojeći scroll koncept (`03_dizajn/prototipi/scroll-koncept-v1`) je ulaz za A3, smjer 2, a ne zadano rješenje. A6 ga ocjenjuje kao i sve ostalo. · Nastao prije istraživanja i strategije; MASTER PROMPT traži animacije samo s funkcijom. · Proglasiti ga osnovom (brže, ali preskače proces). · A0 · prihvaćeno

**ADR-004** · 17. 12. 2026. · Mjerenja: lokalni Lighthouse (3 pokretanja, medijan, mobilni profil), axe-core, pa11y, W3C validacija, Schema validacija; terenski podaci (CrUX) samo ako naručitelj da pristup Search Consoleu. · PSI API nedostupan (429). · — · A0 · prihvaćeno

**ADR-005** · 17. 12. 2026. · Sav razvoj lokalno / na stagingu; bez produkcije i bez izmjena postojeće stranice. · MASTER PROMPT § 7. · — · A0 · prihvaćeno

**ADR-006** · 17. 12. 2026. · Vizualni identitet: plava #02528A (Pantone 2945 C), zelena #7FBE41 (Pantone 376 C), HK Grotesk (web: Hanken Grotesk, OFL), logo SVG izvučen iz PDF-a naručitelja. · Dostavljeni brand materijali. · — · naručitelj · prihvaćeno

**ADR-007** · otvoreno · Platforma i CMS (WordPress blok-tema bez Elementora / headless / statički generator + Git CMS). Odluka u F4 nakon tehničkog spikea 1f, s usporedbom troška i održavanja. · — · — · naručitelj (K4) · otvoreno

**ADR-008** · otvoreno · Trajno spremište projekta (GitHub repozitorij ili mapa na računalu naručitelja). · Radni prostor traje do 30 dana. · — · naručitelj · otvoreno

**ADR-009** · 17. 12. 2026. · Imenovani tipovi agenata (`.claude/agents/rea-a*.md`) nisu učitani u ovoj sesiji („Agent type not found”). Primijenjena predviđena zamjena: općeniti podagent s istim modelom i razinom razmišljanja, koji prvo čita svoju definiciju uloge iz te datoteke. Kontekst je i dalje odvojen. · Provjereno pri prvom pokretanju. · — · A0 · prihvaćeno

**ADR-008 (ažurirano)** · 17. 12. 2026. · Naručitelj je odabrao GitHub. Sesija ne može stvoriti repozitorij (pristup samo postojećim repozitorijima); zatraženo od naručitelja da otvori prazan privatni `i-beljan/rea-sjever-web`. · — · — · naručitelj · čeka

**ADR-010** · 17. 12. 2026. · Na zahtjev naručitelja A2 radi neovisno i paralelno s A1 (bez pristupa `01_istrazivanje/`); nakon toga A0 kritički uspoređuje rezultate, a strategija, IA, funkcionalnosti i projektni zadatak za dizajnera nastaju iz obaju izvora. · Sprječava sidrenje strategije na tuđe primjere. · Sekvencijalno A1 → A2 (izvorni plan). · naručitelj · prihvaćeno

**ADR-011** · 17. 12. 2026. · Datoteke statusa i odluka preimenovane u `PROJECT_STATUS.md` i `DECISION_LOG.md` (nazivi naručitelja). · — · — · naručitelj · prihvaćeno

**ADR-012** · 17. 12. 2026. · Interni navodi naručitelja iz ranijih razgovora zapisani su u `ulazi/interni-materijali/navodi-narucitelja.md`, označeni kao nepotvrđeni za javnu objavu. · A2 treba poslovni kontekst koji nije javan. · — · A0 · prihvaćeno

**ADR-013** · 17. 12. 2026. · Kritička usporedba A1↔A2 (`02_strategija/USPOREDBA_A1_A2.md`): 8 zajedničkih zaključaka, 6 napetosti. Odluke A0: (N1) navigacija u slojevima — publika na vrhu, zadaci unutar publike; (N2) VIREAS kao označen alat, ne kao navigacija, uz popravak/uklanjanje neispravnog widgeta do evaluacije točnosti; (N3) najviše 8–10 vodiča u v1, svaki s vlasnikom i datumom provjere; (N4) FAQ za ljude, ne za rich results. Otvoreno za naručitelja: N5 (regionalno/nacionalno), N6 (uloga objedinjenanabava.hr), brzi popravci prije roka OJN-a. · A1 dokazi + A2 činjenice o agenciji. · — · A0 (N1–N4), naručitelj (N5, N6) · prihvaćeno / otvoreno

**ADR-014** · 17. 12. 2026. · Scroll „zora” prototip ne smije biti hero (odgađa informaciju o tome tko je agencija i za koga radi); eventualno sekcija „Rezultati”. Revidira ADR-003. · A1 nalaz 12, lista „izbjeći”. · Zadržati kao hero (efektno, ali protivno dokazima). · A0 · prihvaćeno

**ADR-007 (stanje)** · 17. 12. 2026. · Spike A4 gotov: preporuka WordPress + nova blok-tema bez Elementora (77/100), alternativa Astro + Sveltia (73), headless odbačen (55). 81 % objava već u blok-uređivaču; 52/54 stranica u Elementoru → nova izrada stranica na bilo kojoj platformi. Odluka naručitelja na K4. · — · — · naručitelj · otvoreno

**ADR-015** · 17. 12. 2026. · Faza 2 A2 prihvaćena kao prijedlog za K2: pozicioniranje (hibrid H1/H3 + temelj H2), IA s 8 stavki glavnog izbornika (publika + ponuda), sadržajni model s 13 tipova (uključujući Brojku kao jedan izvor istine i Javni poziv sa statusom), 56 funkcionalnosti (39 obavezno · 8 poželjno · 9 budući), 10 putanja, projektni zadatak za UX/UI. Primjedba A0 o dvije osi u izborniku prenesena u A3/A6 (USPOREDBA § 7). · — · — · naručitelj (K2) · predloženo

**ADR-016** · 17. 12. 2026. · Definicija A3 ispravljena: ulazi su `PROJEKTNI_ZADATAK_UX_UI.md` i `informacijska-arhitektura.md` (nepostojeće `zahtjevi-za-dizajn.md` i `sitemap.md` uklonjene). · Prijava A2. · — · A0 · prihvaćeno

**ADR-017 · K2** · 17. 12. 2026. · Naručitelj odobrio: (1) pozicioniranje iz USPOREDBE § 4; (2) N5 — regionalni identitet, usluge za cijelu Hrvatsku. N6 — varijanta (a), potvrdio naručitelj 17. 12. 08:54: rea-sjever.hr je glavni izvor informacija o OJN-u, objedinjenanabava.hr ostaje ulaz u platformu. Brzi popravci postojeće stranice: nisu odobreni, produkcija se ne dira. · — · — · naručitelj · prihvaćeno

**ADR-018** · 17. 12. 2026. · Brošura „REA Sjever v3” i letak „PITAI v3” (prosinac 2026.) prihvaćeni kao potvrđen izvor za brojke, strukturu usluga (4 grupe), reference i poruku za JLS; prednost pred nedosljednim brojkama s postojeće stranice i godišnjeg izvješća 2025. (`ulazi/interni-materijali/POTVRDENO_iz_materijala.md`). · Agencija ih je sama objavila. · — · A0 · prihvaćeno

**ADR-019** · 17. 12. 2026. · F3 pokrenut: tri smjera (S1 institucionalni, S2 tehnološki, S3 edukativni) paralelno, imenovani agent rea-a3-dizajner (Opus, razina srednja), isporuka: naslovnica + usluga OJN, 1440/390 px, obrazloženje. Imenovani tipovi agenata sada se učitavaju (nakon registracije repozitorija). · — · — · A0 · prihvaćeno

**ADR-020** · 17. 12. 2026. · F3: tri smjera isporučena (naslovnica + usluga OJN, 1440/390). Provjera A0: axe (WCAG 2.0/2.1/2.2 A i AA) 0 kršenja na svih 12 kombinacija, bez bočnog pomicanja, bez JS grešaka (`03_dizajn/axe-K3.json`). Preporuka A0 za K3: **S2 kao osnova** (na prvom ekranu publika + pretraga + potvrđene brojke; interaktivna karta suradnje kao jedinstven dokaz; alati kao proizvodi s AI oznakom) **+ S1** plave trake i okvir „Agencija ukratko” (kontinuitet s brošurom) **+ S3** komponente koraka, statusa i rokova te jednostavan jezik za građanske stranice. · Usporedba snimki i kriterija iz projektnog zadatka. · Čisti S1 (najveći kontinuitet, ali dug mobitel i karta kao slika), čisti S3 (najpristupačniji, ali slab dojam stručnosti prema JLS-ovima). · naručitelj (K3) · predloženo

**ADR-021 · K3** · 17. 12. 2026. · Naručitelj odabrao preporučenu kombinaciju: S2 osnova + S1 (plave trake, „Agencija ukratko”) + S3 (koraci, statusi, rokovi, jednostavan jezik za građane). Interni prodajni rokovi OJN-a ne prikazuju se kao javni rokovi. Sinteza u dva dijela: (1) design system + ključni predlošci + specifikacija (A3, Opus, visoko), (2) ostali predlošci paralelno iz istog design systema. · — · — · naručitelj · prihvaćeno

**ADR-007 (dopuna)** · 17. 12. 2026. · Odgovori naručitelja (1 urednik u WordPressu, održavanje Kosinus, bez kopije baze) dodatno jačaju opciju A (WordPress, nova blok-tema bez Elementora): nema promjene alata za urednika ni za održavatelja. Način rada: tema + mu-plugin kao paket koji Kosinus instalira na staging; sadržaj se do tada uvozi iz javnog REST API-ja. Formalna odluka K4 traži se od naručitelja nakon dovršetka dizajna. · — · — · naručitelj (K4) · predloženo

**ADR-022** · 17. 12. 2026. · Naručitelj: postojeća produkcijska stranica se sada ne zamjenjuje. Cilj je nova, samostalna verzija koja se kasnije, po odluci naručitelja, može preuzeti kao produkcija. Posljedica: razvoj na zasebnoj čistoj instalaciji s uvezenim sadržajem (REST), bez ovisnosti o Kosinusu i bez pristupa produkcijskoj bazi; isporuka kao paket (tema, mu-plugin, uvozna skripta, upute) spreman za kasniju migraciju. Potvrđuje ADR-005. · — · — · naručitelj · prihvaćeno

**ADR-023** · 17. 12. 2026. · F3 dio 1 prihvaćen (A0 pregled snimki): design system „Provjerljivo” (43 komponente, 41 kontrastni par, JS 8 kB, sve radi bez JS-a), 5 predložaka, axe 0 kršenja. Dio 2 (12 predložaka) podijeljen na 2a (sadržaj i dokazi) i 2b (servis i okvir), paralelno; design system je zaključan, dodaci samo u `dodatak-2a/2b.*` uz napomene. · — · — · A0 · prihvaćeno

**ADR-024** · 17. 12. 2026. · F3 dio 2 gotov (2a: 7 predložaka, 2b: 10 datoteka), axe 0 kršenja. Odluke A0 o pitanjima dizajnera: (1) uloga agencije u projektu („Vodeći partner”/„Partner”) smije se prikazati jer je preuzeta s javnih stranica projekata uz izvor; opis rada i rezultati ostaju `[u pripremi]`. (2) Polje „Oznaka financiranja” u tipu Projekt postaje izbor (EU program / EUKI / EGP i Norveški fondovi / drugo), jer EUKI nije EU program `[PROVJERITI oznake po programu]`. (3) Filtri na mobitelu ispod 760 px sklopljeni. (4) Integracija: dodaci 2a/2b spajaju se u design system, popravci (paginacija `aria-label`, poveznice `#` u build.py), ažuriranje SPECIFIKACIJA § 4. · — · — · A0 · prihvaćeno

**ADR-025** · 17. 12. 2026. · Integracija F3 prihvaćena: dodaci spojeni u design system, jedna skripta za izgradnju (`build_sve.py`), 22 predloška + pregled. Prije programiranja uvodi se **rana neovisna procjena (A6, iteracija 0)** na statičnim predlošcima — ispravci u dizajnu sada su jeftiniji nego nakon gradnje u CMS-u. A6 radi u čistom kontekstu prema `06_evaluacija/iteracija-0/BRIEF.md`. · Proširenje metodologije (MASTER PROMPT dopuštao unapređenje). · Evaluacija tek nakon razvoja. · A0 · prihvaćeno

**ADR-026** · 17. 12. 2026. · A6 iteracija 0: 49,5/100 na statičnom prototipu (85 provjerljivih bodova), preporuka nova iteracija; bez kritičnih pogrešaka po rubrici. Analiza uzroka i plan u `00_projekt/ITERACIJA-1_PLAN.md`. Odluka A0: ulaz „Poduzeća” vraća se u izbornik jer postojeća javna stranica već navodi tri usluge za privatni sektor (uvjet iz K2 ispunjen); naručitelj može promijeniti. Tim i „Za medije” postaju obavezne stranice. · Nalazi A6 V6, V3. · Ostaviti poduzeća samo kao filtar. · A0 · prihvaćeno (poduzeća: čeka potvrdu naručitelja)

**ITERACIJA 1** · start 17. 12. 2026. · A2 sadržaj ∥ A3a struktura → A3b popunjavanje → A5 regresija + A6 ponovna procjena S2–S7.

**ITERACIJA 1 (izvršeno)** · 17. 12. 2026. · A2: 20 datoteka sadržaja + registar brojki (121 = 20 KKŽ + 101; „72 reference u 17 županija” povučeno jer nije ponovljivo; OJN 230+). A3a: mobilni izbornik s uslugama, stranica Usluge, mobilna naslovnica 15 → 10 ekrana, 9 novih predložaka. A3b: 6 stranica usluga, savjetovanje, vodič za višestambene, događaj „održano”, tim (11 osoba, s javne stranice), mediji (N. Terzić). Provjere: 42 stranice × 2 širine, axe 0, 0 mrtvih poveznica na datoteke. Odluke A0: na stranicama usluga opći kontakt uz interno usmjeravanje (u skladu s ranijom preferencijom naručitelja); dvije usluge za poduzeća samo kao naziv s [PROVJERITI] dok ih nositelj ne potvrdi. Slijedi A6 ponovna procjena (čisti kontekst). · — · — · A0 · prihvaćeno

**ADR-027** · 17. 12. 2026. · A6 iteracija 1: 60,5/100 (iteracija 0: 49,5); kritični nalazi K1–K3 riješeni, bez regresija; IA i design system ocijenjeni spremnima za gradnju. Analiza A0: preostali jaz do praga 90 nije u dizajnu — (a) Performanse i Održavanje (10 bodova) provjerljivi tek nakon gradnje, (b) Sadržaj i Korisnost ovise o potvrdama agencije (369 oznaka), (c) SEO i fontovi rješavaju se u gradnji. Daljnje iteracije samo nad statičnim predloškom imaju opadajući povrat. Odluka: iteracija 1b (ciljani popravci A3: N1, N3–N6) + upitnik za djelatnike (A2), zatim K4 i gradnja. · — · Nastaviti iteracije dizajna do 90 (nemoguće bez sadržaja i gradnje). · A0 · prihvaćeno

**ITERACIJA 1b (izvršeno)** · 17. 12. 2026. · A3: N1 (ikone ≤ 32 px na svih 41 predložaka, pregled loga), N3 (jedan izvor zakonske osnove `podaci_obveze.py`), N4 (W3C Nu 0 pogrešaka na 41 predložak), N5 (usluge bez stranice imaju upit s temom), N6 (obavezno „Gdje živite?”). axe 0, 0 JS grešaka, 0 mrtvih poveznica na datoteke. A2: upitnik za djelatnike — 128 pitanja (46 blokira objavu, 65 važno, 17 kasnije), po 7 nositelja. Faza dizajna zaključena; slijedi K4 i F4 gradnja. · — · — · A0 · prihvaćeno

**ADR-028** · 17. 12. 2026. · Predlošci dijele CSS/JS/logo iz `design-system/`, pa se pojedinačna HTML datoteka poslana naručitelju prikazala bez stilova. Dodana skripta `07_isporuka/build_samostalni.py`: svaka stranica s ugrađenim CSS-om, JS-om i logom u `07_isporuka/prototip/` + `REA_Sjever_prototip.zip` (poveznice među stranicama rade unutar mape). Ubuduće se naručitelju šalju samo samostalne verzije. · Prijava naručitelja. · — · A0 · prihvaćeno

**ADR-029 · korekcija smjera** · 17. 12. 2026. · Naručitelj: projekt je otišao predaleko prema produkciji i pitanjima agenciji; vizualno rješenje ne slijedi Scrolltide pravila. Odluka: produkcijski tok (K4, upitnik od 128 pitanja) se **zaustavlja**; fokus je koncept redizajna po Scrolltide pravilima, sa sadržajem koji A0 sam pronalazi (javna stranica, brošura, letak, istraživanje). Isporuka: `08_koncept-scrolltide/index.html` — jedan samostalni HTML, jedan trenutak skrolanja („karta suradnje”: općine KKŽ se boje prema broju usluga do 20/25, zatim kamera odlazi na Hrvatsku, 121 JLS), brand plava/zelena, Hanken Grotesk, papir/tinta. Strategija, IA i design system ostaju kao podloga. · — · Nastaviti produkciju. · naručitelj · prihvaćeno
