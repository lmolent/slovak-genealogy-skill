# Reference: Northeastern Italy (Veneto & Friuli-Venezia Giulia) Genealogy Sources

Use this reference when tracing suspected migration from northeastern Italy (Veneto, Friuli-Venezia Giulia, former Habsburg *Litorale Austriaco* / Gorizia-Gradisca / Trieste) into historical Hungary (17th–19th centuries).

## 1. Chronological Split & Two-Step Research Method

In open online archives for Veneto and Friuli-Venezia Giulia, digitized state civil registration starts in **1806** (*Stato Civile Napoleonico*, 1806–1815) and military conscription databases (*Liste di Leva*) start in the mid-19th century. Pre-1806 Catholic parish registers (*battesimi, matrimoni, morti* and *stati delle anime*) for target areas around Portogruaro and Fiume Veneto are generally **not** bulk-digitized online.

Use a **two-step bridging method**:
1. **Step 1 (19th-Century Open Portals):**
   - Pre-screen exact *comuni* and *frazioni* using text-searchable conscription databases: **Friuli in Prin** (`https://friulinprin.cultura.gov.it/surnames-diffusion`) and **Ufficio di Leva di Venezia** (`https://leva.archiviodistatovenezia.it/`).
   - Search **Portale Antenati** (`https://antenati.cultura.gov.it/`) for 1806–1815 *atti di morte* (deaths) and *atti di matrimonio* (marriages), plus *allegati al matrimonio* (marriage packets) and *indici decennali* (10-year indexes). Extract parents' names and ages to push the pedigree back to ~1700–1785 and identify the exact parish.
2. **Step 2 (Pre-1806 Parish & Diocesan Inventories):**
   - Locate where the parish books (1650–1790) are held via **BeWeB** (`https://www.beweb.chiesacattolica.it/`) and **SIUSA / Ecclesiae Venetae** (`https://siusa-archivi.cultura.gov.it/`).
   - **Critical ecclesiastical boundary:** Even though **Concordia Sagittaria, Pramaggiore, and Fossalta di Portogruaro** lie in the administrative region of Veneto (province of Venezia), ecclesiastically they belong—together with **Fiume Veneto**—to the **Diocese of Concordia-Pordenone** (*Archivio Storico Diocesano*, Via Revedole 1, Pordenone), which holds parish registers (1572–1933) and marriage dispensations (*dispense*).

## 2. Historical Jurisdiction & Portale Antenati Mapping

| Archive (`Portale Antenati`) | Covered Fonds & Periods | Target Localities & Historical Notes |
|---|---|---|
| **Archivio di Stato di Venezia** (`archivio=260`) | *Stato civile napoleonico* (1806–1815), selected *Restaurazione* & *Stato civile italiano* | Concordia Sagittaria (66 vols.), Fossalta di Portogruaro (58 vols.), Pramaggiore e frazioni; also holds occasional Friulian/Gorizia folders. |
| **Archivio di Stato di Udine** (`archivio=166`) | *Stato civile napoleonico* (1806–1815) & *Stato civile italiano* (1871–1900) | Holds 1806–1815 Napoleonic registers for **both** Udine and modern **Pordenone** province, including **Fiume Veneto** (*Fiume*, *Bannia*, *Cimpello*). |
| **Archivio di Stato di Pordenone** | *Ufficio di leva* (1890–1939; archive holds 1884–1954) | No civil registers on Antenati for 1806–1815 — use **AS Udine** for Napoleonic Pordenone records. |
| **Archivio di Stato di Treviso** (`archivio=259`) | *Stato civile napoleonico* (1806–1815) | 1816–1870 kept by Catholic parish priests (see dioceses/parishes). |
| **Archivio di Stato di Gorizia** | Limited selection (Prefettura/Comune di Gorizia, select Napoleonic) | Former Habsburg territory (*Litorale Austriaco*); full Italian *stato civile* began after WWI. |
| **Archivio di Stato di Trieste** (`archivio=165`) | *Stato civile italiano* (post-WWI, incl. territories now in Slovenia) | Habsburg *Litorale Austriaco* prior to 1918. |

* **Restoration Gap (1815–1870):** In Lombardy-Venetia, Austria returned vital registration to Catholic priests (marriages from July 1, 1815; births/deaths from Jan 1, 1816). Two copies were made (parish + diocesan curia). Thus 1816–1870 is mostly absent from *Portale Antenati* and must be sought in parish or diocesan archives.

## 3. Open Portals, Databases, and Technical Access

| Portal / Source | URL | Search / Technical Interface | Language | Access & Legal Limits |
|---|---|---|---|---|
| **Portale Antenati** | `https://antenati.cultura.gov.it/` | Faceted browse (`Trova i registri`), partial name index (`Trova i nomi`). **IIIF Image API 2.0:** `https://iiif-antenati.cultura.gov.it/iiif/2/{IMAGECODE}/full/full/0/default.jpg` (extract `IMAGECODE` from page view; direct manifest downloads on `dam-antenati.cultura.gov.it` are restricted). | IT (UI: IT/EN/DE/FR/ES/PT) | Free, no login. Statutory embargo: **100 yrs** births, **70 yrs** marriages & deaths. |
| **FamilySearch (Italy)** | `https://www.familysearch.org/` | Catalog search by *comune*. Key collections: *Pordenone Civil Reg. (Tribunale) 1871–1911* (unindexed scans incl. Fiume Veneto); *Udine Civil Reg. (State Archive) 1806–1815, 1871–1946* (`1939238`); *Treviso Civil Reg. 1871–1941* (`1947831`); *Trieste Civil Reg. 1924–1944* (`2684447`); *Pola & Trieste Catholic Church Records 1593–1941* (`2152685`). | IT, LA | Free account required; some films restricted to FS Centers / Affiliate Libraries. |
| **Friuli in Prin** | `https://friulinprin.cultura.gov.it/` | Web form by surname/municipality + `/surnames-diffusion` + *soprannomi* (nicknames) dictionary. Based on *Liste di leva* (Udine & Pordenone). Text only, no API/scans. | IT (UI: IT/EN) | Free; covers birth cohorts **1846–1900**. |
| **Ufficio di Leva di Venezia** | `https://leva.archiviodistatovenezia.it/` | Text-searchable conscription database (name, parents, birth date/place, residence, occupations of recruit & father). No API/IIIF. | IT | Free; **70-year** cutoff from recruit's birth year. |
| **AS Padova (Leva & Catasto)** | `https://aspd.cultura.gov.it/aggiornamento-in-corso/` | Conscription (Padova 1846+, Rovigo 1851+) and historical cadastre (1815–1873). | IT | Free, requires password registration. |
| **AS Gorizia (Digital)** | `https://archiviodistatogorizia.cultura.gov.it/` | Open web browse of digitized cadastral maps (*mappe catastali*), *ruoli matricolari*, *libri dei fuochi* (hearth tax), inheritance files (*ventilazioni*), PDF inventories. | IT, DE, LA | Open access, no API. |
| **AS Trieste (Ricerche)** | `https://archiviodistatotrieste.it/servizi/guida-alle-ricerche/ricerche-anagrafiche/` | Guides and scans of military *fogli matricolari* (Trieste, Pola) by cohort and surname. | IT, DE | Open access, no API. |
| **BeWeB (CEI)** | `https://www.beweb.chiesacattolica.it/` | National Catholic ecclesiastical inventory (earliest parish book years, diocesan mergers, archive locations). No register scans. | IT | Open inventory. |
| **SIUSA / Ecclesiae Venetae** | `https://siusa-archivi.cultura.gov.it/` | Archival inventory (`pagina.pl`) covering Veneto dioceses and pre-unification FVG registers (incl. Concordia-Pordenone). | IT (partial EN) | Open inventory, no scans. |
| **Genealogie Friulane** | `https://www.genealogiefriulane.it/humogen/index.php?page=cms_pages&select_page=141` | Volunteer directory of transcribed FVG parish books (e.g., Preone, Raveo, Spilimbergo 1534–1603, Remanzacco 1846+, Trieste families). Does not cover Fiume Veneto or Portogruaro. | IT, LA | Free. |

## 4. Migration & Onomastic Notes (Italy -> Kingdom of Hungary)

* **No centralized passport/emigration databases exist online** for 17th–18th century migration from Veneto/Friuli to Hungary (Antenati emigration sets cover late-19th/early-20th century port records like Genoa, Naples, Turin). Trace migration indirectly via *stati delle anime* absence notes, Hungarian marriage entries (*oriundus ex...*, *Italus*, *Venetus*), guild/estate accounts, and diocesan marriage dispensations.
* **Latin homograph warning:** Miller-related surnames collide with the Latin verb *molere* ("to grind") in its 3rd-person plural forms and with Lombard dialect miller terms. Always verify OCR hits visually against the scan.
