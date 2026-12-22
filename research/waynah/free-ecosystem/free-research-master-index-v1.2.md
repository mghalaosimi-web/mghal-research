# WAYNAH — Free Research Ecosystem Master Index v1.1 (Reconciliation)

**Date:** 2026-12-22  
**Supersedes:** v1.0 for operational counts only; v1.0 is preserved unchanged.  
**Governing protocol:** Comprehensive Research Plan v2.1 (unchanged).

## Verified repository inventory

The GitHub repository contains 40 data rows in `free-fulltext-source-inventory-v1.0.csv`, 26 search-log rows in `free-search-execution-log-v1.0.csv`, 12 rows in `paywalled-and-unavailable-sources-v1.0.csv`, and 41 review-reported leads transcribed from the Aleryani (2020) tables in the new crosswalk reconstruction file.

These counts describe file rows only. They do **not** mean 40 fully verified legal full texts, 26 comprehensive database searches, 12 uniformly paywalled works, or 41 independently verified studies.

## Current status

| Component | Repository/file status | Evidence status |
|---|---|---|
| Core inventory | 40 records present | Mixed source types; record-level verification remains open |
| Search log | 26 rows present | Search coverage and reproducibility not independently validated |
| Paywalled/unavailable register | 12 rows present | Each access classification needs source-level confirmation |
| Aleryani review leads | 41 table entries transcribed | Bibliographic matching, full-text retrieval and sample-independence checks remain open |
| Domain matrix | v1.0 retained | Counts and coverage labels require recalculation; G=0 must not be treated as a proven absence |
| Automation scripts | 3 scripts under scripts/ plus 3 root copies | Not executed; duplicates not yet reconciled |

## Files

- `free-fulltext-source-inventory-v1.0.csv`
- `free-search-execution-log-v1.0.csv`
- `paywalled-and-unavailable-sources-v1.0.csv`
- `aleryani-41-free-access-audit-v1.0.csv` (historical preliminary audit; do not treat as final mapping)
- `aleryani-41-crosswalk-reconstruction-v1.0.csv` (41 leads transcribed from the review tables; not a completed bibliographic audit)
- `free-evidence-coverage-matrix-v1.0.md` (historical snapshot; caveats apply)
- `free-ecosystem-audit-v1.0.md` (structural and consistency audit)
- `free-ecosystem-reconciliation-v1.1.md` (current reconciliation decisions)

## Rules

1. Preserve original v1.0 files and historical dates.
2. Do not call a repository row a verified full text until the URL, actual full text, legal basis/licence, and claim-supporting passage have been checked.
3. Do not count Aleryani's 41 reported works as included studies or as 41 independent peer-reviewed papers.
4. Do not declare domain G absent based only on the current inventory.
5. Do not run scripts over existing output paths; use new output filenames and inspect code first.
6. The research remains independent of the WAYNAH software product. The governing plan v2.1 is unchanged.


---

## Addendum — Evidence update v1.2 (2026-12-22)

This addendum preserves the v1.1 index and records the additional work without rewriting the original snapshot.

### Current reconciled counts

| Artifact | Current count | Interpretation |
|---|---:|---|
| Full-text source inventory v1.0 | 40 | Original inventory records |
| Full-text source inventory v1.1 | 44 | 40 retained + 4 added (WYN-FT-041–044) |
| Historic search execution log v1.0 | 26 | Earlier recorded searches; not retroactively changed |
| Search execution log delta v1.1 | 8 | New searches SR-027–SR-034 on 2026-12-22 |
| Aleryani crosswalk | 41 | Review-reported backward-citation leads, not 41 verified included studies |

### New files

- free-fulltext-source-inventory-v1.1.csv
- free-search-execution-log-delta-v1.1.csv
- aleryani-review-source-verification-v1.1.md
- coverage-evidence-update-v1.1.md
- ../analysis/parallel-work-consolidated-report-v1.0.md

### New evidence classes

The four additional records comprise two official statistical products (CSO/UNICEF MICS report and UNICEF MICS-EAGLE factsheet), one IGC telecommunications sector research report, and one Sana’a Center e-commerce policy brief. They are not four peer-reviewed journal studies. Household device ownership and student internet access indicators must retain their denominators, time periods and definitions.

### Status

The Aleryani article itself is verified as a historical review source; the 41 records it lists remain subject to individual primary-source matching. The domain G gap remains open and is not proven by an empty matrix cell. No PRISMA completion, fieldwork, GIS validation, or final submission readiness is claimed.
