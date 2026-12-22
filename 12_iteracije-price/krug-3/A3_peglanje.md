# A3 · Peglanje, fotografije i deveta scena, krug 3 (22. 12. 2026.)

**Pregledano:** `dist/` iz kruga 2 (39 stranica), snimano kadar po kadar: 1440 i 390 sve stranice; 768 i 1280 obje naslovnice, popis priča, 3 priče, 2 usluge, projekti i jedna do dvije stranice projekta. Hover i fokus na 10 vrsta elemenata (1440). Vodoravnog pomicanja i grešaka u konzoli nema.
**Oznake:** [V] vidi se odmah, [S] smeta pri čitanju, [D] dotjerivanje. Popravci iz tablice **nisu isprobani**, osim gdje piše.

## 1. Nalazi, po vidljivosti

| # | Stranica · širina | Mjesto | Što je krivo | Popravak |
|---|---|---|---|---|
| 1 [V] | Obje naslovnice · 1280×720 | `.cue`, `ul.who` | „Poduzeća” prelazi u drugi red i preklapa „Pomaknite stranicu…”. | `@media (max-height: 800px) { .cue { display: none } }` |
| 2 [V] | poduzeca · 1440 i 390 | `section[aria-labelledby=rel-h]` | „Povezane usluge” zalijepljeno za plavi pojas (razmak 0). | `.band + .s { padding-top: clamp(5rem, 9.5vw, 8.5rem) !important }` (stil je u atributu) |
| 3 [V] | AP EnU, SECAP, plan rasvjete, PITAI · sve | `.steps-grid .stick .eyebrow` | „Kako radimo” siv i zalijepljen za naslov; `.steps-grid .stick p` ga nadjačava. | `.steps-grid .stick p.eyebrow { color: var(--green-ink); margin: 0 0 1.2rem }` |
| 4 [V] | OJN · sve | `.refs-more summary` | „Prikaži još 65↓”: slijepljeno, jer `inline-flex` guta razmak. | dodati `gap: .45em` |
| 5 [V] | Naslovnica A · 1440, 1280, 390 | natpis „Koprivnica · sjedište” | Zelena slova na zelenim općinama, nečitko. | bijela kao druga dva grada, isti tamni obrub |
| 6 [V] | Naslovnice · 390 | zadnji kadar karte | Karta izblijedi na 0,12 (B: 0,10), ispod naslova ostaje prazna trećina ekrana. | do 860 px najmanja prozirnost 0,45; brojke ostaju u donjoj trećini |
| 7 [V] | Projekti i usluge sa scenom · 390, 768 | `.scene__pin` | Sadržaj završava na oko 60–75 % visine, ispod je prazno kroz 4–5 kadrova. | do 880 px `.scene:not(.price) .scene__pin { align-items: center; padding-top: 4rem }`, `.scene__art svg { max-height: 48svh }` |
| 8 [V] | CROSS-EV, RuralMED, PITAI · 390 | tekst u crtežu | Izmjereno 5,3–7,9 px. U PITAI-ju se razgovor ne može pročitati. | `.sc-k, .sc-s` do 880 px najmanje 26 jedinica; PITAI: zaseban `vb` samo s prvim pitanjem i odgovorom (postupak kao `MOB`) |
| 9 [V] | Sve · 390 i 1440 | oznaka koncepta | Prekriva tekst; na naslovnicama i poveznicu „Zaštita osobnih podataka” u podnožju. | `footer { padding-bottom: 5.5rem }`; do 620 px na naslovnicama kraći natpis „Koncept: A · B” |
| 10 [S] | Svijetle podloge · sve | `:focus-visible` | Zeleni obrub na papiru ima kontrast 1,96:1 (treba 3:1). | na papiru `outline-color: var(--blue)` (7,1:1); na tamnom i plavom ostaje zelena |
| 11 [S] | OJN · sve | `.refs-count` | Velikih „125” zbraja 95 za struju i 30 za plin. Različitih naručitelja je **96**; Koprivnica, Varaždin i drugi broje se dvaput. | ispisati 96 ili izostaviti broj; brojke po skupini ostaju |
| 12 [S] | baunow · 1440, 1280, 390 | scena, isprekidana crta | Prolazi kroz natpis „Potencijal krova” i legendu. | crtu do VIREAS-a voditi desno od legende ili legendu premjestiti ispod strelice sjevera |
| 13 [S] | Skupine, usluge, projekti · 390 (i 1440) | `.rel b`, tablica obveza | Strelica sama u novom redu („ISGE-a / →”). | zadnju riječ i strelicu u `<span style="white-space:nowrap">` |
| 14 [S] | e-water, 5 usluga, usluge · 390 | `.contact h2 .g` | „E- / WATER?”, „Pišite / nam.” Pravilo postoji, ali samo u `CASE_CSS`. | premjestiti u `SITE_CSS` |
| 15 [S] | Usluge, skupine · sve | propisi | Prelama se „čl. / 14.”, „(NN / 14/19)”, „2021. – / 2027.”. | u `P.e` tvrdi razmak iza `čl.`, `st.`, `NN` i oko crtice među godinama |
| 16 [S] | gradovi-i-opcine · 768 | tablica obveza | Pet stupaca od po 2–3 riječi, redovi visoki do 10 linija. | prikaz u karticama uključiti od 960 px, ne od mobitela |
| 17 [S] | CROSS-EV, GeoBuilding, INDIGENUM, REDESIGN · sve | „Što ostaje nakon projekta.” | Projekti još traju. | za status „U tijeku”: „Što je dosad napravljeno.” |
| 18 [S] | projekti · 1440 | tablice, arhiva | Datumi se lome u nekim redovima; 17 završenih projekata je jedan dugi stupac s praznom desnom stranom. | „Trajanje” 13 rem; arhiva u 2 stupca od 1000 px |
| 19 [S] | o-nama · 1440 | „Naše vrijednosti” | Tri reda s jednom riječju, prazna desno. | tri riječi u jednom redu, bez crta i brojeva |
| 20 [D] | Popis priča i naslovnice · 390 | `.feature .mini-figs` | Dvije brojke jedna ispod druge, desno prazno. | do 620 px `display: grid; grid-template-columns: 1fr 1fr` |
| 21 [D] | Projekti · sve | nadnaslov i naslov | „Cilj projekta” dvaput; na rasvjeti „Što dobivate” dvaput. | nadnaslov „Zašto”, odnosno „Dokumenti” |
| 22 [D] | gradani, javne-ustanove, poduzeca · sve | gumb u pojasu | „Više” ne kaže kamo vodi. | „Pročitajte vijest” ili „O klimatskom potvrđivanju”, prema odredištu |
| 23 [D] | `.story-teaser`, `.links-row` · 1440 | hover | Nema promjene, a ostale kartice je imaju. | kartica `#dcd7ca` (kao `.rel a:hover`), naslov podcrtan; gumb ispunjen `--text` |
| 24 [D] | usluge, gradovi · sve | `em.tag` „Na upit” | Kurziv; druge oznake su uspravne. | `font-style: normal` |

## 2. Fotografije
Izvornici su 720p. Prikazati ih do širine koju imaju i ne povećavati preko cijelog ekrana. Izrezi (lijevo, gore, desno, dolje) su pogledani.

| Priča | Naslovna, desktop 4:3 | Mobitel 16:10 |
|---|---|---|
| 36 elektrana | `ludbreg-vrtic-radost` (60, 0, 1020, 720) | (0, 70, 1040, 720) |
| Virovitica | `virovitica-dvorac-pejacevic` (178, 0, 885, 530) | (106, 0, 954, 530) |
| Loptica | `loptica-prije-poslije` (110, 0, 1491, 1036) | (0, 120, 1545, 989), 16:9 |

Dosadašnje fotografije ljudi ostaju niže u priči, uz potpis ugovora i nagradu.

**Galerija** (umjesto jedne dodatne fotografije, ispred „Rezultata”): `<ul>` s 3–4 `<figure>`, 2 stupca, 1 na mobitelu, omjer 4:3, razmak 1 rem. Potpis samo „mjesto, zgrada”. Bez vrtuljka i povećavanja.
- 36 elektrana: Križevci, sportska dvorana · Varaždin, dvorana Srednjoškolac · Koprivnica, COOR Podravsko sunce · Križevci, OŠ Ljudevit Modec.
- Virovitica: Opća bolnica (0, 0, 715, 536) · Palača Pejačević (0, 44, 806, 648) · Virkom.
- Loptica: ulaz (330, 0, 1370, 780) · soba.
- Ispod: poveznica „Pogledajte snimku iz zraka na YouTubeu (6:09) ↗”, za Viroviticu (4:18). Obična poveznica, bez ugradnje i bez sličice s oznakom reprodukcije. Izvor: „Kadrovi iz videa REA Sjever, 2024.”

**Prije i poslije (Loptica):** jedna fotografija, bez klizača; granicu već crta zelena crta. Ispod nje dva stupca teksta: „**Lijevo: prije obnove**” i „**Desno: nakon obnove**”, vidljiva svima. `alt`: „Isti vrtić prije obnove (lijevo) i nakon nje (desno), s novim žutim pročeljem.”

**Naslovnica Hrvatska:** istaknuta priča postaje jedna velika slika, `koprivnica-os-antun-nemcic` (krov s panelima desno, grad lijevo). Omjer 21:9, polumjer 28 px, `object-position: 60% 60%`. Tekst je na tamnoj lijevoj strani: gradijent `rgb(4 26 44)` .86 → .62 (38 %) → 0 (68 %). Na mobitelu slika 4:3 (`78% 50%`), tekst ispod na `--ink`. **Isprobano na zasebnom predlošku (1440, 390):** čitko i mirno. Bolnica je na istom mjestu preslabo čitljiva zbog sitnih krovova.

## 3. Scena: nova kotlovnica
`scene/prica-bolnica-koprivnica-nova-kotlovnica.json` i `.js`. Stari blok 10,5 MW spušta se na trećinu površine, dijeli na paru, grijanje i toplu vodu, zatim se spaja na kolektore i povrat kondenzata; na kraju 80.000 €, „prema izračunu”. Površine su točno 10,5 : 3,5; raspodjela snage na tri bloka nije objavljena pa piše da je shematska.

**Provjereno** na privremenoj gradnji sa stvarnim sadržajem A2: 1440, 1280×720, 390 i smanjeni pokret (1440, 390); bez grešaka, axe na sceni 0.

**Za A4:**
1. `MOB`: `'bolnica-koprivnica-nova-kotlovnica': {'p': 1, 'vb': '14 112 616 420'}`.
2. Bez slike kartica na popisu i uvod priče ostaju prazni. Crtež za to: `03_dizajn/price-krug-3/crtez-bolnica-kotlovnica.jpg` → `img/prica-bolnica-koprivnica-nova-kotlovnica.jpg`; `s['_img']` neka uzme tu datoteku kad nema `slika`, uz `ALT` „Crtež: tri bloka kotlova ukupne snage 3,5 MW unutar obrisa prijašnjih kotlova od 10,5 MW”. Isprobano na popisu, u uvodu i na 390.

## 4. Tri nadogradnje (nisu isprobane)
**A. Naslovnica KKŽ: „Što radimo u vašoj općini”.** Ispod karte padajući izbornik s 25 gradova i općina županije. Odabir istakne jedinicu na karti i ispiše usluge, npr. „Općina Hlebine: objedinjena nabava, SECAP, plan rasvjete”, s poveznicama na te stranice. Podaci: `podaci/reference_po_JLS.csv` (20 jedinica). Za ostalih pet: „Nije na popisu suradnje (prosinac 2026.). Javite nam se.” Ispisivati samo stupce s javnim popisom na stranicama usluga; „Ostali ugovori” ne. Obični `<select>` s `aria-live="polite"`; bez JS-a popis. Mobitel: izbornik preko cijele širine, karta iznad.

**B. Stranice projekata: „Gdje je projekt sada”.** Ispod uvoda vodoravna crta od početka do kraja iz polja „Trajanje”, s oznakom današnjeg stanja i datiranim vijestima s iste stranice kao točkama. Zamjenjuje gumbe s datumima u zagradama, koji se na 390 lome u ovalne blokove. Završeni projekt: puna crta. FACTORENO i SKILLSBOOST SEE nemaju stranicu ni trajanje pa crte nemaju. Mobitel: okomita crta (postojeći `.tl`).

**C. Projekti: priča uz projekt.** Četiri završena projekta (BauNOW, OUR-CEE, I-PRODER, RuralMED) i REDESIGN već imaju povezanu priču, ali na samom dnu, iza „Također u provedbi”. Premjestiti je odmah iza scene; na `projekti.html` u red tablice dodati „Pročitajte priču →”. U arhivi istu poveznicu dobivaju Prominent MED (Loptica), Social Green – nastavak (mapa) i Climate Action Zlatibor (SECAP).

## Granice
Nije pregledano: Safari, Firefox, stvarni uređaji, čitač zaslona. Fokus je provjeren na 10 vrsta elemenata, ne na svakoj stranici.
