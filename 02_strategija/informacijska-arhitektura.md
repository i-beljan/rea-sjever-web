---
agent: A2
zadatak: informacijska arhitektura — sitemap HR i EN, navigacija, podnožje, URL načela, sadržajni model, taksonomije, odnosi
faza: F2 (faza 2)
status: gotovo, prijedlog za K2
datum: 2026-12-17
model: opus
ulazi: [02_strategija/USPOREDBA_A1_A2.md, 02_strategija/neovisno/*, ulazi/postojeca-stranica/{struktura.md,inventar.csv}, 01_istrazivanje/SAZETAK.md, 01_istrazivanje/metodologija/pravni-okvir.md, 05_audit/baseline-postojeca/{SAZETAK.md,BASELINE.md}, 04_razvoj/docs/SAZETAK-spike.md]
izlazi: [02_strategija/informacijska-arhitektura.md]
---

# Informacijska arhitektura

Oznake: [Č] činjenica · [P] pretpostavka · [R] preporuka · [S] subjektivna procjena · `[PROVJERITI]`.

Model je neovisan o platformi (ADR-007 je otvoren). Svaki tip sadržaja može se izvesti kao vrsta objave s poljima u WordPressu ili kao kolekcija u Astru.

## 1. Načela

1. **Slojevi (USP N1).** Gornja razina navigacije su publike, a unutar svake publike 3–5 zadataka. Usluge, projekti i znanje imaju vlastite popise, jer partner, novinar i stručnjak ne ulaze preko publike.
2. **Svaka stranica dostupna je na barem dva načina:** preko publike i preko popisa (Usluge, Projekti, Znanje i alati). Pretraga je treći put.
3. **Jedan izvor istine.** Brojke, rokovi, statusi poziva i kontakti unose se jednom (tipovi Brojka, Događaj, Javni poziv, Osoba) i prikazuju svugdje gdje trebaju.
4. **Hijerarhija u izborniku nije isto što i hijerarhija URL-a.** Postojeće putanje ostaju gdje je moguće (§ 5).
5. **Ništa nije samo PDF.** Sadržaj koji korisnik treba pročitati je HTML stranica; PDF je prilog (A1 lista „izbjeći”).
6. **Bez „#” roditelja.** Svaka stavka izbornika koja otvara podizbornik ima i vlastitu stranicu (danas „Dokumentacija” vodi na `#`; struktura.md).

## 2. Glavna navigacija

### 2.1 HR

**Glavni izbornik** (redom):

| # | Stavka | URL | Namjena |
|---|---|---|---|
| 1 | Gradovi i općine | `/gradovi-i-opcine/` | ulaz za JLS i županije (prioritet 1) |
| 2 | Javne ustanove | `/javne-ustanove/` | ulaz za ustanove i javna poduzeća (prioritet 1; većina OJN naručitelja) |
| 3 | Građani | `/gradani/` | građani i suvlasnici (prioritet 2) |
| 4 | Poduzeća | `/poduzeca/` | **uvjetno**, vidi pravilo ispod |
| 5 | Usluge | `/usluge/` | sve usluge na jednom mjestu, filtar po publici i temi |
| 6 | Projekti | `/projekti/` | portfelj, filtar |
| 7 | Znanje i alati | `/znanje/` | vodiči, alati, dokumenti, događaji |
| 8 | O agenciji | `/o-nama/` | tko smo, rezultati, osnivači, transparentnost, tim |

**Pomoćna traka** (zaglavlje, desno): Novosti (`/novosti/`) · Kontakt (`/kontakt/`) · Pretraga · EN.

**Pravilo za „Poduzeća”** [R]: stavka ide u glavni izbornik samo ako K2 potvrdi barem dvije stvarne usluge za poduzeća. Danas je potvrđeno samo klimatsko potvrđivanje (WEB/klimatsko-potvrdivanje; S6 u `neovisno/analiza-postojece-stranice.md`). Ako ostane jedna, poduzeće dolazi preko Usluga (filtar „Poduzeća”) i preko poveznice na naslovnici, a stranica `/poduzeca/` ne postoji. Tako se ne ponavlja današnje „obećanje bez sadržaja”.

[S] Osam stavki plus pomoćna traka je gornja granica za desktop. A3 može vizualno odvojiti grupu „za koga” (1–4) od grupe „što radimo” (5–8). Na mobitelu je redoslijed isti, a Kontakt i Pretraga ostaju vidljivi izvan izbornika.

### 2.2 Ostali navigacijski elementi

- **Krušne mrvice** na svim stranicama osim naslovnice (i kao BreadcrumbList).
- **Lokalna navigacija** na stranicama publike: popis 3–5 zadataka na vrhu.
- **„Na ovoj stranici”** (sadržaj stranice) na uslugama i vodičima duljim od tri odjeljka.
- **Preskočna poveznica** „Preskoči na sadržaj” (baseline nalaz 6).
- **Prebacivanje jezika:** na HR stranici koja ima EN par vodi na par; ako para nema, vodi na `/en/` (ne na strojni prijevod), uz napomenu na EN naslovnici da je engleski sadržaj namijenjen partnerima.

### 2.3 EN

`Home · About · Expertise · Projects · Tools · News · Contact` (+ HR). Detalji u § 3.2.

## 3. Sitemap

Razina 1 = glavni izbornik; razina 2 = stranice ili odjeljci unutar njih; razina 3 = pojedinačni zapisi. **(z)** = zadržan postojeći URL; **(n)** = novi URL; **(301)** = preusmjeravanje sa starog.

### 3.1 HR

```
/                                         Naslovnica (z)
│
├─ Gradovi i općine  /gradovi-i-opcine/ (n)
│   ├─ Zadatak: Što moram po zakonu? → pregled obveza s poveznicama na usluge i vodiče
│   ├─ Zadatak: Nabava struje i plina → OJN usluga, rokovi
│   ├─ Zadatak: Pripremam projekt za EU ili nacionalna sredstva → klimatsko potvrđivanje, strategija ZUO
│   │           (pomoć pri prijavi za JLS izvan osnivača kao tržišna usluga `[PROVJERITI]`)
│   ├─ Zadatak: Reference u mojoj županiji → /reference/?zupanija=…
│   ├─ Odjeljak: Županije (AP EnU, godišnja izvješća)
│   └─ Kontakt za gradove i općine (opći ili nositelji, prema odluci K2)
│
├─ Javne ustanove  /javne-ustanove/ (n)
│   ├─ Zadatak: Uključite ustanovu u objedinjenu nabavu → OJN
│   ├─ Česta pitanja ustanova (sektorski naručitelj, postojeći ugovor, žalbeni postupak)
│   ├─ Podrška tijekom ugovora `[PROVJERITI]` postoji li kao usluga
│   └─ Kontakt
│
├─ Građani  /gradani/ (n)
│   ├─ Status javnih poziva  /gradani/javni-pozivi/ (n)
│   │     └─ /gradani/javni-pozivi/[slug]/ (n, zapis tipa Javni poziv)
│   ├─ Besplatno savjetovanje (tko ima pravo, kako zakazati)  /gradani/savjetovanje/ (n)
│   ├─ Energetska obnova obiteljske kuće  /gradani-energetska-obnova-obiteljskih-kuca/ (z, postaje vodič)
│   ├─ Sunčana elektrana na kući  /solarna-elektrana-na-krovu-vase-kuce/ (z, postaje vodič)
│   ├─ Obnova višestambene zgrade  /energetska-obnova-visestambenih-zgrada/ (z, postaje vodič)
│   └─ Alati za građane → /alati/vireas/, /alati/mapa-solarnog-potencijala/
│
├─ Poduzeća  /poduzeca/ (n, UVJETNO, vidi § 2.1)
│   └─ Klimatsko potvrđivanje za privatne investitore → usluga + privatne reference
│
├─ Usluge  /usluge/ (z)
│   ├─ Objedinjena javna nabava električne energije i prirodnog plina
│   │     /objedinjena-javna-nabava-elektricne-energije-i-prirodnog-plina/ (z)
│   ├─ ISGE  /upravljanje-i-odrzavanje-informacijskog-sustava-za-gospodarenje-energijom-isge/ (z)
│   ├─ Akcijski plan energetske učinkovitosti i godišnja izvješća  /akcijski-plan-energetske-ucinkovitosti/ (z)
│   ├─ SECAP  /akcijski-plan-energetski-i-klimatski-odrzivog-razvitka-secap/ (z; /secap/ → 301)
│   ├─ Plan rasvjete  /plan-rasvjete-akcijski-plan-gradnje-rekonstrukcije-vanjske-rasvjete/ (z)
│   ├─ Klimatsko potvrđivanje  /klimatsko-potvrdivanje/ (z)
│   ├─ Strategija zelene urbane obnove  /strategija-zelene-urbane-obnove/ (z)
│   ├─ Savjetovanje građana → /gradani/savjetovanje/
│   ├─ PITAI, virtualni asistent za općine  /usluge/pitai/ (n, UVJETNO: samo uz odluku K2)
│   └─ Reference  /reference/ (n)
│         ├─ popis svih referenci s filtrom (usluga × županija × godina)
│         └─ /reference/[slug]/ (n, studija slučaja)
│
├─ Projekti  /projekti/ (z)
│   ├─ popis s filtrom (tema, program, status, uloga REA Sjever)
│   └─ /projekti/[slug]/ (n, trajni; /projekti/aktualni-projekti/[slug]/ → 301)
│         └─ nZEB Ready moduli: /nzeb-ready/… (z, maknuti iz glavnog izbornika)
│
├─ Znanje i alati  /znanje/ (n)
│   ├─ Vodiči  /vodici/ (n) → /vodici/[slug]/ (n), najviše 8–10 u v1 (USP N3)
│   ├─ Alati  /alati/ (n)
│   │     ├─ /alati/vireas/ (n)
│   │     ├─ /alati/mapa-solarnog-potencijala/ (n, vodi na solarnamapa.hr)
│   │     └─ /alati/ojn-platforma/ (n, vodi na platformu)
│   ├─ Dokumenti i publikacije  /strucni-dokumenti/ (z, postaje baza znanja s filtrom)
│   └─ Događaji  /dogadaji/ (n) → /dogadaji/[slug]/ (n)
│
├─ O agenciji  /o-nama/ (z)
│   ├─ Rezultati (agencija u brojkama)  /rezultati/ (n)
│   ├─ Gradovi osnivači: što radimo za vaš grad  /osnivaci/ (z, novi sadržaj)
│   ├─ Upravno vijeće  /upravno-vijece-i-osnivaci/ (z)
│   ├─ Tim  /tim/ (z)
│   ├─ Transparentnost  /transparentnost/ (n, središnja stranica)
│   │     ├─ Službeni dokumenti  /sluzbeni-dokumenti/ (z)
│   │     ├─ Javna nabava  /javna-nabava/ (z)
│   │     ├─ Pravo na pristup informacijama  /pravo-na-pristup-informacijama/ (n; /zastita-podataka/ → 301)
│   │     └─ Zaštita osobnih podataka  /zastita-podataka-i-gdpr/ (z; /zastita-podataka-gdpr/ → 301)
│   ├─ Rad u REA Sjever  /rad-u-rea-sjever/ (z) → natječaji (z, postojeće putanje)
│   └─ Za medije  /za-medije/ (n)
│
├─ Novosti  /novosti/ (z) → /vijesti/[slug]/ (z)
├─ Kontakt  /kontakt/ (z) (obrazac: /kontakt/?usluga=[slug])
├─ Pretraga  /pretraga/ (n)
├─ Izjava o pristupačnosti  /izjava-o-pristupacnosti/ (n)
├─ Politika kolačića  /politika-kolacica-eu/ (z)
└─ 404 (n)
```

### 3.2 EN (zaseban sadržaj za partnere, ne prijevod svega)

[R] Svrha EN dijela je jedna: međunarodni partner u nekoliko minuta procijeni kompetencije, ulogu u projektima i rezultate, i nađe kontakt (USP Z6). Usluge za hrvatske JLS i građane ne prevode se.

```
/en/                       Home for partners (n; /en/home/ → 301; /en/home-copy/ → 410)
├─ /en/about/              Who we are: legal status, founders, governance, memberships, key figures, PIC `[PROVJERITI]`
├─ /en/expertise/          Competences (sažetak usluga po temama, bez prodajnih detalja)
├─ /en/projects/           Portfolio s filtrom (programme, topic, role, status)
│   └─ /en/projects/[slug]/   Role of REA Sjever, partners, results, funding
├─ /en/tools/              VIREAS, solar potential map (napomena: alati su na hrvatskom)
├─ /en/team/               (n; /en/our-team/ → 301) stručnjaci, područja, jezici
├─ /en/news/               (z) samo vijesti zanimljive partnerima (rezultati, događaji)
├─ /en/contact/            (z) kontakt za projektnu suradnju
├─ /en/accessibility/      (n) izjava o pristupačnosti
└─ /en/privacy/            (n) zaštita podataka i kolačići
```

Opseg EN sadržaja v1 [R]: 8 stranica + EN verzije projektnih stranica (najprije aktualni projekti, zatim provedeni). Postojeće EN objave (93) migriraju se bez izmjena.

## 4. Podnožje

| Blok | Sadržaj | Zašto |
|---|---|---|
| Kontakt | adresa ureda Koprivnica i Varaždin (tekst, ne `tel:` poveznica), opći telefon i e-mail kao poveznice, radno vrijeme `[PROVJERITI]` | baseline: adresa omotana `tel:` poveznicom |
| Osnivači | Koprivnica, Varaždin, Virovitica (poveznice na točne domene) | USP Z7; danas Virovitica vodi na varazdin.hr |
| Transparentnost | Pravo na pristup informacijama · Službeni dokumenti · Javna nabava · Zaštita osobnih podataka | ZPPI čl. 10 (pravni-okvir.md); **obvezno** |
| Pristupačnost i privatnost | Izjava o pristupačnosti · Politika kolačića · **Postavke kolačića** (ponovno otvara izbor) | ZPM NN 17/19; ZEK NN 76/22 čl. 43(4) (pravni-okvir.md); **obvezno** |
| Agencija | Za medije · Rad u REA Sjever · Članstva (FEDARENE, Energy Cities, HSZG) | WEB/o-nama |
| Pratite nas | Facebook, LinkedIn, YouTube (obične poveznice, bez ugrađenih skripti) | privatnost, performanse |
| Osnovni podaci | puni naziv, OIB, sjedište `[PROVJERITI]` | identifikacija pravne osobe; točan pravni zahtjev `[PROVJERITI]` |
| Godina | © tekuća godina (automatski) | baseline: © 2024. |

Podnožje ne ponavlja cijeli glavni izbornik (A1: duplicirani izbornici).

## 5. URL načela i migracija

### 5.1 Načela [R]

1. **Postojeći URL ostaje** kad stranica postoji i sadržaj ostaje isti po smislu (sve stranice usluga, `/vijesti/[slug]/`, `/en/news/…`, `/kontakt/`, `/tim/`, `/sluzbeni-dokumenti/`, `/javna-nabava/`). Spike A4 potvrdio je da opcija A čuva iste URL-ove (SAZETAK-spike.md).
2. **URL ne ovisi o statusu.** Projekt ima `/projekti/[slug]/` zauvijek; „aktualni/provedeni” je filtar, ne putanja (rizik R1).
3. **Novi URL-ovi su kratki, hrvatski, malim slovima, bez dijakritika**, s crticama.
4. **Svaki promijenjeni URL dobiva 301** na najbliži novi sadržaj; nikad na naslovnicu.
5. **PDF putanje** (`/wp-content/uploads/…`) ostaju iste ili dobivaju 301 na istu datoteku; vanjski sustavi (EOJN, partneri) mogu upućivati na njih [P].
6. **Ostaci i testne stranice** dobivaju 410 ili 301 na srodan sadržaj (popis u struktura.md).
7. **Arhivske stranice oznaka i autora** (`/tag/…`, `/author/…`, `/category/…`): 301 na odgovarajući filtrirani popis ili `noindex` [R]; konačna odluka nakon uvida u Search Console `[PROVJERITI]`.

### 5.2 Mapa za stranice (ne objave)

| Stari URL | Novi | Akcija |
|---|---|---|
| `/` | `/` | zadržati |
| 7 stranica usluga | isti | zadržati, novi predložak |
| `/secap/` | `/akcijski-plan-energetski-i-klimatski-odrzivog-razvitka-secap/` | 301 (spojiti dvije stranice o SECAP-u; koja ostaje kanonska `[PROVJERITI]` prema prometu) |
| `/usluge/` | `/usluge/` | zadržati, popis s opisima |
| `/gradani-energetska-obnova-obiteljskih-kuca/`, `/solarna-elektrana-na-krovu-vase-kuce/`, `/energetska-obnova-visestambenih-zgrada/` | isti | zadržati, prepisati kao vodiče |
| `/projekti/aktualni-projekti/[slug]/` (10) | `/projekti/[slug]/` | 301 |
| `/projekti/[slug]/` (provedeni) | isti | zadržati |
| `/nzeb-ready/` + 10 modula | isti | zadržati; maknuti iz izbornika; vezati uz projekt |
| `/osnivaci/` | `/osnivaci/` | zadržati URL, novi sadržaj (što radimo za osnivače) |
| `/upravno-vijece-i-osnivaci/` | isti | zadržati |
| `/zastita-podataka/` (ZPPI) | `/pravo-na-pristup-informacijama/` | 301 (naziv i URL danas se ne slažu) |
| `/zastita-podataka-gdpr/` | `/zastita-podataka-i-gdpr/` | 301 |
| `/strucni-dokumenti/`, `/sluzbeni-dokumenti/`, `/javna-nabava/` | isti | zadržati |
| `/odrziva-mobilnost/`, `/odrziva-mobilnost-privatni-sektor/`, `/testna-voznja-elektricni-nissan-leaf/` | srodan projekt ili tema | 301 `[PROVJERITI]` |
| `/green-aura/`, `/evcc/`, `/v-educa/`, `/v-educa-2/`, `/infinite-solutions/`, `/2-i-pol-minute-do-ponoci/` | `/projekti/[slug]/` ako je projekt, inače 410 | `[PROVJERITI]` sadržaj |
| `/5685-2/`, `/en/home-copy/` | — | 410 |
| `/en/home/` | `/en/` | 301 |
| `/en/our-team/` | `/en/team/` | 301 |
| `/rad-u-rea-sjever/`, natječaji (`/rad_u_rea/…`, `/natjecaji-posao/…`, `/zatvoreni-natjecaji/…`) | isti | zadržati; nova struktura samo za nove natječaje |

Potpunu mapu za 469 URL-ova iz `inventar.csv` (uključujući 353 objave) izrađuje A4 u F4, uz uvid u Search Console. Vijesti zadržavaju URL-ove.

## 6. Sadržajni model

**Zajednička polja svih tipova:** naslov · slug · jezik · EN par (ako postoji) · sažetak (ujedno meta opis, 120–155 znakova, baseline nalaz 5) · publike · teme · datum objave · **datum zadnje provjere** · vlasnik sadržaja (Osoba, interno) · status objave.

**Pravilo za slike:** alternativni tekst je obavezno polje; slika s tekstom nije dopuštena (spike A4: uzorkovane slike nemaju alt; tim je danas u slikama).

### 6.1 Usluga

| Polje | Tip | Obavezno | Napomena |
|---|---|---|---|
| Naziv, kratki naziv (za izbornik) | tekst | da | |
| Za koga | tekst + publike | da | prva rečenica stranice |
| Zakonska osnova | tekst + poveznice na propis | ako postoji | s datumom provjere |
| Što dobivate | popis isporuka | da | |
| Kako teče | ponavljajuće: korak, opis, okvirno trajanje | da | |
| Što trebate pripremiti | popis | ako postoji | |
| Model plaćanja | izbor: besplatno za građane osnivača · prema ponudi · sufinancirano iz EU projekta · drugo | da | uvijek vidljiv (USP Z3) |
| Napomena o cijeni | tekst | ne | raspon ili „prema ponudi” prema odluci K2 `[PROVJERITI]` |
| Rokovi | relacija → Događaj (vrsta „rok”) | ne | npr. OJN rokovi |
| Reference | relacija → Referenca (automatski popis) | da (ako postoje) | istaknute studije biraju se ručno |
| Brojke | relacija → Brojka | ne | samo potvrđene |
| Vodiči, alati | relacije | ne | najmanje jedna veza preporučena |
| Česta pitanja | ponavljajuće: pitanje, odgovor | ne | za ljude (USP N4) |
| Kontakt | izbor: opći kontakt · Osoba | da | odluka K2 |
| Primarni CTA | izbor: upit za ponudu · iskaz interesa · zakazivanje savjetovanja | da | obrazac dobiva uslugu automatski |
| Interval provjere | broj dana | da | predlaže se 180 |

Schema.org: `Service` (provider: organizacija), `BreadcrumbList`.

### 6.2 Referenca (i studija slučaja)

Svaki završeni posao je jedna Referenca (red u popisu). Odabrane reference dobivaju dodatna polja i vlastitu stranicu (studija slučaja).

| Polje | Obavezno | Napomena |
|---|---|---|
| Naručitelj (→ Organizacija; županija se nasljeđuje) | da | |
| Usluga (→ Usluga) | da | |
| Godina (završetka) | da | danas na webu nema godine (neovisno/analiza-agencije.md § 5) |
| Opseg | studija: da | što je obuhvaćeno |
| Uloga REA Sjever | studija: da | |
| Rezultat (+ Brojka) i metoda ili izvor | studija: da | brojka bez metode se ne objavljuje (A1 nalaz 3) |
| Javni dokument (poveznica) | ne | npr. objavljeni SECAP na stranici grada |
| Izjava naručitelja | ne | samo uz pisanu suglasnost `[PROVJERITI]` |
| Dopuštenje za objavu (da/ne, datum, tko) | da, interno | `[PROVJERITI]` smiju li se JLS-ovi navoditi (U3) |

### 6.3 Projekt

| Polje | Obavezno | Napomena |
|---|---|---|
| Akronim, puni naziv | da | |
| Sažetak: problem i cilj | da | |
| Program financiranja (taksonomija), poziv | da | |
| Početak, završetak; status se računa iz datuma | da | URL ne ovisi o statusu |
| **Uloga REA Sjever** (vodeći partner · partner · drugo) + opis rada | da | danas 0/27 (S4) |
| Vodeći partner, partneri (→ Organizacija) | da | |
| Proračun ukupno i udio REA Sjever | ne | `[PROVJERITI]` objavljuje li se udio |
| **Ostvareni rezultati** (ponavljajuće: rezultat, datum, izvor) | da kad postoje | odvojeno od „planiranih ciljeva” |
| Ishodi (→ Dokument, Alat) | ne | |
| Povezane usluge, teme, publike | da (barem tema) | veza projekt → usluga |
| Oznaka EU financiranja i izjava o odricanju | da za EU projekte | prema pravilima programa `[PROVJERITI]` |
| Web projekta, kontakt voditelja (→ Osoba) | ne | |
| EN polja | da za aktualne | za `/en/projects/` |

Vijesti i događaji vezani uz projekt prikazuju se automatski na stranici projekta.

### 6.4 Vijest

Polja: naslov · datum · sažetak · tijelo · slika (+ alt) · **vrsta** (vijest agencije · projektna vijest · priopćenje · najava) · teme · publike · relacije (projekt, usluga) · „istaknuto za javnost” (da/ne).

Pravilo [R]: projektna vijest prikazuje se na stranici projekta i u popisu Novosti s filtrom, a na naslovnici samo ako urednik označi „istaknuto za javnost”. Time se rješava S2 (oko 70 % vijesti su izvještaji s projekata) bez brisanja sadržaja.

Schema: `NewsArticle` ili `Article`.

### 6.5 Vodič

| Polje | Obavezno | Napomena |
|---|---|---|
| Naslov u obliku pitanja ili zadatka | da | „Kako se općina uključuje u objedinjenu nabavu” |
| Kratki odgovor (2–3 rečenice na vrhu) | da | i za ljude i za tražilice |
| Koraci (ponavljajuće) | da | put u koracima (A1: France Rénov') |
| Dokumenti koje trebate, česte pogreške | ne | |
| Povezana usluga | **da** | veza informativno → komercijalno |
| Povezani javni poziv, alat | ne | |
| Izvori (propis, URL, datum) | da | |
| Vlasnik (nositelj usluge) | **da** | USP N3 |
| Zadnja provjera, interval provjere | **da** | istekom intervala vodič dobiva internu oznaku „za provjeru” |

Schema: `Article` (s `dateModified`), `BreadcrumbList`.

### 6.6 Dokument

Polja: naslov · opis · datoteka i/ili HTML verzija · **vrsta** (službeni dokument · plan nabave · financijski izvještaj · odluka UV · godišnje izvješće · stručni dokument · priručnik · letak · obrazac) · godina · jezik · teme · publike · projekt · izdavač · pristupačan PDF (da/ne) · zamjenjuje (prethodna verzija) · izvorni URL (zadržati putanju).

### 6.7 Događaj

Polja: naziv · **vrsta** (radionica · webinar · konferencija · trening · **rok**) · početak, kraj · mjesto ili online · publike · teme · projekt ili usluga · prijava (poveznica ili obrazac, rok prijave) · materijali nakon događaja · status (najavljen · održan · otkazan).

Vrsta „rok” služi za kalendar OJN-a i rokove poziva; ne prikazuje se kao događaj s prijavom. Schema: `Event` (osim rokova).

### 6.8 Osoba

Polja: ime i prezime · funkcija · područja rada (usluge, teme) · e-mail i telefon **kao tekst** · fotografija (+ alt) · kratki životopis · jezici · prikaz na stranici tima (da/ne) · prikaz kao kontakt na uslugama (da/ne, prema K2) · EN polja.

Schema: `Person` (worksFor). Rješava R10 (kontakti u slikama).

### 6.9 Alat

| Polje | Obavezno | Napomena |
|---|---|---|
| Naziv, kratki opis, za koga | da | |
| Što radi i **što ne radi** (ograničenja) | da | |
| AI sustav (da/ne) | da | ako da: obavezna oznaka i tekst prema AI Act čl. 50 (A1 (e)) |
| Izvori podataka ili znanja | da | |
| Dostupnost (npr. solarna mapa samo za određene JLS) | da | |
| Privatnost (koje podatke obrađuje, gdje) | da | |
| Status (javno · pilot · samo za naručitelje) | da | OJN platforma: za naručitelje |
| Poveznica ili ugradnja | da | ugradnja samo na klik (N2) |
| Povezana usluga, projekt nastanka | ne | VIREAS: BauNOW (GI2025) |
| Tko održava, zadnja provjera | da | `[PROVJERITI]` za VIREAS |

### 6.10 Brojka (jedan izvor istine)

| Polje | Obavezno |
|---|---|
| Oznaka (interna), tekst za prikaz HR/EN | da |
| Vrijednost, jedinica | da |
| Definicija: što se točno broji | da |
| **Datum stanja** | da |
| **Izvor** (→ Dokument ili URL + stranica u dokumentu) | da |
| Vlasnik | da |
| **Status potvrde** (potvrđeno · čeka potvrdu) | da |
| Sljedeća provjera | da |

Pravila: brojka sa statusom „čeka potvrdu” ne prikazuje se nigdje. Uz svaku prikazanu brojku stoji datum stanja, a izvor je jedan klik dalje. Ista brojka se nikad ne upisuje ručno u tekst (USP Z2; rješava „110+ / 150+ / 230+”).

### 6.11 Javni poziv (status poziva)

| Polje | Obavezno | Napomena |
|---|---|---|
| Naziv, davatelj (FZOEU, ministarstvo, grad…) | da | |
| Publika (građani, suvlasnici, JLS, poduzeća) | da | |
| **Status** (najavljen · otvoren · zatvoren) | da | |
| Datum otvaranja, rok | ako je poznat | |
| Službeni izvor (poveznica) | da | agencija ne prepisuje uvjete, nego ih sažima i upućuje na izvor |
| Sažetak uvjeta (iz izvora) | ne | |
| Kako pomažemo (→ Usluga; za koga besplatno) | da | |
| **Zadnja provjera** | da | ako je starija od 14 dana [R], na stranici piše „Podatak možda nije aktualan”, a vlasnik dobiva podsjetnik |
| Vlasnik | da | |

### 6.12 Organizacija (pomoćni tip)

Polja: naziv · vrsta (grad · općina · županija · javna ustanova · poduzeće · projektni partner) · županija · država · web. Služi referencama, popisu OJN naručitelja i partnerima projekata. Logo samo uz dopuštenje.

### 6.13 Natječaj za posao

Postojeći tip (`rad_u_rea`). Polja: naziv · datum objave · rok · status (otvoren · zatvoren) · dokumenti.

## 7. Taksonomije

| Taksonomija | Vrijednosti (v1) | Koristi se u |
|---|---|---|
| **Publika** | gradovi i općine · županije · javne ustanove i poduzeća · gradovi osnivači · građani · suvlasnici višestambenih zgrada · poduzeća · projektni partneri · stručna javnost · mediji | svi tipovi |
| **Tema** (jedna razina, najviše 12) | nabava energije · energetsko planiranje i izvještavanje · gospodarenje energijom u javnim zgradama · energetska obnova zgrada · sunčane elektrane i OIE · javna rasvjeta · klimatska prilagodba i otpornost · održiva mobilnost · energetske zajednice · energetsko siromaštvo · edukacija i vještine · digitalni alati i AI | svi tipovi; 26 postojećih oznaka mapira se na teme pri migraciji |
| **Program EU** | generira se iz polja „program” postojećih 27 projekata (u izvorima: Interreg, LIFE, EUKI, Horizon; GI2025, WEB/projekti) `[PROVJERITI]` konačan popis | Projekt, Vijest |
| **Županija** | 20 županija i Grad Zagreb | Organizacija → Referenca, OJN popis |
| **Uloga u projektu** | vodeći partner · partner · drugo `[PROVJERITI]` nazive | Projekt |
| Vrsta dokumenta, vrsta događaja, vrsta vijesti, status | kontrolirani popisi iz § 6 | pojedini tipovi |

Urednici ne stvaraju nove vrijednosti taksonomija; to radi administrator [R] (sprječava „dvije taksonomije”, A1 nalaz 7).

## 8. Odnosi među tipovima

| Od | Prema | Kardinalnost | Prikaz |
|---|---|---|---|
| Usluga | Referenca | 1 : N | popis referenci na usluzi; filtar na `/reference/` |
| Usluga | Vodič | N : M | „Pročitajte prije” na usluzi; „Želite da to napravimo za vas?” na vodiču |
| Usluga | Alat | N : M | alat kao ulaz u uslugu |
| Usluga | Brojka | N : M | dokaz uz uslugu |
| Usluga | Događaj (rok) | 1 : N | rokovi na usluzi (OJN) |
| Usluga | Osoba | N : M | kontakt (ako K2 odabere osobni) |
| Referenca | Organizacija | N : 1 | naručitelj i županija |
| Projekt | Organizacija | N : M | partneri |
| Projekt | Usluga | N : M | „Iz ovog projekta nastala je usluga / koristi se u usluzi” |
| Projekt | Vijest, Događaj, Dokument, Alat | 1 : N | automatski popisi na projektu |
| Vodič | Javni poziv | N : M | status poziva u vodiču |
| Javni poziv | Usluga | N : 1 | „Kako pomažemo” |
| Brojka | Dokument | N : 1 | izvor |
| Sve | Publika, Tema | N : M | filtri, stranice publika, pretraga |

**Pretraga** obuhvaća: Usluga, Vodič, Projekt, Vijest, Dokument (naslov i opis), Osoba, Alat, Javni poziv, Događaj. Rezultati su grupirani po tipu.

## 9. Otvoreno za K2 (iz ovog dokumenta)

1. „Poduzeća” u glavnom izborniku (ovisi o potvrdi usluga).
2. PITAI kao usluga u v1.
3. Opći ili osobni kontakt na uslugama.
4. Smiju li se JLS-ovi i ustanove javno navoditi kao reference (U3) i trebaju li suglasnost.
5. Službeni engleski naziv i PIC broj.
6. Konačna sudbina starih stranica (mobilnost, testna vožnja, stari projekti).
7. Pristup Search Consoleu za odluku o kanonskoj SECAP stranici i arhivama oznaka.
