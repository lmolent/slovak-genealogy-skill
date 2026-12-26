# Digitálne zdroje — ako sa k dátam dostať (IIIF, tile servisy, tokeny)

Zdroje nižšie sú verejné, ale ich full-res prístup nie je vždy
„klikni a stiahni“. Tieto postupy sme reálne overili; skripty sú
v `scripts/`. Všetko platné len pre verejné digitálne knižnice —
žiadna z metód neobchádza právne limity ani prihlasovanie.

## 1. Hungaricana — tile servis (nie viewer)

- Prehliadač potrebuješ **len na nájdenie `slug` a CDN `path`**
  (z HTML kolekcie: `path: '...'` a `view/<slug>/`). Potom
  skript `scripts/hungaricana_download.py` — sám si z viewer
  stránky získa podpísaný `files_url` token a zostrojí tile URL.
- Tile URL = AES-128-ECB konštrukcia z polí `(f, zoom, x, y)`,
  reverse-engineered z verejného JS viewera
  (`arcimageview-compiled.*.js`). Nezachytávaj tile URL
  interaktívne a neprechádzaj stránky vo vieweri — to je
  pomalé a neSpoľahlivé.
- Full-text vyhľadávanie indexuje **len metadáta** (sídla,
  vlastníci, roky). 0 hitov ≠ absencia obsahu — stiahni a prepisuj.
- Kolekcie: `urberi` (Tereziánsky urbár) vs. `urbarium`
  (Urbaria et Conscriptiones, fond HU MNL OL E 156-a) —
  pozri `hungaricana-urbaria.md`.

## 2. DIKDA / SNK (Kramerius) — Keycloak JWT, nie cookies

- IIIF endpointy `dikda.snk.sk` **cookie-only požiadavky
  zamietajú (403)**. Potrebujú Keycloak Bearer JWT
  (`Authorization: Bearer …`) alebo ten istý JWT ako
  `?access_token=<jwt>`.
- Token leží v `localStorage` aplikácie ako `auth.token.snk`,
  platnosť ~1 hod. Exportuj ho z prihláseného taba do
  súboru s právami `600` — nikdy do repozitára ani chatu.
- `scripts/dikda_iiif_download.py --token-file …`: idempotentné,
  existujúce platné JPEG (>= 50 KB, SOI magic) sa preskočia,
  takže po vypršaní tokenu sa dopĺňajú len medzery.
- Platí aj pre digitálne monografie/kroniky (napr. Reuss,
  snkJ 4014): po stiahnutí PDF bez textovej vrstvy OCR
  cez `scripts/ocr_monograph.py` (pdftoppm → tesseract,
  `slk`, 200 DPI). Výstup je **zdroj na preverenie**, nie autorita.

## 3. Slovakiana — anonymný IIIF, placeholdery nie sú strany

- Full-res IIIF funguje **bez auth**. Skript:
  `scripts/slovakiana_iiif_download.py --manifest manifest.json`
  (manifest: `url_patterns` + zoznam `{doid, fileid, filename}`).
- Varianty URL skúšaj A→B→C; úspešný variant cacheuj na beh.
- **Placeholder < 5 KB (~575 B, typicky `CAIR_FILE_2/3/5/6`)**
  znamená, že hárok tú stranu fyzicky nemá — **nestahuj ho**,
  loguj ako `blank`. Platný sken: JPEG, >= 50 KB.
- Report `ok + cached + blank + failed` musí sedieť s počtom
  položiek manifestu.

## 4. FamilySearch — rebrík prístupov (DAS je primárny)

1. **DAS APID-first** (bez viewera): `fs_das_apids.py` →
   `fs_cookie_download.py` → `verify_downloads.py`. Detail
   v `familysearch.md`.
2. **New viewer (len ak DAS zlyhá):** naviguj z kotvy ARK
   cez „Previous/Next Image“, odčítaj ARK z URL a over cez
   `das/v2/<ark>/name` (DGS pozícia), potom deep-zoom tiles
   v rovnakom (same-origin) tabe — cookies sa posielajú
   automaticky.
3. **Deep-zoom proxy (len ak 1–2 zlyhajú):** endpoint
   `www.familysearch.org/.../dz/v1/<ccid>/image_files/<level>/<x>_<y>.jpg`
   vyžaduje Chrome TLS impersonation (`curl_cffi`,
   Akamai gate); auto-detekcia max levelu (12→7), opakované
   401 = expirované cookies → STOP.
- `scripts/hdr_stitch.py`: pre sčítacie hárky zostrojí z
  hlavičkového pásu (level L11) jeden obrázok na rám — hlavička
  nesie názov obce/jurisdikcie, čo je často kľúč HTR.
- `verify_downloads.py`: < 50 KB súbory, duplicitné MD5
  a **konsekutívne duplicitné MD5** = viewer stale-canvas
  glitch (rám sa len zdupľoval); medzery v číslovaní framov.

## 5. Čo tieto metódy NEsú

Žiadna neobchádza prihlasovanie, právne limity (100 r.),
CAPTCHA ani platené archívy (Arcanum). Tokeny/cookies sú
len lokálne, krátkodobé a nikdy sa necommitujú.
