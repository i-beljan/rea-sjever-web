# A3 · Dizajn, krug 2 (22. 12. 2026.)

**Ocjena.** Svih osam scena izvedeno je prema specifikaciji i razlikuje priče jednu od druge; ne diraju se. Slabija je cjelina oko njih.
- **Ritam naslovnice (1440):** 16,3 ekrana. Nakon karte slijedi 10,5 ekrana papira bez prekida. Priče, najjači sadržaj, počinju tek na 11. ekranu (mobitel: 12,5 od 21,4). Najveći pad je OJN: 3,8 ekrana, a u drugoj polovici stoji samo tanka crta na praznom papiru. To je i jedina scena na svijetloj podlozi.
- **Veze:** priču ima 8 od 22 stranice usluga, projekata i skupina, na 7 njih na samom dnu. Naslovnica u „Uslugama” ne spominje nijednu. Karta suradnje i priče nisu povezane.
- **Što izgleda kao predložak:** ista foto-kartica s tamnom pločicom (naslovnica, popis, dno svih 8 priča) i isti završetak svake podstranice, kontakt s golemim „REA Sjever” od cijelog ekrana.
- **Fotografije:** pločica prekriva ljude i nagradu (Loptica, 390 px). Žuta mapa Varaždina nadglasava sve oko sebe.

Izmjene 1, 2, 3, 5 i 6 isprobane su na privremenoj kopiji (1440 i 390), bez grešaka u konzoli. Kôd probe, dok postoji: `/tmp/a3k2/proto.py`.

## 1. Naslovnica: priče na 5. ekran, OJN kao tamna scena
**Učinak:** 16,3 → 14,4 ekrana (mobitel 21,4 → 18,6); ritam tamno, papir, tamno, papir, plavo. Vrijedi za obje naslovnice.
- **Redoslijed** (`10/build.py`, petlja naslovnica): `home_section` umetnuti ispred `<!-- Usluge -->`, s `style="padding-top:0"`. Blok „Iz prakse” i dalje se briše.
- **Visine** (`08/izvor.html`): `.mreza` 460 → `400svh` (KKŽ već ima 400); `.ojn` 380 → `300svh`, `margin-bottom: 0`.
- **Vrijeme OJN-a** (tempo čitanja koraka ostaje isti): 0.03–0.25 → 0.02–0.17; 0.31–0.41 → 0.21–0.29; 0.41–0.47 → 0.29–0.34; 0.31–0.38 → 0.21–0.27; 0.46–0.51 → 0.33–0.37; 0.45–0.51 → 0.32–0.37; `LEG` → `[0.38, 0.95]`; 0.5–0.53 → 0.37–0.39; 0.93–0.96 → 0.95–0.98; `p < 0.44` → `p < 0.31` (2×).
- **Boje:** `.ojn .stage__pin` dobiva gradijent iz `.mreza .stage__pin` i `color: var(--on-dark)`. Nadnaslov i brojka `--green`; tekst `--on-dark-2`; `.h3` i aktivni natpis `#fff`; `.o-tile rgb(255 255 255/.08)`; `.o-cell` i `.o-cap i` `#cfe6b6`; `.o-ink --green`; krug: budući `--ink-2`, gotov `#eef2f5` s tekstom `--ink`, aktivan `--green`; `.pill--line` bijela.
- **Smanjeni pokret i bez JS-a (obavezno, inače je tekst nečitljiv):** za `.rm .ojn` i `html:not(.js) .ojn`: `.o-steps .t #fff`, `.d --on-dark-2`, `.n` `#eef2f5` s tekstom `--ink`, crta `--line-dark`.
- Isti odjeljak koristi i stranica usluge OJN: provjeriti prijelaz prema susjednim odjeljcima.

## 2. Popis umjesto foto-kartica: naslovnica i „Još priča”
**Učinak:** „Još priča” na mobitelu 2,0 → 0,8 ekrana; priče na naslovnici 3,1 → 1,8. Iste tri fotografije više se ne ponavljaju na svakoj stranici.
- Nova `story_rows(items)` u `build.py`, umjesto `grid()` u `home_section` i `story_page`. Istaknuta priča zadržava fotografiju.
- Redak je jedna poveznica: `<b>` brojka, `<strong>` naslov, `<span>` `t_kartica`, strelica. Mreža `minmax(8rem,.32fr) 1fr auto`, `padding: 1.5rem 0`, crta `--line`, prva `--text`. Brojka `clamp(2.6rem,4.6vw,4rem)`, `--green-ink`; naslov `clamp(1.2rem,1.9vw,1.6rem)`, `--blue`.
- **Mobitel (≤ 620):** `5.6rem 1fr`, brojka 2,3 rem, bez strelice. **Pokret:** samo postojeći `data-reveal`; strelica se pri prelasku pomiče 6 px, uz `.rm` miruje.

## 3. Popis priča: karta u praznoj desnoj polovici uvoda
**Učinak:** povezuje priče s kartom suradnje. Mirna je, bez skrola.
- `list_page()`: `.sub-hero .wrap` postaje mreža `1fr .85fr`. Desno SVG iz `08/podaci/karta_hr.json` (`hr` i samo imenovane jedinice iz `m`), zeleno, `max-height: 68svh`, `aria-hidden`.
- Ispod uvoda popis `where__list` u 2 stupca: Virovitica (2 priče), Varaždin (2), Koprivnica (vrtić), Koprivnička Podravina (SECAP), Kalnik, Gola, Ferdinandovac i Gornja Rijeka (punionice), Od Belog Manastira do Hvara (36 elektrana). Vodi na sidro kartice; karticama dodati `id`.
- Prelazak ili fokus: jedinice te priče ostaju zelene, ostale `opacity .25`, prijelaz 0,2 s (uz `.rm` bez prijelaza).
- Za 36 elektrana označiti samo mjesta koja priča imenuje. Potpis: „Označeni su gradovi i općine koje priče imenuju.”
- **Mobitel (≤ 860):** karta (`max-height: 34svh`) i potpis; popis se skriva jer kartice slijede odmah.

## 4. Usluge i skupine: dokaz uz tvrdnju
- **Naslovnica, `.group`:** na dnu svake kartice poveznica u stilu `.more`. 01 „Iz prakse: 36 elektrana, jedan postupak →”; 02 „Iz prakse: sedam općina, jedan SECAP →”; 03 „Iz prakse: plan obnove u Virovitici →”; 04 „Iz prakse: 50 pregleda kućanstava →”. „Objedinjena nabava u pet koraka ↓” ostaje iznad nje. Time se puni i rupa u kartici 01.
- **`TEASER`** prima popis: `gradani` → 50 pregleda, zatim mapa (sada nedostaje jedina priča o građanima); `projekt-our-cee` → putovnice; `projekt-baunow` → mapa (Legrad). Usluge bez odgovarajuće priče ostaju bez nje.
- **Mjesto:** ispred `id="pitanja"`, a ako pitanja nema, ispred kontakta. U `.story-teaser` iznad naslova dodati brojku i `t_kartica` (mjere iz točke 2). Dvije priče: jedna ispod druge, razmak 1 rem.
- **Mobitel:** poveznica u kartici najmanje 44 px visine. Bez novog pokreta.

## 5. Foto-kartice na popisu priča
- `story_card`: `.fig` premjestiti iz `.im` odmah ispod fotografije, bez pozadine i zamućenja. Brojka `clamp(2.4rem,3.4vw,3.2rem)`, `--green-ink`; opis `--muted`, .95 rem. Nadnaslov sa skupinom izbaciti: šest od osam priča ima istu oznaku „Gradovi i općine” pa ih ne razlikuje.
- Samo za mapu Varaždina: `img[src*="mapa-solarnog"] { filter: saturate(.6) }`.
- **Mobitel:** isto, jedan stupac. Povećanje slike pri prelasku isključiti uz `.rm`.

## 6. Završetak podstranica i neujednačeni detalji
- **Kontakt:** `.wordbox` ostaje samo na naslovnicama i stranici Kontakt; drugdje se ne ispisuje, a `.contact` dobiva `padding-bottom: clamp(3rem,6vw,5rem)`. Kontakt 0,95 → 0,54 ekrana.
- **Nadnaslovi na 17 stranica** i dalje su sivi, 16,8 px i zalijepljeni za naslov („ŠTO RADIMO” dodiruje kvačicu na Š). Pravilo `.s-head p.eyebrow` premjestiti iz `CASE_CSS` u `SITE_CSS`.
- **`.rel` s dvije kartice** ostavlja rupu na 7 stranica: `.rel:has(> :nth-child(2):last-child) { grid-template-columns: 1fr 1fr }` iznad 860 px.
- **Navodnici.** Znak u kodu je ispravan („), ali sam, velik i iznad teksta čita se kao završni ”. Ukloniti `blockquote::before`; umjesto njega `.quote blockquote p::before { content: '„' }` i `p::after { content: '”' }`, u veličini teksta, `--green-ink`, uz `text-indent: -.45em`. U tekstu svih 39 stranica pogrešna su dva navoda, oba u `klimatsko-potvrdivanje.json` (reci 69 i 115): „HNK Varaždin“ i „Leut“ trebaju završiti s ”.

## Redoslijed i granice
Najprije 1, 2 i 6, zatim 4, 5 i 3. **Nije isprobano:** točka 4, isticanje i mobilna inačica u točki 3, `.rel`, naslovnica KKŽ s novim redoslijedom i stranica OJN s tamnom scenom. Nakon izrade pokrenuti axe na OJN-u. Fotografija vrtića i kadar elektrana i dalje su najveća rezerva, ali ih mora dati naručitelj.
