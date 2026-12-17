# Koncept v3 · provedeno prema ODLUKE_A0_v3 · 17. 12. 2026.

Izvor: `08_koncept-scrolltide/izvor.html` → `python3 -I build.py` → `index.html` (248 kB, samostalan). Novi OJN prikaz (mreža 23×10 → traka → crta s 5 koraka) zadržan.

| # | Stavka | Što je napravljeno |
|---|---|---|
| 1 | Hero gumbi na računalu | `.panel` i `.stats` imaju `pointer-events:none` dok su prozirni (JS `show()` uključuje ih tek iznad 5 % vidljivosti). Stvarni klik mišem na sva 4 gumba na 1280, 1440 i 1920 te dodir na 390: svaki pogodi svoju poveznicu (`elementFromPoint`) i spusti stranicu na svoj redak. |
| 2 | OJN natpisi | Natpisi koraka su uvijek tamni (`--muted` → `--text`, aktivni podebljan); nikad bijeli. Zelena točka je ispod kružića (z-index 1 < 2), broj ostaje vidljiv. |
| 3 | H1 u stablu | Uklonjen `visibility:hidden` s heroja; skriveni hero dobiva samo `opacity` + `.is-off` (`pointer-events:none`). Panel i statistika: `aria-hidden` se mijenja s vidljivošću. Fokus na skrivenom heroju vraća stranicu na vrh. Naslov panela više nije H2 (`p.ptitle`). |
| 4 | Hero i meta | Zadnja rečenica uvoda točno prema odluci. Uvod: „Javna neprofitna ustanova. Radimo za gradove, općine i javne ustanove iz cijele Hrvatske: …”. Meta opis 149 znakova. |
| 5 | Karta i brojke | Zadnji korak: „Još 101 grad i općina diljem Hrvatske.” / „Ukupno 121 grad i općina. …”; sr-only odlomak isto. Bez „8 županija” i „JLS”. Statistika s tri zadana teksta (+ 50+ bez izmjene). |
| 6 | Brojač karte | Tekstovi koraka više ne sadrže brojeve („Među njima Koprivnica, Križevci i Legrad.”, „… Peteranec i Virje.”, „… Kalnik i Drnje.”). Brojač je jedini broj; u HR prikazu „121 ukupno”. Legenda „bez suradnje”. |
| 7 | OJN tekstovi | Naslov „Više od 230 naručitelja.” + manji drugi red „Zajednički postupci umjesto mnogih pojedinačnih.”. Koraci prema A2 (1 „Ovlaštenje i dokumenti”, 3 s EOJN/DKOM, 4 bez „stotinu”, 5 „Ugovori” s „manje posla i manji rizik”). Brojač na kraju „1 zajednički postupak”. Tekstovi koraka žive samo u `<ol>` (JS ih čita odande). |
| 8 | Javne ustanove, alati | Opis ustanova prema A2; „Mapa solarnog potencijala” s pet mjesta; primjer s odvozom otpada uklonjen, primjer potpore zadržan; uvod „PITAI … uvijek navodi izvor. VIREAS je AI asistent i može pogriješiti.” VIREAS i OJN platforma prema A2. |
| 9 | Naslovi | Zelena riječ samo u H1, „Sedam općina, jedan SECAP.” i kontaktu. Novi: „Počnite od toga tko ste.”, „Od nabave struje do pitanja mještana.”, „Alati koje smo razvili.”, „Projekti u provedbi”, „Novosti i rokovi” (zadnja dva bez točke). |
| 10 | Projekti, vijest, podnožje | Uvod projekata bez LIFE-a (10 projekata, „Ovdje je pet.”); REDESIGN kartica „Konferencija u Zagrebu, 9. 12. 2026.: …”; podnožje „Javna nabava agencije”. |
| 11 | Izvor i sat | „Izvor: REA Sjever, stanje prosinac 2026.” ispod statistike i u HUD-u. Sat uklonjen iz HUD-a i kontakta (i iz JS-a). |
| 12 | Retci „Za koga” | Svaki redak: naslov je poveznica, zadaci su zasebne poveznice (popis `<ul>`), bez ugniježđenih `<a>`. Odredišta prema odluci. Stranice uloga još ne postoje (404), pa naslov vodi na najbližu postojeću stranicu, a planirani URL je u `data-planned` (`/gradovi-i-opcine/`, `/javne-ustanove/`, `/gradani/`, `/poduzeca/`). |
| 13 | Hero → redak | `#za-gradove`, `#za-ustanove`, `#za-gradane`, `#za-poduzeca`; odabrani redak se kratko označi i dobije fokus. Izbornik vodi na iste retke. |
| 14 | Navigacija | „O nama” u navigaciji i izborniku; mobilni izbornik ima „Pošaljite upit” i „EN” na vrhu; kontakt „Za projektne partnere (EN)”; svi EN na `https://rea-sjever.hr/en/home/` (200, bez 301). |
| 15 | Usluge kao poveznice | Naziv usluge plav sa stalnom strelicom, podcrtavanje na hover i fokus. PITAI stavka vodi na `#alati`. |
| 16 | Pin karte | 460svh → 400svh, svi koraci zadržani (prozori su udjeli, skaliraju se). Oznake gradova na mobitelu ~12,5 px stvarne veličine (izmjereno), dvije male oznake skrivene na mobitelu. |
| 17 | Bez JS-a | `html:not(.js)`: obje scene visine auto; hero + statistika s izvorom; OJN kao popis 5 koraka s opisom; karta, HUD i natpisi koji ovise o skripti skriveni. Bez praznine (snimke `poslije-nojs-*`). |
| 18 | Lenis | `npm pack lenis@1.3.11` → `vendor/lenis/` (min.js, css, LICENSE); build.py ih ugrađuje inline. 0 vanjskih zahtjeva. |
| 19 | SEO | JSON-LD GovernmentOrganization (naziv, URL, e-pošta, telefon, adresa Koprivnica, ured Varaždin kao `location`), canonical, og:type/locale/title/description/url/site_name, favicon = znak iz `logo-color.svg` kao SVG data URI (gradi build.py). Bez `logo` i `sameAs` (nema provjerene putanje/profila). |
| 20 | Kontrast i ciljevi | Hero/karta eyebrow #7FBE41 na tinti (7,9:1); eyebrow na plavim plohama #CFE6B6 (6,1:1). Poveznice u podnožju min. 32 px visine. |

## Provjera
- Scrollshot 21 točka, računalo i mobitel, + `--reduced`: „nothing blocking” (`v3-snimke/scrollshot/`).
- axe-core (wcag2a/aa, 21, 22aa, best-practice) na 1440 i 390, 9 stanja (karta 0/0,2/0,5/0,9, OJN 0,1/0,3/0,66/0,97, kontakt): 0 kršenja.
- Bez JS grešaka u konzoli, bez vanjskih zahtjeva.
- Snimke: `v3-snimke/prije-*` (v2) i `poslije-*` (v3), iste točke; `poslije-m-izbornik.png`; `poslije-nojs-*-cijela.png`.

## Nije provedeno / otvoreno
- Reduced motion i dalje zadržava pinned scene (samo bez Lenisa); A5 #4 nije u odlukama.
- Tekstovi usluga (AP EnU „županije i veliki gradovi”, plan rasvjete, ISGE, SECAP) iz A2 § 2.4 nisu mijenjani jer nisu u odlukama; AP EnU je činjenično preširok i vrijedi ga uzeti u sljedeći krug.
- Stranice uloga (`/gradovi-i-opcine/` …) ne postoje; vidi stavku 12.
