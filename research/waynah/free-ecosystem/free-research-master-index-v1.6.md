# WAYNAH — Free Research Ecosystem Master Index v1.5

**Date:** 2026-12-23  
**Governing protocol:** Comprehensive Research Plan v2.1 (unchanged).  
**Status:** Evidence consolidation improved; research remains open and not ready for submission.

## 1. Unified evidence inventories

- Main inventory v1.1: 44 rows.
- Supplemental discovery inventory: 20 rows.
- Unified register: 64 retained rows, with source IDs and provenance preserved.
- Corrected duplicate adjudication: one confirmed same-report record pair (IGC) and one publication family represented by three discovery rows (Sana'a Center e-commerce policy brief).
- Those five rows represent two canonical works; three rows are duplicate discovery records. This is a bounded adjudication, **not a complete 64-record deduplication**. Other records remain unadjudicated.

The original unified register v1.0 had a Unicode normalization defect that produced false positive duplicate flags for Arabic titles. It is preserved for history but must not be used for duplicate decisions. The corrected v1.1 register preserves Unicode letters and numbers and records the two adjudicated clusters.

## 2. Corrected evidence register and relationship crosswalk

- `unified-evidence-register-v1.1.csv`
- `duplicate-publication-family-crosswalk-v1.0.csv`
- `../analysis/corrected-duplicate-reconciliation-v1.1.md`

Canonical adjudications:
- IGC: WYN-FT-043 canonical; WYN-ADD-012 is the same full-report record.
- Sana'a Center e-commerce policy brief: WYN-FT-005 canonical; WYN-FT-044 and WYN-ADD-010 are duplicate discovery records. Correct canonical year is 2025, author Aylin Junga, Rethinking Yemen's Economy Policy Brief No.35, 15 September 2025. WYN-FT-044's year 2024 is a metadata error.

## 3. Aleryani 41-record backward-citation audit

- The list contains 41 leads transcribed from the 2020 review; it is not a set of 41 eligible or independent studies.
- v1.2 adds primary-source/institutional evidence and explicit corrections for additional leads.
- Legal full-text status in v1.2: 13 Verified, 8 Candidate, 17 Unverified, 2 Unavailable, 1 Candidate — author-hosted copy.
- Sample independence remains Not assessed for all 41. No PRISMA included-study count can be drawn from this list.
- Important metadata corrections: ALERYANI-14 is a thesis by Askar Mohammed Ali Garad alone; ALERYANI-19 title includes “An Explore Study”; ALERYANI-26 has four authors including Abdullah and Henrique Santos; ALERYANI-35 publisher title is singular “Student’s Readiness”; ALERYANI-33 remains a title/year candidate.
- Earlier v1.1 audit and source reconstruction remain preserved.

Files:
- `aleryani-41-bibliographic-audit-v1.2.csv`
- `aleryani-41-bibliographic-audit-report-v1.2.md`
- `aleryani-41-bibliographic-audit-v1.1.csv` (historical)
- `aleryani-41-crosswalk-reconstruction-v1.0.csv` (transcription source)

## 4. Domain G — tourism evidence

The earlier “no Yemen-specific tourism literature” wording is superseded. Publisher/official records now identify:
- 2019 Aden travel-agency internet marketing study (39 workers).
- 2024 Ibb tourism-economy study.
- 2024 Sana'a tourism-promotion policy study (30 officials).
- 2025 study of security constraints on tourism.
- 2026 hotel-resilience study using interviews with 20 four-star hotel general managers.

These works differ in design and focus. Only the first directly studies internet-based tourism marketing; none of these five alone establishes national integrated digital discovery, booking, accommodation, payment and post-booking support. Keep the narrower gap statement.

## 5. Current limitations

1. The 64-row corpus is not fully deduplicated; only the named clusters are adjudicated.
2. Not all landing pages, PDFs, licences, or claim-supporting passages have been checked.
3. The 41 backward-citation leads have unresolved bibliographic and sample-independence questions.
4. Formal database exports, complete screening, and final quality appraisal remain incomplete.
5. Official COD-AB raw geometry and GIS validation remain unresolved.
6. Fieldwork decision/ethics path remains open.
7. The fourteen-domain evidence matrix and all fourteen academic elements still require final reconciliation.
8. PRISMA counts must not be generated until actual qualifying search exports, deduplication and screening are complete.

## 6. Preservation

All previous versions remain unchanged. The governing protocol v2.1 and WAYNAH product repository were not modified. No paid subscription or paywall was used. No claim of submission readiness is made.


## 7. Latest verification and appraisal artifacts (2026-12-23)

- [Fourteen-domain evidence matrix v2.8](../analysis/fourteen-domain-evidence-coverage-and-gap-matrix-v2.8.md) — corrects Domain G discovery status and maps historical Aleryani leads cautiously.
- [Research completion gate v1.3](../analysis/research-completion-gate-v1.3.md) — current release decision and fourteen gate statuses.
- [Supplemental evidence appraisal addendum v1.0](../analysis/supplemental-evidence-appraisal-addendum-v1.0.md) — bounded appraisal notes for the five tourism/hospitality records and selected historical leads.
- [Source-claim verification log v1.4](../analysis/source-claim-verification-log-v1.4.md) — source-level claims and canonical metadata corrections.

## 8. Latest state

- Three previously created audit automations: all three recorded as completed; their outputs were checked against GitHub.
- Aleryani v1.2: 41 rows retained; sample independence remains unassessed for all 41.
- Domain G: five Yemen-specific tourism/hospitality records surfaced and publisher/institutional metadata checked; integrated national digital travel journey remains unestablished by this evidence set.
- Corpus deduplication: only the IGC report pair and Sana'a Center e-commerce brief family have been adjudicated. The remainder of the 64 records remains open.
- Research release: **OPEN — NOT READY FOR SUBMISSION**.
