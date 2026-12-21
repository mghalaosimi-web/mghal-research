# WAYNAH — Pilot Eligibility and Deduplication Log v0.6
**Date:** 2026-12-21 | **Research ID:** MGHAL-RESEARCH-002
**Governing protocol:** research/waynah/protocol/comprehensive-research-plan-v2.1.md
**Supersedes:** v0.5 as the current pilot log; earlier versions retained.

## 1. Scope and explicit non-claims
This is a bounded source-level pilot update, not a completed systematic review, database search, corpus-wide title/abstract screening, or PRISMA flow. The 14-domain protocol remains frozen. Only records whose source descriptions or primary text were actually inspected are dispositioned below.

## 2. Inventory audit of the candidate register
On 2026-12-21, fetched candidate-source-register-v0.1.md from the repository default branch (blob SHA `7f36157cdf4a99d5fab5a287bdf30e5ea15d45d8`). A deterministic parse restricted to the section headed “2. Candidate register” and ending before section 3 found:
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

## v0.3 update — additional register integrity check and Round 31 dispositions

### Deterministic check of the core candidate table
The current core table under section 2 of candidate-source-register-v0.1.md was fetched from the default branch and parsed separately from appended Round 28/29/31 update sections.

- Core candidate rows: 39.
- Non-empty candidate IDs: 39; unique IDs: 39.
- Exact normalized candidate titles: 39; unique normalized titles: 39; no exact-title duplicates.
- Rows containing a DOI in the candidate-source cell: 15.
- Normalized DOI keys: 15; unique normalized DOI keys: 15; no duplicate DOI keys within this 39-row core table.
- DOI normalization for this check: lowercase; trim trailing punctuation. This is a narrow integrity check, not full DOI resolver/Crossref equivalence, fuzzy-title matching, or global corpus deduplication.

This is an integrity check of the core Markdown table only. It does not establish that all scholarly records in later appendices or all database/web records are unique, and it does not resolve related publications from shared samples.

### Round 31 source-level dispositions
| Record | Source inspected | Pilot disposition | Boundary |
|---|---|---|---|
| WEB31-001 | UNICEF *Building Futures* full report | Retain as institutional/context evidence for F | Not a primary survey; underlying source years and denominators must be preserved |
| WEB31-002 | UNICEF February 2026 education article | Retain as dated programme/context statement | 3.2m estimate attributed to 2025 HNRP; age denominator not stated in article; no trend comparison |
| WEB31-003 | UNICEF end-of-year 2025 humanitarian report text surfaced through indexing | Hold as institutional programme-output evidence pending full-PDF inspection | Partner/programme outputs, potential overlap; not national prevalence or unique beneficiary counts |
| WEB31-004 | CSO 2023 Annual Statistical Book launch page and inaccessible official PDF link | Hold as official retrieval lead | No tables or figures extracted |
| WEB31-005 | CSO arrivals/departures official page | Retain as official data-availability/context evidence | Tables/metadata still labelled Coming soon; no current tourism counts extracted |

No Round 31 record is a new peer-reviewed empirical study. None changes the scholarly inclusion count.

### Current screening boundary
The 39-row core register passes narrow exact-title and exact-DOI integrity checks. Formal bibliographic deduplication across a complete literature corpus remains **not performed**, because original database exports and a complete machine-readable corpus are unavailable. Title/abstract screening remains incomplete, full-text eligibility remains partial, and no PRISMA count is defensible.


## v0.4 correction — DOI cell scope and possible publication alias

A second, narrower parse of the 39-row core table extracted DOI values only from the candidate-source column (not from the full Markdown row). It found **15 DOI-bearing candidate-source cells and 15 unique normalized DOI keys**, with no exact DOI collisions. The earlier v0.3 note that counted 16 was over-inclusive because it searched the entire row, including non-source columns. This v0.4 value supersedes that earlier count.

The separate [Candidate Register Record-Level Duplicate Audit v0.1](candidate-register-record-level-duplicate-audit-v0.1.md) also flags a possible same-publication alias requiring manual confirmation:
- WEB2-001 — Junga (2025), *Fostering Opportunities for E-Commerce Growth in Yemen*.
- WEB6-008 — Sana'a Center (2025), same displayed publication title/year.

Do not merge or delete either record until canonical report metadata/title page is compared. This is a possible alias, not a confirmed duplicate.

The audit also preserves the separate Murshed (2023)/Murshed & Ugurlu (2023) shared-sample dependence flag; it is not a duplicate-record determination.

## Round 32 screening dispositions
- CSO Foreign Trade methodology page: retain as official data-provenance/context source for C; not an empirical study.
- IMF Yemen trade metadata: retain as international statistical metadata for C; verify current vintage before reuse.
- MOIT CPA licensing page: retain as official service description for J/D; no live transaction tested.
- UN S/2025/650: retain as official port-activity/security-context source for C/E; one port, bounded period and report purpose.
- Yemen Mobile annual reports page: hold as retrieval lead only; no PDF or data inspected.

No Round 32 record is a new peer-reviewed empirical study. Global database deduplication and complete screening remain incomplete; no PRISMA count is defensible.


## Round 33 source-level dispositions

| Record | Evidence inspected | Pilot disposition | Reason and boundary |
|---|---|---|---|
| R33-001 — ESCWA GEMS-2024 | Full Arabic primary report, Yemen pp. 94–97 | Retain as primary institutional digital-service assessment for L/M/N; exclude from peer-reviewed study count | 4 services/7 institutions only; government services only; not citizen survey or private-sector measure |
| R33-002 — UN DESA EGDI 2026 country page | Official UN country data page | Retain as primary composite-index context for L/M/N | Distinct from GEMS; composite index, not individual service performance |
| R33-003 — Bawazir & Ateş (2023) | Full 13-page journal PDF | Retain as qualitative empirical study for L/M/N | 12 snowball-selected public employees, four ministries, all male; ethics approval reported; limited transferability |
| R33-004 — Al-Gori (2024) | Full 23-page journal PDF | Retain as documentary/qualitative secondary synthesis | No original sample; source claims must be traced to underlying primary sources |
| R33-005 — Al-Ahnomi (2022) | Full 18-page policy report | Retain as qualitative grey literature for B/C/D/E | Nine targeted interviews and desk review; not representative market data |
| R33-006 — Bazarah (2020) | AMCIS proceedings abstract only | Hold for full-text retrieval | Full paper inaccessible; no detailed methods/results verified |
| R33-007 — Al-Aghbari et al. (2015) | Journal abstract/metadata only | Hold for full-text retrieval; historical context | Full PDF inaccessible; indicator series ends 2014 |
| R33-008 — Al-Hawri (2026) | Full HTML article | Retain as secondary comparative analysis | No primary sample; duplicate/incomplete references; use primary ESCWA/UN data for index values |

### Screening and dependence boundaries
- No Round 33 abstract-only record is promoted to full-text inclusion.
- GEMS and EGDI are different index constructs and cannot be pooled.
- Al-Hawri's GEMS figure is corroborated by the primary ESCWA report; it is not an independent second observation.
- Bawazir & Ateş and Al-Ahnomi provide separate qualitative samples and should not be treated as nationally representative.
- Al-Ahnomi's cited ROWAD 68-startup survey is a secondary source within that paper; do not count it as an independent dataset until the original ROWAD report is retrieved and checked.

The core register DOI check remains 15 DOI-bearing source cells/15 unique DOI keys; the possible Junga/Sana'a Center publication alias remains unresolved. Global deduplication and complete screening remain incomplete.


## Round 34 prior-review disposition

Aleryani (2020) was fully inspected and retained as a prior narrative review. Its 41 listed works were extracted into `yemen-egov-2020-review-41-records-crosswalk-v0.1.md` as backward-citation leads.

- The 41 leads are not added to the 39-row core candidate table and are not counted as current-study records.
- The review reports 17 + 24 = 41 records, includes at least three PhD theses and two master's dissertations, and uses an English-only online search period May–August 2020.
- The review does not provide raw exports, per-database counts or complete deduplication/exclusion logs.
- The crosswalk identifies priority sources for individual retrieval, metadata verification and sample-dependence checks.
- Several Al-Ajam & Nor internet-banking papers (2013a/b/c) and multiple e-learning/mobile-learning papers may be related; do not assume independent samples.
- Al-Aghbari et al. (2015) already appears as WEB33-007, abstract-only; avoid creating a duplicate candidate record.

No Round 34 lead is automatically included. Global database deduplication and full screening remain incomplete.
