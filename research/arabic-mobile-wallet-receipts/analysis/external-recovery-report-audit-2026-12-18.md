# External Recovery Report Audit and Reconciliation

**Audit date:** 2026-12-18  
**Input:** User-supplied Gemini handoff package, including the report, recovered-record list, duplicate decisions, screening decisions, extraction table, and full-text access log.  
**Purpose:** Preserve the external recovery work while preventing unsupported PRISMA counts, metadata errors, and unverified study-level claims from entering the manuscript.

## 1. What the handoff contributes

The handoff reports 30 supplementary records (REC-001–REC-030), two duplicate records removed (REC-002 and REC-026), one companion dataset record linked to a paper (REC-007 linked to REC-006), 28 records screened, 13 title/abstract Includes, 12 Awaiting classification, and three title/abstract Excludes.

It reports two full texts read completely (REC-001 and REC-003), one partial full-text extraction (REC-004), and one abstract/header-only review (REC-005). These are handoff-reported activities, not independently audited screening operations. The six subscription databases did not yield official exports or verified hit counts.

## 2. Reconciliation issues to resolve before PRISMA publication

### 2.1 Screening category inconsistency

The narrative category table places REC-015 (TruFor) under Close evidence, while supplementary_screening.csv places it under Component evidence. The screening register should use one classification consistently. The more defensible classification is Component evidence because TruFor is a general image-forgery detector rather than a receipt- or payment-specific study.

### 2.2 Full-text status accounting is incomplete

The report says 25 reports were sought, but the listed status groups account for only 18:
- 2 complete full texts;
- 1 partial full text;
- 1 abstract/header-only record;
- 11 open URLs not yet read in full;
- 3 paywalled/metadata-only records.

Seven of the 25 sought reports are not assigned a clear retrieval/read status in the narrative reconciliation. REC-015 is listed as paywalled although a CVF Open Access copy exists and should be checked before classifying it as not retrieved.

Required action: create one row per sought report and assign exactly one mutually exclusive status: full text retrieved and assessed; full text retrieved but not yet assessed; partial text only; abstract only; not retrieved; or awaiting retrieval. Do not publish a PRISMA flow until all 25 rows reconcile.

### 2.3 Records, reports, and studies are not interchangeable

The 28 screened items are records/reports, not necessarily 28 independent studies. REC-007 is a dataset/preprint companion to REC-006 and should remain linked to the same study family where appropriate. The PRISMA record flow may count the retrieved record if it was separately identified, but the included-study count must not double-count the companion dataset artifact.

### 2.4 Subscription database counts remain unavailable

The handoff explicitly reports no official Scopus, Web of Science, IEEE Xplore, ACM DL, ScienceDirect, or SpringerLink exports and no verified hit counts for those sources. The 30 supplementary records must not be represented as records retrieved from those subscription databases. The database search component and its PRISMA identification counts remain incomplete unless official exports or auditable direct search logs are supplied.

### 2.5 The 13 title/abstract Includes are not 13 final included studies

The report's own full-text table indicates only three records assessed at full-text stage, with REC-004 only partially reviewed. Therefore the reported three “included so far” are provisional evidence candidates, not a completed final included-study set. REC-005 is abstract/header-only and cannot yet support detailed data-charting claims.

## 3. Bibliographic corrections and verification flags

- **REC-001 / DOCFORGE-BENCH:** The current arXiv metadata lists the title as “DOCFORGE-BENCH: A Comprehensive 0-shot Benchmark for Document Forgery Detection and Analysis” and authors Zengqi Zhao, Weidi Xia, En Wei, Yan Zhang, Jane Mo, Tiannan Zhang, Yuanqin Dai, Zexi Chen, Yiran Tao, and Simiao Ren. Use the current arXiv v3 record as canonical; do not use the alternate author list in any mirror. The source abstract confirms 14 methods, eight datasets, sparse manipulated-pixel ratios, and threshold-calibration findings. https://arxiv.org/abs/2603.01433
- **REC-003 / FSTS:** This is a NeurIPS 2025 Datasets and Benchmarks Track paper, not merely an arXiv preprint. The proceedings record supplies DOI 10.52202/085713-5085. Add the proceedings DOI and cite the NeurIPS proceedings version as the canonical publication. https://proceedings.neurips.cc/paper_files/paper/2025/hash/df34ea73a7e2108b816194200f1442be-Abstract-Datasets_and_Benchmarks_Track.html
- **REC-004 / AIForge-Doc:** The arXiv record has DOI 10.48550/arXiv.2602.20569 and a later v2 revision dated 25 October 2026. The handoff extracted only selected sections/tables, so its metrics remain partially charted rather than independently full-text-audited. Check the latest arXiv version and dataset card errata before using numeric results. https://arxiv.org/abs/2602.20569 and https://huggingface.co/datasets/Scam-AI/AIForge-Doc-v1
- **REC-005 / ReceiptSense:** The canonical arXiv identifier is arXiv:2406.04493, originally submitted in June 2024 and revised as v2 in September 2025. The correct title is “ReceiptSense: Beyond Traditional OCR -- A Dataset for Receipt Understanding”; do not cite it as “CORU: Comprehensive Post-OCR Parsing...” unless that title is separately substantiated. The report's year 2025 reflects the v2 revision, whereas the arXiv record identifier retains 2024. Choose and explain a consistent citation convention. It is Arabic-English retail receipt understanding, not a forgery dataset. https://arxiv.org/abs/2406.04493
- **REC-008 / STFD:** The paper is a published ICASSP 2023 conference paper. Use the conference DOI already present in the manuscript bibliography (10.1109/ICASSP49357.2023.10095070), not a resource-center page identifier. Its existence and scope are corroborated by the IEEE resource page and official project repository.
- **REC-015 / TruFor:** The report calls it paywalled despite an open CVF proceedings copy being available. Retrieve and inspect the CVF version before assigning a not-retrieved status.
- **REC-021 / SECUREPAY:** The paper itself states that it is at the proposed research and development stage and that complete experimental results are not available. It must not be treated as empirical validation or as evidence of achieved accuracy. Its DOI is 10.5281/zenodo.24286180. Retain as a proposal/grey-literature context item only if the protocol permits such sources; otherwise exclude with a documented reason. https://ijctjournal.org/securepay-explainable-cross-modal-ai-framework-upi-payment-evidence/
- **REC-011, REC-012, REC-013, REC-016–REC-020, REC-022–REC-024, REC-027–REC-030:** Author lists, publication status, DOI, peer-review status, and/or full-text details are incomplete in the supplied package. Keep these as provisional records until verified against their primary records.

## 4. Evidence that can be used cautiously in synthesis

1. **Document-forgery benchmark evidence:** DOCFORGE-BENCH reports zero-shot evaluation of 14 methods over eight document datasets and identifies severe fixed-threshold calibration problems when manipulated pixels are sparse. This supports a methodological discussion of why Pixel-AUC alone is insufficient and why receipt-domain threshold calibration matters. It does not establish performance on Arabic wallet screenshots.
2. **Smartphone screenshot evidence:** FSTS is a peer-reviewed NeurIPS 2025 paper and includes evaluation on STFD smartphone screenshots and receipt-related datasets. This is strong adjacent/direct evidence for screenshot text-forgery localization, but it does not establish Arabic-language or messaging-app recompression performance.
3. **AI-generated document tampering:** AIForge-Doc is a recent arXiv benchmark focused on diffusion-model inpainting of financial/form documents. Treat its metrics as preprint-reported and verify the latest version, data card, split integrity, and known errata before making quantitative claims.
4. **Arabic receipt OCR:** ReceiptSense is relevant component evidence for Arabic-English retail receipt OCR and field understanding. It does not contain forgery labels and must not be described as a tampering-detection benchmark.
5. **Payment evidence proposals:** SECUREPAY describes a proposed cross-modal workflow for payment screenshots, QR intent, and transaction anomalies, but explicitly lacks completed experimental results. It is not empirical proof of effectiveness.

## 5. Provisional count ledger (not a final PRISMA flow)

| Quantity | Handoff value | Audit disposition |
|---|---:|---|
| Supplementary records recovered | 30 | Retain as handoff-reported count; source-level record audit pending |
| Duplicate records removed | 2 | Provisional; decisions REC-002 and REC-026 are plausible |
| Unique records after duplicate removal | 28 | Arithmetic checks: 30 - 2 = 28 |
| Companion dataset record linked | 1 | REC-007; do not count as a separate study without a study-family decision |
| Title/abstract Includes | 13 | Provisional screening decisions only |
| Title/abstract Awaiting | 12 | Provisional; full-text/quality checks pending |
| Title/abstract Excludes | 3 | Provisional decisions; retain reasons |
| Reports sought | 25 | Derived as 13 + 12; reconcile report-level units and companion records |
| Complete full texts read | 2 | Handoff-reported; no independent audit yet |
| Partial full text | 1 | Handoff-reported |
| Abstract/header only | 1 | Handoff-reported; not sufficient for full data extraction |
| Final included studies | NOT ESTABLISHED | Do not report N=3 as final; current three are provisional candidates |

The table above is an audit ledger, not a PRISMA flow diagram. Do not combine these values with the earlier repository screening totals until the prior register and record identifiers have been reconciled.

## 6. Required next actions

1. Reconcile the 25 report-level retrieval statuses and identify the seven unaccounted reports.
2. Retrieve and fully inspect the CVF copy of TruFor (REC-015).
3. Complete full-text screening for all 13 Include and 12 Awaiting candidates, or document a defensible final eligibility decision for each.
4. Verify every DOI, complete author list, year/version, venue, and publication type against the primary source.
5. Correct REC-015's relevance category and the ReceiptSense title/year convention.
6. Merge this supplementary register with the repository's existing 19-record register only after record-level matching; do not add counts arithmetically without deduplication across batches.
7. Recompute PRISMA counts from the reconciled record-level ledger, distinguishing records, reports, and studies.
8. Complete data charting for every eligible study. The current detailed extraction of REC-001, REC-003, and REC-004 is a starting point, not a complete review.

## 7. Primary-source verification links

- DOCFORGE-BENCH: https://arxiv.org/abs/2603.01433
- FSTS / NeurIPS 2025: https://proceedings.neurips.cc/paper_files/paper/2025/hash/df34ea73a7e2108b816194200f1442be-Abstract-Datasets_and_Benchmarks_Track.html
- AIForge-Doc: https://arxiv.org/abs/2602.20569
- AIForge-Doc dataset card: https://huggingface.co/datasets/Scam-AI/AIForge-Doc-v1
- ReceiptSense: https://arxiv.org/abs/2406.04493
- STFD official project: https://github.com/ZeqinYu/STFL-Net
- SECUREPAY: https://ijctjournal.org/securepay-explainable-cross-modal-ai-framework-upi-payment-evidence/

## 8.1 Retrieval audit correction — 18 December 2026

The subsequent primary-source pass located the CVF Open Access full paper for REC-006 (DocTamper/DTD) and an open Zenodo conference-paper copy for REC-015 (TruFor). REC-015 must no longer be labelled paywalled/not retrieved; it is retrievable, although detailed extraction remains pending. REC-008 (STFD) is supported by the official author repository/dataset card and the NeurIPS 2025 FSTS paper, but the original ICASSP 2023 full paper has not yet been fully charted.

The earlier report's arithmetic “reports sought = 25” is not justified by the supplied status ledger. The 13 Include decisions are candidates retained for full-text retrieval; the 12 Awaiting-classification decisions have not all been shown to have undergone retrieval attempts. Therefore the 12 Awaiting records must not be automatically added to “reports sought.” The 25 figure is a count of Include + Awaiting screening states, not a verified PRISMA report-retrieval count. Use the record-level log in `extraction/fulltext-access-log-2026-12-18.md` and keep reports sought, reports retrieved, reports assessed, and awaiting classification as separate fields.


## 9. Full-text charting completed after the initial audit — 18 December 2026

Two important records previously marked as pending detailed extraction have now been charted from full primary text:

- **REC-003 FSTS (NeurIPS 2025):** The proceedings full PDF and appendix were inspected. The extraction now includes 67 participants, 16,750 real-world editing instances, five manipulation types, four evaluation protocols, five real-world test sets, Tables 2–3 and extended Tables 5–7, and the authors' stated limitations. In the synthetic-to-real protocol, TruFor's mean pixel F1/AUC is reported as 0.477/0.912 with FSTS-T versus 0.198/0.785 with DocT-T; on STFD, 0.190/0.865 versus 0.091/0.787. These are publisher-paper results, not independent replication.
- **REC-015 TruFor (CVPR 2023):** The full arXiv paper, IEEE record, and Zenodo paper copy were inspected. The paper explicitly evaluates Facebook/WhatsApp uploaded images; TruFor fixed-threshold F1 on WhatsApp is 0.713 (CASIAv1), 0.465 (DSO-1), and 0.461 (CocoGlide). These are general image-forgery datasets, not wallet-receipt results. The paper also reports the model's limitation that it cannot detect fully generated images and requires pixel-level supervision for its separate training phases.

The supplementary extraction worksheet and primary-source note contain the full charting fields and transferability caveats. This changes the full-text status of REC-003 and REC-015, but does not resolve final eligibility, full database searching, all remaining records, or final PRISMA counts.


## 10. Additional full-text retrieval — REC-001 and REC-004

The arXiv full PDFs for DOCFORGE-BENCH v3 (REC-001) and AIForge-Doc (REC-004) were retrieved on 2026-12-18. Preliminary charting now records the benchmark design and calibration failure reported by DOCFORGE-BENCH, and the source-dataset composition, numeric-field inpainting pipeline, train/test split, and headline baseline results reported by AIForge-Doc. These remain preprint-level evidence. Exhaustive result-table extraction, quality appraisal, and independent verification of all metrics remain incomplete; the log therefore does not classify either source as fully charted in every field.


## 11. DOCFORGE-BENCH detailed table and reporting audit

Further full-text inspection of the arXiv HTML/PDF clarified several points that should accompany any use of REC-001:

- TruFor reports Pixel-F1 0.664 on T-SROIE, 0.689 on MixTamper, and 0.522 on FSTS-1.5k, but falls below 0.2 on the other five datasets. ASCFormer leads on T-SROIE (0.779), RTM (0.265), and ReceiptForgery (0.260); CAFTB-Net leads on FSTS-1.5k (0.671). No method meets the authors' own criterion of Pixel-F1 >=0.3 on at least six of eight datasets.
- ReceiptForgery's test split is 218 images (35 forged, 183 authentic); pixel metrics are calculated only on the 35 forged images and use rasterized bounding-box annotations. The paper explicitly defers image-level AUROC analysis, even though authentic/forged images are available in three datasets.
- The detailed calibration experiment covers only 8 of 112 method-dataset pairs; systematic threshold-calibration recovery over all pairs is deferred. The abstract's 39–55% recovery statement must not be interpreted as a comprehensive experiment across the full benchmark.
- The paper describes eight datasets overall, but Table 3's mean Pixel-F1/AUC summary is explicitly averaged over seven datasets; other figures describe eight-dataset averages. These denominators are not interchangeable.
- **Bibliographic reconciliation (completed):** The full DOCFORGE-BENCH v3 PDF title page and its author-contact table were inspected directly. The PDF author order is Zengqi Zhao, Weidi Xia, En Wei, Yan Zhang, Jane Mo, Tiannan Zhang, Yuanqin Dai, Zexi Chen, Yiran Tao, and Simiao Ren. The manuscript and BibTeX use these PDF spellings and this order. The arXiv metadata has name variants for two authors; they are not substituted for the names printed in the v3 PDF. Preserve DataCite DOI 10.48550/arXiv.2603.01433 and version 3 revision date 24 Oct 2026.

These issues do not invalidate the benchmark, but they affect how its aggregate metrics, calibration claims, and bibliographic record should be reported.


## 12. Critical AIForge-Doc release audit and new 2026 text-forensics papers

A current-version check of the official AIForge-Doc Hugging Face dataset cards materially changed the interpretation of REC-004 and added REC-031–REC-035.

### REC-004 / AIForge-Doc v1 release correction
The paper's original 4,061 specifications and headline results refer to the v1.0.0 dataset. The current v1.0.2 release contains 3,970 paired forged/authentic images (3,189 train, 781 test). The v1.0.1 correction removed 91 entries and fixed severe train/test leakage: v1.0.0 had 527 training forgeries whose untouched authentic originals appeared in the test authentic pool. The current card explicitly warns that published v1 baseline metrics are not directly comparable with v1.0.1 or later. The current release also has a measurable grayscale shortcut (57.5% balanced accuracy overall, 81.0% SROIE), repeated authentic pages within splits, and source-level imbalance. The current licence is CC BY-NC-SA 4.0, not the older inconsistent CC BY 4.0 metadata. These facts are now recorded in the new source note and supplementary chart.

### REC-031 / AIForge-Doc v2
The full arXiv paper and current v2.0.2 dataset card are charted. Its zero-shot detector baseline evaluates all 3,066 forged + 3,066 authentic pairs across the full supplied package, not only the 613-pair testing split. TruFor AUC is 0.599, DocTamper 0.585; the self-judge's 0.532 is binary balanced accuracy, not continuous ROC-AUC. The card documents cross-generation source overlap (479/613 v2 test rows share pages from v1 training), six within-v2 duplicate-page test rows, a grayscale shortcut, source-selection imbalance, and current CC BY-NC-SA 4.0 terms. It has no Arabic or mobile-wallet screenshot subset.

### REC-033 to REC-035
- EviForensics (arXiv:2612.26038) adds full-text component evidence on evidence-grounded forensic VLM reasoning, with important source-overlap/transfer caveats.
- SC-RF (ACM MM 2026, DOI 10.1145/3767308.3836003) adds peer-reviewed open-set visual text localization evidence across DocTamper, T-IC13, and OSTF.
- SEED (ACM MM 2026, DOI 10.1145/3767308.3837701) adds a peer-reviewed challenge-system paper on joint text-forgery detection/localization and structured reporting.

These additions expand selected-source charting only. They do not constitute a systematic database export, complete title/abstract screening, final eligibility decision, or PRISMA flow update.


## 13. REC-036 — MLLM-Edit full-text recovery

The NeurIPS 2026 Evaluations and Datasets Track paper and official repository were inspected. MLLM-Edit contains text images from 20 sources, including photographed receipts and screenshots spanning Android, iOS, HarmonyOS, Linux, macOS, and Windows. It uses 18 MLLM editors and insertion/removal/replacement edits. The repository lists 44,286 v1 images and 197,927 v2 images. Exact receipt/payment-receipt/wallet-screenshot counts are not separately reported in the inspected material; Arabic coverage is not established. The paper reports severe performance drops for traditional detectors on MLLM-based text forgeries and no error bars/significance tests. It is retained as close/component evidence, not direct wallet evidence. Dataset redistribution is prohibited by the project terms.


## 14. REC-037 to REC-040 — WhatsApp and Arabic OCR resource pass

- **REC-037:** Full JASTE-hosted PDF inspected. It is a technical review proposing metadata/ELA/clone/OCR/interface-consistency and corroboration workflow. It has no original experiment or performance metrics. The PDF contains ISSN and editorial-date placeholders; the journal self-reports double-blind peer review and Garuda lists the journal/article (E-ISSN 31645739, no DOI), but the article's individual review history cannot be confirmed from the PDF. ELA caveat is useful, but this is not validated evidence.
- **REC-038:** A 2026 Arabic OCR technical benchmark reports CER on 44 common real scans/photos (Surya 3.9%, Apple Live Text 5.0%, Apple Vision 8.1%, EasyOCR 18.7%, Tesseract 19.7%, PaddleOCR 33.5%). The author explicitly excludes receipts/invoices/forms; it is not peer-reviewed and not target-domain validation.
- **REC-039:** Synthetic Egyptian Arabic/English receipt OCR dataset. Hugging Face viewer shows 8.5k rows while the description says about 50k images; licence field was not populated in the inspected card. Do not use as a real-world dataset or assume redistribution rights.
- **REC-040:** Alhazen-OCR card reports 52,726 training and 1,000 evaluation rows, largely synthetic Arabic documents/invoices plus handwriting. It has no forgery labels or wallet screenshots; source-level licences should be preserved.

These sources enrich the contextual OCR and messaging-app evidence map. REC-038 to REC-040 are dataset/technical resources, not independent peer-reviewed studies. REC-037's journal status needs verification before final inclusion.


### REC-037 venue verification correction

The journal's official “About” and “Peer Review Process” pages state that JASTE uses double-blind review by at least two independent reviewers. Garuda's journal directory lists JASTE and E-ISSN 31645739; Garuda also lists the article. Thus, journal-level peer-review claims and directory presence are now documented. The article PDF itself still contains placeholder ISSN and editorial dates, so its individual review history is not independently verifiable. The source remains a technical review with no empirical results.


## 15. REC-041 — direct payment screenshot verification disclosure

The full Technical Disclosure Commons record and PDF were inspected. Seetharaman and Bulusu (25 Oct. 2024) propose extracting transaction ID, timestamp, payer/payee, and amount from a payment screenshot, then cross-checking these values against payment-platform records (UPI is the example). The disclosure explicitly describes screenshots sent through messaging apps, recipient-initiated verification, consent-based access to payment data, and optional on-device processing. It is a CC BY 4.0 defensive publication, not a peer-reviewed study or patent grant. It provides no dataset, implementation, algorithm specification, experiment, or performance metrics. It is therefore direct conceptual evidence with very low empirical weight.
