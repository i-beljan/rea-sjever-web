# Scene (vizualni trenutak po stranici)

Svaka scena = dvije datoteke s istim ključem:
- `scene/<kljuc>.json` — tekst i crtež:
  `{"eyebrow", "title", "alt", "vb": "0 0 800 560", "note" (neobavezno, npr. „Ilustracija.”), "steps": [{"h","p"}, … 3–4], "svg": "<unutarnji SVG bez <svg> omotača>"}`
- `scene/<kljuc>.js` — JEDAN izraz `function (p, svg, U) { … }` koji crta stanje za napredak `p` 0→1.
  `U = { clamp, lerp, range(v,a,b), ease, smooth }`. Ne smije imati nuspojave izvan `svg`; mora biti brz (bez stvaranja elemenata u svakom pozivu; jednokratno inicijaliziraj preko `if (!svg._init)`).

Ključ: `projekt-<slug>` za stranice projekata (umeće se odmah ispod uvoda), `<slug usluge>` za stranice usluga (ispod „Zašto”).
Generator (`build_podstranice.py`) sam slaže sekciju: lijevo nadnaslov, naslov i koraci (aktivni se mijenja po p: n koraka = n jednakih dijelova), desno SVG. Visina = n × 85svh + 100svh; sticky. Smanjeni pokret i bez JS-a: `fn(1)`, svi koraci vidljivi.

Pravila:
- Pozadina scene je tamna (ink). Koristi zajedničke klase iz `SCENE_CSS` (`sc-k`, `sc-s`, `sc-t`, `sc-big`, `sc-line`, `sc-ground`, `sc-soil`, `sc-wall`, `sc-paper`, `sc-dark`, `sc-blue`, `sc-green`, `sc-green-s`, `sc-water`, `sc-water-s`, `sc-muted`, `sc-pin`…). Boje samo iz branda: zelena #7FBE41 (naglasak), plava #02528A, svijetla #eef2f5, voda #4ea3d9. Bez drugih boja.
- Crtež je ilustracija mehanizma, ne podatak. Svaki broj ili naziv u crtežu mora biti iz sadržaja projekta/usluge (`podstranice/sadrzaj/*.json`). Ništa izmišljeno: bez izmišljenih postotaka, lokacija, kW, ušteda. Ako je crtež shematski, napiši `note`.
- Koraci (`steps`) su iz istog JSON-a (aktivnosti, rezultati, opis usluge), skraćeni; svaki korak odgovara jednoj fazi crteža.
- Animiraj samo atribute/transform/opacity; jedan pokret po fazi; mirno, bez treperenja.
- Tekst u SVG-u najmanje 12 px na 1440 px širine; labele s obrubom (`paint-order: stroke`) ako stoje preko crteža.
- Provjera: `python3 build_podstranice.py`, zatim Playwright snimke stranice na p = 0.05, 0.3, 0.55, 0.8, 0.97 (1440×900 i 390×844), 0 grešaka u konzoli.

Primjeri: `projekt-cross-ev.*` (utikač u auto + shematska granica s 5 punionica), `projekt-ruralmed-mobility.*` (karta KKŽ, 4 općine).
