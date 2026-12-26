# slovak-genealogy-skill

Univerzálny skill pre slovenskú (a historicky uhorskú) genealógiu —
matriky, súpisy a urbáre, štátne archívy, FamilySearch / Hungaricana /
DIKDA / Slovakiana, vojenský výskum, SNP, paleografia a HTR prepis
rukopisov. Regionálne neutrálny: Horehronie a Gemer sú len jedným
z príkladov v referenciách.

## Čo tu NIE JE (zámerne)

Žiadne osobné ani rodinné dáta: žiadne profily osôb, žiadne matričné
karty, žiadne JSON výťažky, žiadne skeny, žiadne zoznamy cieľových
priezvisk ani rodinné hypotézy. Príklady sú fiktívne (Novák, Kováč).
Pozri [`PRIVACY.md`](PRIVACY.md).

## Inštalácia

OpenCode / agenti s podporou skillov:

```bash
git clone https://github.com/lmolent/slovak-genealogy-skill.git
cp -r slovak-genealogy-skill/skills/slovak-genealogy ~/.config/opencode/skills/
# alebo do projektu: .agents/skills/slovak-genealogy
```

Iní agenti (Claude Code, Cursor, …): skopíruj priečinok
`skills/slovak-genealogy/` do svojho skills adresára, prípadne vlož
`SKILL.md` do kontextu a nechaj agenta čítať `references/` podľa potreby.

## Obsah

- `skills/slovak-genealogy/SKILL.md` — rozhodovací workflow
- `skills/slovak-genealogy/references/` — 22 referencií (archívy, súpisy,
  databázy, paleografia, HTR, SNP, právne limity, migrácia, sídelný vývoj,
  digitálne zdroje/IIIF, …)
- `skills/slovak-genealogy/templates/` — karta dokumentu, profil osoby,
  JSON výťažok, SNP šablóna (všetko s fiktívnymi príkladmi)
- `scripts/` — 13 deterministických skriptov (optimalizácia skenov,
  Pass-2 tie-breaker, Hungaricana/DIKDA/Slovakiana/FamilySearch
  downloady, OCR monografií, generátor výskumného plánu,
  kontrola súkromia)
- `scripts/check_no_personal_data.py` — kontrola pred pushom (heslá,
  tokeny, e-maily, domáce cesty, …)

## Príklady použitia

Všetky príklady sú **fiktívne** (Novák, Kováč). Stačí agentovi dať
prompt ako nižšie a nechá si čítať príslušné `references/` a volať
`scripts/` — skill sám neukladá žiadne rodinné dáta.

### 1. Audit už existujúcich dát — „čo mi ešte chýba?“

> „Mám vo vlastnom archíve karty, JSON výťažky a skeny pre rodinu
> Novákov (cca 1850–1950). Prejdite ich a povedzte mi, čo mi chýba:
> duplicity, neoverené prepisy, osoby bez zdroja a zdroje, ktoré
> som ešte neskontroloval. Nechcem nové fakty, len inventár a medzery.“

Agent podľa `references/exporty-a-organizacia.md` a `SKILL.md`:
zostaví inventár podľa osoby / obdobia / typu zdroja, skontroluje,
či každé tvrdenie má citáciu `Zdroj:`, či sú prepisy označené
`[nečitateľné]` / `[slovo?]` overené Pass-2, a porovná pokrytie
s rozhodovacím stromom (matriky → súpisy → sčítania → vojenské →
SNP). Výstupom je tabuľka medzier, nie nový rodokmeň.

### 2. Overenie, či je výskum jednej osoby vyčerpaný

> „Mám krstný list Ján Novák (1892, farnosť X). Je výskum
> vyčerpaný, alebo ešte zostáva nepreverené? Urob audit podľa
> všetkých úrovní, nie len jedného vyhľadávania.“

Agent prechádza úrovne a každú explicitne zaznamenať ako
*skontrolované / negatívne / blokované právnym limitom*:

| Úroveň | Skontrolovať | Referencia |
|---|---|---|
| Matriky | narodenie, sobáš, úmrtie + susedné farnosti, obe vierovyznania | `matriky-a-archivy.md`, `databazy-online.md` |
| Sčítania | 1869 (FS), 1930 / 1940 (Slovakiana, scitacieharky.sk) | `supisy-urbare-scitania.md` |
| Súpisy / urbáre | ak siahaš pred 1869, príp. pred začiatok matriky | `supisy-urbare-scitania.md`, `hungaricana-urbaria.md` |
| Vojenské / SNP | kmeňový list podľa ročníka; SNP/Arolsen len ak vek a rok pasujú | `vojensky-vyskum.md`, `snp-online-vyskum.md` |
| Cintoríny, oral history | virtuálny cintorín, svedectvá | `databazy-online.md`, `pramene-a-metodika.md` |

**Kritérium „vyčerpané“:** každá úroveň má dátum kontroly,
použité pravopisné varianty a výsledok. 0 hitov v jednom
vyhľadávaní nestačí — Hungaricana full-text indexuje len
metadáta a FamilySearch „Image not Available“ znamená
pravdepodobne limit 100 rokov, nie absenciu záznamu.

### 3. Jeden cieľ do maxima — nájsť sobáš otca pred r. 1895

> „Cieľ: sobáš otca Jána Nováka (nar. 1892). Vyčerpaj maximum:
> v akých farnostiach, v akých variantách mena a v akých
> ďalších zdrojoch to hľadať, ak matrika farnosti X zlyhá?“

Postup agenta: `python3 scripts/generate_research_plan.py --surname "Novák" --place "<obec>" --year 1892`
→ ortografické varianty (Novák / Novak / Nováková) → Wikidata
pre historické názvy obce a župy (`migracia-a-zahranicie.md`)
→ matriky farnosti X, potom susedných farností a druhého
vierovyznania → kmotri a svedkovia z krstného listu ako
vedúci k otcovmu sobášu → ak je farnosť mladšia než 1895,
urbáre/súpisy v `HU MNL OL E 156-a`. Každý neúspešný krok
zaznamenať, aby sa nerobil dvakrát.

### 4. Analýza skenov, ktoré už máš doma

> „Mám stiahnuté skeny matrík (5 strán). Prepis ich podľa
> paleografie, označ neistotu, over neisté riadky Pass-2 a
> daj mi karty + JSON podľa šablón. Nechcem, aby si mená hádal.“

Agent: `scripts/optimize_scan.py` → `references/paleografia.md`
(identifikácia písma, Scribe Calibration kontrolným slovom
na tej istej strane) → `references/htr-prepis.md` (doslovný
pravopis, `[nečitateľné]`) → `scripts/htr_tiebreak_crops.py`
pre riadky s `confidence < 4`, `?` alebo `[nečitateľné]`
→ výstupy podľa `templates/`. Skeny sa čítajú stránku po
stránke; bledý atrament sa zvýrazňuje (červený kanál), nie
sa „dohaduje“.

### 5. Poľovnícka migrácia 1945–55 (napr. Jáchymov)

> „Rodina Novákov sa podľa rodinnej tradície presťahovala
> po r. 1945 do Jáchymova. Aké verejné zdroje to môžu potvrdiť
> alebo vyvrátiť?“

Agent podľa `references/sources-and-legal-limits.md` §4 a
`migracia-a-zahranicie.md` §3: matričný úrad Ostrov/Jáchymov,
archív DIAMO, s. p., Porta fontium (MNV/ONV Jáchymov),
Kramerius (dobová tlač), Paměť národa (svedectvá), MNV
rodnej obce (stavebné povolenia po návrate). Rodinná tradícia
sa berie ako hypotéza, nie ako dôkaz.

## Bezpečnosť

Pozri [`SECURITY.md`](SECURITY.md): cookies/JWT sú bearer
poverenia (len lokálne, `chmod 600`, nikdy do gitu), skripty
neobsahujú heslá ani API kľúče a pred pushom sa spúšťa
`scripts/check_no_personal_data.py`.

## Pred pushom

```bash
python3 scripts/check_no_personal_data.py
python3 -m py_compile scripts/*.py
```

## Licencia

MIT. Obsah referencií je metodická syntéza verejných zdrojov
(geni.sk, archívne katalógy, legislatíva) — overuj vždy v primárnom zdroji.
Nie je to právna rada ani náhrada za konzultáciu s archívom.
