---
agent: A1
zadatak: K4 — AI integracije na stranicama javnih i stručnih organizacija
faza: F1
status: djelomično
datum: 2026-12-17
model: sonnet
ulazi: [BRIEF_F1_val1.md (K4), PLAN.md § 4]
izlazi: [metodologija/ai-integracije.md, izvori-K4.csv]
---

## Sažetak

Dokumentiranih, mjerljivih primjera javnog sektora ima malo; najbolji koji sam našao je GOV.UK Chat (Velika Britanija): nakon 18 mjeseci i dva javna pilota točnost je došla s 76 % na 90 %, uz zaštitne mehanizme i velik tim. Pravne i poslovne posljedice netočnog odgovora padaju na organizaciju: u slučaju Moffatt v. Air Canada (2024.) tribunal je zaključio da tvrtka odgovara za sve što stoji na njezinoj stranici, uključujući chatbot. Prema izvoru, **obveza obavijesti da korisnik komunicira sa sustavom umjetne inteligencije (AI Act čl. 50(1)) primjenjuje se od 2. 8. 2026.** Preporuka za REA Sjever: redoslijed od najmanjeg rizika: (1) dobra pretraga i navigacija, (2) deterministički kalkulatori i karte s izvorom, (3) tek onda AI asistent s odgovorima samo iz vlastitog, verificiranog sadržaja i s navođenjem izvora, uz ljudsku predaju. Chatbot ne bi smio biti dio prvog izdanja stranice bez dokazane evaluacije.

## Činjenice (izvor + datum pristupa 2026-12-17)

- **GOV.UK Chat** (GDS, blog 16. 3. 2026.): dva javna pilota u 18 mjeseci; web: 10.136 korisnika i 23.838 pitanja; aplikacija: 641 korisnik i 2.670 pitanja u 4 tjedna; 73 % ocijenilo korisnim, 64 % zadovoljno; točnost 76 % → 90 % (točnim se smatra odgovor koji zadovoljava sve standarde objavljenog sadržaja GOV.UK-a); 508 pokušaja zaobilaženja zaštite, svi spriječeni (prema autorima); dodatna pitanja za nejasne upite podigla su stopu odgovora na 88 %; prosječno vrijeme odgovora 10,7 s; radi na Amazon Bedrocku s Anthropicovim modelima (Claude); najprije u aplikaciji, test na webu kasnije 2026. (https://insidegovuk.blog.gov.uk/2026/03/16/5-things-we-learned-testing-gov-uk-chat-an-ai-assistant-for-government). Vlastite brojke autora, nisu neovisno provjerene.
- **Moffatt v. Air Canada** (BC Civil Resolution Tribunal, 14. 2. 2024.): odgovornost za nemarno pogrešno prikazivanje; argument da je chatbot zasebna pravna osoba odbijen; tvrtka odgovara za sve informacije na stranici, statične ili iz chatbota; dosuđeno oko 650 CAD uz kamate i naknade (https://www.americanbar.org/groups/business_law/resources/business-law-today/2024-february/bc-tribunal-confirms-companies-remain-liable-information-provided-ai-chatbot/). Kanadska odluka, nije presedan za RH; ilustracija rizika.
- **EU AI Act čl. 50(1)** (obavijest o interakciji s AI sustavom): primjenjuje se od 2. 8. 2026., neovisno o razini rizika; osobe moraju biti jasno obaviještene da komuniciraju s AI sustavom, osim ako je to očito iz konteksta; Digital Omnibus nije promijenio čl. 50(1), a odgoda od 2. 12. 2026. odnosi se na označavanje sintetičkih izlaza čl. 50(2) za sustave stavljene na tržište prije 2. 8. 2026.; Komisija je smjernice o transparentnosti usvojila 20. 7. 2026.; kazne do 15 milijuna EUR ili 3 % prometa (čl. 99(4)) (https://www.goodwinlaw.com/en/insights/publications/2026/08/alerts-technology-dpc-eu-ai-act-transparency-obligations-now-in-force). **Sekundarni izvor (odvjetnički ured); službeni tekst u EUR-Lexu nije dohvaćen.**
- **Google** o sadržaju nastalom uz AI: navesti kako je sadržaj nastao kad čitatelj to očekuje; masovni AI sadržaj radi rangiranja krši pravila (https://developers.google.com/search/docs/fundamentals/creating-helpful-content).
- GDPR/AZOP/ZPPI obveze koje bi chatbot aktivirao: vidi `pravni-okvir.md` (obavijest o obradi, službenik za zaštitu podataka, kolačići/lokalna pohrana).
- Pristupačnost: sučelje chata ulazi u opseg zakona o pristupačnosti ako ga razvija ili financira agencija (vidi `pristupacnost.md`, izuzeće za sadržaj trećih strana ne vrijedi za naručeni widget).

## Pretpostavke
1. Agencija nema vlastiti ML tim i oslanjala bi se na API komercijalnog modela ili na gotov proizvod.
2. Korisnici bi postavljali pitanja koja uključuju osobne podatke (adresa, potrošnja, iznosi računa, OIB) i pitanja o pravnim obvezama (natječaji, rokovi, subvencije).
3. Sadržaj agencije (usluge, projekti, vodiči) dovoljno je malen da ga je moguće sustavno provjeriti i održavati.

## Preporuke

**Ljestvica uvođenja (od najmanjeg do najvećeg rizika)**
1. **Pretraga** po stranici (puni tekst + filteri po vrsti sadržaja: usluge, projekti, vodiči, vijesti, dokumenti), uz tolerantan unos (hrvatski padeži). Najviša korist/rizik. Semantička pretraga (vektori) je moguća kasnije, bez generiranja teksta.
2. **Kalkulatori i karte** (determinističke): izvor formula, datumi i pretpostavke vidljivi; „procjena, nije ponuda ni projekt”; izlaz bez osobnih podataka na poslužitelju kad god je moguće (izračun u pregledniku); tablični/tekstualni ekvivalent karti (zakon o pristupačnosti čl. 3(2)(d)). Agencija već razvija alate tog tipa [prema korisniku; nisam vidio dokument] — provjeriti spremnost za integraciju (za A2/A4).
3. **AI asistent (RAG)** tek nakon: odluke naručitelja o trošku i odgovornosti; evaluacijskog skupa pitanja (npr. 100–200 stvarnih pitanja s ispravnim odgovorima koje potvrđuje stručnjak); praga prihvaćanja (npr. ≥ 95 % točnih na „kritičnim” pitanjima — **prijedlog**, ne referentna vrijednost; GOV.UK je s velikim timom stigao na 90 %); pilota na ograničenoj publici.

**Ako se gradi asistent**
- **Samo vlastiti izvori:** odgovor mora dolaziti iz odobrenog sadržaja stranice i dokumenata; uz svaki odgovor navesti izvor (poveznica na stranicu); kad izvora nema: „Ne znam; javite se na…” i predaja ljudima (obrazac/telefon).
- **Izvan opsega:** pravno i investicijsko savjetovanje, jamstva o iznosima subvencija, rokovima natječaja i cijenama; tada vratiti na službeni izvor. Ništa što bi dalo dojam ponude ili obveze agencije.
- **Obavijest o AI-ju** od prve poruke (AI Act čl. 50(1)); vidljiv natpis „odgovori su automatski, mogu sadržavati pogreške”; uvjeti korištenja; poveznica na obavijest o privatnosti.
- **Privatnost:** upozorenje „ne unosite osobne podatke”; detekcija i maskiranje OIB-a, IBAN-a i sl.; ugovor o obradi s pružateljem; lokacija obrade u EU (ako moguće); zabrana korištenja upita za treniranje; kratko, definirano čuvanje zapisa; službenik za zaštitu podataka sudjeluje; razmotriti procjenu učinka na zaštitu podataka [procjena, odluka je pravnika]. EDPB Mišljenje 28/2024 o AI modelima i osobnim podacima postoji (naslov potvrđen pretragom; sadržaj nije čitan).
- **Sigurnost:** zaštita od injekcije prompta (korisnik ili dokument pokušava promijeniti pravila); asistent ne smije imati alate koji mijenjaju podatke ili šalju e-poštu; ograničenje broja upita po korisniku i dnevni limit troška (zaštita od zlouporabe i „denial of wallet”); OWASP lista rizika za LLM aplikacije kao kontrolna lista (nisam dohvatio).
- **Kvaliteta:** automatska evaluacija na svakoj promjeni sadržaja ili modela; zapisnik pitanja bez osobnih podataka, tjedno pregledavanje nezadovoljavajućih odgovora; gumb „odgovor nije točan” s e-adresom odgovorne osobe; vlasnik sadržaja za svaku temu.
- **Trošak:** nema pouzdanih referentnih brojki u izvorima koje sam čitao; zato ne navodim cijene. Računati: broj upita × (ulazni + izlazni tokeni) × cijena modela + pretraga + hosting + **rad urednika/stručnjaka** (najveća stavka kod GOV.UK-a je tim). Postaviti mjesečni plafon i prekid kad se dosegne. Manji/jeftiniji model za većinu upita, jači za složene [procjena; potvrditi mjerenjem].
- **Pristupačnost chata:** tipkovnica, čitači zaslona (najava novih poruka), kontrast, ne otvarati sam od sebe, ne prekrivati sadržaj i fokus (WCAG 2.2: 2.4.11, 2.5.8, 4.1.3).
- **Sadržaj generiran AI-jem na stranici:** samo uz ljudski pregled; ne izmišljati reference, brojke ni citate (PLAN § 4).

**Što se ne preporučuje u prvom izdanju:** javni chatbot koji savjetuje o subvencijama ili pravnim obvezama; automatski prijevodi cijelih stranica bez pregleda; automatsko odgovaranje na e-poštu; „AI sažetci” dokumenata bez izvora.

## Subjektivne procjene
- Za agenciju s ograničenim brojem usluga, dobro strukturiran sadržaj, pretraga i vodiči „korak po korak” vjerojatno donose većinu koristi AI asistenta uz djelić rizika. To je moja procjena, nije mjerenje.
- Jedini bitan razlog za asistenta: velika količina stručnih dokumenata koje korisnici ne mogu pronaći pretragom. Za to treba prvo utvrditi stvarne upite (Search Console, e-pošta, pozivi).

## Neprovjereno
- Službeni tekst AI Acta i Digital Omnibusa; datumi iz sekundarnog izvora.
- Postoje li smjernice AZOP-a ili Povjerenika za informiranje o chatbotovima u javnom sektoru.
- Cijene API-ja i trošak po upitu; kvaliteta modela za hrvatski jezik na stručnoj temi (zahtijeva test s evaluacijskim skupom).
- Domaći primjeri chatbotova javnih tijela (nisam tražio; zadatak benchmarka K1–K3).
- OWASP LLM Top 10, EDPB Mišljenje 28/2024 (nisu čitani).

## Otvorena pitanja i blokade
1. Strateška odluka naručitelja: želi li agencija AI asistenta u prvom izdanju ili tek kasnije (preporuka: kasnije, uz pilot)?
2. Tko bi bio vlasnik sadržaja i odgovoran za točnost odgovora?
3. Proračun za rad API-ja i evaluaciju.

## Za sljedećeg agenta
A2: u sadržajni koncept uključiti popis „stvarnih pitanja korisnika” (izvor evaluacijskog skupa). A4: arhitektura pretrage kao zasebni modul; ADR o AI asistentu odgoditi do odluke naručitelja. A5/A6: ako asistent postoji, test s adversarijalnim upitima i provjera odgovora na kritična pitanja.
