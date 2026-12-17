# Brief A6 · iteracija 0 · rana neovisna procjena dizajna (statični predlošci) · 17. 12. 2026.

Svrha: prije programiranja provjeriti hoće li dizajn izdržati stvarne korisnike. Ispravak u dizajnu sada je jeftin; nakon gradnje u CMS-u nije.

Što se ocjenjuje: statični HTML predlošci, početna točka `file:///home/claude/rea-sjever-web/03_dizajn/predlosci/index.html` (popis predložaka) i `naslovnica.html`. Poveznice između predložaka dijelom vode na `#` ili na drugi predložak kao primjer — to je prototip, ne gotova stranica. Sadržaj označen `[u pripremi]` / `[PROVJERITI]` je svjesno nepotvrđen; ocijeni bi li struktura radila kad sadržaj bude upisan, ali zabilježi gdje praznine ruše scenarij.

Prođi svih 8 scenarija iz MASTER PROMPTA (§ 3, Agent 6) na 1440 i 390 px. Scenarij „zaposlenik objavljuje sadržaj” ovdje nije provjerljiv (nema CMS-a) → označi neprovjereno i procijeni samo je li sadržajni model na stranici razumljiv urednicima. Dodaj usporedbu s postojećom stranicom https://rea-sjever.hr/ za iste scenarije (curl/preglednik).

Boduj po `00_projekt/EVALUACIJA_RUBRIKA.md` samo ono što se na statičnom prototipu može ocijeniti; ostalo neprovjereno. Izlazi u `06_evaluacija/iteracija-0/`: `IZVJESCE.md` (scenariji s koracima, klikovima, mjestima zapinjanja i snimkama; nalazi po ozbiljnosti s odgovornim agentom; preporuka), `ocjene.json`, `snimke/`.

Alati: Playwright (NODE_PATH=/opt/npm-tools/node_modules), Chrome /usr/bin/google-chrome; preglednik u oblaku za rea-sjever.hr ako treba.
