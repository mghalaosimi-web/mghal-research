# WAYNAH — Candidate Register Record-Level Duplicate Audit v0.1
**Date:** 2026-12-21  
**Research ID:** MGHAL-RESEARCH-002  
**Input:** `research/waynah/screening/candidate-source-register-v0.1.md` (main; fetched from current repository state)  
**Input blob SHA:** `7f36157cdf4a99d5fab5a287bdf30e5ea15d45d8`

## Scope and non-claims
This audit is restricted to the 39 data rows in section 2 (“Candidate register”), ending before section 3. It does not treat the register as a literature corpus, raw search export, or PRISMA population. No new source discovery records, manuscript text, or source dispositions were changed.

## Deterministic procedure
1. Parse only Markdown table rows in section 2, excluding header and separator.
2. Check candidate ID uniqueness exactly.
3. Normalize DOI values when present: lowercase; remove DOI URL/prefix and whitespace; trim trailing punctuation. Exact normalized DOI equality is a duplicate candidate key.
4. Normalize the displayed candidate-source string using Unicode lowercase; remove Markdown emphasis/code markers; replace every non-letter/non-number run with one space; collapse whitespace.
5. Compare normalized displayed strings exactly. This is a narrow exact-string check, not semantic title matching.
6. Where source labels visibly describe the same named publication despite differing author/publisher prefixes, record a manual possible-alias flag; do not merge without primary metadata confirmation.

## Results on records actually present
- Candidate rows parsed: **39**.
- Non-empty IDs: **39**; unique IDs: **39**; repeated IDs: **0**.
- DOI-bearing rows: **15**; exact normalized DOI collision groups: **0**.
- Rows without a DOI in the displayed register string: **24**.
- Exact normalized displayed-source-string collision groups: **0**.

### Manual possible-alias requiring confirmation
- **WEB2-001** — Junga (2025), *Fostering Opportunities for E-Commerce Growth in Yemen*, Sana'a Center.
- **WEB6-008** — Sana'a Center (2025), *Fostering Opportunities for E-Commerce Growth in Yemen*.

The publication title and year appear to describe the same report with different attribution formatting. Treat as a **possible same-publication alias**, not a confirmed duplicate, until the report's title page/canonical landing-page metadata and publication identifier are compared. Preserve both register rows and provenance for now.

### Existing sample-dependence flag (not a duplicate-record finding)
The pilot log already flags Murshed (2023) and Murshed & Ugurlu (2023) as a likely shared-sample family (both reported n=395 and overlapping fieldwork periods). This is a study/sample-dependence issue, not proof that the two bibliographic records are duplicates. Keep both records visible and do not count them as independent samples absent respondent-cohort evidence.

## Interpretation
This audit finds no exact ID, DOI, or normalized displayed-string duplicate inside this register snapshot. It identifies one plausible publication alias for manual resolution. It does **not** establish corpus-wide deduplication: there are no complete Scopus, Web of Science, IEEE Xplore or ACM Digital Library exports in the documented database execution log, and this register is a pre-screening inventory only.

## Reproducibility limits
- The DOI scan can only detect DOI strings present in the candidate-source cell; missing DOI metadata may conceal duplicate publications.
- Exact string matching does not detect translated titles, abbreviated titles, conference-to-journal extensions, author-order changes, preprint/published pairs, corrections, or reports with alternate titles.
- No fuzzy-match threshold was used to auto-merge records. Similarity-only candidates require human review against actual metadata.
- No title/abstract or full-text exclusion decisions were added by this audit. Only sources actually inspected in the existing pilot retain their prior dispositions.

## Disposition
**G4 remains incomplete. G5 remains pilot-only.** The 39-row count is a register integrity count only, never a literature-corpus or PRISMA count.

No paid tools or services were used.
