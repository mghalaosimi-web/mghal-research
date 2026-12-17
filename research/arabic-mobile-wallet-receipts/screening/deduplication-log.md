# Deduplication Log

**Status:** Preliminary identity reconciliation only  
**Updated:** 2026-12-18

## Rules to apply to database exports

1. Preserve each original database export unchanged.
2. Normalize DOI by lowercasing and removing `https://doi.org/`, `http://dx.doi.org/`, whitespace, and trailing punctuation.
3. Exact DOI match is a duplicate candidate; confirm title and publication identity.
4. If DOI is absent, normalize title (Unicode normalization, lowercase, punctuation/whitespace normalization), then compare first author and year.
5. Manually review conference-to-journal extensions, preprint-to-publication pairs, dataset paper-to-dataset-card pairs, and translated titles.
6. Retain the most complete canonical bibliographic record; preserve all source-database provenance in a separate field.
7. Do not deduplicate distinct studies merely because they use the same dataset.

## Identity decisions already supported by inspected records

| Canonical record | Related record/page | Treatment |
|---|---|---|
| Abdallah et al. (2024), CORU / ReceiptSense | GitHub and Hugging Face dataset cards | One research work; repository cards are resource locations, not additional papers |
| Mesabah et al. (2026), GAIDA | AraReceipt dataset card | One research work plus one dataset artifact |
| Martínez Tornés et al. (2023), Find it again! | Project page and DOI/publisher metadata | One research work/dataset, multiple verification sources |
| Gowtham et al. (2026), FORENSIQ | IEEE Xplore and proceedings/author metadata | One publication, multiple metadata sources |
| Nandanwar et al. (2020) | ICPR 2018 contest dataset | One paper using a benchmark subset; benchmark is not a second publication by the same authors |

## Current counts

- Existing bibliography records: 19.
- Additional records discovered in the latest web pass: 3 (one grey-literature disclosure, one screenshot-forensics article candidate, one model card).
- Confirmed duplicate pairs within a database export: **not available**.
- Database-export records processed: **0**.
- PRISMA duplicates removed: **not reportable**.

Do not use the count of identity relationships above as a PRISMA duplicate-removal count.
