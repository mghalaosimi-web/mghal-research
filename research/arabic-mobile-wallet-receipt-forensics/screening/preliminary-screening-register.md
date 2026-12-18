# Preliminary Record Screening Register

**Version:** 0.3  
**Updated:** 2026-12-18 — supplementary public discovery  
**Purpose:** Auditable preliminary screening of the 19 bibliographic records already held in the project, plus newly discovered records. This is a working title/abstract and source-type triage register. It is **not** the final PRISMA selection log and does not establish a final included-study count.

## Decision vocabulary

- **Retain — full text required:** title/abstract or source record is relevant; final eligibility awaits full-text review.
- **Retain as contextual/resource evidence:** useful for methods, datasets, standards, or background; do not mix with empirical detector studies.
- **Exclude from evidence set:** does not meet the review's evidence-source criteria; it may still be mentioned as methodological guidance or grey-literature context.
- **Pending verification:** bibliographic identity, peer-review status, or full text requires checking.

## A. Existing 19 records

| Ref. | Record | Preliminary decision | Reason / limitation | Next action |
|---:|---|---|---|---|
| [1] | PRISMA-ScR statement (Tricco et al., 2018) | Exclude from topic evidence; retain as reporting guidance | Review-reporting guideline, not evidence about image forensics, OCR, or payment screenshots | Use only to guide reporting checklist |
| [2] | Arabic OCR survey (Faizullah et al., 2023) | Retain — contextual/component | Directly informs Arabic OCR pipeline and script-specific challenges; survey rather than target-domain detector | Full-text charting of datasets, methods, and limits |
| [3] | KITAB-Bench (2025) | Retain — component/resource | Arabic OCR/document-understanding benchmark; not wallet screenshot forgery | Full 19-page ACL paper inspected; 8,809 samples across 9 domains/36 subdomains; no quantified receipt subset or forgery labels. Official ACL metadata supplies canonical 10-author citation and DOI; PDF title page uses abbreviated/different name forms |
| [4] | Zheng et al. image-tampering survey (2019) | Retain — contextual | Broad image-forensics taxonomy; not receipt- or wallet-specific | Full-text chart methods and limitations |
| [5] | Mareen et al. (2024) | Retain — component | Image-forgery detection/localization fusion; adjacent technical evidence | Full-text chart fusion design and evaluation |
| [6] | Duszejko et al. (2025) | Retain — contextual/component | Review of passive/active image-manipulation detection; broad domain | Full-text chart scope and relevant methods |
| [7] | Anwar et al. WhatsApp PNG quality (2021) | Retain — transformation evidence | Publisher abstract and metadata inspected; compares PNG before/after WhatsApp using RMSE, SSIM, PSNR, and MD5; gallery image vs document sending differ | PDF text not yet extracted; chart tested devices/app version and exact protocol from full text |
| [8] | Chen & Hsu JPEG recompression (2011) | Retain — forensic component | JPEG recompression traces relevant to image processing; not wallet-specific | Full-text chart assumptions and test conditions |
| [9] | Chen et al. JPEG-resampling-JPEG (2017) | Retain — forensic component | Processing-chain detection; transferability to screenshots requires caution | Full-text chart pipeline and dataset |
| [10] | CORU / ReceiptSense (Abdallah et al., 2024; arXiv v2 2025) | Retain — Arabic receipt resource | Full-text-reviewed Arabic-English retail receipt OCR/information extraction and QA; no forgery labels | 20k key-information receipts, 30k OCR images, 10k item annotations, 1,265 QA receipts; cite arXiv v2 only because the PDF's ACM venue/DOI fields remain template placeholders |
| [11] | NIST IR 8387 (2022) | Retain — contextual guidance | Digital evidence preservation guidance; not a detector study | Extract relevant preservation recommendations; label technical report |
| [12] | Mehrjardi et al. image-forgery survey (2023) | Retain — contextual | Deep-learning image-forgery survey; broad domain | Full-text chart taxonomy and evaluation caveats |
| [13] | FIDD-6000 (Rana et al., 2026) | Retain — close adjacent evidence | Publisher full text inspected: 6,000 images (1,000 authentic/5,000 manipulated), pixel masks, 15 classical methods; highly relevant to social-platform degradation but not wallet UI/Arabic | Dataset taxonomy has a three-vs-four-category reporting ambiguity; inspect release and chart external validity |
| [14] | GAIDA / AraReceipt (Mesabah et al., 2026) | Retain — Arabic OCR/annotation component | Preprint and 100-image Arabic receipt dataset; single annotator, no independent agreement; not a forgery dataset | Chart full text and dataset card; keep paper and dataset as one research contribution |
| [15] | Bill Safe (Chakraborty, 2025) | Retain provisionally — full text inspected | Retail bill/receipt forgery task; reports 97.1% accuracy, 97.3% precision, 97.5% recall, but abstract/private-dataset sample counts conflict with detailed section counts | Resolve dataset-count inconsistency (5,000 vs 1,041 vs 2,014); private data unavailable; treat metrics cautiously |
| [16] | Find it again! (Martínez Tornés et al., 2023) | Retain — closest receipt-forgery resource | 988 scanned receipts, 163 modified; scanned retail receipts, not Arabic wallet UI | Full-text chart labels, benign edits, baselines, split |
| [17] | Nandanwar et al. forged text (2020) | Retain — localized text-forgery component | Receipt price-text alterations; segmented text task, not end-to-end wallet screenshot | Full-text chart task, sample construction, metrics |
| [18] | Arabic Documents OCR Dataset (Humans in the Loop) | Retain — dataset/resource | 10,000 Arabic document images across 12 categories; receipt subset count unspecified; no forgery labels | Verify actual dataset release/version and receipt subset size |
| [19] | FORENSIQ (Gowtham et al., 2026) | Retain — adjacent financial-document system | Multimodal invoice detection; 1,972 counterfeit samples synthetically generated per source record; no Arabic wallet evaluation | Full-text chart synthetic construction, splits, metrics, limits |

**Interpretation:** Records marked “retain” are candidates for full-text charting or contextual/resource mapping, not a final set of included studies. The current project has not yet completed full-text eligibility assessment for all records.

## B. Newly discovered records

| ID | Record | Preliminary decision | Reason / limitation | Next action |
|---|---|---|---|---|
| N1 | Seetharaman & Bulusu, “Payment Screenshot Verification for Fraud Prevention” (Technical Disclosure Commons, 2024) | Exclude from empirical evidence set; retain as grey-literature context | Directly addresses manipulated payment screenshots and comparison with payment-platform data, but accessible record is a technical disclosure abstract without enough reproducible method/evaluation detail; linked full text could not be inspected in this pass | If full disclosure text becomes accessible, reassess against technical-report eligibility |
| N2 | Simanjuntak, “Digital Image Forensics for Authenticating WhatsApp Screenshots Using Metadata and Error-Level Analysis” (JASTE, 2026) | Pending verification / retain candidate | Direct screenshot-forensics relevance; accessible metadata/abstract only; journal and full-text methodological quality not yet independently checked | Retrieve full text, verify venue/publisher, inspect references and methods before eligibility decision |
| N3 | ElNeMeR Receipt Forgery Detector ONNX model card | Exclude from scholarly evidence set; retain only as an implementation lead if needed | Model-card/product description, not a peer-reviewed study or independently validated benchmark; promotional claims cannot establish detector performance | Do not cite as research evidence; optional code/model inspection outside this review |

| N4 | Yu et al., “Learning to Locate the Text Forgery in Smartphone Screenshots” (ICASSP 2023; DOI 10.1109/ICASSP49357.2023.10095070) | Retain — direct screenshot-forgery component | STFD/STFL-Net addresses text manipulation localization in real-device screenshots; official project lists mobile-payment and online-banking contexts and five manipulation types; not specifically Arabic wallet screenshots | Full paper extraction: dataset counts, language distribution, splits, metrics, payment subset and limitations |
| N5 | Martínez Tornés et al., “Detecting Forged Receipts with Domain-Specific Ontology-Based Entities & Relations” (ICDAR 2023; DOI 10.1007/978-3-031-41682-8_12) | Retain — close receipt-semantic component | Separate ICDAR paper on receipt fraud using raw text, extracted entities and ontology-based triples; distinct DOI/title from the Find it again! dataset paper | Retrieve chapter and verify dataset overlap, evaluation and generalizability |
| N6 | Kasem et al., “Advancements and Challenges in Arabic Optical Character Recognition: A Comprehensive Survey” (DOI 10.1145/3768150) | Retain — Arabic OCR component | Peer-reviewed ACM Computing Surveys article; complements the 2023 Arabic OCR survey; not a receipt-forgery detector | Freeze final version-of-record issue year/volume/pages from ACM and chart full text |
| N7 | Al-Wesabi et al., “A zero watermarking approach for content authentication and tampering detection of Arabic text…” (DOI 10.1016/j.jksuci.2019.11.005) | Retain as contextual component; do not treat as screenshot detector | Arabic text-content authentication via zero-watermarking; distinct from pixel-level screenshot manipulation localization | Verify complete citation and full-text assumptions, especially need for reference text |
| N8 | “Robust Content Authentication and Tampering Detection of Arabic Text Transmitted Through the Internet” (IEEE record 10351462) | Pending verification | Search result indicates Arabic text integrity/authentication, but DOI and proceedings identity are not yet confirmed | Verify exact IEEE metadata and full text before adding to bibliography |

## C. Deduplication and record identity decisions

| Records / names | Deduplication decision | Rationale |
|---|---|---|
| CORU and ReceiptSense | Treat as one research resource/publication family, not two independent studies | ReceiptSense is the dataset name associated with the CORU paper and release |
| GAIDA and AraReceipt | Treat as one paper plus its dataset artifact, not two independent studies | AraReceipt is the dataset contribution produced by the GAIDA workflow |
| Find it again! project page and ICDAR 2023 paper | One dataset/study record with multiple source locations | Project page and paper describe the same 988-receipt resource |
| FORENSIQ IEEE record and author/proceedings metadata | One publication record | Secondary metadata checks are verification sources, not additional studies |
| Nandanwar et al. publisher page and contest dataset description | One paper plus its underlying benchmark reference | Do not count the dataset page as a second paper |

No database-export deduplication has been performed because no Scopus, Web of Science, IEEE Xplore, ACM DL, ScienceDirect, or SpringerLink exports are currently present in the repository. Therefore, no overall duplicate-removal number is reported.

## D. Full-text charting status

No record in this register should be considered fully charted merely because its abstract, publisher page, or dataset card was inspected. For each retained record, the charting worksheet must capture the full citation, source type, dataset provenance, sample construction, language, acquisition pathway, manipulation labels, ground truth, methods, evaluation split, metrics, limitations, and evidence-strength classification.

## E. Screening integrity statement

The decisions above are preliminary source-level triage based on the 19 references already in the manuscript and the additional discovery records listed here. They are not a completed title/abstract screening of database exports, and they are not a full-text selection count. The PRISMA flow diagram must remain unpopulated until database records and screening decisions are available at record level.


## F. Additional 2026 sources recovered on 18 December 2026

| ID | Record | Preliminary decision | Reason / limitation | Next action |
|---|---|---|---|---|
| REC-031 | Wu et al., “When the Forger Is the Judge: GPT-Image-2 Cannot Recognize Its Own Faked Documents” (arXiv:2604.25213) | Retain — close/adjacent financial-document evidence | Full text charted; GPT-Image-2 document forgeries, not Arabic wallet screenshots. Headline baseline is zero-shot over full paired set; self-judge statistic is balanced accuracy. | Critical appraisal; preserve dataset-version and sampling caveats |
| REC-032 | AIForge-Doc v1.0.2 and v2.0.2 official dataset cards | Retain as dataset/release documentation; **not an independent study** | Current release cards reveal v1.0.0 leakage, corrected counts, grayscale shortcuts, cross-generation overlap, and licence details. Linked to REC-004 and REC-031. | Cite as dataset artifacts; do not add to independent study count |
| REC-033 | Pandey & Chang, “EviForensics: Do Forensic Reasoners Check the Image?” (arXiv:2612.26038) | Retain — component evidence | Full text charted; evidence-grounded VLM reasoning and text localization. Not Arabic receipt or wallet-specific. Source overlap constrains transfer claims. | Critical appraisal; distinguish held-out from in-training benchmarks |
| REC-034 | Zhang et al., “Open-Set Visual Text Forensics via Sparse-Constraint Rectified Flow” (ACM MM 2026; DOI 10.1145/3767308.3836003) | Retain — component evidence | Peer-reviewed text-forgery localization across DocTamper, T-IC13, and OSTF; no Arabic wallet or messaging-app test. | Critical appraisal and transferability mapping |
| REC-035 | Wong et al., “SEED: Simple ViT and Evolving Harness for Explainable Text Forgery Detection” (ACM MM 2026; DOI 10.1145/3767308.3837701) | Retain — component/system evidence | Peer-reviewed challenge-system paper; RealText-V2 plus synthetic training; not wallet-specific. Authors report overfitting/capacity sensitivity. | Critical appraisal; do not interpret challenge rank as external validation |

**Record-family and counting rule:** REC-004 (AIForge-Doc v1 paper), REC-031 (AIForge-Doc v2 measurement paper), and REC-032 (versioned dataset cards) belong to one research/data family but are not duplicate records: the two papers answer different questions, while the cards are data-release artifacts and must not be counted as independent studies. No PRISMA totals are updated by this supplementary retrieval alone.


| REC-036 | Yu et al., “MLLM-Edit: Benchmarking Image Forgery Detection and Localization under MLLM-based Editing” (NeurIPS 2026) | Retain — close/component evidence | Full paper and official dataset repo inspected; 20 text-image sources include receipts and screenshot images across six OS families, 18 MLLM editors; no identified Arabic/wallet-specific count; no messaging-app transfer test | Final appraisal; link dataset as same research family, do not count card separately |


## G. WhatsApp and Arabic OCR supplementary records — 18 December 2026

| ID | Record/resource | Preliminary decision | Reason / limitation | Next action |
|---|---|---|---|---|
| REC-037 | Simanjuntak, “Digital Image Forensics for Authenticating WhatsApp Screenshots Using Metadata and Error-Level Analysis” (JASTE-hosted article, Feb. 2026) | Retain as contextual technical review; journal self-reports double-blind peer review and is listed in Garuda | Full PDF proposes a layered workflow and cautions ELA; no original dataset, experiment, sample, or metrics; PDF has ISSN/date placeholders and journal-title inconsistency | Record Garuda E-ISSN 31645739/no DOI; article PDF still has editorial-date/ISSN placeholders; do not treat as empirical validation |
| REC-038 | Ribeaud, “Arabic OCR in the UAE: 14 engines on UAE laws and real scans” (technical report/repository, 2026) | Retain as contextual OCR resource, not peer-reviewed study | 44-page common real scan/photo comparison; no receipt/invoice/form evaluation | Map CER/reading-order methodology; no forgery evidence |
| REC-039 | Egyptian Receipts OCR Dataset (Hugging Face) | Retain as dataset artifact only | Synthetic Arabic/English receipts; viewer 8.5k rows vs narrative about 50k; licence unclear; no wallet/transaction truth | Verify release count and licence; do not count as study |
| REC-040 | Alhazen-OCR dataset (Hugging Face) | Retain as dataset artifact only | 52,726 train / 1,000 eval; mostly synthetic docs/invoices and handwriting; no receipt forgery masks | Map as Arabic OCR resource; not a study |

No PRISMA study count is changed by adding dataset artifacts. REC-037 may or may not meet the protocol's technical-report inclusion threshold after venue and peer-review verification.


| REC-041 | Seetharaman & Bulusu, “Payment Screenshot Verification for Fraud Prevention” (Technical Disclosure Commons, 25 Oct. 2024) | Retain — direct conceptual/technical evidence | Explicitly addresses manipulated payment confirmation screenshots sent via messaging apps; proposes extracting transaction fields and cross-checking provider-side payment records. CC BY 4.0. No dataset, implementation, detector, experiments, or measured results. | Include in conceptual evidence map; do not count as empirical detector study or peer-reviewed paper |


## H. Supplementary primary-source full-text screening — 18 December 2026

| ID | Record | Screening decision | Primary-source assessment | Counting / next action |
|---|---|---|---|---|
| REC-024 | Wong et al., ADCD-Net (ICCV 2025) | **Include — Component evidence** | Full ICCV paper and supplement inspected. RGB/DCT document-forgery localization; trained on DocTamper and evaluated on cross-domain document sets with compression and geometric distortions. | Existing record enriched, not new. Not Arabic-wallet or messaging-app evidence. |
| REC-042 | Gardella et al., scanned-document character insertion forensics (ICCVW VisionDocs 2025) | **Include — Component evidence** | Full paper inspected. Word-level tests on 34 scanned documents / 6,229 words from the SUPATLANTIQUE retouching subset; scanner-noise and chromatic methods. | New study; scanned-document evidence only, not native screenshots. |
| REC-043 | Qu et al., Detect Any AI-Counterfeited Text Image (CVPR 2026) | **Include — Close evidence** | Full paper and supplement inspected. DanceText covers 108 image categories, six listed languages including Arabic, and eight test subsets; no separately quantified Arabic wallet-receipt subset. | New study; preserve the 48-vs-49 generator-count discrepancy and cross-language generalization caveat. |
| REC-044 | Guan et al., NTIRE FR³ receipt restoration and reasoning (CVPRW 2026) | **Include — Adjacent receipt-processing component** | Full paper inspected. Paired degraded/clean printed-and-photographed receipts; restoration and financial QA, without forgery labels. | New adjacent component source; do not classify as a forgery detector. |
| REC-045 | MLLM-Edit (2026) | Duplicate of REC-036 | Same paper already charted in the repository. | Merge metadata to REC-036; no new record/study. |
| REC-046–REC-047 | AIForge-Doc v1.0.2 / v2.0.2 cards | Dataset artifacts already represented by REC-032 | Versioned dataset release cards for REC-004/REC-031. | Link to REC-032; no independent-study count. |
| REC-048 | Simanjuntak JASTE (2026) | Duplicate of REC-037 | Same article and article URL. | Merge metadata to REC-037; no new record/study. |
| REC-049 | Seetharaman & Bulusu TDC (2024) | Duplicate of REC-041 | Same defensive disclosure and TDC article 7477. | Merge metadata to REC-041; no new record/study. |
| REC-050 | Ketaba-OCR (NakbaNLP 2026) | **Exclude from core topic evidence; retain as out-of-scope Arabic HTR context** | Full paper inspected; historical Palestinian memoir handwriting, not receipts or financial documents. | Do not transfer manuscript CER/WER to receipt OCR. DOI 10.63317/3inc2znes52o. |
| REC-051 | Mubsir OCR (NakbaNLP 2026) | **Exclude from core topic evidence; retain as out-of-scope Arabic HTR context** | Full paper inspected; historical Arabic handwriting on NAKBA corpus, not receipts or financial documents. ACL metadata and PDF author-name renderings differ. | Do not transfer manuscript CER/WER to receipt OCR. DOI 10.63317/44f6f4a6cxma. |
| REC-052 | Ribeaud Arabic OCR benchmark | Duplicate grey-literature resource of REC-038 | Same non-peer-reviewed benchmark/report. | Merge to REC-038; exclude from peer-reviewed study count. |

**Cross-batch integrity:** REC-045 = REC-036; REC-048 = REC-037; REC-049 = REC-041; REC-052 = REC-038. REC-046 and REC-047 are dataset release artifacts already covered by REC-032. No new records overwrite REC-031–REC-041.

**Interpretation:** The three new core/adjacent papers REC-042–REC-044 add scanned-document forensics, multilingual AI-counterfeit text detection, and receipt restoration/financial reasoning. They answer different questions and must not be presented as direct validation of Arabic mobile-wallet screenshots.


## I. Additional full-text source — REC-053

| ID | Record | Screening decision | Primary-source assessment | Counting / next action |
|---|---|---|---|---|
| REC-053 | Zhang et al., GPT4o-Receipt (arXiv:2603.11442, 2026) | **Include — Close evidence** | Full PDF inspected. 1,235 receipts: 935 GPT-4o/GPT-Image-1-generated and 300 authentic public-source images; 159 merchant categories; five MLLM evaluators and 30 human annotators. | Distinct study on fully AI-synthesized receipts. Primarily English North American/UK; no Arabic/wallet subset or messaging-app test. Arithmetic error assessments are not independently verified ground truth. |

REC-053 is distinct from REC-004/REC-031/REC-032: it studies full-image receipt synthesis and arithmetic/factual consistency, whereas AIForge-Doc studies inpainting-based document tampering and has separate dataset versions.


## J. Full-text reassessment of existing Arabic OCR resources

| Record | Screening decision | Full-text findings | Evidence boundary |
|---|---|---|---|
| REC-005 ReceiptSense / CORU | Include — Component evidence | Full arXiv v2 paper and project dataset documentation inspected. 20,000 key-information receipt records, 30,000 OCR images, 10,000 item annotations, 1,265 QA receipt images with 40 questions each; 53.6% Arabic, 26.2% English, 20.3% mixed. | Retail receipt OCR/understanding only; no forgery labels or mobile-wallet screenshot test. Cite arXiv v2, not a peer-reviewed ACM version, because the PDF retains publication-template placeholders. |
| REC-011 KITAB-Bench | Include — Component evidence | Full ACL 2025 paper inspected. 8,809 samples, 9 domains, 36 subdomains; includes image-to-text, layout, tables, charts, diagrams, VQA, handwriting, and synthetic task subsets. | Arabic OCR benchmark; no separately quantified receipt subset or manipulation labels. Canonical author citation uses ACL metadata; PDF title page uses shortened/different author-name forms. |


## K. Additional full-text review — LogicLens and DocTwin

| Record | Screening decision | Full-text findings | Evidence boundary |
|---|---|---|---|
| REC-020 LogicLens | Include — Close evidence | Full arXiv paper inspected. RealText 5,397 images, including 905 dense-text images; external T-SROIE receipt benchmark contains 986 images. On T-SROIE, detection F1 is 99.4%, while grounding mF1 is 11.0 and mIoU 9.1. | Text-centric receipt forgery analysis; PR² annotations are LLM multi-agent generated and dataset release is stated as future work. No Arabic or mobile-wallet subset. |
| REC-054 DocTwin | Include — Close evidence | Full paper and supplementary material inspected. 43,365 images with 27,314 forgeries and matched genuine twins; 32,015 train, 3,726 validation, 7,624 test. Six source corpora include CORD/SROIE/WildReceipt receipts, DocILE business documents, XFUND forms, and Ghega technical pages. | Paired generative-document benchmark; no Arabic receipt corpus or wallet interface. Two generators, three attack scopes, and explicit source-shortcut controls. |

REC-020 and REC-054 are distinct papers and are not duplicates of the existing AIForge-Doc records. REC-054 uses AIForge-Doc only as an external transfer benchmark.


## L. Full-text reassessment — REC-015 TruFor

| Record | Screening decision | Full-text findings | Evidence boundary |
|---|---|---|---|
| REC-015 TruFor | Include — Component evidence | Full CVPR 2023 paper inspected. RGB/Noiseprint++ fusion, confidence map, generic manipulation datasets, and social-platform robustness results charted. Table 4 tests Facebook and WhatsApp uploads/downloads on CASIAv1+, DSO-1, and CocoGlide. | Fixed-threshold pixel F1 on DSO-1 is 0.685 Facebook vs 0.465 WhatsApp. This is generic image-forgery evidence, not Arabic receipt/wallet validation. The authors state that TruFor cannot detect fully generated images. |


## M. REC-023 — Tampered-SROIE receipt text tampering

| Record | Screening decision | Verified source facts | Evidence boundary |
|---|---|---|---|
| REC-023 Wang et al. (2022) | Include — Close/component evidence | Publisher abstract and official author repository identify Tampered-SROIE with 986 receipt images (626 train/360 test), RGB/frequency relationship modeling, and reported F1 95.97% real text / 96.80% tampered text. DOI 10.11959/j.issn.2096-109x.2022035; Chinese Journal of Network and Information Security, 8(3), 29–40. | Abstract/repository verified; full paper not inspected. SROIE retail receipts, not Arabic wallets. LogicLens REC-020 later evaluates the same T-SROIE benchmark; these are distinct papers. |
