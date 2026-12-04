"""Last 2 species: search Commons by title search."""
import requests, os, time

OUTPUT_DIR = os.path.join("public", "images", "species")
HEADERS = {"User-Agent": "SIMAKSI-Bot/1.0 (academic capstone project)"}
COMMONS_API = "https://commons.wikimedia.org/w/api.php"

SEARCH = {
    "kijang-muntjak": "Muntiacus muntjak",
    "beruk": "Macaca nemestrina",
}

for slug, query in SEARCH.items():
    existing = [f for f in os.listdir(OUTPUT_DIR) if f.startswith(slug + ".")]
    if existing:
        print(f"[SKIP] {slug}")
        continue

    print(f"[SEARCH] {slug}: {query}")

    # Search Commons for files
    params = {
        "action": "query",
        "list": "search",
        "srsearch": query,
        "srnamespace": "6",
        "srlimit": "10",
        "format": "json",
    }
    resp = requests.get(COMMONS_API, params=params, headers=HEADERS, timeout=30)
    data = resp.json()
    results = data.get("query", {}).get("search", [])

    print(f"  Found {len(results)} results:")
    for r in results[:5]:
        title = r["title"]
        print(f"    {title}")

    # Try to get image from first result that's a jpg/png
    for r in results:
        title = r["title"]
        if not any(title.lower().endswith(ext) for ext in [".jpg", ".jpeg", ".png"]):
            continue

        params2 = {
            "action": "query",
            "titles": title,
            "prop": "imageinfo",
            "iiprop": "url",
            "iiurlwidth": "800",
            "format": "json",
        }
        time.sleep(2)
        resp2 = requests.get(COMMONS_API, params=params2, headers=HEADERS, timeout=30)
        data2 = resp2.json()
        pages = data2.get("query", {}).get("pages", {})

        for pid, pdata in pages.items():
            ii = pdata.get("imageinfo", [{}])[0]
            img_url = ii.get("thumburl") or ii.get("url")
            if img_url:
                print(f"  Downloading: {title}")
                time.sleep(3)
                filepath = os.path.join(OUTPUT_DIR, f"{slug}.jpg")
                dl = requests.get(img_url, timeout=60, stream=True, headers=HEADERS)
                if dl.status_code == 200:
                    with open(filepath, "wb") as f:
                        for chunk in dl.iter_content(8192):
                            f.write(chunk)
                    print(f"  OK: {os.path.getsize(filepath)//1024} KB")
                    break
                else:
                    print(f"  Download: {dl.status_code}")
        else:
            continue
        break

    time.sleep(5)

print("\nAll files:")
for f in sorted(os.listdir(OUTPUT_DIR)):
    print(f"  {f} ({os.path.getsize(os.path.join(OUTPUT_DIR, f))//1024} KB)")
