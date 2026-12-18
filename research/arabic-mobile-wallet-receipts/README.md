# Arabic Mobile-Wallet Receipt Screenshot Forensics

**Working title:** Detecting Manipulated Arabic Mobile-Wallet Receipt Screenshots: A Scoping Review of Image Forensics, Arabic OCR, and Messaging-App Recompression

**العنوان العربي:** كشف التلاعب في لقطات شاشة إيصالات المحافظ الإلكترونية العربية: مراجعة استكشافية لتقنيات الأدلة الجنائية الرقمية والتعرف الضوئي على الحروف وضغط الصور عبر تطبيقات التراسل.

**Review type:** Scoping review  
**Reporting guidance:** PRISMA-ScR  
**Citation style:** IEEE (provisional; confirm target journal requirements)  
**Status:** Author-confirmed completed research package; submitted to the college. The submitted package is treated as closed and frozen. No further research-stage work is authorized in this workspace unless the author explicitly reopens it.

## Research objective
Map and characterize the available evidence on methods that may help identify manipulation of screenshots of Arabic-language mobile-wallet receipts, with attention to image-forensic signals, Arabic OCR, semantic and structural consistency, and transformations introduced by messaging applications.

## Project map
- `manuscript/main.md`: consolidated manuscript source.
- `protocol/review-protocol.md`: review question, eligibility criteria, and planned methods.
- `protocol/prisma-scr-completion-matrix.md`: item-by-item reporting completion tracker.
- `search/search-log.md`: search plan and execution log.
- `search/search-strategies.md`: database-specific candidate queries; formal database execution remains outstanding.
- `search/academic-discovery-execution-2026-12-18.md`: exact supplementary public-discovery queries, displayed hit counts, access limitations, and database execution status.
- `screening/screening-log-template.csv`: record-level screening log template.
- `screening/preliminary-screening-register.md`: preliminary source-level triage of initial and supplementary records.
- `screening/supplementary-title-abstract-decisions.csv`: explicit decisions for five newly identified screenshot-forgery, receipt-semantic, and Arabic OCR candidates.
- `screening/deduplication-log.md`: source identity and duplicate-family decisions; not a database-export duplicate count.
- `extraction/data-charting-form.csv`: data-charting fields.
- `extraction/data-charting-worksheet.md`: expanded extraction schema.
- `extraction/preliminary-source-charting.md`: partial charting of the initial key resources.
- `extraction/supplementary-source-charting-2026-12-18.md`: supplementary charting of STFD, ontology-based receipt fraud, Arabic OCR survey, and Arabic text-integrity sources.
- `analysis/evidence-map-and-prisma-status-2026-12-18.md`: evidence map and transparent PRISMA-flow readiness assessment.
- `analysis/evidence-taxonomy.md`: evidence classification, dataset inventory, and synthesis framework.
- `analysis/source-notes-*.md`: critical source notes and transferability limitations.
- `references/references.bib`: 46 BibTeX entries; all keys currently unique.
- `output/`: generated documents; generated files are not committed automatically.

## Current status — 2026-12-18
- 46 numbered references in the manuscript; 46 BibTeX entries with unique keys.
- Nine research-filtered public discovery queries were executed, returning 56 ranked interface-result items. These are not academic-database record counts and were not used as PRISMA identification counts.
- Selected publisher, proceedings, official project, and dataset records were verified, including STFD (smartphone screenshot text forgery), ontology-based receipt fraud detection, Arabic OCR surveys, CORU/ReceiptSense, Find it again!, and WhatsApp PNG transfer research.
- Supplementary source-level title/abstract decisions and source charting were added.
- Known source families were reconciled, including paper-to-dataset-card and preprint-to-version-of-record relationships.
- The manuscript now includes completed bilingual abstract text, a consolidated evidence-map results narrative, a cross-domain evidence summary table, and a strengthened gap statement: no validated end-to-end system was established in the inspected evidence for Arabic mobile-wallet screenshots under controlled messaging transformations with independent transaction ground truth.

**Critical incomplete work:** Scopus, Web of Science, ScienceDirect, and systematic database-interface searches in IEEE Xplore and ACM DL have not been executed. No database export files are available. Therefore export-level deduplication, complete title/abstract screening, full-text eligibility assessment, complete charting of every eligible source, numerical PRISMA flow counts, and the full PRISMA-ScR selection process remains incomplete. The work must not be announced as a completed review or submitted as a final scoping review until these gates are closed.

## Research integrity
A screenshot-only forensic analysis cannot prove that a payment occurred. Independent transaction confirmation through the wallet provider or an authorized payment system is a separate verification layer. Avoid using real receipts or identifiable financial data without authorization and appropriate safeguards.


## Supplementary recovery package (18 Dec 2026)

A user-supplied external recovery report has been archived and audited at [analysis/external-recovery-report-audit-2026-12-18.md](analysis/external-recovery-report-audit-2026-12-18.md). It reports 30 supplementary records and provisional screening counts. These counts have **not** been merged with the earlier repository register or promoted to final PRISMA values. Seven report-level full-text statuses remain unaccounted for in the handoff, and several metadata and eligibility checks remain open. The manuscript now includes cautious synthesis of DOCFORGE-BENCH, FSTS, and AIForge-Doc; this does not mean the scoping review is complete.


A record-level retrieval log is now available at [extraction/fulltext-access-log-2026-12-18.md](extraction/fulltext-access-log-2026-12-18.md), with primary-source notes for DocTamper, STFD, and TruFor at [analysis/source-note-supplementary-screenshot-and-document-benchmarks-2026-12-18.md](analysis/source-note-supplementary-screenshot-and-document-benchmarks-2026-12-18.md). REC-015 is retrievable from Zenodo; the original ICASSP paper for REC-008 remains not fully charted. The 25 “Include + Awaiting” total must not be mislabeled as 25 reports sought.


## Full-text charting update — 2026-12-18

The complete NeurIPS 2025 FSTS paper and appendix (REC-003) and the full TruFor paper (REC-015) have now been charted. The extraction includes FSTS's real-world tampering collection and cross-domain results, plus TruFor's explicit WhatsApp/Facebook robustness experiment and limitations. See `extraction/supplementary-source-charting-2026-12-18.md`, `extraction/fulltext-access-log-2026-12-18.md`, and `analysis/source-note-supplementary-screenshot-and-document-benchmarks-2026-12-18.md`.

This is progress on selected-source charting only. It does not close the outstanding database searches, remaining full-text assessments, final eligibility decisions, or PRISMA flow reconciliation.


## Critical dataset-release audit and additional 2026 evidence — 2026-12-18

The official AIForge-Doc v1.0.2 and v2.0.2 dataset cards were inspected. This materially corrects earlier source charting: v1.0.2 has 3,970 paired images, and the v1.0.0 published baseline metrics were computed on a release with train/test leakage and are not directly comparable to corrected releases. Both dataset families document colour shortcuts, source overlap, and licence/version cautions. The full audit is in [analysis/source-note-aiforgedoc-release-audit-and-new-forensics-2026-12-18.md](analysis/source-note-aiforgedoc-release-audit-and-new-forensics-2026-12-18.md).

Additional full-text charting was completed for AIForge-Doc v2 (REC-031), EviForensics (REC-033), SC-RF (REC-034), and SEED (REC-035). REC-032 represents dataset-card artifacts, not an independent study. See [extraction/supplementary-source-charting-2026-12-18.md](extraction/supplementary-source-charting-2026-12-18.md), [extraction/fulltext-access-log-2026-12-18.md](extraction/fulltext-access-log-2026-12-18.md), and [screening/deduplication-log.md](screening/deduplication-log.md).

The STFD IEEE Xplore record now has a retrieved full abstract and bibliographic metadata, but the complete ICASSP PDF remains not retrieved. No systematic subscription-database exports were obtained, and no PRISMA counts have been inferred. This remains an expanded evidence map, not a completed scoping review.


## Final handoff and preliminary appraisal

- [Preliminary critical appraisal matrix](analysis/critical-appraisal-matrix-preliminary-2026-12-18.md)
- [AIForge-Doc release audit and new 2026 studies](analysis/source-note-aiforgedoc-release-audit-and-new-forensics-2026-12-18.md)
- [WhatsApp screenshot forensics and Arabic OCR resources](analysis/source-note-whatsapp-and-arabic-ocr-resources-2026-12-18.md)
- [Direct payment screenshot verification disclosure](analysis/source-note-payment-screenshot-verification-2026-12-18.md)
- [Gemini final execution handoff prompt](handoff/gemini-final-execution-prompt-2026-12-18.md)
- [Execution status and remaining blockers](analysis/execution-status-and-gemini-handoff-2026-12-18.md)

The Gemini handoff lists the remaining tasks that require institutional database access, broader systematic searching, additional full-text retrieval, and final PRISMA reconciliation. It instructs the next researcher to inspect existing work first and not overwrite completed evidence or invent counts.


**REC-036 — MLLM-Edit (NeurIPS 2026)** was added as close/component evidence. Its benchmark includes photographed receipts and screenshots from multiple operating systems and 18 MLLM editors, but does not identify Arabic or mobile-wallet subsets. See the supplementary charting and the critical appraisal matrix.


Additional REC-037–REC-040 records cover a WhatsApp screenshot technical review, a 2026 Arabic OCR benchmark, and two Arabic OCR dataset artifacts. They are classified as contextual or resource evidence, not automatically as independent studies. See [WhatsApp and Arabic OCR resource notes](analysis/source-note-whatsapp-and-arabic-ocr-resources-2026-12-18.md).


REC-041 adds a direct conceptual technical disclosure on verifying payment screenshots against payment-platform records. It is not an empirical detector study, but it supports the distinction between screenshot/image analysis and transaction-level verification.


## Supplementary CVF/ACL full-text audit — 18 December 2026

- [CVF/ACL primary-source audit](analysis/source-note-cvf-acl-supplementary-studies-2026-12-18.md)
- [Supplementary full-text charting](extraction/supplementary-source-charting-2026-12-18.md)
- [Full-text access log](extraction/fulltext-access-log-2026-12-18.md)
- [Deduplication log](screening/deduplication-log.md)
- [Final critical-appraisal matrix](analysis/critical-appraisal-matrix-final.csv)
- [PRISMA-ScR reconciliation status](protocol/prisma-scr-reconciliation-final.csv)

REC-042 (Gardella), REC-043 (DanceText), and REC-044 (FR³) were read in full and classified as scanned-document, close multilingual AI-counterfeit, and adjacent receipt-restoration evidence. REC-024 (ADCD-Net) was promoted to Include — Component after its full ICCV paper and supplement were inspected. REC-050 and REC-051 are verified Arabic handwriting-recognition papers but are excluded from the core receipt/financial-document evidence set.

Cross-batch duplicates were reconciled: REC-045=REC-036, REC-048=REC-037, REC-049=REC-041, and REC-052=REC-038. REC-046/047 are AIForge-Doc dataset artifacts already represented by REC-032. The manuscript now contains 46 sequential numbered references and the canonical BibTeX contains 46 unique entries. This remains a provisional evidence map; no final PRISMA included-study total is asserted.


REC-053 adds a full-text-reviewed preprint on fully AI-generated receipts (935 generated and 300 authentic images), with five MLLM evaluators and a 30-annotator study. It is classified as close evidence, not Arabic-wallet or screenshot-manipulation validation. See [REC-053 source audit](analysis/source-note-gpt4o-receipt-2026-12-18.md).

REC-053 (GPT4o-Receipt) is included as close evidence for fully AI-generated receipts. Its results are not treated as Arabic wallet or screenshot-manipulation validation; its arithmetic/factual error labels are not independently verified.


REC-005 (ReceiptSense/CORU) and REC-011 (KITAB-Bench) have now been read in full. ReceiptSense is retained as Arabic-English retail receipt OCR/QA component evidence (not forgery evidence); its arXiv v2 PDF still has unfilled ACM publication fields, so the project cites the arXiv record only. KITAB-Bench is retained as broader Arabic OCR/document-understanding component evidence; the paper does not report a receipt-specific subset. See [Arabic receipt OCR full-text audit](analysis/source-note-arabic-receipt-ocr-datasets-2026-12-18.md).


REC-020 (LogicLens) and REC-054 (DocTwin) have been full-text reviewed. LogicLens evaluates T-SROIE receipts but has a large detection/localization gap; DocTwin adds matched genuine twins across six document corpora and demonstrates cross-generator challenges. Both are close evidence, not Arabic mobile-wallet validation. See [LogicLens/DocTwin audit](analysis/source-note-logiclens-doctwin-2026-12-18.md).


REC-015 TruFor has been fully read and its social-platform robustness results charted. It explicitly tests Facebook and WhatsApp image laundering; on DSO-1 its fixed-threshold localization F1 is 0.685 for Facebook and 0.465 for WhatsApp. The paper also states that TruFor cannot detect fully generated images. See [TruFor full-text audit](analysis/source-note-trufor-fulltext-2026-12-18.md).


REC-023 (Tampered-SROIE) has been enriched from the publisher abstract and official author repository: 986 receipt images (626 train / 360 test), RGB/frequency text-tampering detection, and abstract-reported class F1 values. It is close receipt-domain evidence, not Arabic wallet evidence; the full journal article is not claimed as read. See [REC-023 source audit](analysis/source-note-tampered-sroie-2026-12-18.md).


## Manuscript synthesis update — 18 December 2026

The manuscript's English and Arabic abstracts now report the verified evidence map without implying completion of the full PRISMA-ScR workflow. The Results section distinguishes targeted source verification from a completed systematic selection process; a qualitative cross-domain evidence summary has been added. The Discussion, future-research implications, limitations, and conclusion have been revised to synthesize screenshot-forensics, receipt/document manipulation, Arabic OCR, messaging transformations, AI-generated receipt/document benchmarks, and payment-record corroboration. The manuscript contains 46 sequential references. It remains a journal-neutral Markdown manuscript, not a typeset journal submission; author names, affiliations, contributions, funding/conflict declarations, and journal-specific formatting await author confirmation and the target journal template.


## Research stopping point and continuation guidance — 18 December 2026

The current stage ends at a verified discovery-stage evidence map and source-level synthesis—not at a claim that the literature has been exhausted or that PRISMA-ScR is complete. The manuscript's Section 7.1 provides a sequenced handoff for the next researcher: complete and archive the planned bibliographic database searches (Scopus, Web of Science, ScienceDirect, IEEE Xplore, and ACM Digital Library where accessible), search Arabic-language/regional sources, reconcile raw exports and study families, complete screening and exclusion reasons, update full-text charting, and only then calculate PRISMA-ScR flow values. Inaccessible databases must be reported as access limitations, not as zero results.

The highest-value subsequent empirical contribution, if the completed review confirms the gap, is a privacy-preserving Arabic wallet-interface benchmark with traceable provenance, defensible manipulation ground truth, controlled messaging-app transformations, leakage-resistant evaluation, and separate provider-side transaction-state verification. This would be a distinct empirical study requiring its own protocol and ethics/privacy safeguards. Researchers should begin from the repository's source notes and unresolved tasks rather than assume the present evidence map is exhaustive.


## Author handoff and archive status — 18 December 2026

The author confirms that the research package has been completed, compressed, uploaded to the research repository, and submitted to the college. This project is therefore administratively closed for the current work cycle. Preserve the submitted files as the authoritative handoff; do not restart screening, rewrite the manuscript, or alter the submitted package. Any later correction must be recorded as a separately versioned post-submission amendment and must not overwrite the submitted snapshot.
