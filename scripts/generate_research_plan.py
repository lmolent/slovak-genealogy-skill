#!/usr/bin/env python3
"""Generate Central European surname seed variants, API URLs, and browser targets."""

from __future__ import annotations

import argparse
import json
import sys
import unicodedata
from urllib.parse import quote_plus, urlencode


def strip_diacritics(text: str) -> str:
    normalized = unicodedata.normalize("NFKD", text)
    return "".join(ch for ch in normalized if not unicodedata.combining(ch))


def generate_orthographic_variants(surname: str) -> list[str]:
    """Generate common Central European orthographic seed variants.

    Combine these seed spellings with full Daitch-Mokotoff Soundex coding when
    matching across Slavic, Hungarian, German, and Polish archival indexes.
    """
    base = surname.strip()
    if not base:
        return []

    variants = {base, strip_diacritics(base)}
    lower = base.lower()

    replacements = [
        ("š", "sz"),
        ("š", "sch"),
        ("č", "cs"),
        ("č", "cz"),
        ("č", "tsch"),
        ("ž", "zs"),
        ("c", "tz"),
        ("v", "w"),
        ("j", "y"),
        ("i", "y"),
        ("k", "ck"),
        ("á", "a"),
        ("é", "e"),
        ("í", "i"),
        ("ó", "o"),
        ("ú", "u"),
        ("ľ", "l"),
        ("ť", "t"),
        ("ň", "n"),
        ("ď", "d"),
        ("ř", "rz"),
    ]

    for src, dst in replacements:
        if src in lower:
            replaced = lower.replace(src, dst)
            variants.add(replaced.capitalize())
            variants.add(strip_diacritics(replaced).capitalize())

    if lower.endswith("y"):
        variants.add((lower[:-1] + "i").capitalize())
    elif lower.endswith("i"):
        variants.add((lower[:-1] + "y").capitalize())

    return sorted(v for v in variants if v)


def build_plan(surname: str, place: str, year: int | None) -> dict[str, object]:
    variants = generate_orthographic_variants(surname)
    combined_query = f"{surname} {place}".strip()

    wikidata_search_url = (
        "https://www.wikidata.org/w/api.php?"
        + urlencode(
            {
                "action": "wbsearchentities",
                "search": place,
                "language": "sk",
                "format": "json",
            }
        )
    )

    wikidata_entities_template = (
        "https://www.wikidata.org/w/api.php?"
        + urlencode(
            {
                "action": "wbgetentities",
                "ids": "{QID}",
                "languages": "sk|hu|de|la|pl|en",
                "format": "json",
            }
        )
    )

    return {
        "input": {"surname": surname, "place": place, "year": year},
        "orthographic_variants": variants,
        "api_endpoints": {
            "wikidata_entity_search": wikidata_search_url,
            "wikidata_get_entities_template": wikidata_entities_template,
            "wikidata_sparql_portal": "https://query.wikidata.org/",
            "onb_api_portal": "https://api.onb.ac.at/",
            "onb_raw_ocr_txt_template": "https://api.onb.ac.at/rest/v1/ie/{ieId}/txt/{pageNumber}",
            "europeana_api_portal": "https://api.europeana.eu/",
            "familysearch_developer_portal": "https://developers.familysearch.org/",
        },
        "browser_urls": {
            "slovakiana_census": "https://slovakiana.sk/scitacie-harky",
            "scitacie_harky_index": "https://scitacieharky.sk/",
            "familysearch_church_1592_1935": "https://www.familysearch.org/en/search/collection/1554443",
            "familysearch_census_1869": "https://www.familysearch.org/sk/search/collection/1986782",
            "familysearch_urbar_1767_1775": "https://www.familysearch.org/search/catalog/668800",
            "familysearch_census_1828": "https://www.familysearch.org/search/catalog/231564",
            "hungaricana": "https://www.hungaricana.hu/en/",
            "arcanum_maps": "https://maps.arcanum.com/sk/",
            "geneteka_search": "https://geneteka.genealodzy.pl/index.php?op=gt&lang=eng",
            "szukaj_w_archiwach": "https://www.szukajwarchiwach.gov.pl/",
            "porta_fontium": "https://www.portafontium.eu/",
            "digitalni_knihovna_kramerius": "https://www.digitalniknihovna.cz/",
            "pamet_naroda": "https://www.pametnaroda.cz/",
            "arolsen_search": (
                f"https://collections.arolsen-archives.org/en/search?s={quote_plus(combined_query)}"
            ),
        },
    }


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Build Central European genealogy variants and target URLs."
    )
    parser.add_argument("--surname", required=True, help="Target ancestral surname")
    parser.add_argument("--place", default="Šumiac", help="Settlement or parish name")
    parser.add_argument("--year", type=int, default=None, help="Approximate event year")
    args = parser.parse_args()

    if not args.surname.strip():
        print("Error: --surname must be non-empty.", file=sys.stderr)
        return 1

    plan = build_plan(args.surname, args.place, args.year)
    print(json.dumps(plan, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
