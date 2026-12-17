---
tip: stranica publike (IA § 3.1, „Poduzeća”)
predložak: publika poduzeća (novi predložak I1-A3a, isti obrazac kao publika-gradovi-i-opcine)
URL: /poduzeca/ (n)
rješava: V6
odluka: ADR-026 (A0: ulaz se vraća; naručitelj može promijeniti)
izvori: WEB-N = https://rea-sjever.hr/ (naslovnica, stupac „Privatni sektor”, pristup 17. 12. 2026.); WEB-KP = https://rea-sjever.hr/klimatsko-potvrdivanje/; WEB-ON = https://rea-sjever.hr/o-nama/; VIJ-KP = vijest 17. 7. 2026. (vidi usluga-klimatsko-potvrdivanje.md)
zadnja provjera: 17. 12. 2026.
---

# Poduzeća

## Kritička napomena A2 (za A0 i naručitelja)

ADR-026 kaže da postojeća stranica navodi tri usluge za privatni sektor. To je **djelomično točno**:

| Usluga | Gdje je na WEB | Ima li sadržaj |
|---|---|---|
| Priprema prijave za energetsku obnovu poslovnih objekata | WEB-N, stupac „Privatni sektor” | **ne.** Stavka nije poveznica i nema stranicu |
| Sunčana elektrana na krovu poslovnog objekta | WEB-N, stupac „Privatni sektor” | **ne.** Vodi na stranicu za obiteljske kuće (2024.) |
| Klimatsko potvrđivanje | WEB-N pod „Javni sektor”; na WEB-KP poseban popis „Privatni sektor” | **da.** 6 privatnih projekata, uglavnom hoteli |

Uz to, WEB-ON (2022.) kaže da su partneri agencije i „mali i srednji poduzetnici”.

[R] Stranica `/poduzeca/` objavljuje se **s jednom potpunom uslugom** (klimatsko potvrđivanje). Druge dvije su kratke stavke sa statusom `[PROVJERITI]`. U prototipu imaju oznaku „opis u pripremi”, a u produkciji se ne objavljuju dok nositelj ne potvrdi opseg, model plaćanja i barem jedan primjer. Inače se ponavlja problem S6 stare stranice („obećanje bez sadržaja”). Odluka ostaje naručitelju.

## Sadržaj stranice

| Polje | Sadržaj |
|---|---|
| H1 | Za poduzeća |
| Uvod (≤ 2 rečenice) | Poduzećima izrađujemo procjenu otpornosti na klimatske promjene za projekte koji se prijavljuju na EU fondove. Izradili smo je, među ostalima, za hotele i poslovne građevine. (WEB-KP) |
| Sažetak (≤ 155) | Klimatsko potvrđivanje za projekte poduzeća koji se prijavljuju na EU fondove. Primjeri: hoteli, poslovne i turističke građevine. |
| Publike | poduzeća |
| Kontakt | Damir Mandić, voditelj razvoja poslovanja, damir.mandic@rea-sjever.hr, 099 524 9816 (WEB-KP; WEB/tim) · opći info@rea-sjever.hr |

### Usluga 1: Klimatsko potvrđivanje za privatne investitore (potpuno)

- **Što je:** procjena otpornosti na klimatske promjene, obavezna za većinu infrastrukturnih projekata financiranih iz EU fondova 2021. – 2027. (WEB-KP) Obveza obuhvaća i privatne projekte, npr. hotele, turističke i poslovno-stambene komplekse. (VIJ-KP, tablica sektora)
- **Model plaćanja:** prema ponudi (WEB-KP)
- **Primjeri iz prakse** (WEB-KP, „Privatni sektor”):
  - Hotel 4*, rekonstrukcija (AMALIA UGOSTITELJSTVO d.o.o.)
  - mješovita poslovno-stambena i društvena građevina, rekonstrukcija (BEN d.o.o.)
  - eko biljna farma i hotel (MARA1 d.o.o.)
  - Hotel Jezerčica, rekonstrukcija i dogradnja (Međunarodna agencija za razvoj d.o.o.)
  - hotelski kompleks Minerva, zeleno-digitalna transformacija (Specijalna bolnica za medicinsku rehabilitaciju Varaždinske Toplice)
  - `[PROVJERITI]` dopuštenje za navođenje imena tvrtki (IA § 6.2). Projekt naručitelja fizičke osobe se ne navodi.
- **CTA:** Pošaljite upit za klimatsko potvrđivanje → `/kontakt/?usluga=klimatsko-potvrdivanje&publika=poduzeca`
- Poveznica: `/klimatsko-potvrdivanje/`

### Usluga 2: Priprema prijave za energetsku obnovu poslovnih objekata (`[PROVJERITI]`)

- Izvor: samo naziv na WEB-N.
- `[PROVJERITI — nositelj]`: koji pozivi (npr. FZOEU, NPOO), što agencija radi (prijava, energetski pregled, projekt), model plaćanja, primjer.
- Prototip: kartica s nazivom i oznakom „opis u pripremi”, bez CTA-a za ponudu. CTA je opći upit.

### Usluga 3: Sunčana elektrana na poslovnom objektu (`[PROVJERITI]`)

- Izvor: samo naziv na WEB-N. Poveznica vodi na stranicu za kućanstva.
- `[PROVJERITI — nositelj]`: opseg (izvedivost, dimenzioniranje, projekt, prijava na poziv), model plaćanja, primjer.
- [P] Agencija ima iskustva s elektranama na javnim zgradama (projekti One Sun i Solar Roofs for Green Virovitica, WEB-N „Istaknuti projekti”). To **nije** dokaz usluge za poduzeća i ne smije se tako prikazati.

### Ostalo na stranici

- „Agencija ukratko” (zajednički blok): javna ustanova, osnovana 2009., gradovi osnivači (registar).
- EU projekti s privatnim dionicima: BauNOW („kapaciteti lokalnih samouprava i privatnih dionika”, WEB-N, opis projekta). Prikazuje se samo kao „Projekti”, ne kao usluga.

## Česta pitanja

**Trebam li procjenu otpornosti za hotel koji prijavljujem na EU fondove?**
Vrlo vjerojatno da. Procjena se traži za većinu infrastrukturnih projekata financiranih iz EU fondova 2021. – 2027., uključujući hotele i turističke komplekse. Stručnjak prvo provjeri spada li vaš projekt pod obvezu. (VIJ-KP)
