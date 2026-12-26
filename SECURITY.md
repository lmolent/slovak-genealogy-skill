# Security

## Model hrozieb

Toto je **verejný, metodický skill** (markdown + lokálne
download/preprocessing skripty). Obsahuje:

- verejné metodické poznatky, zoznamy archívov, URL portálov,
- skripty, ktoré stahujú **verejné** digitálne záznamy do lokálneho
  priečinka, keď používateľ použije vlastné prihlásenie.

**Neobsahuje:** osobné/rodinné dáta, heslá, cookies, tokeny,
API kľúče. Žiadna telemetria, žiadne volania domov, žiadne
zber údajov. Skripty bežia len lokálne na príkaz používateľa.

## Pravidlá pre používateľov (povinné)

1. **Cookies a JWT sú bearer poverenia.** Nikdy ich necommituj,
   nezdieľaj v chate/logoch ani ich nevkladaj do repozitára.
   Súbory s cookie/tokenmi drž mimo git (`downloads/`, `/tmp/`),
   s právami `chmod 600`. `.gitignore` ich blokuje
   (`*_cookies.txt`, `*_token.txt`, `fs_cookies.txt`, …).
2. **Heslá len v správcovi hesiel**, nikdy v skriptoch ani
   v dokumentácii. Skripty v tomto repo heslá vôbec nespracúvajú
   — používajú len vopred exportovanú session.
3. **Skripty sú lokálne nástroje, nie služby.** Príjímajú URL,
   manifesty a súbory od používateľa — spúšťaj ich len s
   dôveryhodnými vstupmi (manifest z vlastného výskumu, URL
   z oficiálnych portálov). `slovakiana_iiif_download.py`
   odmieta non-https patterny a cesty mimo `--outdir`;
   `hungaricana_download.py` odmieta neočakávané `files_url`
   hosty; `dikda_iiif_download.py` varuje, ak token-súbor
   nie je `600`.
4. **Právne limity sú súčasťou bezpečnosti:** záznamy
   mladšie ako 100 rokov a údaje o žijúcich osobách
   nepublikuj. Pozri `references/sources-and-legal-limits.md`.

## Klasifikácia nálezov z auditu (2026-12-26)

| Nález | Verdikt | Oprava |
|---|---|---|
| `PUBLIC_CLIENT_KEY` v `hungaricana_download.py` | **INFO, nie tajomstvo** — 16-bajtový kľúč z verejného JS viewera Hungaricana, ktorý šifruje len tile súradnice. Každý ho môže extrahovať z prehliadača. | Pomenovaný a zdokumentovaný ako verejný; `files_url` host allowlist pridaný. |
| Default `/tmp/fs_cookies.txt` a frame rozsah v `fs_cookie_download.py` | **STREDNÉ** — zdieľaný `/tmp` + tichý predvolený rozsah. | `--cookies` a `--frames` sú teraz povinné. |
| Path traversal cez `filename` v manifestu Slovakiana | **STREDNÉ** — manifest je untrusted vstup. | Len basenames, `https://`-only, containment check. |
| Token-súbor DIKDA bez kontroly práv | **NÍZKE** | Varovanie, ak súbor nie je `600`. |
| `check_no_personal_data.py` bez JWT/generických secretov | **NÍZKE** | Pridané vzory `jwt` a `secret_assignment`. |
| Žiadne reálne tajomstvá v histórii git (overené `git log -p` grepom) | Čisté | — |
| Žiadne logovanie hodnôt cookie/token, žiadny `shell=True`/`eval` | Čisté | — |

## Pred pushom

```bash
python3 scripts/check_no_personal_data.py   # heslá, tokeny, JWT, e-maily, /home/…
python3 -m py_compile scripts/*.py
git grep -nE 'ghp_|gho_|github_pat_|AKIA|BEGIN .*PRIVATE KEY' -- . || true
```

## Hlásenie zraniteľnosti

Otvorte issue **bez** akýchkoľvek tajomstiev, tokenov ani
príkladov s reálnymi údajmi. Ak ste našli tajomstvo v tomto
repe, nahlaste ho a okamžite ho rotujte — vymazanie z aktuálnej
verzie históriu git neodstráni.
