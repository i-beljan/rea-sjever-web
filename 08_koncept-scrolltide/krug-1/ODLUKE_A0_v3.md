# Krug 1 → v3 · odluke A0 · 17. 12. 2026.

Ulazi: `06_evaluacija/koncept-v2/IZVJESCE.md` (A6, 5,4/10), `05_audit/koncept-v2/AUDIT.md` (A5: LH mob 94/100/96/100), `02_strategija/koncept-v2-tekstovi.md` (A2), novi OJN (A3, `krug-1/OJN-OBRAZLOZENJE.md`).
Provodi: A3 u `08_koncept-scrolltide/izvor.html` + `build.py`. Novi OJN prikaz (mreža 23×10 → traka → vodoravna crta s 5 koraka) **zadržati**; mijenjati samo ono što je ovdje navedeno.

## A. Blokirajuće (obavezno)
1. Hero gumbi na računalu: nevidljivi slojevi (`[data-stats]`, `[data-panel]`) ne smiju hvatati klikove → `pointer-events: none` dok su prozirni; provjeri stvarnim klikom mišem na 1280/1440/1920.
2. OJN natpisi koraka nikad bijeli na papiru (provjeri u novoj izvedbi; aktivni/prošli korak: tamnoplavi tekst ili bijeli u plavoj pilulici). Zelena točka ne smije prekrivati broj.
3. H1 ostaje u pristupnom stablu: ne koristiti `visibility:hidden` na heroju; samo opacity + `pointer-events:none` + `aria-hidden` na panel/statistici dok su skriveni (obrnuto za hero kad je skriven: zadržati H1 kao sr-only ako treba).

## B. Tekstovi i činjenice (iz A2; točne zamjene su u `02_strategija/koncept-v2-tekstovi.md`)
4. Hero: „Građanima Koprivnice, Varaždina i Virovitice besplatno savjetujemo o energetskoj obnovi kuća.” Opis meta ≤ 155 znakova.
5. Karta, zadnji korak i sr-only: „Još 101 grad i općina diljem Hrvatske. Ukupno 121 grad i općina.” Bez „8 županija”. Statistika: „121 grad i općina s kojima surađujemo”, „23 grada i općine obuhvaćena SECAP-om”, „230+ javnih naručitelja kojima smo proveli objedinjenu nabavu struje i plina”.
6. Karta: tekstovi koraka bez brojeva koji se ne slažu s brojačem (npr. „Među njima Koprivnica, Križevci i Legrad.”). Brojač je jedini izvor broja.
7. OJN: naslov „Više od 230 naručitelja. Zajednički postupci umjesto mnogih pojedinačnih.” (ili kraća varijanta iz A2 ako stane u 2 retka); bez „umjesto stotinu”; korak 5 bez „stabilnija cijena” → „manji rizik i manje posla za naručitelja” prema izvoru. Brojač na kraju „zajednički postupak”.
8. Javne ustanove, Solarna mapa („Mapa solarnog potencijala”, pokrivenost iz A2), PITAI: ukloni primjer s odvozom otpada; zadrži primjer potpore (iz letka). Uvod alata: „PITAI uvijek navodi izvor” (ne „asistenti”).
9. Naslovi sekcija — ne svaki s istom formulom (zelena riječ + točka). Zelena riječ ostaje u H1 i najviše još 2 naslova. Prijedlozi A2: „Počnite od toga tko ste.”, „Od nabave struje do pitanja mještana.”, „Alati koje smo razvili.”, „Projekti u provedbi”, „Novosti i rokovi”.
10. Projekti uvod (bez LIFE-a), REDESIGN konferencija 9. 12., podnožje „Javna nabava agencije”.
11. Ispod statistike i u HUD-u: „Izvor: REA Sjever, stanje prosinac 2026.” Ukloni sat (Koprivnica hh:mm) iz HUD-a i kontakta.

## C. Putovi i navigacija (A6 #3, #4, #7)
12. Retci „Za koga radimo”: naslov retka je poveznica na stranicu uloge; svaka oznaka zadatka je **prava poveznica** na točnu stranicu (Višestambene → `/energetska-obnova-visestambenih-zgrada/`; 600 €/kW → vijest EnU-5/26; Obnova kuće → `/gradani-energetska-obnova-obiteljskih-kuca/`; Nabava struje i plina → `#ojn`; Što općina mora po zakonu → `#usluge`; Projekt za EU sredstva → klimatsko potvrđivanje; ISGE → stranica ISGE). Bez ugniježđenih `<a>`.
13. Hero gumbi vode na odgovarajući redak (`#za-gradove`, `#za-ustanove`, `#za-gradane`, `#za-poduzeca`).
14. Navigacija: dodaj „O nama” (`/o-nama/`); mobilni izbornik: EN i „Pošaljite upit”. Kontakt: redak „Za projektne partnere (EN)” → `/en/home/`. EN poveznica → `https://rea-sjever.hr/en/home/` (izbjeći 301).
15. Stavke usluga izgledaju kao poveznice (strelica uvijek vidljiva, podcrtavanje na hover/fokus).

## D. Trenuci skrolanja
16. Karta: pin skratiti na ~400svh (zadržati sve korake), uskladiti prozore. Oznake gradova na mobitelu ≥ 12 px stvarne veličine.
17. Bez JS-a: pinned sekcije ne ostavljaju prazninu (`html:not(.js)` → visina auto, statičan prikaz: hero + statistika; OJN popis koraka vidljiv).

## E. Tehnika i SEO (A5)
18. Lenis ugraditi u stranicu (preuzmi `lenis@1.3.11` iz npm registra — `npm pack` radi — i ugradi `dist/lenis.min.js` i `dist/lenis.css` kroz build.py; nema vanjskih zahtjeva).
19. JSON-LD GovernmentOrganization (predložak u AUDIT.md § 7, samo provjerene činjenice), canonical `https://rea-sjever.hr/`, og:title/description/type/locale, favicon (inline SVG data URI znaka iz loga).
20. Kontrast: eyebrow na plavim i tamnim plohama ≥ 4,5:1 (npr. #cfe6b6 na plavoj; zelena #7FBE41 na tamnoj tinti je u redu); hero eyebrow trenutno koristi tamnu zelenu na tamnoj podlozi — popraviti. Ciljevi u podnožju ≥ 24 px.

## Ne ulazi (s razlogom)
Fotografije i logotipi EU programa (nema materijala s pravima — naručitelj može dostaviti), pretraga (nije dio koncepta naslovnice), CMS.

## Provjera prije predaje (A3)
Scrollshot na računalu i mobitelu (najmanje 16 točaka) + `--reduced`; stvarni klik na hero gumbe; axe 0 kršenja u početnom i srednjim stanjima obaju trenutaka; bez JS grešaka; bez vanjskih zahtjeva osim poveznica; snimke prije/poslije ključnih mjesta u `krug-1/v3-snimke/`; kratak popis provedenog u `krug-1/V3-PROVEDENO.md` (stavka → što je napravljeno).
