---
name: slovak-genealogy
description: >-
  Univerzálny slovenský genealógický workflow (matriky, súpisy a urbáre,
  štátne archívy, FamilySearch/Hungaricana/DIKDA/Slovakiana, vojenský výskum,
  SNP a poľovnícky/migrácia výskum, paleografia a HTR prepis rukopisov v
  latinčine, maďarčine, nemčine a cyrilike). Použiť pri hľadaní predkov na
  Slovensku alebo v historickom Uhorsku — bez ohľadu na región; Horehronie
  a Gemer sú len jedným z príkladov v referenciách, nie špecializáciou.
license: MIT
metadata:
  version: "1.0.0"
  region: slovakia-hungary
  language: sk
---

# Slovak Genealogy — univerzálny workflow

Tento skill spája **kde hľadať** (archívy, databázy, právne limity) s **ako čítať**
(paleografia, HTR pravidlá, Pass-2 overenie). Je regionálne neutrálny:
postup je rovnaký pre Šumiac aj pre Košice — líši sa len obec, farnosť a fond.

> **Súkromie predovšetkým.** Skill obsahuje len verejné metodické poznatky,
> zoznamy archívov a historické fakty. Nikdy sem neukladaj rodinné dáta,
> osobné údaje žijúcich osôb, heslá, cookies ani zoznamy cieľových
> priezvisk konkrétnej rodiny. Pozri `PRIVACY.md` v koreni repozitára.
> Príklady v tomto skilli sú fiktívne (Novák, Kováč).

## Referencie — čítaj podľa potreby, nie všetky naraz

| Súbor | Obsah | Kedy |
|---|---|---|
| `references/matriky-a-archivy.md` | dejiny matrík, kam patria (fara / štátny archív / matričný úrad), archívy a pobočky, poplatky | výber miesta uloženia |
| `references/supisy-urbare-scitania.md` | súpisy 1715/1720, Tereziánsky urbár, regnikolárny 1828, 1857, 1869, čs. sčítania, miery | pred rokom 1869, majetok, poddanstvo |
| `references/databazy-online.md` | FamilySearch, Hungaricana, Arcanum, matriky.genedict.net, scitacieharky.sk, Slovakiana, DIKDA | online fáza |
| `references/terminologia-a-prepisy.md` | rubriky matrík, sviatostné termíny, povolania, dejiny priezvisk | čítanie a prepis |
| `references/vojensky-vyskum.md` | kmeňové listy podľa ročníka, branná povinnosť, databázy padlých | vojaci |
| `references/pramene-a-metodika.md` | keď matriky zlyhávajú, citovanie, 5 najčastejších chýb, interview | rozšírený výskum |
| `references/geni-sk-clanky-index.md` | index 445 článkov encyklopédie geni.sk (len názvy + URL) | dohľadanie primárneho zdroja |
| `references/paleografia.md` | **kaligrafia:** Kurrent, latinská kurzíva, maďarská notárska, cyrilica; Scribe Calibration, konfuzibilné dvojice, anti-error pravidlá | KAŽDÝ prepis rukopisu |
| `references/htr-prepis.md` | doslovnosť, značenie neistoty, HITS pravidlo, vylepšenie bledého atramentu, crop-space pravidlo | KAŽDÝ prepis + Pass-2 |
| `references/snp-online-vyskum.md` + `online-databazy.md`, `kontext-jednotky-snp.md` | SNP 1944–45: verejné registre, taktické skupiny, brigády | účastníci SNP / odboj |
| `references/sources-and-legal-limits.md` | právne limity (100 rokov), jurisdikcia archívov, Horehronie/Gemer, poľovnícka migrácia a Jáchymov (1945–55) | právne limity, regióny, migrácia |
| `references/slovak-kinship-terminology.md` | slovenská príbuzenská terminológia | rodokmeň, vzťahy |
| `references/migracia-a-zahranicie.md` | koncentrický postup miestne → Uhorsko → Európa; právne limity SK/ČR/HU/IT; Wikidata, Europeana, ONB, OAI-PMH, Geneteka, Arolsen | neznámy pôvod, cezhraničná migrácia |
| `references/italian-genealogy-sources.md` | Veneto / Friuli-Venezia Giulia: Portale Antenati, Friuli in Prin, Leva, BeWeB, SIUSA | taliansky pôvod |
| `references/hungaricana-urbaria.md` | fond HU MNL OL E 156-a vs. Tereziánsky urbár; menné súpisy pred začiatkom matrík | pred rokom začiatku matriky |
| `references/familysearch.md` | session/cookies, DAS APID-first, deep-zoom download, katalógové vyhľadávanie | FamilySearch |
| `references/digitalne-zdroje-iiif.md` | ako sa dostať k full-res dátam: Hungaricana tile servis (AES), DIKDA Keycloak JWT, Slovakiana anonymný IIIF (placeholdery), Kramerius OCR, FS rebrík prístupov, HDR pás | downloady z digitálnych knižníc |
| `references/sidelny-vyvoj.md` + `data-zdroje-geo.md` | retrogresívna rekonštrukcia obce: ZBGIS, ESKN, DMR 5.0, HOFM, III. vojenské mapovanie, kataster 1:2880 | pôvod jadra obce, kostol, cintoríny |
| `references/exporty-a-organizacia.md` | priečinky, cp-pred-rm, pomenovanie, JSON (12 kľúčov), export do Gramps | organizácia vlastného archívu |

## Skripty (v koreni repozitára, `scripts/`)

| Skript | Účel |
|---|---|
| `optimize_scan.py` | lokálna optimalizácia skenu (Lab-CLAHE + deskew, voliteľné tiles) pred HTR — bez LLM/API |
| `htr_tiebreak_crops.py` | deterministický Pass-2: crop neisté riadky (`confidence < 4`, `?`, `[nečitateľné]`). **Bez natvrdo zapísaných priezvisk** — cieľové priezviská len cez `--hit-re` od volajúceho |
| `verify_downloads.py` | integrita / anti-stuck kontrola stiahnutých skenov |
| `hungaricana_download.py` | full-res stránky z Hungaricana (ArcGIS tile servis) |
| `dikda_iiif_download.py` | IIIF download z DIKDA/SNK (Keycloak JWT, nie cookies) |
| `slovakiana_iiif_download.py` | anonymný IIIF download zo Slovakiana (manifest, placeholdery < 5 KB = blank) |
| `hdr_stitch.py` | hlavičkový pás (L11) sčítacieho hárka → jeden obrázok na HTR |
| `ocr_monograph.py` | OCR vytlačenej monografie/kroniky (pdftoppm → tesseract `slk`) |
| `fetch_deepzoom.py`, `fs_das_apids.py`, `fs_cookie_download.py` | FamilySearch deep-zoom: APID → full-res JPEG. Cookies len z lokálne exportovanej session, nikdy heslá |
| `generate_research_plan.py` | ortografické varianty priezviska + URL/API ciele pre výskum |

## Postup

1. **Zber a vierovyznanie.** Najstarší papierovo doložiteľný predok + obec +
   vierovyznanie rozhodujú o farnosti a archíve (`matriky-a-archivy.md`).
2. **Online najprv.** FamilySearch / Hungaricana / matriky.genedict.net
   (`databazy-online.md`). Pozor na limit 100 rokov — ak film obsahuje aj
   mladšie dáta, celá kolekcia môže byť offline.
3. **Matriky podľa roku:** do 1895 cirkevné → Štátny archív; 1896–1906 →
   pobočka Štátneho archívu; od 1907 → matričný úrad (nie archív).
4. **Pred 1869:** súpisy 1715/1720, Tereziánsky urbár, regnikolárny 1828,
   1857, 1869 (`supisy-urbare-scitania.md`).
5. **Prepis — kaligrafia je povinná fáza, nie dodatok:**
   1. `optimize_scan.py` → preprocessovaný obrázok + `lines.json`.
   2. `paleografia.md` §1: najprv identifikuj písmo (3-sekundové rozhodnutie).
   3. `paleografia.md` §2: Scribe Calibration — kontrolné slovo rovnakého
      písmena na tej istej strane pred čítaním cieľového slova.
   4. `htr-prepis.md`: doslovný pravopis, `[nečitateľné]` / `[slovo?]`,
      nikdy nehádaj priezvisko.
   5. Pass-2: `htr_tiebreak_crops.py --only-near-hits` (analóg), crop-y
      overiť druhým prečítaním; tie-breaker rozhoduje až kontrolné písmeno,
      nie kontext.
6. **Výstup:** karta podľa `templates/dokument-karta.md`, profil podľa
   `templates/profil-osoby.md`, strojový výťažok podľa `templates/vytazok.json`
   (12 povinných kľúčov). Každé tvrdenie so zdrojom. `story-hook` len pre
   živé, zdokumentované detaily (ceny, mzdy, migrácie, spory) — nikdy pre
   domnienky.
7. **Kvalita:** cituj každý údaj, overuj domnienky, drž sa 5 pravidiel v
   `pramene-a-metodika.md`. Žijúce osoby a záznamy mladšie ako 100 rokov:
   nepublikuj, začierňuj, zdieľaj len s oprávnenou osobou.

## Tvrdé pravidlá

- **Nulová halucinácia:** nečitateľné = `[nečitateľné]`, neisté = `[slovo?]`.
- **Nespaď do rodinných predpokladov:** žiadne vonkajšie znalosti o konkrétnej
  rodine/dedine, ak to nie je vidieť na aktuálnom výreze.
- **Izolácia línií:** ak výskum vedie k dvom rodinám, spájaj ich len
  doloženým sobášom/rodič-dieťa väzbou a vždy to explicitne označ.
- **Žiadne tajomstvá v repu:** heslá, cookies, tokeny, API kľúče len z
  premenných prostredia / lokálnych súborov mimo git. Pred pushom spusti
  `scripts/check_no_personal_data.py`.
