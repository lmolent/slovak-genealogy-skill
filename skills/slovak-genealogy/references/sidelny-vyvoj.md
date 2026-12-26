# Retrogresívna rekonštrukcia sídelného vývoja obce

Metóda spätného čítania: od presných súčasných dát cez historické
mapy a letecké snímky až po urbáre a matriky. Použiteľná pre
akúkoľvek slovenskú obec — príkladom v pôvodnom výskume bola
Šumiac (Horehronie), vrátane miestnej časti Červená Skala.

## 1. Postup (6 krokov)

1. **Referenčný rámec — súčasnosť:** ZBGIS (WMS/WMTS, S-JTSK),
   ESKN katastrálna mapa, DMR 5.0 (LiDAR, min. 5 bpo/m²).
   Katalóg služieb: `data-zdroje-geo.md`.
2. **Historické vrstvy v obrátenom časovom poradí:**
   HOFM SK historické letecké snímky 40.–50. rokov (TU Zvolen)
   → III. vojenské mapovanie 1875–1883 (GKÚ, WMS) → historické
   mapy SR (národný geoportál) → Arcanum Maps (Mapire).
3. **Katastrálne mapy 19. storočia (1:2880):** Arcanum; originály
   a parcelné protokoly v ÚAGK / GKÚ Bratislava (žiadosť, pozri §4).
   Zachované pásy záhumienkových parciel indikujú pôvodnú
   cestnú/potočnú os dediny.
4. **LiDAR / DMR 5.0:** terénne relikty — zaniknuté cintoríny,
   pôvodný kostol, studne, vodné zdroje, zaniknuté dvory.
   ZBGIS a vojenské mapy individuálne studne **nezobrazujú**.
5. **Textové a obrazové pramene:** urbáre a súpisy, matriky
   (kmotrovské väzby = susedstvo), pozemkové knihy, kroniky,
   fotografie. Preveruj aliasy názvov (slovenské, maďarské,
   nemecké, latinské podoby) — názvoslovie ZBGIS obsahuje
   aj historické podoby mien.
6. **Štruktúrovaná archívna žiadosť** pre ľudského riešiteľa
   (ÚAGK, ŠÚBA, Pamiatkový úrad SR), pozri §4.

## 2. Pravidlá vyhodnotenia

- **Tri úrovne spoľahlivosti pre KAŽDÝ zakreslený prvok:**
  `overené` (≥2 nezávislé pramene) / `pravdepodobné` (1 prameň
  + terénna stopa) / `hypotéza` (len inferencia). Nikdy bez triedy.
- Pôvodný kostol / stred dediny / uličná sieť: hľadaj
  konvergenciu katastrálnej osi, cintorína a najstarších
  usadlostí, nie jeden prameň.
- Zaniknuté cintoríny a studne: len LiDAR + písomný prameň
  spolu; jeden z nich nestačí.
- **Dve hranice poznania (povinné v závere):** (a) čo sa nedá
  preukázať z dostupných vrstiev, (b) čo vyžaduje terén /
  archív, ktorý sa ešte neotvoril. Nezatváraj otvorené otázky.

## 3. Výstup

- GeoJSON/GeoPackage v **EPSG:5514 (S-JTSK)**, povinné atribúty
  prvku: `nazov`, `typ`, `horizont`, `spoľahlivost`,
  `zdroje` (presné odkazy na vrstvy/pramene).
- Chronologická matica zmien podľa horizontov (15.–16. st.,
  17.–18. st., do 1898, medzivojnové, po 1950 — prispôsobiť
  obci) + analytický protokol s rozdielmi a rozpormi prameňov.
- Súradnice: S-JTSK je národná sústava; pri konverzii
  z WGS84 používaj oficiálny transform (pyproj 5514), nie
  odhadnutý posun.

## 4. Archívna žiadosť (vzor, všeobecný)

Adresát: ÚAGK Bratislava (bádateľňa, skenovanie). Obsah:
identifikácia obce (všetky historické podoby mena), žiadané
operáty (katastrálne mapy + parcelné protokoly, roky),
požadované výrezy, formát (sken/DZI), spôsob prevzatia.
Doplnky: ŠÚBA (banské fondy), Pamiatkový úrad SR (pamiatkové
dokumentácie), overenie v tlačených monografiách obce.
