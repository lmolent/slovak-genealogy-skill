# Organizácia výskumu a výstupy (všeobecný vzor)

Vzor pre vlastný archív bádateľa — názvy priečinkov si
prispôsobte, ale dodržte postup. Tento skill sám žiadne
rodinné dáta neukladá.

## 1. Priečinky

```
00_inbox_scans/        surové skeny čakajúce na spracovanie
01_processed_media/    roztriedené skeny (YYYY-MM-DD_typ_Meno_Priezvisko)
02_documents_md/       Markdown karty dokumentov (YAML frontmatter)
03_people_md/          profily osôb
04_json_extracts/      strojové JSON výťažky (12 povinných kľúčov)
99_irrelevant/         overené negatívne dávky
```

## 2. Postup spracovania jednej strany

1. `optimize_scan.py` → prepis (paleografia + HTR pravidlá)
   → Pass-2 tie-breaker pre neisté riadky.
2. Grep cez prepisy; **najprv `cp` sken do `01_processed_media/`**
   pre každý hit, až potom vytvor JSON, kartu a profil.
3. Až po uložení všetkých záznamov zo strany ju odstrán
   z inboxu; pri 0 nálezoch ju presuň do `99_irrelevant/`
   a zapíš overený negatívny rozsah do výskumnej poznámky.
4. Každé tvrdenie v profile: citácia `Zdroj: [[YYYY-MM-DD_typ_Meno_Priezvisko]]`.

## 3. Pomenovanie

`YYYY-MM-DD_typ-dokumentu_Meno_Priezvisko.ext`
(neznámy dátum `0000-00-00`), profily `Meno Priezvisko (YYYY).md`,
vydaté ženy `Meno Priezvisková (r. Rodná, YYYY).md`,
neznámy rok `(okolo YYYY)` / `(0000)`.

## 4. JSON výťažok

Štruktúra a fiktívny príklad: `templates/vytazok.json`.
Overuj `python3 -m json.tool`. Dátumy ISO, originálny
pravopis v `raw_transcription`, moderný slovenský tvar
v `normalized_name_sk` / `modern_place_sk`.

## 5. Dolodžovanie a ďalšie systémy

- Každé tvrdenie má zdroj; domnienky označuj explicitne
  (`[domnienka]`, `pravdepodobné`, `hypotéza`).
- Ak exportuješ do Gramps / Gramps Web: generuj z JSON
  výťažkov, nikdy opačne — lokálny archív je source of truth.
- Pred každým commitom do vlastného repo: preverte zdravie
  `HEAD` (`git rev-parse --verify HEAD^{tree}`) a audit
  vlastných výstupov. Pred pushom do **verejného** repo
  spusti `scripts/check_no_personal_data.py` — verejný
  skill/repo nesmie obsahovať rodinné dáta.
