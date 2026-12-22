# Zajednički brief: razvoj koncepta s pričama iz prakse (artifakt B)

Predmet: `10_koncept-price/dist/` (37 stranica; index.html = naslovnica Hrvatska, index-kkz.html = naslovnica KKŽ, price-iz-prakse.html, 6 × prica-*.html, usluge, projekti, skupine).
Izvori: `10_koncept-price/build.py`, `10_koncept-price/sadrzaj/*.json`, `08_koncept-scrolltide/` (izvor.html, izvor-kkz.html, build_podstranice.py, podstranice/sadrzaj, scene).
`dist/` je izlaz: ne uređuje se ručno.

## Pravila naručitelja
- Koncept, NE produkcija. rea-sjever.hr se ne mijenja; ne šalju se obrasci ni poruke; nema plaćenih servisa.
- Ništa izmišljeno: usluge, reference, rezultati, brojke, izjave. Svaka činjenica ima objavljen izvor.
- Izgled ostaje „stil prvog koncepta” (Scrolltide: tamno/papir, scene, jedan pokret po ekranu). Naručitelj je odbio CSG izgled za ovaj artifakt, ali želi snagu CSG-ovih priča iz prakse.
- Brand: plava #02528A, zelena #7FBE41, Hanken Grotesk. Piše „Novosti”, „Varaždin · ured”.
- Fokus: gradovi osnivači (Koprivnica, Varaždin, Virovitica) i cijela Hrvatska, ne samo KKŽ. Traži smislene vizualne momente; kritizirao je kaos, zbijene i izrezane elemente.
- Upiti: info@rea-sjever.hr. Mediji: Nikola Terzić. Ostaju noindex i oznaka „Koncept · interni pregled”.
- E-WATER, PITAI Legrad i CROSS-EV nemaju objavljen ishod pa nisu priče.
- Izvan opsega: engleska verzija, priprema za Kosinus, CMS.
- Hrvatski, jednostavno, bez marketinških fraza.

## Način rada
- Ne pokretati druge agente. Ne raditi git commit/push. Pisati samo datoteke navedene u zadatku.
- Playwright: NODE_PATH=/opt/npm-tools/node_modules, Chrome /usr/bin/google-chrome; axe: /tmp/a5/node_modules/pa11y/node_modules/axe-core/axe.min.js. Prije axe/snimke skrolati i pričekati 2,5 s (reveal). fullPage snimke varaju: snimati po kadru.
- Privremene datoteke u /tmp/<agent>/. Izvješće najviše 1 stranica; nalazi poredani po važnosti (kritično/važno/sitno) s točnim mjestom i konkretnim popravkom.
