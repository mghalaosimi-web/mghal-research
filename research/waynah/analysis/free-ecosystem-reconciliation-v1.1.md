# WAYNAH — Free Ecosystem Reconciliation v1.1

**Date:** 2026-12-22  
**Scope:** Reconcile counts and status claims across the free-ecosystem package.  
**Preservation:** All v1.0 source files remain unchanged. No change to Comprehensive Research Plan v2.1.

## Directly observed counts

| File | Count | Interpretation |
|---|---:|---|
| free-fulltext-source-inventory-v1.0.csv | 40 rows | Heterogeneous source inventory; not 40 verified academic articles |
| free-search-execution-log-v1.0.csv | 26 rows | Logged search actions; not proof of exhaustive search |
| paywalled-and-unavailable-sources-v1.0.csv | 12 rows | Mixed unavailable, paywalled, metadata-only and excluded classifications |
| Aleryani (2020) source tables | 41 leads | Backward-citation leads, not independent included studies |
| aleryani-41-free-access-audit-v1.0.csv | 1 parent + 6 preliminary candidates + 35 placeholders | Historical preliminary file; not a complete crosswalk |

## Reconciliation decisions

- Use 40 / 26 / 12 / 41 only with the definitions above.
- Retain 35 and 18 as historical counts appearing in v1.0, but mark them superseded for current file-row counts.
- The new 41-row transcription is based on the Crosswalk and Source Retrieval Round 34. It preserves author/title/year as reported and explicitly marks canonical metadata, full-text access and sample independence as unassessed.
- Do not map the old ALU-01..ALU-06 candidate IDs to the new sequential list without an explicit title-level match. The old identifiers are retained as historical audit identifiers.
- The matrix's G=0 means zero currently classified specialist Yemen tourism sources in that inventory snapshot. It does not establish that no such literature exists.
- The 40 inventory rows must be checked individually for source identity, full-text availability, legal access basis, source type, claim support and methodological quality.
- The three root-level script copies remain untouched until their contents and references are compared against the copies under scripts/.

## Evidence boundaries

No script was run. No new API result was collected. No DOI or publisher metadata was independently resolved for all 41 leads. No GIS validation, fieldwork, PRISMA count, or quality appraisal was performed in this reconciliation.

## Next gate

Proceed with record-by-record bibliographic matching for the 41 leads, then full-text access verification. Keep uncertain records as unresolved rather than guessing.
