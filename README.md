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
- `skills/slovak-genealogy/references/` — 12 referencií (archívy, súpisy,
  databázy, paleografia, HTR, SNP, právne limity, …)
- `skills/slovak-genealogy/templates/` — karta dokumentu, profil osoby,
  JSON výťažok, SNP šablóna (všetko s fiktívnymi príkladmi)
- `scripts/` — 9 deterministických skriptov (optimalizácia skenov,
  Pass-2 tie-breaker, Hungaricana/DIKDA/FamilySearch downloady)
- `scripts/check_no_personal_data.py` — kontrola pred pushom (heslá,
  tokeny, e-maily, domáce cesty, …)

## Pred pushom

```bash
python3 scripts/check_no_personal_data.py
python3 -m py_compile scripts/*.py
```

## Licencia

MIT. Obsah referencií je metodická syntéza verejných zdrojov
(geni.sk, archívne katalógy, legislatíva) — overuj vždy v primárnom zdroji.
Nie je to právna rada ani náhrada za konzultáciu s archívom.
