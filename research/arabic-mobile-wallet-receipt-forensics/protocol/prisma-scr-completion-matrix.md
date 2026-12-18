# PRISMA-ScR Completion Matrix

**Status date:** 2026-12-18  
**Purpose:** Track reporting completeness for the working scoping review. This matrix is not a claim of PRISMA compliance or completed review conduct.

| Item | Reporting requirement (short description) | Current status | Evidence / action required |
|---:|---|---|---|
| 1 | Identify the report as a scoping review | Drafted | Title identifies the review type; final title page formatting remains. |
| 2 | Structured abstract | Drafted — evidence-map version | English and Arabic abstracts now summarize the verified evidence map and explicitly disclose that the full PRISMA-ScR selection process is incomplete. |
| 3 | Rationale | Drafted | Introduction explains the fragmented evidence domains and target-domain distinction. |
| 4 | Objectives and questions | Drafted | Review objectives and questions are specified. |
| 5 | Protocol and registration | Partial | Protocol file exists; registration status and any amendments must be stated. |
| 6 | Eligibility criteria | Drafted | Include/exclude criteria exist; finalize any date/publication-type limits before search execution. |
| 7 | Information sources | Partial — public discovery only | Nine research-filtered public discovery queries executed on 2026-12-18; publisher/proceedings pages used for selected-record verification. Scopus, WoS, ScienceDirect and systematic IEEE/ACM database queries remain unexecuted. |
| 8 | Search | Partial — supplementary discovery logged | Exact public discovery queries and displayed hit counts are preserved in academic-discovery-execution-2026-12-18.md. No reproducible bibliographic database export is available; formal database search strategies remain unexecuted. |
| 9 | Selection of sources | Partial — source-level triage only | Existing records plus new candidates have preliminary decisions; no complete exported record set, full title/abstract screening, or full-text eligibility log exists. |
| 10 | Data charting process | Partial — expanded full-text charting | Full-text charting completed for selected REC-003 FSTS and REC-015 TruFor; REC-006 core methods/results also charted. Other retained candidates remain incomplete, and final eligible set is not yet established. |
| 11 | Data items | Drafted | Extraction form defines the principal variables; confirm final form after pilot. |
| 12* | Critical appraisal of individual sources | Not planned as formal appraisal | If a formal appraisal is introduced, justify the tool and explain how results inform synthesis; otherwise state not performed. |
| 13 | Synthesis of results | Partial — narrative evidence-map synthesis drafted | Qualitative cross-domain synthesis and evidence summary table added; final synthesis remains contingent on complete selection and charting. |
| 14 | Selection of sources: numbers | Not completed | Derive all counts from preserved exports, deduplication and screening records; create flow diagram. |
| 15 | Characteristics of sources | Not completed | Populate from included-source charting only. |
| 16* | Critical appraisal within sources | Not applicable unless item 12 is adopted | Do not report appraisal results unless appraisal is actually performed. |
| 17 | Results of individual sources | Partial — selected sources charted | Results narrative includes selected full-text and abstract-level records with evidence-level caveats; complete eligible-source coverage remains outstanding. |
| 18 | Synthesis of results | Partial — evidence map synthesized | Distinguishes direct screenshot, adjacent receipt/document, OCR component, messaging, AI-generated document, and contextual payment-verification evidence. Final synthesis requires completed screening/charting. |
| 19 | Limitations of the evidence | Partial | Provisional transferability limits are discussed; revise based on actual search coverage and included sources. |
| 20 | Conclusions | Drafted — bounded evidence-map conclusion | Conclusion states the current transferability gap and limits its claims to verified sources; must be revisited after full screening and PRISMA reconciliation. |
| 21 | Funding | Pending author confirmation | State actual funding and funder role; do not infer. |
| 22 | Conflicts of interest | Pending author confirmation | State the author's actual disclosures; do not infer. |

* Optional PRISMA-ScR items.

## Release gate

The manuscript must not be labelled a completed scoping review until items 7–11 and 13–20 have been completed to the extent applicable, the PRISMA flow counts reconcile with record-level logs, and the abstract/conclusion accurately reflect the resulting evidence map.

## Integrity rule

Discovery-stage web searches, source notes, and manually verified starting references are not substitutes for database exports, formal screening, or charted included studies. Never convert them into PRISMA counts or claim a completed systematic search.


## External recovery package received — 2026-12-18

A supplementary Gemini report and record package was received and audited. It reports 30 recovered records, 2 duplicates removed, 28 records screened, 13 provisional title/abstract Includes, 12 Awaiting classification, and 3 Excludes. These figures are **supplementary handoff counts only** and have not been merged with the earlier 19-record repository register.

The external audit identified an unresolved seven-report gap in the full-text retrieval accounting, a category mismatch for REC-015, an accessible CVF copy of TruFor that was incorrectly described as paywalled, and incomplete metadata for several records. Official subscription-database exports and hit counts remain unavailable. Consequently, final eligibility, complete charting, and final PRISMA counts remain open.

Audit record: analysis/external-recovery-report-audit-2026-12-18.md.


## Supplementary full-text retrieval correction — 2026-12-18

- REC-006 (DocTamper/DTD): CVF Open Access full paper located and inspected for dataset, method, compression, and evaluation details.
- REC-008 (STFD): official author repository/dataset card and FSTS proceedings corroborate screenshot contexts, including mobile payment/money-transfer receipts; original ICASSP full paper remains to be fully charted.
- REC-015 (TruFor): open Zenodo copy of the CVPR 2023 paper located; correct prior “paywalled/not retrieved” label. Detailed extraction pending.
- The handoff's “25 reports sought” is not supported: 12 Awaiting-classification records are not automatically reports sought. See `extraction/fulltext-access-log-2026-12-18.md`.


## Selected-source full-text charting update — 2026-12-18

REC-003 (FSTS, NeurIPS 2025) and REC-015 (TruFor, CVPR 2023) now have full-text charting records, including quantitative tables and limitations. TruFor explicitly includes a WhatsApp/Facebook upload robustness experiment, while FSTS evaluates real-world screenshot and receipt-adjacent datasets including STFD. These results strengthen the evidence map but remain adjacent to the target domain: no Arabic/Yemen-specific wallet validation is established. Remaining candidates, full database searching, complete eligibility decisions, and final PRISMA counts remain outstanding.


## Additional selected-source charting and dataset-release audit — 2026-12-18

Full-text charting was added for REC-031 (AIForge-Doc v2), REC-033 (EviForensics), REC-034 (SC-RF), and REC-035 (SEED). REC-032 is versioned dataset-release documentation linked to REC-004/REC-031, not an independent study. The AIForge-Doc v1.0.2/v2.0.2 release cards were audited for train/test leakage, version-specific sample counts, colour shortcuts, source overlap, split definitions, and licensing. The v1.0.0 baseline metrics must not be treated as results on the corrected v1.0.2 release.

This increases the number of selected sources with substantive charting but does not establish the final eligible set. Formal database exports, cross-source deduplication, complete screening, remaining full-text retrieval, and final PRISMA counts remain outstanding.


REC-036 (MLLM-Edit, NeurIPS 2026) has also received full-text charting. It is classified as close/component evidence because it includes photographed receipts and screenshots among its text-image sources, but the paper does not identify an Arabic or wallet-specific subset and does not evaluate messaging-app forwarding. This selected-source addition does not change final PRISMA counts.


REC-037–REC-040 have been added to the contextual evidence/resource map. REC-037 is a WhatsApp screenshot workflow technical review without empirical validation and with publication metadata requiring verification. REC-038 is a non-peer-reviewed Arabic OCR benchmark that does not evaluate receipts or invoices. REC-039 and REC-040 are dataset artifacts, not independent studies. These records do not change PRISMA study counts; final eligibility remains pending.


REC-041 (Seetharaman & Bulusu, Technical Disclosure Commons, 2024) is retained as direct conceptual evidence for screenshot field extraction and provider-side payment-record corroboration. It is a defensive publication without empirical validation, not a peer-reviewed study or patent grant; it does not alter empirical-study counts.


## Supplementary primary-source review — 18 December 2026

- REC-024 ADCD-Net: full ICCV paper and supplement inspected; promoted to Include — Component evidence.
- REC-042 Gardella et al.: full ICCVW paper inspected; retained as scanned-document character-insertion component evidence.
- REC-043 Qu et al.: full CVPR paper and supplement inspected; retained as close evidence. DanceText lists six languages including Arabic, but no separately quantified Arabic mobile-wallet subset is reported. The 48-vs-49 generator count inconsistency is preserved.
- REC-044 Guan et al. FR³: full CVPRW paper inspected; retained as receipt restoration/financial reasoning component evidence, not forgery detection.
- REC-050 Ketaba-OCR and REC-051 Mubsir OCR: full ACL Anthology papers inspected and excluded from the core receipt/financial-document evidence set because both address historical Arabic handwriting rather than receipts.
- Cross-batch duplicates: REC-045 = REC-036; REC-048 = REC-037; REC-049 = REC-041; REC-052 = REC-038. REC-046/047 are dataset artifacts already represented by REC-032.

These source-level decisions refine the evidence map but do not create final PRISMA selection totals. No counts are inferred from unexported database searches.


## Additional source-level updates — 18 December 2026

- REC-015 TruFor: full CVPR paper inspected; WhatsApp/Facebook laundering robustness results charted.
- REC-020 LogicLens: full arXiv paper inspected; T-SROIE receipt detection and localization gap charted.
- REC-023 Tampered-SROIE: publisher abstract and official author repository verified; not marked full-text read.
- REC-053 GPT4o-Receipt: full arXiv paper inspected; close evidence for fully AI-generated receipts.
- REC-054 DocTwin: full arXiv paper, supplement, code repository and dataset card inspected; paired generative-document benchmark charted.

The final included-study total remains unreleased until all record-level eligibility decisions and study-family reconciliations are complete.


## Research handoff and continuation point — 18 December 2026

The manuscript now contains a dedicated Section 7.1 specifying the stopping point of the current evidence-map stage and a sequenced handoff for subsequent researchers. This does not close the PRISMA-ScR review. Outstanding release gates remain: institutional database searches and exports (including Scopus, Web of Science, ScienceDirect, IEEE Xplore, and ACM Digital Library where access is available); Arabic-language/regional source searching; complete export-level deduplication; title/abstract and full-text screening with exclusion reasons; full charting of all eligible sources; final PRISMA flow counts; and checklist completion. Database access failures must be documented as limitations, never interpreted as zero results. Any later empirical benchmark requires a separate privacy/ethics and ground-truth protocol.
