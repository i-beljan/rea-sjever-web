# Brief A4 · tehnički spike platforme · 17. 12. 2026.

Cilj: utemeljen prijedlog platforme/CMS-a (ADR-007) za naručitelja. NE gradi web stranicu; samo dokaz izvedivosti i usporedba.

Kontekst: postojeća stranica je WordPress 7.2 + Elementor Pro + Polylang + Yoast + Slider Revolution + Complianz (vidi `00_projekt/PLAN.md` § 7 i `ulazi/postojeca-stranica/`): 54 stranice, 353 objave, ~263 jedinstvena PDF-a, HR + djelomično EN. Mali tim mora sam objavljivati vijesti, projekte, dokumente (javna nabava!) i uređivati usluge.

Opcije za usporedbu (dodaj ili odbaci uz obrazloženje):
A) WordPress, nova blok-tema (FSE) bez Elementora i Slider Revolutiona, Polylang, minimalni dodaci.
B) Statički generator (npr. Astro) + Git-based CMS (npr. Sveltia/Decap), hosting na statičkom hostingu.
C) Headless WordPress (urednici ostaju u WP-u) + Astro frontend.

Za svaku: uređivačko iskustvo za netehničko osoblje, višejezičnost, migracija postojećeg sadržaja (WP REST API je javan), dokumenti i arhiva javne nabave, obrasci i GDPR, sigurnost i održavanje (ažuriranja), performanse, pristupačnost, spremnost za chatbot/kalkulatore, ovisnost o developeru, trošak (hosting, licence) — cijene samo s izvorom ili `[PROVJERITI]`, bez izmišljanja.

Dokaz izvedivosti u sandboxu (kratko, vremenski ograničeno na ~20 min po opciji): pokreni minimalni primjer A (PHP 8.3 je instaliran; @wp-playground/cli ili `php -S` + SQLite) i B (Astro + jedan sadržajni tip + CMS konfiguracija), te probni uvoz 5 objava s https://rea-sjever.hr/wp-json/wp/v2/posts. Zapiši što je radilo, što nije i zašto (npr. mrežna ograničenja: shell doseže samo dopuštene domene; npm registar radi).

Izlazi u `04_razvoj/`: `spike/` (minimalni kod), `docs/ADR-007-platforma-prijedlog.md` (usporedna tablica, preporuka, rizici, pitanja za naručitelja), `docs/SAZETAK-spike.md` (≤ 400 riječi, zaglavlje iz HANDOFF_PREDLOZAK).
