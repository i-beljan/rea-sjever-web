---
agent: A1
klaster: K3
url: https://www.fzoeu.hr/
datum: 2026-12-17
razlog_odabira: Hrvatski kontekst koji korisnici JLS-a već poznaju; izvor sufinanciranja za većinu usluga REA Sjever; kriterij 1 i kontekstualna važnost
dubina: detaljno
model: sonnet
---

## Sažetak
FZOEU je funkcionalno bogat, ali organiziran po programima Fonda, ne po korisniku. Za REA Sjever je važan jer je korisnici (JLS, građani) koriste kao polaznu točku za javne pozive; nova stranica agencije treba biti "prijevod" tih poziva u konkretan sljedeći korak.

## Činjenice (izvor: https://www.fzoeu.hr/, WebFetch i curl 2026-12-17)
- Glavni izbornik: Područja djelovanja, Publikacije, O Fondu, Naknade, Pristup informacijama; gornja traka Kontakt, Predaja otpada, HR/EN. Gniježđenje do 4 razine (npr. Energetska učinkovitost > EnU u zgradarstvu > Energetsko certificiranje).
- Naslovnica redom: rotirajući baneri, "Javni pozivi i natječaji", brze veze po temama, Novosti, video, Obavijesti, teaser banneri, traka logotipa ministarstava/međunarodnih financijera, podnožje.
- Pozivi: datum, "Prijave od", naslov sa šifrom (npr. EnU-5/26). Rok zatvaranja nije vidljiv u popisu (prema WebFetchu; potvrditi na živoj stranici).
- Izjava o pristupačnosti povezana u podnožju i u Pristup informacijama > Pristupačnost.
- Direktno provjereno curlom: `<meta name="viewport" ... maximum-scale=1.0, user-scalable=no>` — blokira zumiranje (WCAG 1.4.4 / 1.4.10 rizik). Nema JSON-LD strukturiranih podataka u HTML-u naslovnice. `<html>` bez lang atributa.
- Povjerenje: logotipi ministarstava i međunarodnih financijera (UNIDO, GEF, Svjetska banka), zapisnici Upravnog odbora po godinama, izjave o sukobu interesa, etički kodeks, stranica za prijavu nepravilnosti, pregled proračuna.
- Publike se prepoznaju po nazivima: građani (obiteljske kuće, solarni paneli, kondenzacijski kotlovi), JLS i javna tijela (javne zgrade, rasvjeta), poduzetnici (državne potpore, de minimis). "One Stop Shop" je najbliže jedinstvenoj ulaznoj točki, ali je dubok unutar EnU.
- Loše prakse: dupli izbornici (O Fondu, Naknade, Propisi), zastarjeli sufiksi URL-ova (npr. "-10314"), dvije paralelne novosti (Novosti/Obavijesti), nedosljedni nazivi (Kontakt/Kontakti), izbornik velikim slovima, ponavljajuće arhive nabave 2018–2026 bez filtera, generički "Pročitaj više", nema vidljive tražilice (samo Mapa weba), nema FAQ-a.

## Pretpostavke
- Mobilno iskustvo vjerojatno slabo zbog blokiranog zuma (pretpostavka, nije testirano uređajem).

## Preporuke
- Preuzeti: kombinaciju pregleda poziva s oznakom statusa; transparentnost (zapisnici, izjave) kao uzor za rubriku "O agenciji / Transparentnost".
- Izbjeći: navigaciju po internoj strukturi organizacije, nepostojanje filtera i roka u popisu, blokadu zumiranja, generičke CTA.

## Subjektivne procjene
- Primjenjivost za REA Sjever: **visoka** kao kontekst (korisnici ga poznaju; REA treba biti "razumljivi sloj" iznad njega), **niska** kao uzor dizajna i IA.

## Neprovjereno
- Postojanje i rad tražilice, kontrast boja, tipkovnička navigacija, brzina (nije mjereno).

## Za sljedećeg agenta
Iskoristiti kao protuprimjer za IA po korisniku (JLS / građani / poduzetnici) i kao uzor za sekciju transparentnosti.

## Vizualna i mobilna provjera (dopuna)
_Metoda: preglednik u oblaku, 17. 12. 2026.; desktop 1440 px, "mobitel" = 500 px (najmanja širina koju preglednik dopušta, ne 390 px; svi testirani izgledi tada prelaze na mobilni raspored). Snimke su JPEG. Činjenice = viđeno na snimci; ocjene su subjektivne procjene; kontrast, brzina i CWV nisu mjereni (neprovjereno)._
Snimke: [desktop](../snimke/fzoeu.hr-desktop.jpg), [mobitel](../snimke/fzoeu.hr-mobile.jpg), [podstranica Energetska učinkovitost desktop](../snimke/fzoeu.hr-energetska-ucinkovitost-desktop.jpg), [mobitel](../snimke/fzoeu.hr-energetska-ucinkovitost-mobile.jpg).
- **Prvi dojam (činjenica):** tanka plavosiva uslužna traka (Kontakt, Predaja otpada, jezik, pretraga), logotip lijevo, pet stavki izbornika desno. Hero-karusel s ilustriranim plakatom kampanje "Kreni od sebe" ("do 50 % sufinanciranja"); tekst plakata je dio slike.
- **Hijerarhija:** ispod karusela traka "Javni pozivi i natječaji" s datumima, datumom početka prijava i naslovima (na mobitelu vremenska crta s datumima u boji ocher), zatim Novosti i Obavijesti. Poziv na prijavu je dakle vidljiv, ali ispod karusela.
- **Podstranica:** nebo-fotografija s centriranim bijelim H1, lijevi bočni izbornik s ikonom i stablom, breadcrumb, ikone za dijeljenje (ispis, Facebook, Twitter, WhatsApp, Viber) iznad teksta; tekst u jednom gustom stupcu, mali sivi font, dugi odlomci; nema CTA na stranici.
- **Boja:** plava, zelena i žuta iz logotipa; bijeli H1 na oblacima djeluje slabijeg kontrasta (procjena).
- **Kolačići:** traka preko cijele širine pri dnu; unaprijed označeno samo "Nužni", jedan gumb "Prihvaćam" (nema izričitog "Odbij"; zadani odabir je minimalan, što je prihvatljivo).
- **Mobitel:** hamburger u okviru; plakat kampanje se smanji pa je tekst u slici nečitak; ikone za dijeljenje zauzimaju red iznad breadcrumba; kolačići pokrivaju oko četvrtine ekrana.
- **Uočeni problemi (procjena):** tekst u slikama (nepristupačno i nečitko na mobitelu); guste duge stranice bez sažetka i CTA; dijeljenje putem Twittera/Viber-a ispred sadržaja.
- **Preporuka:** za REA Sjever preuzeti "vremensku crtu" poziva s datumima, a ne tekst u slikama; dodati sažetak i CTA na vrh stranica usluga.
