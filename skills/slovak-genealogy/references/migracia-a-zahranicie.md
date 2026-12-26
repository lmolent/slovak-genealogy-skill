# Migrácia a zahraničné zdroje — keď slovenská stopa končí

Koncentrický postup: **miestne záznamy → historické Uhorsko → Európa**.
Používaj ho, keď je pôvod predka neznámy alebo keď sa rodina po roku
1918 / po druhej svetovej vojne presúva za hranice.

## 1. Príprava

1. **Normalizuj fakty a vygeneruj varianty priezviska:**
   ```bash
   python3 scripts/generate_research_plan.py --surname "<PRIEZVISKO>" --place "<OBEC>" --year <ROK>
   ```
   Pri podozrení na cezhraničnú migráciu dopĺň ortografické varianty
   Daitch-Mokotoff Soundexom (slovenský `č/š/ž` ↔ maďarské `cs/sz/zs`,
   `ť` ↔ `ty`, `v` ↔ `w`, `j` ↔ `y`).
2. **Multilingválne názvy obce** cez Wikidata Action API
   (`wbsearchentities` → `wbgetentities`): získaj slovenské, maďarské,
   nemecké a latinské podoby obce a historickej župy. Jurisdikciu
   archívu zmapuj podľa `sources-and-legal-limits.md`.
3. **Princíp:** každý OCR/HTR hit overuj vizuálne proti skenu. Webové
   stránky, fóra ani indexy nie sú dôkaz — sú to len stopy.

## 2. Právne limity (prečo „Image not Available“ nie je koniec)

| Krajina | Limity (od posledného zápisu v knihe) |
|---|---|
| Slovensko (zák. č. 154/1994 Zb.) | **100 rokov** — FamilySearch skrýva celý film, ak má aj mladšiu časť |
| Česko (zák. č. 301/2000 Sb.) | narodenia 100 r., sobáše 75 r., úmrtia 30 r.; priamy príbuzný → matričný úrad |
| Maďarsko (MNL AdatbazisokOnline) | úmrtia 30 r., sobáše 86 r., narodenia 110 r. |
| Taliansko (Portale Antenati) | narodenia 100 r., sobáše/úmrtia/conscription 70 r. |

Pri blokovaných záznamoch: presný odkaz na film/fond + žiadosť
kompetentnému archívu/matrikačnému úradu s dôkazom príbuzenského vzťahu.

## 3. Poľovnícke a poľnohospodárske migrácie (Slovensko ↔ Česko, 1945–55)

- **Jáchymov (St. Joachimsthal):** po odsťahovaní Nemcov 1945–46 masový
  nábor civilistov z vysoko nezamestnaných lesníckych a banských regiónov
  (vrátane Horehronia) do uránových bane *Jáchymovské doly, n. p.*
  (od nov. 1945; hromadná politická nútená práca až od 1948/49).
- **Zdroje:** matričný úrad Ostrov/Jáchymov (doslovné výpisy, adresy,
  zamestnávateľ), archív DIAMO, s. p. (Stráž pod Ralskem / Příbram —
  osobné a mzdové spisy, banské pridelenia), Porta fontium
  (MNV/ONV Jáchymov a Karlovy Vary — ohlašovne, pridelenie bytov),
  Kramerius / Digitálna knižnica (dobová tlač), Paměť národa (svedectvá),
  archív MNV príslušnej slovenskej obce (stavebné povolenia po návrate).
  Detail: `sources-and-legal-limits.md` §4.

## 4. Poľsko, Ukrajina, Litva, Bielorusko, karpatské pohraničie

- Geneteka (`geneteka.genealodzy.pl`) — hľadaj dvojicou priezvisk,
  možnosť 15 km okolitých farností; odkazy ďalej do
  `szukajwarchiwach.gov.pl`.
- Hľadaj aj v maďarčine/nemčine: katolícke aj gréckokatolícke matriky,
  rôzne pravopisné varianty.

## 5. Európske API a digitálne knižnice

- **Wikidata:** Action API (`wbsearchentities`/`wbgetentities`);
  SPARQL timeout 60 s → prepni na sekvenčné API volania a cacheuj Q-ID.
- **Europeana:** `https://api.europeana.eu/` (Search, Record, IIIF) —
  kľúč len z premennej prostredia `EUROPEANA_API_KEY`, nikdy do repo.
- **ONB (Rakúska národná knižnica):** `https://api.onb.ac.at/` —
  IIIF Presentation v3, Content Search v2, OCR/ALTO endpointy.
- **OAI-PMH 2.0:** `Identify`, `ListSets`, `ListRecords`
  (`metadataPrefix=oai_dc` alebo `edm`) pre zber metadát z inštitúcií.
- **Kramerius** (Česko), **DIKDA** (SNK), **Slovakiana** — digitálne
  knižnice; pri výpadku DIKDA pivotuj na Europeana/ONB/Slovakiana.

## 6. Tábory, nútená práca, DP a poľovníctvo (1939–1950)

- **Arolsen Archives** (`collections.arolsen-archives.org`) — zapni
  `Synonyms`, zaznamenávaj `Doc-ID` každého nálezu.

## 7. Severovýchodné Taliansko (Veneto, Friuli-Venezia Giulia)

Plný postup, archívy a IIIF prístup: `italian-genealogy-sources.md`.
Kľúč: otvorené digitálne záznamy až od 1806 (*Stato Civile Napoleonico*);
predtým len inventáre farností (BeWeB, SIUSA) a Leva databázy
(Friuli in Prin, Ufficio di Leva di Venezia).

## 8. Výstup

Oddel **overené primárne záznamy** od neoverených OCR/HTR a dobrovoľných
indexov. Zaznamenať obdobia blokované právnymi limitmi a presné URL /
kontakty archívu na ďalší krok.
