# Brief A3 · krug 1 · OJN trenutak skrolanja bez nereda · 17. 12. 2026.

Naručitelj: „Malo mi kaotično izgleda taj dio kod OJN s previše točkica, zanimljiv mi je pristup, ali bi htio da ne izgleda tako messy.”

Zadržati ideju: **mnogo naručitelja → jedan postupak → pet koraka do ugovora**, uz brojač 230+. Promijeniti izvedbu da bude uredna, mirna i čitljiva.

Smjernice (odaberi i obrazloži; možeš probati 2 varijante i zadržati bolju):
- Nema nasumičnog raspršenja. Naručitelji u urednom rasteru (npr. 23 × 10 zaobljenih kvadratića ili točaka u pravilnoj mreži, eventualno grupirani po vrsti ako to ne traži izmišljene podatke — ne izmišljaj raspodjelu po vrstama; jednaka mreža je sigurna).
- Prijelaz u „jedan postupak” je uredan: npr. mreža se red po red slijeva u jednu traku/točku, ili se stupci slažu u jedan stupac, s jasnim smjerom kretanja, bez preklapanja i treperenja.
- Put kroz 5 koraka: čista geometrija (vodoravna ili okomita vremenska crta s 5 čvorova, ili blagi luk), oznake koraka nikad ne preklapaju čvorove ni crtu, čitljive na 390 px.
- Najviše 3 boje (plava #02528A, zelena #7FBE41 samo za aktivni korak/rider, neutralna), puno zraka. Pokret samo gdje objašnjava. `prefers-reduced-motion` poštovan.
- Uzorci: `krug-1/drawn.md`, `krug-1/engine.md`, stil `krug-1/house-style.md`.

Mijenjaš SAMO OJN odjeljak (`<section class="stage ojn" ...>`, njegov CSS i njegov JS blok „SECOND MOMENT: OJN”) u `08_koncept-scrolltide/izvor.html`. Ostatak stranice ne diraj (paralelno ga drugi agenti procjenjuju). Gradi s `python3 -I 08_koncept-scrolltide/build.py`.

Provjera: snimke OJN odjeljka na 1440 i 390 px u najmanje 6 točaka njegovog napretka (prije i poslije), spremi u `08_koncept-scrolltide/krug-1/ojn-snimke/` (prefiks `prije-` iz `krug-1/index-v2.html`, `poslije-` iz novog `index.html`). Bez JS grešaka, bez bočnog pomicanja. Kratko obrazloženje u `krug-1/OJN-OBRAZLOZENJE.md`.
