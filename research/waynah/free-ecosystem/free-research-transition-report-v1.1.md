# WAYNAH — Free Research Ecosystem Transition Report v1.1

**Date:** 2026-12-22  
**Purpose:** Correct the operational counts and status claims in v1.0 without deleting or rewriting historical source files.  
**Governing protocol:** Comprehensive Research Plan v2.1 remains unchanged.

## 1. Corrected file-level counts

A direct repository read establishes the following row counts:

- Free-source inventory: **40 data rows** (WYN-FT-001 through WYN-FT-040).
- Search execution log: **26 entries** (SR-001 through SR-026), not 18.
- Paywalled/unavailable/excluded register: **12 entries** (WYN-PW-001 through WYN-PW-012).
- Aleryani source review: **41 works listed in its two tables**, now transcribed into `aleryani-41-crosswalk-reconstruction-v1.0.csv`.

These are inventory counts, not quality or inclusion counts. The 40 inventory rows contain different evidence types, including datasets, institutional reports, policy papers, book chapters and research articles. Their presence does not certify that every linked file is currently accessible, legally reusable, peer reviewed, or sufficient to support every summary claim.

## 2. Corrections to v1.0 claims

1. The v1.0 master index and transition report said 35 free sources; the current inventory contains 40 rows. The earlier 35 count is retained as a historical snapshot, not the current total.
2. The v1.0 index and report said 18 searches; the execution log contains 26 rows. The log still requires validation of query quality, dates, coverage, and reproducibility.
3. The previous Aleryani audit left ALU-07–ALU-41 as placeholders because the Crosswalk was not accessible in that earlier session. The Crosswalk and Source Retrieval Round 34 are now readable in the repository. A new 41-row transcription is provided; the older audit file remains unchanged and is not a final mapping.
4. The claim that the 41 works are 41 independent peer-reviewed studies is not supported. The source review explicitly includes at least three PhD theses and two master's dissertations and lacks complete raw search exports and record-level screening decisions.
5. Domain G cannot be declared a confirmed national research absence from the current files. The matrix's zero count is a property of the inventory's current classification, not proof that no relevant Yemen-focused tourism literature exists. WYN-FT-040 is described as contextual rather than a specialist tourism study; that distinction should be retained.
6. The platform and journal catalogues contain time-sensitive claims (API limits, indexing, APCs, platform status) that require official-source verification before operational reliance.

## 3. Aleryani 41-record reconstruction

The new CSV transcribes all 41 titles and author/year strings as they appear in the Source Retrieval Round 34 record of the review's two tables. It is a backward-citation lead list only.

Not completed by this transcription:
- canonical publisher metadata and DOI matching for every record;
- retrieval and legality checks for full text;
- extraction of methods, samples, locations and findings;
- identification of overlapping samples or companion publications;
- design-appropriate quality appraisal;
- eligibility decisions for the current WAYNAH study.

The 41 records must not be added to PRISMA or other included-study totals merely because they are listed by Aleryani.

## 4. Immediate next actions

| Priority | Action | Required output |
|---|---|---|
| P0 | Match each of the 41 leads to canonical metadata | DOI/landing-page verification table with unresolved matches explicit |
| P0 | Check legal full-text access for each matched record | URL, retrieval date, version type, licence/legal basis, and full-text status |
| P0 | Correct source-level claims in the 40-row inventory | Evidence ledger linking each claim to exact pages/sections |
| P1 | Recalculate domain coverage from normalized records | Deduplicated domain matrix with evidence class and confidence |
| P1 | Verify platform and journal claims from official documentation | Dated verification log; remove unsupported operational claims |
| P1 | Review and patch scripts safely | New versioned scripts and outputs; no overwrite of existing files |

## 5. Current decision

**Repository packaging:** present.  
**Internal count reconciliation:** corrected in this v1.1 note and index.  
**Source verification:** incomplete.  
**Aleryani backward-citation mapping:** 41 leads transcribed; audit still open.  
**Systematic/scoping review completion:** not established.  
**Submission readiness:** not ready.

No paid subscription, paywall circumvention, fabricated evidence, or modification of the governing protocol is authorized or claimed.
