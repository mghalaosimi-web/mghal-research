# WAYNAH — Corrected Duplicate and Publication-Family Reconciliation v1.1

**Date:** 2026-12-23  
**Scope:** Main inventory v1.1 (44 records) plus supplemental discovery inventory (20 records). All 64 input records are preserved.

## Important correction to v1.0

The first automated reconciliation used a title-normalization rule that removed Arabic letters. That caused unrelated Arabic titles to collapse to an empty normalized title and produced false duplicate flags. Therefore the four duplicate flags in v1.0 must not be used. The v1.0 files remain preserved as historical artifacts, but this corrected v1.1 register supersedes their duplicate classification.

The corrected matching rule preserves Unicode letters and numbers, checks exact DOI, normalized URL, and normalized title, and then adds a separate human-reviewed publication-family layer.

## Results

- Input records retained: **64** (44 main + 20 supplemental).
- Confirmed same-record / same-report duplicate: **1 relationship** (IGC report).
- Confirmed same publication family with three discovery rows: **1 family** (Sana'a Center e-commerce policy brief).
- Canonical unique works among these two reviewed clusters: **2**, not 5.
- Other records remain unadjudicated; absence of a match does not prove uniqueness.

## Adjudicated clusters

### DUP-IGC-001 — IGC telecommunications report

Canonical record: WYN-FT-043. WYN-ADD-012 is the same report record reached through the same IGC landing page. The IGC page identifies the project report as published 15 August 2023, names Saleh Fadhl and Camilla Sacchetto, and links the February 2023 final report PDF. The page also lists a separate policy brief; that brief is a distinct publication and must not be confused with the full report.

Primary evidence:
- https://www.theigc.org/publications/reforming-yemens-telecommunications-sector
- https://www.theigc.org/sites/default/files/2023-08/Fadhl%20and%20Sacchetto%20Final%20report%20February%202023_EN_0.pdf

### FAMILY-ECOM-001 — Sana'a Center / RYE e-commerce policy brief

Canonical record: WYN-FT-005. WYN-FT-044 and WYN-ADD-010 are alternate discovery records for the same work. Sana'a Center and CARPO identify the publication as Aylin Junga's Rethinking Yemen's Economy Policy Brief No. 35, dated 15 September 2025. WYN-FT-044's 2024 date and generic organization authorship are inconsistent with the primary publisher record and must not be carried into the canonical citation.

Primary evidence:
- https://sanaacenter.org/publications/policy-research/25516
- https://carpo-bonn.org/en/publications/carpo-cooperations/fostering-opportunities-for-e-commerce-growth-in-yemen
- https://sanaacenter.org/files/RYE_E_Commerce_in_Yemen_NO35_en.pdf

## Output interpretation

The corrected register marks both sides of each relationship and retains original IDs, file provenance, and source fields. It does not delete or merge source records. The relationship crosswalk records canonical IDs and counting rules.

This is not a complete deduplication of the 64-record corpus. Exact title/URL/DOI matching can miss translated titles, variant editions, alternate URLs, and related outputs. Human adjudication remains required for all remaining records and publication families.

## Files

- `unified-evidence-register-v1.1.csv` — corrected Unicode-aware record register.
- `duplicate-publication-family-crosswalk-v1.0.csv` — adjudicated relationships and canonical records.
- This report.

## Preservation

Original v1.0 unified register, original 44-row and 20-row input inventories, master index v1.4, and governing protocol v2.1 remain unchanged. No product repository was touched.
