---
name: htr-prepis
description: >-
  Doménové pravidlá slepého prepisu rukopisu zo skenov matrík, listov a korešpondencie
  (slovenčina, maďarčina, latinčina, nemčina): doslovný pravopis, značenie neistoty,
  vylepšenie vyblednutého modrého atramentu a otočených poznámok, slovenská / americko-slovenská
  slová, majetkové termíny a pravidlo HITS pre cieľové priezviská. Použiť pri prepise
  cez HTR/prepis alebo pri kontrole HTR výstupu.
---

# HTR — doménové pravidlá prepisu

Technický postup (`scripts/optimize_scan.py`, presné JSON kľúče, dávky) je v hlavnom `SKILL.md`; tu sú len pravidlá čítania a interpretácie.

## 1. Doslovnosť a neistota

- Prepíš presne to, čo je vidieť na atramente: historický pravopis, ligatúry a skratky.
  Nikdy neopravuj gramatiku ani nemodernizuj slová.
- Jedno nečitateľné písmeno → `?`; celé nečitateľné slovo → `[nečitateľné]`;
  neisté slovo → `[slovo?]`. Nehádaj hodnotu, ktorú nie je vidieť.
- BBox riadky s `confidence < 4` alebo s týmito značkami patria do `LOW_CONF_LINES`.

## 2. Pravidlo HITS

- Cieľové priezviská vždy prichádzajú od volajúceho v zadaní úlohy; natvrdo ich v
  skillu ani v agente neudržiavame.
- Za hit sa počíta aj výskyt ako krstný rodič, svedok, sused, kontakt alebo marginálna
  poznámka – nielen hlavná osoba záznamu. Zapíš ho v plnom znení riadku.
- **HITS = LEN cieľové priezviská z zadania (vrátane zdokumentovaných variantov). Nikdy nepridávaj lokálne časté priezviská ani miestne značky.** Overené 2026-11-25: `Halgas/Organ/Zenka` nie sú targety; `[Gas]`, `[Lupos]`, `[Praga]`, `[Mashora]`, `[Lachota]` sú **miestne značky** (lokality), nie priezviská; `Maskova`/`maskory`/`maskor`/`Maskobiens` = miesto **Mašková**, nie priezvisko. Celý riadok prepíš doslovne, decision o hite nechá volajúci agent.
- **Prepíš VŠETKY viditeľné riadky, nie len targety + vzorku.** Vzorkovanie stráca targety písané bledým atramentom alebo pod neznámym variantom. `lines.json` nikdy nevracaj prázdny — nečitateľný riadok zapíš s `[nečitateľné]` a `confidence: 1-2`.
- **Grounduj aj `Testes:` a pokračovacie riadky:** svedkovia, `nata`, `*ensis`, vek a bydlisko musia mať vlastný bbox v `lines.json`. Pred vrátením skontroluj, či počet riadkov `.txt` == počet položiek `lines.json`.
- **Bledý atrament ≠ stratený film:** ak stránka má veľa `[slovo?]` pri 0 hitoch, označ ju ako rizikovú a pošli priame crop-y do Pass-2 overenia. Nestačí grep na HTR výstup — verifier číta priamo z atramentu.
- Zachovaj historické varianty priezvisk tak, ako sú na stránke; normalizáciu rieši
  až volajúci agent pri tvorbe karty.

## 3. Vylepšenie skenu

- Vyblednutý modrý atrament na výreze: extrahuj červený kanál
  (`r, g, b = img.split(); ImageOps.autocontrast(r, cutoff=2)`).
- Otočené ceruzkové poznámky: otoč o 90°/270° a zvýrazni kontrast.
- Few-shot referencia od volajúceho (od volajúceho dodaná referencia pisára `<fond>/`) sa číta
  prvá a počíta sa do limitu obrázkov dávky.

## 4. Slovník a kontext (Slovensko / americkí Slováci)

- Expectuj tvary ako `atresa`, `mufovat`, `Est Chicago`, `<obec> p.p. <poštová stanica>`,
  `kapustnica`, `čiastka`, `plác`, `lachter`.
- Rozlišuj adresu v rámčeku od záverečného podpisu (`maj sa dobre [Name]`).
- V hlavičke prepisu označ majetkové a dedičské termíny (prevody, podiely, dlhy).

## 5. Crop-first dôkazy

- **Crop-space rule:** manuálne crop-y sa NEREŽUjú z `tile_XX.jpg` podľa plochých bbox z `lines.json` — `tile` label a bbox space nemusia sedieť (crop z nesprávneho tile = čierna snímka). Správny základ = full-space preprocessovaný obrázok stránky + cross-check s metadata `tile`/`tile_image`; pri pochybnosti použiť `scripts/htr_tiebreak_crops.py` s explicitným `--image` alebo tiles regenerovať v tom istom behu, čo `lines.json`.
- Presný postup výrezu a popis `> **Dôkaz č. X:** …` si definuj vo svojom workflowe; skill ho neduplikuje;
pri tvorbe výrezu vždy over čitateľnosť a žiadne citlivé údaje osôb mladších ako 100 rokov.
