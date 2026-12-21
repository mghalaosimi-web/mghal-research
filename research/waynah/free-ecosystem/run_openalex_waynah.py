#!/usr/bin/env python3
"""
WAYNAH — Reproducible OpenAlex Free OA Search Script (2026 API compliant)
Usage:
  export OPENALEX_API_KEY="your_free_email_verified_key"   # optional but recommended ($1/day free budget)
  python3 run_openalex_waynah.py --queries ../open-access-search-queries.json --out openalex_waynah_results.csv
"""
import argparse, csv, json, os, time, urllib.parse, urllib.request

def fetch_domain(domain, query, api_key, max_pages=3):
    results = []
    cursor = "*"
    for _ in range(max_pages):
        params = {
            "search": query,
            "filter": "from_publication_date:2015-01-01,open_access.is_oa:true",
            "per_page": 100,
            "cursor": cursor,
            "select": "id,doi,title,publication_year,type,open_access,primary_location,authorships"
        }
        if api_key:
            params["api_key"] = api_key
        url = "https://api.openalex.org/works?" + urllib.parse.urlencode(params)
        req = urllib.request.Request(url, headers={"User-Agent": "WAYNAH-Academic-Research/1.0"})
        with urllib.request.urlopen(req, timeout=30) as resp:
            data = json.loads(resp.read().decode("utf-8"))
        for w in data.get("results", []):
            oa = w.get("open_access") or {}
            loc = w.get("primary_location") or {}
            src = (loc.get("source") or {}).get("display_name", "")
            authors = "; ".join(a.get("author", {}).get("display_name", "") for a in (w.get("authorships") or [])[:5])
            results.append([
                domain, w.get("id", ""), w.get("doi", ""), w.get("title", ""),
                authors, w.get("publication_year", ""), w.get("type", ""), src,
                oa.get("oa_status", ""), oa.get("oa_url", ""), loc.get("pdf_url", "")
            ])
        cursor = (data.get("meta") or {}).get("next_cursor")
        if not cursor:
            break
        time.sleep(0.5 if api_key else 1.1)  # stay well under 2026 rate caps
    return results

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--queries", required=True)
    ap.add_argument("--out", default="openalex_waynah_results.csv")
    ap.add_argument("--pages", type=int, default=2)
    args = ap.parse_args()
    api_key = os.environ.get("OPENALEX_API_KEY", "").strip()
    with open(args.queries, "r", encoding="utf-8") as f:
        qdata = json.load(f)
    rows = []
    for dom, q in qdata["domains"].items():
        print(f"Searching OpenAlex domain {dom}...")
        try:
            rows.extend(fetch_domain(dom, q["en"], api_key, args.pages))
        except Exception as e:
            print(f"  ERROR on {dom}: {e}")
    with open(args.out, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f)
        w.writerow(["Domain", "OpenAlex_ID", "DOI", "Title", "Authors", "Year", "Type", "Venue", "OA_Status", "OA_URL", "PDF_URL"])
        w.writerows(rows)
    print(f"Done. Wrote {len(rows)} OA records to {args.out}")

if __name__ == "__main__":
    main()
