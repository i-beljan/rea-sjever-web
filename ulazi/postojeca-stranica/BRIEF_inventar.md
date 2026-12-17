# Brief · inventar postojeće stranice rea-sjever.hr · 17. 12. 2026.

Cilj: potpun, mehanički popis sadržaja postojeće stranice za migraciju i strategiju. Bez ocjenjivanja dizajna.

Shell može dohvatiti rea-sjever.hr (curl radi). Koristi XML sitemap (pokušaj `/wp-sitemap.xml`, `/sitemap_index.xml`, `/sitemap.xml`, `robots.txt`) i REST API WordPressa ako je javan (`/wp-json/wp/v2/pages?per_page=100`, `posts`, `media?mime_type=application/pdf`). Budi pristojan prema poslužitelju: najviše 1 zahtjev u sekundi, bez preuzimanja velikih datoteka (PDF-ove samo popiši, ne preuzimaj).

Izlazi u `ulazi/postojeca-stranica/`:
1. `inventar.csv` — url;tip (stranica/objava/kategorija/dokument/ostalo);jezik (hr/en);naslov;datum_objave;datum_izmjene;roditelj/sekcija
2. `dokumenti.csv` — url;naziv;vrsta (pdf/docx/xlsx…);sekcija;datum
3. `struktura.md` — stablo izbornika (HR i EN), broj stavki po tipu i jeziku, kategorije vijesti, učestalost objava po godinama, stranice bez EN para, očite slomljene poveznice ako ih uočiš usput
4. `SAZETAK.md` (≤ 300 riječi) sa zaglavljem iz `00_projekt/HANDOFF_PREDLOZAK.md`

Ne izmišljaj; ako nešto nije dostupno, zapiši što si pokušao i što je vratilo.
