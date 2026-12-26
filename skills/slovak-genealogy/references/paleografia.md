---
name: paleography-central-europe
description: >-
  Multi-script paleographical guide and decision matrix for historical Central European
  records (17th–20th century). Covers German Kurrent, Humanist/Baroque Latin Cursive,
  Hungarian Notarial Cursive, and Cyrillic/Church Slavonic (Greek Catholic). Optimized
  for local vision models with Scribe Calibration Protocols, diagnostic feature trees,
  and confusable character tables.
---

# Paleography Central Europe — Multi-Script Recognition Guide

A compact, table-driven paleographical handbook designed for vision models and human researchers transcribing and verifying Central European records (Kingdom of Hungary, Slovakia, Czech lands, Austria, Germany; 1650–1920).

---

## 1. Fast Script Identification Gate (3-Second Decision Tree)

Before transcribing any word, observe 2 universal diagnostic markers in the body text:

```
[Look at lowercase 'e' and 'h' across the page]
   │
   ├─► Lowercase 'e' consists of 2 parallel vertical strokes (looks like 'n')
   │   AND lowercase 'h' has loops BOTH above and below the baseline:
   │   └──► SCRIPT = GERMAN KURRENT (Kurrentschrift)
   │
   ├─► Lowercase 'e' is a rounded loop (standard cursive 'e')
   │   AND text is predominantly in Latin with standard ligatures:
   │   └──► SCRIPT = HUMANIST / BAROQUE LATIN CURSIVE
   │
   ├─► Latin ecclesiastical formula words (Baptisatus, Susceptores) are in Latin cursive,
   │   BUT surnames/notes switch to angular, 2-stroke 'e' or Kurrent majuscules:
   │   └──► SCRIPT = MIXED SCRIPT (Mischschrift)
   │
   └─► Observable Cyrillic majuscules/minuscules (Д, Ж, Ш, Ѣ, titlo marks):
       └──► SCRIPT = OLD CHURCH SLAVONIC / CYRILLIC (Greek Catholic / Orthodox)
```

---

## 2. Scribe Calibration Protocol (Mandatory Step)

Never evaluate an ambiguous surname in isolation. First, extract the scribe's baseline alphabet from **uncontroversial control words** on the exact same page or double-spread:

| Target Letter to Calibrate | Control Words to Locate on Same Page | What to Observe |
| :--- | :--- | :--- |
| **`M`** | *Maria, Matthias, Michael, Martius, Maius* | Count downstrokes: true 'M' consistently exhibits **3 vertical strokes/minims**. |
| **`V` / `W`** | *Valentinus, Viduus, Virgo, Velky, Walent* | Observe initial flourish: 2 strokes meeting at a base point (often with a decorative top loop). |
| **`G` vs. `J` / `I`** | *Georgius* vs. *Joannes, Januarius* | *Georgius* has an enclosed top loop with a descending tail; *Joannes* has a single tall vertical shaft. |
| **`B` vs. `P`** | *Baptisatus, Bánk* vs. *Parentibus, Peter* | *B* has an enclosed double-lobe; *P* has an open descender. |
| **`S`** | *Susceptores, Stephanus, September* | In Latin cursive, tall looping ascender; in Kurrent, sharp vertical downstroke with leftward tick. |

---

## 3. Diagnostic Modules by Script

### Module A: German Kurrent (Kurrentschrift)
*Dominant in Lutheran registers, Spiš/Zips, German urban enclaves, and Austrian civil/military administration.*

| Ambiguous Glyphs | Actual Kurrent Letter | Frequent False Reading | Diagnostic Key |
| :--- | :--- | :--- | :--- |
| **`w` (majuscule/minuscule)** | **`W` / `w`** | `M` / `m` | Starts with a high loop, followed by 2 downward cups. Looks like Latin *m* or *nn*, but connects from the right. |
| **`e` (minuscule)** | **`e`** | `n` | Two parallel vertical strokes close together. If wider apart, it is `n`. |
| **`u` (minuscule)** | **`u`** | `n` | Always carries a small curved cup or horizontal titlo mark (`˘` or `¯`) above it. |
| **`h` (minuscule)** | **`h`** | `l` or `b` | Long loop extending above the x-height AND a descending loop below the baseline. |
| **`c` vs `i`** | **`c`** | `i` or `e` | Small downstroke without a dot. If dotted, it is `i`. |
| **`s` (long) vs `f`** | **`ſ` (long s)** | `f` | Long 's' extends below baseline without crossbar. 'f' has a distinct right-side crossbar. |

### Module B: Baroque & Humanist Latin Cursive
*Dominant in Roman Catholic and Lutheran Latin church registers (17th–18th c.).*

| Ambiguous Glyphs | Actual Letter | Frequent False Reading | Diagnostic Key |
| :--- | :--- | :--- | :--- |
| **`V` / `W` with flourish** | **`V` or `W`** | `M` (napr. *Valent*, *Novák* vs. *Walent*) | Leftward entry flourish is purely ornamental. Trace the main ductus: only **2 converging stems**. |
| **`M`** | **`M`** | `N` or `W` | Must possess **3 distinct downward legs** or rounded humps. |
| **`-ensis` / `-iensis`** | **Toponym tag** | Surname / Origin | Terminal word ending in *-ensis* indicates local chapel/parish jurisdiction (e.g., *Bankiensis*, *Petriensis*). |
| **`ux.` / `uxor`** | **Abbreviation** | Surname component | Means "wife of" (*uxor*). Scribe often writes `ux. Mart. [Surname]` = "wife of Martin [Surname]". |
| **`f. d.`** | **Abbreviation** | Given name initial | *Filius defuncti* = "son of the deceased [father]". |

### Module C: Hungarian Notarial Cursive (18th–19th Century)
*Dominant in county censuses (dica), urbaria, and 19th-century church books.*

| Orthographic Cluster | Historical Meaning | Modern Equivalent | Paleographical Trap |
| :--- | :--- | :--- | :--- |
| **`ts`, `cz`, `tz`** | Affricate /t͡ʃ/ or /t͡s/ | **č** or **c** | Do not read *ts* as *is* or *ls*. |
| **`sz`** | Sibilant /s/ | **s** | Scribe writes *sz* where modern Slovak has *s*. |
| **`s`** | Postalveolar /ʃ/ | **š** | Single *s* in Hungarian context is pronounced and modernised as *š*. |
| **`gy`, `dy`** | Palatal /ɟ/ | **ď** | Frequently written with a long sweeping descender. |
| **`-ov`, `-ova` in Latin** | Slavic genitive/possessive | Patronymic suffix | Scribes Latinise Slavic names: *Novákov* = "[from the house of] Novák". Do not read *-ov* as *-nt*. |

### Module D: Old Church Slavonic & Cyrillic (Greek Catholic)
*Present in Greek Catholic registers (e.g., Šumiac, Telgárt, Zemplín, Šariš) prior to Latinisation/Magyarisation.*

| Cyrillic Glyph | Name | Sound | Transliteration Trap |
| :--- | :--- | :--- | :--- |
| **`В`** | Vede | /v/ | Looks like Latin 'B', represents sound 'V'. |
| **`Н`** | Nash | /n/ | Looks like Latin 'H', represents sound 'N'. |
| **`Р`** | Rtsi | /r/ | Looks like Latin 'P', represents sound 'R'. |
| **`С`** | Slovo | /s/ | Looks like Latin 'C', represents sound 'S'. |
| **`Ѣ` / `ѣ`** | Yat | /e/ or /ie/ | Frequently denotes patronymic or locative case. |
| **Titlo (` ҃ `)** | Abbreviation marker | Compressed word | Word is contracted (e.g., Бца = Богородица, Снъ = Сынъ). |

---

## 4. Universal Confusable Pairs Matrix (Quick Lookup)

When evaluating an uncertain line crop, run this 5-point verification checklist:

1. **Initial Letter Test:**
   * Does the target surname start with `M`? $\to$ Verify 3 vertical minims against a control `Maria` or `Matthias`. If 2 minims converging, it is `V`, `W`, or `U`.
2. **Medial Grapheme Test:**
   * Does the candidate contain foreign clusters (`-cz-`, `-sz-`, `-k-`) absent from the target? If yes $\to$ REJECT (`UNRELATED_SURNAME`).
3. **Consonant Continuity Test:**
   * An initial consonant never mutates randomly (e.g., `Walent` $\neq$ `Novák`, `Desjov` $\neq$ `Novák`).
4. **Locality Integrity Test:**
   * Suffix *-ensis* preceded by a known local village stem (e.g., *Bank-*, *Petr-*, *Legend-*) is a parish jurisdiction tag, NEVER an ancestral migration marker.
5. **No Blind Completion:**
   * If letters are partially degraded or faint, record `?` or `[illegible]`. Never let context fill in missing letters.

---

## 5. Vision Model Output Schema (Chain-of-Thought Hook)

When this skill is invoked by a verification pass or a local vision model, the model must output the analysis in this structured JSON format:

```json
{
  "crop_id": "page_01_row2",
  "script_identified": "German Kurrent | Latin Cursive | Hungarian Notarial | Cyrillic | Mixed",
  "calibration_anchor_used": "Maria (row 5) confirms 3-stroke M vs Valentini (row 2) 2-stroke V",
  "initial_letter_type": "M (3 strokes) | V/W (2 strokes) | Other",
  "verbatim_transcription": "Georg. Valentini",
  "verdict": "CONFIRMED_TARGET | CANDIDATE_VARIANT | UNRELATED_SURNAME | ILLEGIBLE",
  "confidence": 5,
  "justification": "Initial letter has 2 converging strokes matching V in Valentinus, not 3 downstrokes of M in Maria."
}
```

---

## 6. Pravidlá proti chybám pri čítaní matriky (Anti-Error Rules)

*Tieto pravidlá platia pre KAŽDÉ vision/HTR prečítanie matričného riadku. Cieľ: zabrániť konfabulácii priezvisk a mien z bledého inku — najčastejšia príčina falošných hitov.*

### 1. Nikdy nehádaj mená ani priezviská
- Ak je písmeno alebo slovo rozmazané, preškrtnuté, orezané alebo má nejasný ťah, zapíš ho ako `[?]` alebo pri neistom tvare uveď `[možný_tvar?]`.
- Nikdy nedopĺňaj chýbajúce písmená len preto, aby ti vyšlo známe meno alebo priezvisko.

### 2. Rozlišuj krstné meno dieťaťa, priezvisko a mená rodičov
- Riadok má zvyčajne poradie: `[Deň] [Krstné meno dieťaťa] [Priezvisko] [Otec] a [Matka] [Poznámka/Status] [Obec/Skratka]`.
- Nezamieňaj krstné meno dieťaťa s priezviskom a nepresúvaj slová medzi stĺpcami alebo susednými riadkami.

### 3. Pozor na zradné ťahy v rukopise
- Veľké začiatočné písmená (`G`, `L`, `J`, `K`, `H`, `S`) môžu mať podobný oblúk alebo slučku. **Porovnaj ťah s inými slovami v tom istom stĺpci, nie naspamäť** (pozri §2 Scribe Calibration — kontrolné slovo rovnakého písmena na tej istej strane).
- Rozlišuj mená ako `Gašper` od priezvisk podobného tvaru (napr. `Gaško`, `Kriz`) — ak si nie si istý, neoznačuj to ako Gašper.
- Čítaj celé slovo od začiatku po koniec; ak je priezvisko v zdrobnenom alebo odvodenom tvare (napr. `-ko`), zapíš ho presne tak, ako je napísané.

### 4. Kontroluj koniec riadku (skratky obcí a poznámky)
- Na konci riadku býva skratka obce alebo poznámka (napr. `m. g.`, `Mal.`, `M.`, `Byst.`, `Osz.`).
- Nezamieňaj podobné skratky (napr. `Mal.` vs. `Sum.`) — ak koncové písmená nie sú jasne čitateľné, označ ich ako `[?]`.

### 5. Drž sa len toho, čo je v obraze
- Nepoužívaj vonkajšie znalosti o konkrétnej rodine, dedine ani predchádzajúcich stránkach, ak to nie je priamo viditeľné na aktuálnom výreze.
- Ak riadok nie je celý v obraze (napr. je odrezaný na okraji), uveď len čitateľnú časť a chýbajúcu časť označ ako `[odrezané?]`.

### 6. Pri každej položke uveď mieru istoty (`high` / `medium` / `low`)
- `high`: všetky hlavné znaky sú jasne čitateľné.
- `medium`: niektorý znak alebo skratka je mierne nejasná.
- `low`: silný šum, rozmazanie alebo neistota — pri `low` nikdy netvrď meno s istotou.

### Príklad z praxe (fiktívny, ilustračný)
Riadok „20. Ondr. **?** Jura a Dor. m. g. M." — dva modely prečítali druhý token ako priezvisko začínajúce na `G` (conf 3). Počiatočný ťah tohto tokenu má však **iný tvar než kontrolné „G"** v slove `Gasko` o pár riadkov vyššie na tej istej strane (rovnaký pisár). Po aplikácii pravidla #3 (porovnanie ťahu s kontrolným slovom v tom istom stĺpci) sa priezvisko prečítalo ako `Kriz?` — nie `G…`. **Ponaučenie:** letter-level analýza sama osebe nedokáže chytiť misread priezviska; kľúčové je porovnať počiatočný ťah s kontrolným písmenom rovnakého tvaru na tej istej strane (pravidlo #3 + §2).
