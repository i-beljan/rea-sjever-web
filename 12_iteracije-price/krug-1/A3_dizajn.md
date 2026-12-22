# A3 · Dizajn priča, krug 1 (22. 12. 2026.)

**Ocjena.** Stranice su čitljive, ali sve priče izgledaju isto: tamni uvod, zatim ravan niz teksta na papiru. Najjači element su dvije kartice s brojkom, koje ne pokazuju kako je ishod nastao. Fotografije su uglavnom ljudi za stolom.
**Prijedlog.** Svaka priča dobiva jednu tamnu scenu odmah iza „Izazova”; scena zamjenjuje `.case-figs`. Ritam: tamno (uvod) → papir (izazov) → **tamno (scena)** → papir (rješenje, fotografija, rezultati). Ostatak miruje. Zeleno u sceni znači ishod.

## 1. Izvedba (vrijedi za svih 8)
Koristi se postojeći sustav scena iz `08/build_podstranice.py` (`scene_html`, `scene_js`, `drive`).
**Scene su gotove** u `10_koncept-price/scene/`: `prica-<slug>.json` + `.js` (8 parova) i `price-scene.css`. To je jedino važeće mjesto; kopija u `/tmp` je zastarjela.
1. U `build.py` nakon `import … as P` dodati `P.SC = HERE / 'scene'`; `price-scene.css` dodati u stil samo na `prica-*`.
2. U `story_page`, na mjestu `figs_html`: `P.scene_html(f'prica-{slug}').replace('class="scene"', 'class="scene price"')`. Ako scene nema, ostaje `figs_html`.
3. U izlazu `P.page` zamijeniti `set(0); drive(sec, set);` s: `const still = matchMedia('(max-width: 880px)'), go = (p) => set(still.matches ? 1 : p); go(0); const d = drive(sec, go); still.addEventListener('change', () => { go(0); d.force(); });`

- **Raspored:** lijevo naslov i koraci (0,8 fr), desno SVG (1,2 fr), `viewBox 0 0 640 520`. Visina `n × 70svh + 100svh`.
- **Koraci:** svi opisi stalno su vidljivi, neaktivni s neprozirnošću 0,78, pa naslov ne poskakuje. Ispod 720 px visine vidi se samo opis aktivnog koraka.
- **Boje:** podloga `--ink`, ishod `--green`, prije/neutralno `#8fa6b6`, `#eef2f5`, linije `#cfe6b6`.
- **Mobitel (≤ 880 px):** bez prikvačivanja. Crtež u završnom stanju, ispod njega svi koraci; oznake u SVG-u 20–32 jedinice.
- **Smanjeni pokret i bez JS-a:** završno stanje, visina `auto`. Kod smanjenog pokreta postojeći kôd već poziva `set(1)`.

## 2. Osam scena (postoci = napredak skrola kroz scenu)

| Priča · naslov scene | Koraci i kretanje | Završno stanje |
|---|---|---|
| **36 elektrana** · „Dvadeset naručitelja, jedan postupak.” | **0–25** 20 točaka i „20”. **25–50** 20 linija spaja se u čvor „1 postupak”. **50–75** crta se grana na 29 (One Sun) i 7 (Green Virovitica) praznih ploča. **75–95** ploče redom pozelene. | 36 zelenih ploča, veliko „36” |
| **Punionice** · „Četiri mjesta, 49 punjenja.” | **0–33** na karti KKŽ redom Kalnik, Gola, Ferdinandovac, Gornja Rijeka; tekst navodi razlog za svaku. **35–64** puni se 49 crtica. **68–86** crtice se stapaju u jednu traku. | Traka „914 kWh” |
| **Loptica** · „Ista zgrada, 61 % manje topline.” | **0–25** kuća puna sive „topline”. **27–46** razina pada na 39 % visine, oslobođeni dio je zelen, „−61 %”. **50–70** dva stupca (primarna energija, CO₂) padaju: „−66 %”. **75–93** traka cijene do polovice. | Tri usporedbe prije/poslije; „obnova: manje od 50 %” |
| **SECAP** · „Sedam općina, jedan dokument.” | **0–25** uvećana karta 7 općina, na svaku sjeda list. **34–60** listovi klize u jedan dokument; granice nestaju, područje postaje zeleno. **70–90** u dokumentu: mjere ublažavanja i mjere prilagodbe. | Jedno područje, jedan SECAP |
| **Virovitica** · „Do 2050. u tri koraka.” | Vremenska crta u mjerilu 2025.–2030.–2040.–2050. **5–28** ovojnica se iscrta oko zgrade, gubici nestaju. **38–60** sustavi na krovu. **71–93** mreža točaka za pametno upravljanje. | Zgrada i crta do 2050. |
| **Varaždin, mapa** · „Od krova na mapi do upita.” | **0–30** svjetlo prelazi preko krovova, jedan se označi. **35–62** kartica s podacima iz izračuna, bez vrijednosti. **68–82** označeni krov pozeleni, kartica se zamijeni brojem upita. | Kartica „120+ upita građana”; uz krovove piše „Krovovi su ilustracija” |
| **Virovitica, 7 elektrana** · „Sedam elektrana, krov po krov.” | Niz zgrada: Bolnica, Vrtić Cvrčak, Dvorac, Palača, Virkom. **4–64** sunce prelazi luk. **32–62** ploče sjedaju na krovove (Palača 3, ostali po 1), prozori se pale. **73–90** traka se puni do 85 %. | „7”, „85 % bespovratno” |
| **Varaždin, 50 pregleda** · „Od jednog doma do pedeset.” | **3–30** svjetlo pregledava jedan dom. **34–61** tuš ručka, perlator, brtve, termostatski ventil, LED žarulja i razdjelnik redom pozelene. **67–91** pogled se odmiče, dom postaje jedan od 50 prozora. | Pročelje s 50 prozora, „50 pregledanih kućanstava” |

**Tekst koraka** je u JSON-ovima, samo iz činjenica priče. Primijenjena je ispravka A1: „u 95 dana rada”.
**Obavezne napomene u sceni** (`note`): Virovitica „Shematski prikaz plana, ne izvedenih radova” (koraci vrijede za smjernice za Glazbenu školu i OŠ Vladimir Nazor, ne za sve putovnice). Punionice „bez rasporeda po danima i općinama”. Mapa Varaždina „Krovovi su ilustracija, ne podaci s mape. 120+ je broj upita građana.” Sedam elektrana „zgrade nisu u mjerilu · jedna ploča = jedna elektrana”. Pedeset pregleda „jedan prozor = jedno kućanstvo”. Loptica „dugoročni učinak”.
**Usklađeno s izmijenjenim JSON-ima (dopuna):** One Sun bez „1,6 MWp”; punionice bez riječi „procjena”, tekst prema A2; u SECAP-u samo mjere ublažavanja i prilagodbe; mapa Varaždina više ne izjednačuje krov i upit. Virovitica (putovnice) nije trebala izmjenu.
**Bez netočnih međustanja:** nijedna scena ne odbrojava. Broj se pojavi tek kad je crtež dovršen (npr. „36” nakon zadnje ploče, „914 kWh” nakon pune trake, „−61 %” kad razina stane). Za sljedeće scene vrijedi isto pravilo.
**Ne dodavati:** snagu po elektrani, broj punjenja po općini, iznose u kartici izračuna, nazive prigradskih naselja. Ti podaci nisu u pričama.

## 3. Ostali popravci (po važnosti)
1. **Brojke koje lažu dok se broje.** Dok brojač radi, stranica prikazuje „34 elektrane”, „< 48 %”, „876 kWh”. Ukloniti `data-count`. Konačne brojke staviti u uvod ispod naručitelja, statično: uzorak `.mini-figs`, broj `clamp(2.4rem, 4vw, 3.4rem)` zelen, opis `--on-dark-2`. SECAP ima jednu brojku, što je u redu.
2. **Fotografije.** Obje izrezati iz postojećih datoteka u `img/`:
   - Loptica: izbaciti kolaž, ostaje tim s nagradom, `crop(592, 8, 1582, 750)`; alt „Tim s priznanjem Procura+ Awards 2020 za Grad Koprivnicu”.
   - Varaždin: `crop(640, 140, 1200, 560)`; ostaje obris grada, nestaje prerezano sučelje.
   - Ispod `.case-photo` dodati vidljiv `figcaption` iz `slike_dodatne[0].alt` i maknuti `aria-hidden`. U priči o Varaždinu fotografija je iz Legrada, a to nigdje ne piše.
   - `.case-photo` na 16/9 umjesto 21/9; kod punionica `object-position: 50% 62%` da se vidi punionica.
3. **Podnaslovi odjeljaka** ispadaju krupni i crni jer ih nadjačava `.prose p:first-child`. Selektor promijeniti u `.case-sec .prose p.sub` (0,74 rem, `--blue`). U „Rezultatima” izbaciti podnaslov „Rezultati”, jer ponavlja naslov. Isti uzrok u „Još priča”: `.s-head p` nadjačava `.eyebrow`, pa dodati `.s-head p.eyebrow { font-size: .72rem; margin: 0 0 1.2rem; color: var(--green-ink) }`.
4. **Navodnik prekriva prvi redak izjave.** `.quote blockquote::before`: `line-height: 1; height: 3.2rem; margin: 0 0 .4rem`, uz `font-family: Georgia, serif` da se „ vidi kao donji navodnik.
5. **Kartice.** `.fig b { white-space: nowrap }` („61 %” se lomi). Popis od 5 kartica ostavlja rupu: mreža od 6 stupaca, prve tri `span 2`, zadnje dvije `span 3` sa slikom 16/9 (samo > 1000 px).
6. **Završetak i izbor priča.** „Još priča” uvijek nudi prve tri iz redoslijeda; koristiti polje `povezane` i dopuniti do tri. Tamni okvir „Suradnja s nama…” ukloniti jer kontakt slijedi odmah iza; ostaviti samo poveznicu „O usluzi →” ispod rezultata. Na hrvatskoj naslovnici istaknuti 36 elektrana umjesto punionica u KKŽ; `index-kkz.html` ostaje na punionicama.

## 4. Provjera prije predaje
Svih osam scena snimljeno je na 15, 30, 45, 62, 78 i 97 % (1440×900), na 390×844, uz smanjeni pokret (1440 i 390) i bez JS-a: bez grešaka u konzoli i bez vodoravnog pomaka. Prvih šest provjereno je i na 1280×720, prije dopune. Nije provjereno: axe, Safari/Firefox i scena unutar stvarne stranice priče.
**Treba od naručitelja:** fotografija obnovljenog vrtića i kadar iz zračnih snimki elektrana. To bi popravilo priče više od daljnjeg oblikovanja.
