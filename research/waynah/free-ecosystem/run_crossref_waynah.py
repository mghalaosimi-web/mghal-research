#!/usr/bin/env python3
"""
WAYNAH — Reproducible Crossref Polite Pool Search Script (Dec 2025 / July 2026 limits: 10 req/s w/ mailto)
Note: Crossref returns METADATA ONLY — verify OA full text separately via OpenAlex / publisher / CORE.
Usage:
  export CROSSREF_MAILTO="your_email@example.com"
  python3 run_crossref_waynah.py --queries ../open-access-search-queries.json --out crossref_metadata.csv
"""
import argparse, csv, json, os, time, urllib.parse, urllib.request

def search_crossref(domain, query, mailto, rows=50):
    params = {
        "query": query,
        "filter": "from-pub-date:2015-01-01",
        "rows": rows,
        "mailto": mailto,
    }
    url = "https://api.crossref.org/works?" + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, headers={"User-Agent": f"WAYNAH-Research/1.0 (mailto:{mailto})"})
    with urllib.request.urlopen(req, timeout=30) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    out = []
    for item in data.get("message", {}).get("items", []):
        title = (item.get("title") or [""])[0]
        container = (item.get("container-title") or [""])[0]
        year = ""
        dp = item.get("issued", {}).get("date-parts", [[""]])
        if dp and dp[0]:
            year = dp[0][0]
        out.append([domain, item.get("DOI", ""), title, year, item.get("type", ""), container, item.get("URL", ""), "Free Metadata Only"])
    time.sleep(0.25)
    return out

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--queries", required=True)
    ap.add_argument("--out", default="crossref_metadata.csv")
    args = ap.parse_args()
    mailto = os.environ.get("CROSSREF_MAILTO", "").strip()
    if not mailto:
        raise SystemExit("Set CROSSREF_MAILTO environment variable to use Crossref Polite Pool.")
    with open(args.queries, "r", encoding="utf-8") as f:
        qdata = json.load(f)
    all_rows = []
    for dom, q in qdata["domains"].items():
        print(f"Searching Crossref domain {dom}...")
        try:
            all_rows.extend(search_crossref(dom, q["en"], mailto))
        except Exception as e:
            print(f"  ERROR on {dom}: {e}")
    with open(args.out, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f)
        w.writerow(["Domain", "DOI", "Title", "Year", "Type", "Venue", "URL", "Access_Note"])
        w.writerows(all_rows)
    print(f"Done. Wrote {len(all_rows)} metadata rows to {args.out}")

if __name__ == "__main__":
    main()
