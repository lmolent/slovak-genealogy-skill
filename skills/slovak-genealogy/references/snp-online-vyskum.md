---
name: snp-online-vyskum (v rámci slovak-genealogy)
description: >-
  Systematický online výskum účastníkov Slovenského národného povstania (SNP) a
  protifašistického odboja (1944 – 1945). Preveruje verejné registre: žiadosti a
  osvedčenia podľa zák. č. 255/1946 Sb. vo VÚA Praha, padlých v 2. sv. vojne,
  evidenciu vojnových hrobov ÚEVH MV SR, deportácie v Arolsen Archives, zoznamy
  ÚPN, pamätníkov Paměť národa, zborníky a publikácie VHÚ Bratislava, a digitálne
  knižnice DIKDA a Slovakiana. Aktivuj pri otázkach na účasť predka v SNP,
  partizánske brigády, 1. ČSA na Slovensku, vojnové hroby alebo preverenie odboja.
compatibility: >-
  Vyžaduje prístup na internet a nástroje na prehliadanie webu (WebFetch, Browser
  alebo Bash s curl/python) na dopytovanie verejných online databáz.
metadata:
  author: genealogy-military-research
  version: "1.0.0"
  standard: "agentskills.io"
  region: "slovakia-central-europe"
allowed-tools: Bash Read WebFetch Browser
---

# SNP Online Výskum (1944 – 1945)

Tento skill riadi metodický a overiteľný online výskum účastníkov Slovenského národného povstania (SNP), príslušníkov 1. československej armády na Slovensku (1. ČSA), partizánov, povstaleckých letcov a obetí represálií z rokov 1944 – 1945.

---

## 1. Zásady ochrany proti halucináciám a kategorizácia

Agent musí pri každom tvrdení striktne oddeliť a označiť tri kategórie faktov:

1. **Kategória A (Priamo overený online fakt):**
   - Údaj je priamo doložený z verejného online registra, digitálneho skenu alebo PDF dokumentu.
   - Povinne obsahuje: presnú URL adresu, číslo spisu / registratúrnu značku (napr. `čj. 12345/47` vo VÚA Praha, `evid. č. hrobu` v ÚEVH).
2. **Kategória B (Historicko-vojenská hypotéza a kontext):**
   - Dedukcia odvodená z veku, miesta bydliska alebo mobilizačného obvodu v septembri 1944 (napr. zaradenie pod II. taktickú skupinu „Fatra“ pri bydlisku na Horehroní).
   - Musí byť explicitne označená slovami: *„Hypotéza / Odborná rekonštrukcia na základe geografickej príslušnosti“*.
3. **Kategória C (Kroky do kamenného archívu):**
   - Používa sa vtedy, ak online pramene neobsahujú plný kmeňový list alebo personálny spis.
   - Správny archív sa určí striktne podľa **ročníka narodenia** (viď sekciu 4).

> [!CAUTION]
> **Prísny zákaz vymýšľania menovcov a jednotiek:**
> Nikdy nepriraďuj osobu k partizánskej brigáde alebo veliteľovi bez priameho prameňa. Ak databáza vráti viacero osôb s rovnakým menom, vypíš všetkých kandidátov s dátumami narodenia a označ neistotu.

---

## 2. Pracovný postup krok za krokom (Pipeline)

### Krok 1: Normalizácia vstupných údajov a generovanie variantov
Zozbieraj od používateľa základné údaje:
- Meno a priezvisko (u žien aj rodné priezvisko).
- Dátum alebo rok narodenia (formát `DD.MM.RRRR` alebo `RRRR`).
- Miesto narodenia a obec bydliska v roku 1944.

Vygeneruj vyhľadávacie varianty:
- Slovenský tvar s diakritikou (napr. *Ján Novák*).
- Tvar bez diakritiky (napr. *Jan Cupka*).
- Historické a maďarské varianty pri starších ročníkoch (napr. *Novák* → *Novák / Nowák*, *Kováč* → *Kovács*).

---

### Krok 2: Sekvenčné online preverovanie (prioritné databázy)
Postupuj sekvenčne cez nasledujúce registre podľa príručky [references/online-databazy.md](references/online-databazy.md):

1. **VÚA Praha – Žiadosti podľa zákona č. 255/1946 Sb.:**
   - URL: `https://www.vuapraha.cz/osvedceni-dle-zakona-c-255-1946-sb/`
   - Vyhľadaj abecedný index podľa začiatočného písmena priezviska.
   - Zaznamenaj: číslo spisu (`čj.`), priznaný paragraf (§ 1 ods. 1 partizán/armáda, ods. 2 pomocník) a prípadnú poznámku o delimitácii na Slovensko.
2. **VÚA Praha – Databáza padlých v 2. sv. vojne a personálna dokumentácia:**
   - URL: `https://www.vuapraha.cz/databaze-vha/` a `https://www.vuapraha.cz/personalni-dokumentace/`
   - Prever databázu padlých (vojaci 1. ČSA, partizáni).
   - Prever kartotéku západ (ak slúžil v zahraničných jednotkách pred SNP).
3. **Ústredná evidencia vojnových hrobov MV SR (ÚEVH):**
   - URL: `https://ives.minv.sk/uevh/`
   - Hľadaj podľa mena a priezviska, aj podľa obce úmrtia / cintorína.
   - Zaznamenaj evidenčné číslo hrobu, text náhrobku a GPS lokalitu.
4. **Arolsen Archives (zajatci a koncentračné tábory po potlačení SNP):**
   - URL: `https://collections.arolsen-archives.org/en/search`
   - Hľadaj povstalcov odvlečených po 28. októbri 1944 do ríše (KL Mauthausen, Dachau, Buchenwald, Stalag).
   - Skontroluj transportné zoznamy a väzenské karty (*Häftlings-Personal-Karte*).
5. **Ústav pamäti národa (ÚPN):**
   - URL: `https://www.upn.gov.sk/`
   - Prever PDF zoznam padlých slovenských vojakov na východnom fronte (1941–1944) na vylúčenie alebo potvrdenie predchádzajúcej služby v armáde SR pred prechodom k povstalcom.
6. **Paměť národa (Post Bellum):**
   - URL: `https://www.pametnaroda.cz/`
   - Fulltextové hľadanie mena predka, rodnej obce a jednotky v spomienkach spolubojovníkov.
7. **Vojenský historický ústav (VHÚ Bratislava):**
   - URL: `https://www.vhu.sk/`
   - Prehľadaj archív časopisu *Vojenská história* (PDF štúdie s registrami).
   - Prehľadaj biografický slovník *Vojenské osobnosti dejín Slovenska 1939 – 1945* (`https://www.vhu.sk/data/files/568.pdf`).
8. **Digitálna knižnica DIKDA a Slovakiana:**
   - URL: `https://dikda.snk.sk/` a `https://slovakiana.sk/`
   - Hľadaj v zborníkoch k SNP, regionálnych monografiách a dobovej tlači z jesene 1944.
9. **Katalógy a zborníky SAV a Múzea SNP:**
   - Zborník *Generál Golian a jeho doba* (`https://www.forumhistoriae.sk/sites/default/files/golian1.pdf`).
   - Prehľad fondov Múzea SNP (`https://muzeumsnp.sk/engine/wp-content/uploads/2025/04/fondy.pdf`).

---

### Krok 3: Historicko-geografická syntéza
Podľa príručky [references/kontext-jednotky-snp.md](references/kontext-jednotky-snp.md) priraď osobu k operačnému priestoru 6 taktických skupín 1. ČSA alebo partizánskych brigád:
- **I. TS „Kriváň“:** Banská Bystrica, Sliač, Zvolen.
- **II. TS „Fatra“:** Horehronie, Brezno, Čierny Balog, Telgárt, Kráľova hoľa.
- **III. TS „Gerlach“:** Zvolen, Krupina, Banská Štiavnica.
- **IV. TS „Muráň“:** Prievidza, Handlová, Horná Nitra, Kremnica.
- **V. TS „Ďumbier“:** Turiec, Martin, Vrútky, Strečno.
- **VI. TS „Zobor“:** Ružomberok, Liptov, Orava.

---

### Krok 4: Zostavenie výstupnej správy
Výsledok naformátuj striktne podľa šablóny v [assets/vystupna-sablona.md](assets/vystupna-sablona.md).

---

## 3. Pravidlá pre kamenné archívy (Smerovanie žiadostí)

Ak online zdroje neposkytnú plný kmeňový list, nasmeruj používateľa do príslušného štátneho archívu podľa **ročníka narodenia**:

| Ročník narodenia | Príslušný archív | Kontakt | Poznámka k fondom |
|---|---|---|---|
| **do 1910** | **VÚA Praha** (Vojenský historický archiv) | `podatelna-vua@mo.gov.cz` | Pilotů 217/12, Praha 6. Pozor: ročníky 1887–1900 sú z veľkej časti skartované. |
| **1911 – 1920** | **VHA Bratislava** (Vojenský historický archív) | `vha@vhu.sk` | Krajná 27, Bratislava. Kmeňové listy slovenskej armády a 1. ČSA. |
| **1921 a mladší** | **Centrálna registratúra Trnava** (VA MO SR) | `podatelna.va@mil.sk` | Univerzitné nám. 2, Trnava. Personálna agenda, vojenské knižky a delimitované spisy 255/46. |

---

## 4. Sprievodné súbory skillu

- [references/online-databazy.md](references/online-databazy.md) – Podrobný manuál k online portálom, poliam a limitom.
- [references/kontext-jednotky-snp.md](references/kontext-jednotky-snp.md) – Prehľad 6 taktických skupín 1. ČSA, posádok, partizánskych brigád a časová os.
- [assets/vystupna-sablona.md](assets/vystupna-sablona.md) – Šablóna záverečnej správy s rozdelením na Kategórie A, B, C a vzorom archívnej žiadosti.
