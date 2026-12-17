# OJN trenutak: obrazloženje (krug 1, A3)

**Trenutak u jednoj rečenici:** skrolanje puni 230 pločica (jedna po naručitelju), sabija ih u jednu crtu, a ta crta postaje postupak od pet koraka do ugovora.

## Što je promijenjeno i zašto

| Prije (v2) | Sada | Zašto |
|---|---|---|
| 230 nasumično raspršenih točaka različite veličine | Pravilna mreža 23 × 10 zaobljenih pločica, jednake veličine, popunjava se red po red slijeva nadesno uz brojač | Red umjesto šuma. Brojač i pločice uvijek pokazuju isto (183 na brojaču = 183 plave pločice). Nema izmišljene raspodjele po vrstama naručitelja. |
| Točke lete dijagonalno u čvor 1 i preklapaju se | Redovi se simetrično sabijaju prema srednjem redu, a razmaci se zatvaraju u jednu traku | Jedan smjer kretanja po polovici mreže, bez križanja i treperenja. Traka je doslovno „jedan postupak”. |
| Cik-cak krivulje kroz pet čvorova, oznake leže na crti i postaju bijele | Vodoravna crta s pet čvorova na 10, 30, 50, 70 i 90 % širine, oznake u vlastitom stupcu ispod čvora | Oznake nikad ne diraju crtu ni čvor. Crta se iscrtava od koraka do koraka (putovanje, zatim zadržavanje na koraku). |
| Brojač „230+” ostaje i dok se crta postupak | Brojač broji do „230+”, a nakon sabijanja prelazi u „1 zajednički postupak” | Grafika izvodi naslov („230+ naručitelja, jedan postupak”). |
| Tri boje i zeleni rider s tamnim rubom | Plava za naručitelje, odrađene korake i iscrtanu crtu; zelena samo za aktivni korak i rider; topla neutralna za prazne pločice i stazu | Najviše tri boje, zelena samo ondje gdje se nešto događa. |
| Traka s pet crtica u tekstu kao dodatni indikator | Uklonjena | Vremenska crta sama je indikator napretka, pa bi crtice bile dvostruke. |

## Mobitel (390 px)

Ista mreža i ista crta. Čvorovi su 26 px, a nazivi koraka skriveni su vizualno, ne i za čitače zaslona. Naziv i opis aktivnog koraka čitaju se u tekstnom bloku iznad, pa na 350 px ništa nije sitno ni stisnuto.

## Pristupačnost

- Pet koraka je stvarni `<ol>` s nazivima, dostupan čitačima zaslona i vidljiv bez JavaScripta.
- Opis koraka i dalje se najavljuje kroz `aria-live="polite"`, a brojač i grafika imaju `aria-hidden`.
- `prefers-reduced-motion`: nema Lenis zaglađivanja, a mapiranje prati traku za pomicanje bez ikakve vremenske animacije.
- Kontrast: neaktivni nazivi koraka `#56606a` na `#f2efe7` (oko 5,6 : 1), broj na zelenom čvoru u tamnoj boji `#041a2c`.

## Ritam (napredak odjeljka, 380svh)

- 0,03–0,25: pločice se pune, a brojač ide od 0 do 230+
- 0,25–0,31: puna mreža se zadržava
- 0,31–0,41: redovi se sabijaju u srednji red
- 0,41–0,47: razmaci se zatvaraju u jednu traku
- 0,45–0,51: traka se povlači u stazu, pojavljuju se koraci, a brojač pokazuje „1”
- 0,51–0,93: crta se iscrtava kroz korake 2–5

Snimke: `krug-1/ojn-snimke/prije-*` (v2) i `poslije-*`, na 1440 i 390 px.
