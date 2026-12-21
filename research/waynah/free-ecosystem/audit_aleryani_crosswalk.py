#!/usr/bin/env python3
"""
WAYNAH — Local Aleryani (2020) 41-Record Crosswalk Free-Access Auditor
Reads the local markdown crosswalk, extracts DOIs (10.xxxx/...), and checks OpenAlex for legal OA full-text links.
Usage:
  export OPENALEX_API_KEY="your_free_key"
  python3 audit_aleryani_crosswalk.py ../../screening/yemen-egov-2020-review-41-records-crosswalk-v0.1.md
"""
import csv, json, os, re, sys, time, urllib.parse, urllib.request

DOI_RE = re.compile(r"10\.\d{4,9}/[-._;()/:A-Z0-9]+", re.I)

def check_openalex_doi(doi, api_key):
    url = f"https://api.openalex.org/works/https://doi.org/{urllib.parse.quote(doi)}"
    if api_key:
        url += f"?api_key={urllib.parse.quote(api_key)}"
    req = urllib.request.Request(url, headers={"User-Agent": "WAYNAH-Audit/1.0"})
    try:
        with urllib.request.urlopen(req, timeout=20) as resp:
            d = json.loads(resp.read().decode("utf-8"))
        oa = d.get("open_access") or {}
        loc = d.get("primary_location") or {}
        return d.get("title", ""), d.get("publication_year", ""), oa.get("is_oa", False), oa.get("oa_status", ""), oa.get("oa_url", ""), loc.get("pdf_url", "")
    except Exception as e:
        return "", "", False, f"ERROR:{e}", "", ""

def main():
    if len(sys.argv) < 2:
        raise SystemExit("Pass path to yemen-egov-2020-review-41-records-crosswalk-v0.1.md")
    md_path = sys.argv[1]
    api_key = os.environ.get("OPENALEX_API_KEY", "").strip()
    text = open(md_path, "r", encoding="utf-8").read()
    dois = sorted(set(d.rstrip(".,;)|]") for d in DOI_RE.findall(text)))
    print(f"Found {len(dois)} unique DOIs in {md_path}")
    rows = []
    for doi in dois:
        title, year, is_oa, status, oa_url, pdf_url = check_openalex_doi(doi, api_key)
        rows.append([doi, title, year, "Open Access" if is_oa else "Paywalled / Unverified", status, oa_url, pdf_url])
        time.sleep(0.35)
    out = "aleryani-41-free-access-audit-auto.csv"
    with open(out, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f)
        w.writerow(["DOI", "Title", "Year", "Audit_Access_Status", "OpenAlex_OA_Status", "OA_URL", "PDF_URL"])
        w.writerows(rows)
    print(f"Wrote {len(rows)} audited DOI records to {out}")

if __name__ == "__main__":
    main()
