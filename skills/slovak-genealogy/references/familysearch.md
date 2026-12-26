# FamilySearch — katalóg, session a deep-zoom downloady

## 1. Zásady

- Nikdy neukladaj heslá, cookies ani tokeny do repozitára, chatu
  ani výstupov. Cookies len v lokálnom súbore mimo git
  (napr. `/tmp/fs_cookies.txt`), heslo len v správcu hesiel.
- JavaScript v prehliadači musí byť zapnutý (katalóg aj viewer).
- Prihlásenie: **max 1 pokus** na session; pri 2FA/CAPTCHA/anti-bot
  gatee STOP a vráť `BLOCKER: <presný dôvod>` — CAPTCHA neobchádzaj.
- `Image not Available` = pravdepodobne limit 100 rokov → zaznamenať
  film/collection a ísť do archívu (`matriky-a-archivy.md`).
- Katalógové UI môže byť rozbitý (500/404 „Something Went Wrong") —
  to **nie je** dôvod na BLOCKER: DAS API je samostatná služba.
  Fallback pre DGS metadáta: externý zoznam cirkevných záznamov
  (poosch.sk).

## 2. Session a cookies (princíp, nástrojovo neutrálne)

1. Najprv skontroluj existujúci lokálny cookie súbor: vek
   (mladší ako ~2 hod.) a prítomnosť session cookie
   (`fssessionid` / `TAsessionID`).
2. Ak neplatí, prihlás sa v prehliadači a exportuj cookies.
   **Dôležité:** ak výstup nástroja trunkuje na ~2500 znakov a
   `document.cookie` je dlhší, exportuj v 2 base64 chunkoch
   a dekóduj shellom (`base64 -d`) — priamy write surového
   reťazca zlyhá na shell escapingu (`|`, `:`, `/`, `%`).
3. Validácia: veľkosť súboru > 2000 B **a** mtime mladší ako
   začiatok úlohy (starý súbor session cookie tiež obsahuje).
   Reportuj len „cookies exported OK / reused" — nikdy hodnoty.

## 3. Deep-zoom download — APID-first, bez vieweru

Predpoklad: platný cookie súbor. **Prehliadač sa používa len
na cookies** — DAS je obyčajné autentifikované HTTP GET.

```bash
# 1) DGS MUSÍ BYŤ 9-CIFERNÝ s doložením nulami: 005016482, nie 5016482
python3 scripts/fs_das_apids.py --cookies /tmp/fs_cookies.txt \
  --dgs 005016482 --film <FHL> --frames 1,100,500 \
  --out downloads/<fond>/apid_map_<dgs>_<segment>.json

# 2) Celkový počet framov: binárne hľadanie DAS 404 hranice
#    (m_1 môže byť 404 = title frame; začni od m_2)

# 3) Download full-res m_NNN.jpg
python3 scripts/fs_cookie_download.py --cookies /tmp/fs_cookies.txt \
  --apid-map downloads/<fond>/apid_map_<dgs>_<segment>.json \
  --out-dir downloads/<fond>/ --prefix m_ --frames <START-END>

# 4) Integrita
python3 scripts/verify_downloads.py downloads/<fond>/
```

- Číslovanie: DAS používa **0-indexovaný** `i`, skeny sú
  **1-indexované** `m_NNN` → `m_N → _0(N-1)`.
- Rozsah: max 12–20 framov na jedno volanie; zvyšok nahlás
  ako `NEXT SEGMENT`. `NO_LEVEL` / `TOO_MANY_MISSING_TILES` →
  raz obnov cookies, potom `BLOCKER`.
- Žiadne ručné tile URL, žiadny viewer, žiadne hádanie ARK variantov.

## 4. Pracovná disciplína pri prehliadačoch

- Max **1 snapshot na novú stránku** — žiadne dumpovanie
  celého HTML; max **2–3 obrázky/snímky na prompt**.
- Dlhý download bež **v popredí s explicitným timeoutom**
  (napr. 30 min). Žiadne background `sleep`/polling slučky
  na čakanie — overenie len jedným ohraničeným čakaním.
- **Timebox:** krok dlhší ako 5 minút alebo 2 zlyhania →
  STOP a vráť `BLOCKER: <presný dôvod>`. Žiadne retry-loopy
  ani tiché čakanie. Rozbitý katalóg (500/404) ≠ rozbitý
  DAS — pozri §3.

## 5. Katalógové vyhľadávanie

- Search URL parametre filtrovať až po nájdení záznamu
  (UI filter / textové pole), nie v URL — niektoré parametre
  vracajú „Something Went Wrong".
- Pred sériou dotazov otestuj **jedným** jednoduchým dotazom;
  ak aj ten zlyhá, search backend je down → pracuj len cez ARK.
- Pozor na nesprávne zaradené filmy medzi cirkvami/okresmi —
  overuj farnosť podľa obsahu, nie len podľa názvu kolekcie.
- Klúčové kolekcie: cirkevné matriky
  (`familysearch.org/en/search/collection/1554443`),
  sčítanie 1869 (`collection/1986782`).
