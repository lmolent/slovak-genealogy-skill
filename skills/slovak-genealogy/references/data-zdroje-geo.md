# Katalóg geopriestorových dátových zdrojov (univerzálny)

Pôvodne zostavené pre jednu obec; všetky služby sú verejné a použiteľné pre akúkoľvek obec na Slovensku. Rozlišuj medzi **online dopytovateľnými geopriestorovými službami
(WMS, WMTS)**, **digitálnymi textovými a matričnými archívmi** a **fyzickými
archívnymi fondmi**.

## 1. Súčasné referenčné vrstvy (WMS/WMTS)

### 1.1 ZBGIS (štátna geoportál Slovenska)

| Služba | URL | Parametre |
|---|---|---|
| ZBGIS WMS (všetky kategórie, vodstvo, názvoslovie, ortofoto) | `https://zbgisws.skgeodesy.sk/zbgis_wms_featureinfo/service.svc/get` | aktuálna topografia SR; S-JTSK |
| ZBGIS ortofoto WMS | `https://zbgisws.skgeodesy.sk/zbgis_ortofoto_wms/service.svc/get` | **Ortofotomozaika stred SR (2024)** a **východ SR (2025)** |
| ZBGIS WMTS (S-JTSK) | `https://zbgisws.skgeodesy.sk/zbgis_wmts_sjtsk/service.svc/get` | dlaždice v S-JTSK |
| DMR 5.0 WMS | `https://zbgisws.skgeodesy.sk/zbgis_dmr_wms/service.svc/get` | 1. cyklus (2017–2023): min. **5 bpo/m²**, výšková presnosť **≤ 0,15 m**; prebiehajúci 2. cyklus **DMR 6.0 (2022–2026)**: min. **15 bpo/m²** |
| Surové mračná bodov LLS (stiahnutie) | `https://www.skgeodesy.sk/geoportal/zbgis/lls/` | formáty: **tiff, x-ascii-grid, Esri Grid, LAZ/LAS** |

- **Licencia:** CC BY 4.0.
- Databáza geografického názvoslovia ZBGIS **obsahuje aj predchádzajúce
  historické podoby mien** → využiť na overenie aliasov (§ aliasy-a-parametre.md).
- **Obmedzenie:** ZBGIS ani vojenské mapy 1:25 000 **nezobrazujú individuálne
  obecné a dvorové studne** — ich lokalizácia vyžaduje poľné náčrty z ÚAGK.

### 1.2 ESKN katastrálna mapa

| Služba | URL |
|---|---|
| ESKN katastrálna mapa WMS | `https://kataster.skgeodesy.sk/eskn/services/NR/kn_wms_norm/MapServer/WmsServer` |

- Aktuálny stav **parciel registra C** a **hraníc intravilánu**.
- **Sídelno-analytická hodnota:** odhaľuje **zachované pásy záhumienkových
  parciel** a neskoršie delenie stavebných pozemkov — dlhé rovnobežné záhumienkové
  parcely indicujú pôvodnú cestnú/potočnú os dediny.

## 2. Historické geovrstvy

### 2.1 III. vojenské mapovanie (GKÚ) — WMS

| Služba | URL |
|---|---|
| WMS III. VM | `https://zbgisws.skgeodesy.sk/hm_III_vm/service.svc/get` |

- Mierka **1:25 000**; mapovanie **1875–1883** (reambulácia 20.–50. roky 20. storočia);
  sken **400 DPI v S-JTSK**.
- **Licencia CC0.**
- **Kľúčová hodnota:** zachytáva obec **pred požiarom 1898 a pred železnicou 1903**
  → primárna vrstva horizontu H3.

### 2.2 Národný geoportál — historické mapy SR

| Služba | URL |
|---|---|
| Kompozícia / prehliadač | `https://geoportal.gov.sk/maps/historical-maps` |
| WMTS (vm_I) | `https://tiles.geocloud.gov.sk/mapproxy/wmts/1.0.0/WMTSCapabilities.xml` |

- Topografické mapy **1:5 000 (1955–1961)**, **1:10 000 (1957–1971)**,
  **I. vojenské mapovanie (vm_I v EPSG:5514)**.
- ⚠️ **Obmedzenie:** ukážky **katastrálnych** máp v tomto datasete pokrývajú
  iba **Spiš, Rimavskú Sobotu a Detvu (nie Šumiac)** → agent sa nepokúša stiahnuť
  katastrálne mapy 1:5 000 pre Šumiac z tohto zdroja; použije len topografické
  listy.

### 2.3 Historická ortofotomapa SR (HOFM SK) — TU Zvolen

| Služba | URL |
|---|---|
| HOFM SK | `https://mapy.tuzvo.sk/hofm/` |

- Čierno-biele letecké snímky zo **40. a 50. rokov 20. storočia**,
  rozlíšenie **0,5 m**, celé Slovensko.
- **Kľúčový zdroj** na oddelenie **povojnovej výstavby a kolektivizácie** od
  staršej štruktúry → horizont H4.

### 2.4 Arcanum Maps (Mapire) — komerčný portál

| Služba | URL |
|---|---|
| III. VM 1:25 000 | `https://maps.arcanum.com/sk/map/thirdsurvey25000/` |
| Katalóg katastrálnych máp | `https://maps.arcanum.com/sk/browse/cadastral/` |

- III. vojenské mapovanie (**1869–1887**) a **katastrálne mapy Habsburskej ríše
  z 19. storočia**.
- ⚠️ **Obmedzenie:** vysoké rozlíšenie a archívne funkcie sú viazané na
  **platené predplatné**. Agent používa portál len na **kontrolu katalógu a
  náhľadov** pod aliasmi `Sumjácz` a `Királyhegyalja`; plné mapy → do archívnej
  žiadosti (Krok 6).

## 3. Pôvodné katastrálne operáty (fyzický archív)

### 3.1 ÚAGK / GKÚ Bratislava (bádateľňa a skenovanie)

| Parametr | Hodnota |
|---|---|
| Kontakt | **`uagk@skgeodesy.sk`** |
| Adresa | **Chlumeckého 4, 827 45 Bratislava** |
| Materiál | Katastrálne mapy **1:2880** (stereografická / Faschingova projekcia do r. 1918, potom S-JTSK), **poľné náčrty** a **parcelné protokoly** |
| Skenovanie | **3,50 € / sken** (TIF/CIT/JPG s transformáciou do S-JTSK), elektronické doručenie |

- Fondy siahajú k **Franciscejskému katastru (1817–1824)**.
- ⚠️ **Dátová medzera:** verejné katalógy neuvádzajú presný rok vyhotovenia
  prvej siahovej katastrálnej mapy 1:2880 špecificky pre k. ú. Šumiac ani
  inventárne umiestnenie pozemkovoknižných vložiek → vyriešiť priamym dopytom
  (Krok 6).

## 4. Banský a technický archív (ŠÚBA)

| Parametr | Hodnota |
|---|---|
| Katalóg | **BKTB II**: `https://www.minv.sk/swift_data/source/verejna_sprava/sba/doc/BKTB%20II.pdf` |
| Cieľové signatúry | Rukopisná mapa **Sumjácz-Pohorella (1882)**; mapa kutieb skupiny Šumiac (**1930, 1:75 000**) |
| Prístup | vyžiadať z archívu podľa signatúr v katalógu |

## 5. Textové, matričné a fotografické pramene

| Zdroj | URL | Obsah / pokrytie | Poznámky |
|---|---|---|---|
| **Hungaricana** | `https://www.hungaricana.hu/` | Uhorské **daňové súpisy (1715, 1720)**, súpisy **Muránskeho panstva**, listiny | hľadať cez `Sumjácz` / `Királyhegyalja` (aj rané podoby `Schvmecz`, `Seömecz`, `Sumiacz`); mená gazdov → párovanie rodov s parcelnými protokolmi |
| **Matriky (genedict)** | `https://matriky.genedict.net/sumiac/` | Druhopisy matrík narodení **1828–1873, 1877–1878**; súpis 1828 | overiť rozsah zachovaných matrík |
| **Virtuálny cintorín** | `https://www.virtualnycintorin.sk/cintoriny/2314` | Evidencia **najstarších dochovaných hrobov** cintorína Šumiac | poloha hrobov = minimálny rozsah aktívneho cintorína |
| **Pamiatkový úrad SR** | (web PÚ SR) | Archív PÚ SR eviduje pre Šumiac **35 fotodokumentačných položiek** | prevziať signatúry; aktuálna mapa hrobov a lokálne tradície |
| **Obecný web** | `https://www.sumiac.sk/` | aktuálna obecná dokumentácia, monografia | kontext |
| **Obecná monografia** | kniha *Šumiac, Šumiac, dedinôčka naša...* (2008) | miestna historiografia, tradície, domové čísla | zdroj pre overenie dátovania rannej fázy a pre zoznam kapitol v archívnej žiadosti |
| **Maďarská encyklopédia / turistické portály / cestopisné blogy** | (sekundárne) | zničenie 1548; daňové súpisy okolo 1566; privilégium 1573; drevený chrám 1643; píla a sklárna; požiar 1898; veže kostola; železnica 1903; kaplnky | **sekundárne** — všetky údaje uviesť ako „encyklopédia / portál“ a ponechať otvorené na overenie |

## 6. Matrix dostupnosti (rýchla kontrola pred začatím analýzy)

| Vrstva / prameň | Dostupnosť online | Ak nie → |
|---|---|---|
| ZBGIS WMS/WMTS, ortofoto 2024/25 | ✅ voľné (CC BY 4.0) | — |
| ESKN kataster WMS | ✅ voľné | — |
| DMR 5.0 WMS | ✅ voľné | stiahnuť dlaždice cez LLS portál |
| DMR 6.0 | ⚠️ cyklus prebieha (2022–2026) | použiť 5.0, 6.0 overiť na portáli |
| III. VM WMS | ✅ voľné (CC0) | — |
| vm_I WMTS | ✅ voľné | — |
| Topo 1:5 000 / 1:10 000 (geoportal) | ⚠️ len topografické listy (katastrálne = Spiš/RS/Detva) | katastrálne → ÚAGK |
| HOFM SK | ✅ voľné (0,5 m) | — |
| Arcanum (náhľady) | ⚠️ náhľady voľné, plné mapy platené | → ÚAGK / predplatné |
| Katastrálne mapy 1:2880 + poľné náčrty | ❌ len fyzický archív | **Krok 6 — ÚAGK** |
| Daňové súpisy 1715/1720, listiny | ✅ Hungaricana | — |
| Matriky 1828–1878 | ✅ genedict | — |
| Banské mapy 1882/1930 | ⚠️ katalóg online, skeny cez archív | → ŠÚBA |
| Fotografie PÚ SR (35 položiek) | ⚠️ signatúry online, skeny dopytom | → PÚ SR |
