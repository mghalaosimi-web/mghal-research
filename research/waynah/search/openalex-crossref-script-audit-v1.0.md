# OpenAlex / Crossref Search Pipeline Audit v1.0

**Date:** 2026-12-23  
**Files read:** `run_openalex_waynah.py`, `run_crossref_waynah.py`, `audit_aleryani_crosswalk.py`, `open-access-search-queries.json`, database execution log v0.4 and search logs v1.0/v1.1.

## 1. Search strategy asset

`open-access-search-queries.json` contains all fourteen domains A–N and both English and Arabic query strings. The query definitions are present and useful; the execution scripts do not currently consume both languages.

## 2. OpenAlex script findings

The script:
- loops through the fourteen domains;
- uses only `q["en"]` and ignores `q["ar"]`;
- filters from 2015 and OA=true;
- uses cursor pagination, with a default of two pages per domain from CLI (maximum passed value is user-controlled);
- selects ID, DOI, title, year, type, OA metadata, primary location and authorship;
- writes one CSV and prints the final row count.

Gaps:
- no raw JSON response preservation;
- no query-level result total from API `meta.count`;
- no saved request URL/query, timestamp, cursor history or per-domain count;
- no error table in output (errors only print to console);
- no deduplication or cross-language query comparison;
- no independent check that OA URLs resolve to the cited full text;
- only first five authors are retained.

The script can support discovery, but its output alone is not a complete auditable search record.

## 3. Crossref script findings

The script:
- searches one English query per domain;
- requests a fixed 50 records per domain;
- filters from 2015;
- requires `CROSSREF_MAILTO`;
- writes DOI metadata to CSV and labels the access note "Free Metadata Only".

Gaps:
- no Arabic query execution;
- no cursor/offset pagination and no `message.total-results` saved;
- no raw JSON preservation;
- no request URL, query date/time, response headers or per-domain error file;
- 50 records can truncate a domain result set;
- metadata retrieval is not open-full-text retrieval.

The script's 50-row output must not be interpreted as the total number of Crossref results.

## 4. Aleryani DOI auditor findings

`audit_aleryani_crosswalk.py` extracts unique DOI strings from the Markdown crosswalk and queries OpenAlex one DOI at a time. It does not ensure one output row per the 41 original records; records without DOI strings disappear. It does not preserve the original Aleryani record ID or match evidence. Its "Paywalled / Unverified" label combines closed access, DOI-not-found and API errors, which are different states. It writes to the current working directory and does not save a run log or raw API response.

The existing CSV audit is more informative than rerunning this script unchanged; do not replace the manual audit with this output.

## 5. Existing search logs — actual counts

- `free-search-execution-log-v1.0.csv`: 26 rows; 24 Google Search (Web Index) runs with 131 records retrieved and 86 entries marked as free full text found; one GitHub static browse; one IJSRP static browse.
- `free-search-execution-log-delta-v1.1.csv`: 8 web-search rows; 8 records retrieved and 7 marked as free full text found.
- Visible result-count values are blank in the parsed rows; the counts above are retrieved-record counters, not search-engine total result counts.
- The logs document open-web discovery, not formal Scopus/WoS/IEEE/ACM exports.

## 6. Corpus reconciliation

- Unified evidence register v1.1: 64 rows = 44 primary + 20 supplemental.
- Duplicate flags in the 64-row register: 59 no exact/family match recorded, 3 same-publication-family, 2 confirmed-same-record.
- Duplicate-family crosswalk v1.0: four relationship rows; original record IDs remain preserved.
- Aleryani audit v1.2: 41 backward-citation leads. Legal full-text status: 13 Verified, 8 Candidate, 17 Unverified, 2 Unavailable, 1 Candidate author-hosted. Canonical metadata is not independently verified for all 41; sample independence is not assessed for all 41.
- The 41 leads are not eligible studies. The 64-row register is not fully deduplicated or screened.

## 7. Required next execution

After MR-01 approval:
1. amend the OpenAlex script to execute both language fields, save raw JSON per domain/query/page and a run manifest;
2. amend Crossref to save raw JSON, total-results, pagination and error log, with polite-pool mailto only when supplied;
3. run both services on the same frozen query set, with query-level counts and timestamps;
4. retain all raw exports; deduplicate only in working copies;
5. map every Aleryani row to its canonical metadata and DOI; do not let DOI-only extraction drop records;
6. reconcile all new results against original IDs before screening.

**Gate decision:** G2/G3 remain Blocked/Partial. No complete OpenAlex or Crossref API export was generated in this pass.


## 8. Duplicate script copies

The repository contains top-level and `free-ecosystem/scripts/` copies of the OpenAlex, Crossref and Aleryani auditor scripts. Each pair differs only by one trailing newline byte (top-level files are one byte larger); the executable logic is otherwise identical. Treat them as duplicate copies, not separate search implementations.
