# WAYNAH — Pilot Eligibility and Deduplication Log v0.2
**Date:** 2026-12-20 | **Research ID:** MGHAL-RESEARCH-002
**Governing protocol:** research/waynah/protocol/comprehensive-research-plan-v2.1.md
**Supersedes:** v0.1 as the current pilot log; v0.1 retained.

## 1. Scope and explicit non-claims
This is a bounded source-level pilot update, not a completed systematic review, database search, corpus-wide title/abstract screening, or PRISMA flow. The 14-domain protocol remains frozen. Only records whose source descriptions or primary text were actually inspected are dispositioned below.

## 2. Inventory audit of the candidate register
On 2026-12-20, fetched candidate-source-register-v0.1.md from the repository default branch (blob SHA `7f36157cdf4a99d5fab5a287bdf30e5ea15d45d8`). A deterministic parse restricted to the section headed “2. Candidate register” and ending before section 3 found:
- 39 Markdown candidate rows;
- 39 non-empty candidate IDs;
- 39 unique IDs;
- no repeated IDs;
- no repeated exact normalized candidate-title strings within that table.

Normalization used for this narrow audit: Unicode lowercase; remove Markdown emphasis/code markers; replace non-letter/non-number runs with one space; trim and collapse whitespace. This is a Markdown register-integrity check only. It does not test DOI equivalence, author/year variants, preprint/published pairs, shared samples, or records absent from the register. The 39 rows are not raw search results, unique bibliographic records, or screened studies.

## 3. Round 29 source-level pilot dispositions
| Record | Evidence inspected | Pilot disposition | Reason and boundary |
|---|---|---|---|
| R29-001 — Central Bank of Yemen (Aden), First Half 2025 Payment Report | Official report page and one-page payment-system graphic/PDF inspected; counts and currency units transcribed in Source Retrieval Round 29 | Retain for domain D contextual/administrative synthesis; exclude from peer-reviewed empirical-study count | Administrative system snapshot, not a sampled consumer study. Active-vs-registered definitions, territorial coverage, unique-user method, failures, fees and geographic distribution remain unresolved. |
| R29-002 — Consumer Protection Executive Regulation | Ministry-hosted Arabic PDF; Articles 4, 11–16 and 21–24 inspected | Retain as primary legal evidence for I/L; exclude from empirical-study count | Establishes formal invoice, warranty, maintenance, repair/replacement/refund and complaint provisions. Does not establish compliance, remedies obtained or enforcement. OCR/header year/number artifacts require authoritative legal-text cross-check. |
| R29-003 — Yemen Gulf of Aden Ports Corporation ACD circular (2024-09-24) | Issuer circular inspected; scope and effective date recorded | Retain as primary operational/legal-context evidence for C/E; exclude from empirical outcome count | Applies to containerized shipments destined for ports under that Corporation, mandatory from 2025-01-01 according to circular. Does not prove compliance or extend to all Yemeni ports, air freight or postal parcels. |
| R29-004 — ACD Yemen portal fee page | Operator-published fee and payment statements inspected | Hold as provider/operator claim; exclude from legal tariff and empirical outcome evidence | No independent tariff instrument or billing sample establishes universal applicability. |
| R29-005 — Yemen Consumer Protection Association electronics guidance | Public advocacy/consumer-education page inspected | Retain as issue signal/context for I/L; exclude from prevalence or outcome evidence | No sampling frame, denominator, product-testing protocol or complaint series. |
| R29-006 — Al-Haidary Trading Corp warranty/service page | Single-company service description inspected | Market-scan lead only; exclude from independent empirical synthesis | Self-description by one firm; no audited repair volume, coverage, turnaround, parts fill rate or customer outcomes. |

No record above is counted as a peer-reviewed empirical study merely because it contains numbers or formal obligations.

## 4. Cross-record duplication and dependence flags
- Murshed (2023) and Murshed & Ugurlu (2023) remain one likely shared-sample family: both report n=395 and overlapping fieldwork periods. Do not count them as independent samples without evidence that respondent cohorts differ.
- The register-level exact-title check above cannot resolve this shared-sample issue because the titles differ. Keep a manual dependence flag until source-level methods or respondent provenance resolves it.
- No global DOI/title/author-year deduplication has been performed. No database export corpus exists in the repository to support it.

## 5. Reproducible method for the next actual export batch
1. Preserve each original export unchanged and record database, exact query, timestamp/timezone, filters, displayed count, exported row count, file bytes and SHA-256.
2. Parse to a working copy while retaining original database IDs and provenance.
3. Normalize DOI by lowercasing and removing DOI URL/prefix, whitespace and trailing punctuation; exact normalized DOI is the primary duplicate key.
4. Where DOI is absent, create a candidate key from normalized title + first-author surname + year; use it to flag candidates, not silently delete them.
5. Flag title variants, translations, preprint/published pairs, conference/journal extensions, corrections/retractions and shared datasets for human adjudication.
6. Preserve duplicate clusters and adjudication reasons. Do not collapse multiple reports from a shared sample into independent samples.
7. Conduct title/abstract and full-text eligibility stages separately; record only inspected fields and a specific exclusion reason at the stage where exclusion occurred.

## 6. Current screening status
- Candidate-register integrity: 39 rows/39 unique IDs; no repeated exact normalized title in that Markdown table.
- Source-level pilot: five Round 28 rows previously documented in v0.1, plus six Round 29 dispositions in this update.
- Formal bibliographic deduplication: not performed.
- Complete title/abstract screening: not started.
- Full-text eligibility screening: partial source-level appraisal only.
- Corpus-wide exclusions and PRISMA counts: unavailable and must not be estimated.

## 7. Evidence required to close G4/G5
Original exports and hashes; machine-readable normalized records; duplicate clusters and adjudication; complete stage-specific screening decisions; exclusion reasons; reviewer/conflict-resolution records; and a dated flow count generated from those actual records.

## 8. Provenance
Round 29 source descriptions, exact URLs, source classes and limitations are recorded in:
- ../search/source-retrieval-round-29-2026-12-20.md
- ../search/database-execution-status-log-v0.2.md
- ../protocol/comprehensive-research-plan-v2.1.md

No paid service or tool was used.