# Reference: Regional Archives, Legal Cutoffs, and API Patterns

## 1. Slovak Archive Jurisdiction (Horehronie and Gemer)

* **State Archive in Banska Bystrica (`archiv.bb@minv.sk`)**: Covers Banska Bystrica region districts including Brezno (Sumiac, Telgart, Pohorela, Helpa, Polomka, Bacuch), Revuca (Muran, Revuca, Jelsava, Lubenik, Ratkova, Sirk, Tornala), Rimavska Sobota (Hnusta, Klenovec, Rimavska Sobota, Tisovec), plus Banska Bystrica, Banska Stiavnica, Detva, Krupina, Lucenec, Poltar, Velky Krtis, Zvolen, Zarnovica, and Ziar nad Hronom. Branch offices operate in Banska Bystrica, Banska Stiavnica, Kremnica, Lucenec, Rimavska Sobota, Velky Krtis, and Zvolen.
* **State Archive in Kosice (`archiv@sake.vs.sk`)**: Covers eastern Gemer via its **Roznava** branch office, plus Spisska Nova Ves, Michalovce, and Trebisov (complemented by State Archive in Levoca for northern Spis inquiries).
* **Central Archives**: Slovak National Archive (`archiv.sna@minv.sk`, Bratislava) for census retrieval requests (30-working-day turnaround); State Central Mining Archive (Banska Stiavnica) for mining and metallurgical records.

## 2. Sumiac Parish Split

* **Greek Catholic Parish Sumiac**: Covers Sumiac and Cervena Skala (historically associated in community and historical records with Telgart, Vernar, Pohorela, Helpa, Hronec, and Banska Bystrica). Unofficial community register spans: births 1775–1893, marriages 1775–1928, deaths 1775–1919.
* **Roman Catholic Parish Cervena Skala**: Church built 1825, Roznava Diocese. Check alongside neighboring Pohorela parish (priest records documented from 1669 with links to Helpa, Muran, and Cervena Skala).

## 3. Statutory Access Cutoffs and Portal Caveats

* **Slovakia (Act No. 154/1994 Coll., Act No. 395/2002 Coll.)**: 100 years from the last entry in a register volume. Pre-1895 registers are in regional State Archives; 1896–1906 registers are transferring from civil offices to archive branches. FamilySearch hides whole films if any section is under 100 years old ("Image not Available"). Slovakiana 1940 census sheets redact fields other than names and surnames.
* **Czech Republic (Act No. 301/2000 Coll. on Registers, Name and Surname)**: 
  * 100 years for birth registers (*kniha narození*) after the last entry.
  * 75 years for marriage registers (*kniha manželství*) and partnership registers.
  * 30 years for death registers (*kniha úmrtí*).
  * Records under statutory cutoff are kept at the local municipal registry office (*matriční úřad*). Direct descendants (*přímí příbuzní*: children, grandchildren) have statutory access upon proof of identity and kinship (submitting applicant's birth certificate linking to ancestor).
* **DIKDA SNK (`dikda.snk.sk`)**: Service notice reports a partial restriction effective September 1, 2026 until further notice.
* **Hungary (MNL AdatbazisokOnline)**: Death registers accessible 30 years after creation, marriage registers 86 years, birth registers 110 years (determined by volume closure year). Always verify AI HTR transcripts against the scanned image.

## 4. Postwar Internal Czechoslovak Labor Migration & Jáchymov Uranium Mines (1945–1955)

* **Historical Phenomenon**: Following the 1945–1946 expulsion of Sudeten Germans, the Krušné hory / Ore Mountains region (St. Joachimsthal / Jáchymov) suffered severe depopulation. In November 1945, a secret Czechoslovak-Soviet agreement created *Jáchymovské doly, n. p.* for uranium ore extraction. Prior to mass political prisoner penal labor (1948/1949+), the state conducted massive civilian recruitment campaigns across high-unemployment, forestry, and mining regions of Slovakia—especially **Horehronie (Šumiac, Telgárt, Pohorelá, Heľpa)**. Recruits received high wages, priority ration vouchers, and housing/salvage rights.
* **Building Material Dismantling & Railway Transport to Horehronie**: Abandoned, deteriorating German stone and brick houses were formally designated for demolition (*asanace*) by the Resettlement Office (*Osidlovací úřad*) and National Renewal Fund (*Fond národní obnovy - FNO*). Horehronie workers salvaged cleaned baked bricks, beams, and joinery, loaded them onto discounted Czechoslovak State Railways (ČSD) freight wagons via Karlovy Vary / Prague, routed them across the republic to **Červená Skala** railway station (the regional transshipment yard), and hauled them by cart or truck up to Šumiac to build family houses.
* **Competent Archives & Repositories**:
  * **Registry Office (Matriční úřad) Ostrov / Jáchymov**: Holds post-1945 civil birth, marriage, and death registers for Jáchymov. Crucial for births under the 100-year privacy limit (e.g. 1947 births). A certified full transcript (*doslovný výpis*) reveals the exact street address/house number in Jáchymov where the family resided and the father's registered occupation/mine employer.
  * **DIAMO, s. p. Corporate Archive (Stráž pod Ralskem / Příbram)**: Holds the complete personnel and payroll archives of the liquidated *Jáchymovské doly, n. p.* (personal employee files, hiring questionnaires, photos, mine assignments such as *Svornost, Rovnost, Bratrství, Eduard*, injury records, and social security records).
  * **Státní okresní archiv Karlovy Vary (SOkA Karlovy Vary)** via **Porta fontium (`portafontium.eu`)**: Holds fonds *Místní národní výbor Jáchymov (1945–1955)* and *Okresní národní výbor Jáchymov/Karlovy Vary* (residence registration cards / ohlašovna obyvatel, property allocation, demolition permits for German houses, and town chronicles).
  * **State Archive in Banská Bystrica – Archív Brezno branch**: Holds fond *Místny národný výbor Šumiac* (building permits, land allocations, and house completion records for postwar returnees).
  * **Czech Digital Library / Kramerius (`digitalniknihovna.cz`)**: Historical regional and national press (*Hraničář*, *Stráž severu*, *Práce*, *Rudé právo*, *Pravda*) documenting recruitment drives, shock-worker lists, and material salvage campaigns.
  * **Paměť národa (`pametnaroda.cz`)**: Oral history testimonies of Horehronie miners describing life in Jáchymov, work conditions, and the brick transport phenomenon.

## 5. API Protocol Cheatsheet

* **Wikidata Action API**: `wbsearchentities`, `wbgetentities`, `wbgetclaims` (courtesy throttle `maxlag`: 5 seconds).
* **Wikidata SPARQL (`[https://query.wikidata.org/](https://query.wikidata.org/)`)**: CC0 1.0, 60 s query timeout, max 5 concurrent queries.
* **ONB-API (`[https://api.onb.ac.at/](https://api.onb.ac.at/)`)**: IIIF Presentation `/iiif/presentation/v3`, IIIF Image `/iiif/image/v3`, IIIF Content Search `/iiif/search/v2` (manifest-scoped), Raw REST `/rest/v1/ie/{ieId}/txt/{pageNumber}` and `/alto/{pageNumber}`. Non-commercial use license (`NoC-NC/1.0`).
* **Europeana API (`[https://api.europeana.eu/](https://api.europeana.eu/)`)**: Requires `wskey`; supports Search, Record, Entity, Annotations, IIIF Manifest (`format=3` for v3), SPARQL, OAI-PMH, and IIIF Change Discovery.
* **OAI-PMH 2.0**: Mandatory verbs `Identify`, `ListMetadataFormats`, `ListSets`, `ListIdentifiers`, `ListRecords`, `GetRecord` (`metadataPrefix=oai_dc` or `edm`).
