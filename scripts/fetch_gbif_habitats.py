"""
Fetch real habitat occurrence data for SIMAKSI's 14 species from GBIF API.
Uses GBIF's free Occurrence Search API (no authentication required for search).
Filters to Sumatra bounding box only, with valid coordinates.

Output: habitat_occurrences.json (for Laravel seeder)
"""

import requests
import json
import time
import sys

# 14 spesies SIMAKSI dengan nama ilmiah
SPECIES_LIST = [
    {"slug": "harimau-sumatra", "scientific_name": "Panthera tigris sumatrae", "nama_umum": "Harimau Sumatra"},
    {"slug": "gajah-sumatra", "scientific_name": "Elephas maximus sumatranus", "nama_umum": "Gajah Sumatra"},
    {"slug": "tapir-asia", "scientific_name": "Tapirus indicus", "nama_umum": "Tapir Asia"},
    {"slug": "beruang-madu", "scientific_name": "Helarctos malayanus", "nama_umum": "Beruang Madu"},
    {"slug": "rusa-sambar", "scientific_name": "Rusa unicolor", "nama_umum": "Rusa Sambar"},
    {"slug": "babi-hutan", "scientific_name": "Sus scrofa", "nama_umum": "Babi Hutan"},
    {"slug": "kijang-muntjak", "scientific_name": "Muntiacus muntjak", "nama_umum": "Kijang Muntjak"},
    {"slug": "landak-raya", "scientific_name": "Hystrix brachyura", "nama_umum": "Landak Raya"},
    {"slug": "beruk", "scientific_name": "Macaca nemestrina", "nama_umum": "Beruk"},
    {"slug": "monyet-ekor-panjang", "scientific_name": "Macaca fascicularis", "nama_umum": "Monyet Ekor Panjang"},
    {"slug": "kuau-raja", "scientific_name": "Argusianus argus", "nama_umum": "Kuau Raja"},
    {"slug": "kambing-hutan-sumatra", "scientific_name": "Capricornis sumatraensis", "nama_umum": "Kambing Hutan Sumatra"},
    {"slug": "musang-leher-kuning", "scientific_name": "Martes flavigula", "nama_umum": "Musang Leher Kuning"},
    {"slug": "musang-akar", "scientific_name": "Paguma larvata", "nama_umum": "Musang Akar"},
]

# Sumatra bounding box (broad, filtered by country=ID)
SUMATRA_WKT = "POLYGON((95.0 -6.0, 106.0 -6.0, 106.0 6.0, 95.0 6.0, 95.0 -6.0))"

GBIF_API = "https://api.gbif.org/v1"


def get_species_key(scientific_name):
    """Resolve scientific name to GBIF taxon key."""
    url = f"{GBIF_API}/species/match"
    params = {"name": scientific_name, "strict": False}
    resp = requests.get(url, params=params, timeout=30)
    if resp.status_code == 200:
        data = resp.json()
        if data.get("matchType") != "NONE":
            return data.get("usageKey"), data.get("canonicalName", scientific_name)
    return None, scientific_name


def fetch_occurrences(taxon_key, scientific_name, limit=300):
    """Fetch occurrence records from GBIF within Sumatra bounding box."""
    url = f"{GBIF_API}/occurrence/search"
    params = {
        "taxonKey": taxon_key,
        "geometry": SUMATRA_WKT,
        "country": "ID",
        "hasCoordinate": "true",
        "hasGeospatialIssue": "false",
        "limit": min(limit, 300),
        "offset": 0,
    }

    all_records = []
    while len(all_records) < limit:
        params["offset"] = len(all_records)
        params["limit"] = min(300, limit - len(all_records))
        
        resp = requests.get(url, params=params, timeout=60)
        if resp.status_code != 200:
            print(f"  API error {resp.status_code}")
            break
        
        data = resp.json()
        results = data.get("results", [])
        if not results:
            break
        
        for r in results:
            lat = r.get("decimalLatitude")
            lng = r.get("decimalLongitude")
            if lat is not None and lng is not None:
                all_records.append({
                    "lat": round(lat, 6),
                    "lng": round(lng, 6),
                    "year": r.get("year"),
                    "basis": r.get("basisOfRecord"),
                    "dataset": r.get("datasetName", ""),
                    "locality": r.get("locality", ""),
                    "country": r.get("country", ""),
                    "gbif_id": r.get("key"),
                })
        
        if data.get("endOfRecords", True):
            break
        
        time.sleep(0.5)  # rate limit courtesy
    
    return all_records


def main():
    output = {}
    total = 0

    for sp in SPECIES_LIST:
        name = sp["scientific_name"]
        slug = sp["slug"]
        print(f"\n[{slug}] Searching GBIF for: {name}")

        taxon_key, matched_name = get_species_key(name)
        if taxon_key is None:
            # Try parent species name (without subspecies)
            parent_name = " ".join(name.split()[:2])
            print(f"  No exact match. Trying parent: {parent_name}")
            taxon_key, matched_name = get_species_key(parent_name)

        if taxon_key is None:
            print(f"  Could not resolve taxon key. Skipping.")
            output[slug] = {"scientific_name": name, "nama_umum": sp["nama_umum"], "gbif_taxon_key": None, "occurrences": [], "count": 0}
            continue

        print(f"  Matched: {matched_name} (key: {taxon_key})")

        records = fetch_occurrences(taxon_key, name, limit=100)
        print(f"  Found {len(records)} occurrence records in Sumatra")

        output[slug] = {
            "scientific_name": name,
            "nama_umum": sp["nama_umum"],
            "gbif_taxon_key": taxon_key,
            "gbif_matched_name": matched_name,
            "occurrences": records,
            "count": len(records),
        }
        total += len(records)

        time.sleep(1)  # rate limit

    # Save output
    output_path = "habitat_occurrences.json"
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(output, f, indent=2, ensure_ascii=False)

    print(f"\n{'='*60}")
    print(f"Total: {total} occurrence records across {len(SPECIES_LIST)} species")
    print(f"Saved to: {output_path}")
    
    # Summary
    print(f"\n{'Species':<30} {'Count':>6}")
    print("-" * 38)
    for slug, data in output.items():
        print(f"  {data['nama_umum']:<28} {data['count']:>6}")


if __name__ == "__main__":
    main()

