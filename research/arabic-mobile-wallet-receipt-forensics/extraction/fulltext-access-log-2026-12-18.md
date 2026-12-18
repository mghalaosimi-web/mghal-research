# Supplementary Full-Text Retrieval and Assessment Log — 2026-12-18

**Important:** This is a record-level audit of the Gemini handoff candidates. “URL available” is not equivalent to “full text read”; “retrieved” is not equivalent to “eligible.” The 12 Awaiting-classification records have not automatically become reports sought.

| Record | Screening status in handoff | Primary-source access located | Retrieval / assessment status after this pass | Next action |
|---|---|---|---|---|
| REC-001 DOCFORGE-BENCH v3 | Include | arXiv v3 full PDF/HTML | Full PDF retrieved; benchmark design, 14 methods/8 datasets, calibration findings, and limitations preliminarily charted; exhaustive result-table extraction pending | Complete per-dataset/per-method table charting and verify version/metrics |
| REC-003 FSTS | Include | NeurIPS proceedings full PDF and appendix | **Full proceedings paper and appendix inspected**; dataset construction, four protocols, Tables 2–3, extended Tables 5–7, and limitations charted | Complete bibliographic reconciliation and quality/transferability appraisal |
| REC-004 AIForge-Doc v1 | Include | arXiv v2 full text; official Hugging Face v1.0.2 card | Paper methods/results preliminarily charted; **current release audit completed**: 3,970 paired images, 91 records removed after v1.0.0 leakage, corrected licence, grayscale/source confounds. Original paper baselines are not comparable to corrected release. | Final quality appraisal; do not treat v1.0.0 baseline as corrected-release performance |
| REC-005 ReceiptSense | Include | arXiv v2 full text and CORU project/Hugging Face dataset card | Full paper and dataset documentation inspected; task-specific splits, language distribution, data provenance, baselines, and publication-template caveats charted | Component evidence only; no forgery labels or wallet screenshots |
| REC-006 DTD / DocTamper | Include | CVF Open Access full PDF | Full paper retrieved; dataset/method/compression sections and core result tables inspected; key F-scores and JPEG-Q IoU values charted | Complete remaining protocol/quality appraisal and verify all secondary tables |
| REC-008 STFD / STFL-Net | Include | IEEE metadata/abstract; official author repository and dataset card; corroborating NeurIPS appendix | Publisher full text not retrieved in this pass; primary project/dataset documentation inspected; cross-source sample counts verified | Retrieve publisher PDF through author/university access and chart original ICASSP paper |
| REC-010 VISION | Include | Springer Open Access PDF URL | URL located; full text not charted in this pass | Retrieve and chart only if retained by protocol |
| REC-011 KITAB-Bench | Include | ACL Findings 2025 full PDF and official Anthology metadata | Full 19-page paper inspected; 8,809 samples, task distribution, synthetic-vs-collected components, OCR results, and author metadata variants charted | Component evidence only; no quantified receipt subset or forgery labels |
| REC-012 Baseer | Include | arXiv record | URL located; full text not charted in this pass | Verify title/authors/version and chart |
| REC-013 Invizo | Include | arXiv HTML URL | URL located; full text not charted in this pass | Verify primary record and peer-review status |
| REC-015 TruFor | Include | arXiv full HTML, IEEE record, open Zenodo conference-paper copy, official implementation | **Full paper charted**: method, training/test datasets, metrics, WhatsApp/Facebook robustness table, and limitations inspected | Complete quality/transferability appraisal; keep as adjacent evidence, not wallet-specific evidence |
| REC-016 JPEG quantization | Include | arXiv HTML URL | URL located; full text not charted in this pass | Verify title/authors/version and chart applicability |
| REC-017 scanned-document copy-move | Include | University repository PDF | URL located; full text not charted in this pass | Retrieve and chart method/assumptions |
| REC-007 DocTamper companion preprint | Awaiting classification | arXiv record | Companion dataset/preprint linked to REC-006; not yet separately sought as an independent study | Decide whether it adds unique methods/data beyond CVPR paper |
| REC-009 ICDAR receipt competition | Awaiting classification | Project/GitHub link in handoff | Official competition paper/report not verified | Locate proceedings paper and determine if it is a separate report |
| REC-014 real text manipulation | Awaiting classification | DOI / publisher record | Metadata only in this pass | Verify publisher full text availability |
| REC-018 print/copy document forgery | Awaiting classification | Springer Open Access PDF URL | URL located; full text not charted | Retrieve and screen against protocol |
| REC-019 Token-to-Pixel | Awaiting classification | ACL Anthology PDF URL | URL located; full text not charted | Verify title/authors/proceedings record and screen |
| REC-020 LogicLens | Awaiting classification | arXiv HTML URL | URL located; full text not charted | Verify primary metadata and scope |
| REC-021 SECUREPAY | Awaiting classification | Journal PDF and journal page | Full text/abstract indicates proposal-stage work with no completed experimental results | Grey-literature/quality decision; do not treat as empirical validation |
| REC-022 AI deepfake/payment fraud | Awaiting classification | arXiv PDF URL | URL located; full text not charted | Verify primary record and direct relevance |
| REC-023 Tampered SROIE | Awaiting classification | arXiv record | Companion/underlying dataset record referenced in REC-001; full-text status not reconciled | Link to parent study and avoid duplicate study counting |
| REC-024 ADCD-Net | Awaiting classification | arXiv/ICCV record | URL located; full text not charted | Verify ICCV version and screen |
| REC-027 JPEG double-compression tool | Awaiting classification | ResearchGate page | Secondary repository only; primary publication not verified | Find original publication or exclude as unverified grey literature |
| REC-028 social-network compressed-image forgery | Awaiting classification | ResearchGate page | Secondary repository only; primary publication not verified | Find original publication or exclude as unverified grey literature |

## Reconciled interpretation

- The 13 Include decisions are title/abstract-stage candidates, not final included studies.
- The 12 Awaiting decisions remain unresolved and must not be counted as reports sought unless an actual retrieval attempt is recorded.
- REC-006 has a verified open full-text PDF and has been inspected at full-text level for core methodological sections.
- REC-008 is not yet a fully charted conference paper; its official repository and dataset documentation have been inspected.
- REC-015 is retrievable and now fully charted from the arXiv full text, IEEE record, and open Zenodo copy; its WhatsApp/Facebook robustness table and limitations are extracted.
- REC-007 and REC-023 are related dataset/preprint records; study-family relationships must be resolved before final study counts.
- Do not produce final PRISMA totals from this table until cross-batch duplicate matching and all eligibility decisions are complete.


## Full-text completion update — REC-003 and REC-015

On 2026-12-18, the NeurIPS 2025 FSTS proceedings PDF and appendix were inspected through the publisher proceedings source. Dataset construction, four evaluation protocols, main result Tables 2–3, extended result Tables 5–7, and author-stated limitations were charted. REC-015 TruFor was independently inspected using its full arXiv HTML version, IEEE record, and Zenodo conference-paper record; its social-network robustness table explicitly includes WhatsApp and Facebook uploads. Both records move from “full text located/pending extraction” to “full text charted.” They remain subject to final eligibility, duplicate-family, and critical transferability assessment.

Important interpretation: TruFor's WhatsApp numbers are for general image-forgery datasets, not Arabic wallet screenshots. FSTS uses STFD as a real-world screenshot test set and reports 4,094 images/30,269 patches, but does not establish Arabic/Yemeni wallet-specific coverage or a dedicated messaging-app transfer experiment.


## Additional full-text retrieval — REC-001 and REC-004

The arXiv full PDFs for DOCFORGE-BENCH v3 (REC-001) and AIForge-Doc (REC-004) were retrieved on 2026-12-18. Both now have preliminary source charting in `supplementary-source-charting-2026-12-18.md`. DOCFORGE-BENCH's calibration findings and AIForge-Doc's receipt/form inpainting pipeline and headline results have been extracted. Neither record is marked as exhaustively table-charted: per-dataset/per-method results and critical appraisal remain outstanding.


## Additional primary-source retrieval and charting — 18 December 2026

| New record | Source type / status | Full-text or release inspection | Screening / counting treatment |
|---|---|---|---|
| REC-031 — *When the Forger Is the Judge* (arXiv:2604.25213) | arXiv measurement-study preprint; full HTML and appendices inspected | Full dataset construction, four-judge protocol, Tables 2–4, per-source results, prompt ablation, calibration, and limitations charted | Retain as close/adjacent financial-document evidence; distinct paper from REC-004 |
| REC-032 — AIForge-Doc v1.0.2 and v2.0.2 dataset cards | Official dataset release artifacts, not independent papers | Current README/version notes, split corrections, leakage, source overlap, colour confounds, licensing, and baseline protocol inspected | Resource/artifact linked to REC-004/REC-031; never count as a separate study |
| REC-033 — EviForensics (arXiv:2612.26038) | arXiv preprint; full text and appendices indexed/inspected | Counterfactual reasoner protocol, localizer, text-localization benchmarks, source-overlap audit, and limitations charted | Retain as component evidence; no Arabic wallet or messaging-app evaluation |
| REC-034 — SC-RF (arXiv:2608.02258; ACM MM 2026, DOI 10.1145/3767308.3836003) | Peer-reviewed ACM MM 2026 paper; full text inspected | Training/evaluation datasets, zero-shot/full-shot definitions, Table 1, stress test, and method charted | Retain as text/document-forensics component evidence |
| REC-035 — SEED (arXiv:2606.21138v2; ACM MM 2026, DOI 10.1145/3767308.3837701) | Peer-reviewed ACM MM 2026 challenge-system paper; full text inspected | Challenge framing, training composition, model architecture, localization/report pipeline, and limitations charted | Retain as component/system evidence; not a wallet-specific detector |

### Important corrected interpretations

- REC-031's four-judge baseline uses the full paired AIForge-Doc v2 collection (3,066 forged + 3,066 authentic across the provided train/test partitions) in a zero-shot evaluation. The 2,453/613 split is for future fine-tuning; the headline baseline is not a test-only 613-pair result.
- REC-031's self-judge score of 0.532 is a binary balanced-accuracy statistic, not a continuous-score ROC-AUC directly comparable to TruFor/DocTamper.
- The v1 paper's 4,061 construction count differs from the current v1.0.2 release count of 3,970. The original v1.0.0 baseline metrics were calculated on a leaked unpaired authentic pool and must not be presented as corrected-release performance.
- The current v1/v2 dataset cards specify CC BY-NC-SA 4.0; older dataset_info files/releases may contain inconsistent licence metadata. Use the current release card and verify the version of any downloaded archive.
- The current STFD original ICASSP paper is accessible at the IEEE record with full abstract and limited page content, but the complete publisher PDF was not retrieved. It remains not fully charted from the original paper; official repository/dataset documentation is charted.


| REC-036 — MLLM-Edit | NeurIPS 2026 Evaluations and Datasets Track | OpenReview full paper PDF, official project repository, and Hugging Face dataset card | Full paper sections on text/screenshot sources, editor pipeline, annotation, four protocols, Protocol 1 results, and checklist inspected | Final eligibility/quality appraisal; exact receipt/screenshot subtype counts are not separately reported; no Arabic/wallet-specific subset identified |


| REC-037 — WhatsApp screenshot forensic workflow | Journal-hosted PDF, journal peer-review policy, Garuda article and journal directory | Full PDF, journal review policy, and Garuda records inspected | Technical review only; no experiment/sample/metrics; PDF editorial dates/ISSN placeholders; Garuda lists E-ISSN 31645739 and no DOI; journal self-reports double-blind peer review | Retain as contextual technical review; low empirical weight; article-level review history not independently confirmed |
| REC-038 — Arabic OCR in the UAE benchmark | Official GitHub repository and author report | Full repository README and technical report inspected | 152 page images; 44-page common real scan/photo set; CER results charted; no receipts/invoices/forms | Contextual OCR resource, not peer-reviewed or receipt-specific |
| REC-039 — Egyptian Receipts OCR Dataset | Official Hugging Face card/viewer | Card and visible sample records inspected | Synthetic Arabic/English receipts; viewer 8.5k rows vs narrative “about 50k”; licence unclear | Dataset artifact only; verify count/licence before use |
| REC-040 — Alhazen-OCR dataset | Official Hugging Face card | Dataset composition, splits, source licences inspected | 52,726 train / 1,000 eval; synthetic docs/invoices and handwriting; no forgery labels | Dataset artifact only; no study count |


| REC-041 — Payment Screenshot Verification for Fraud Prevention | Technical Disclosure Commons defensive publication and full PDF | Full disclosure page and PDF inspected | Direct conceptual workflow for extracting screenshot fields and comparing with authoritative payment-platform records; no experiment, sample, algorithm, or performance metrics; CC BY 4.0 | Retain as direct conceptual evidence, not peer-reviewed empirical study or patent grant |


## Full-text retrieval update — CVF and ACL supplementary records

| Record | Primary source | Retrieval / assessment status | Screening treatment |
|---|---|---|---|
| REC-024 ADCD-Net | ICCV 2025 full PDF and supplement | Full paper and supplementary material inspected; datasets, method, distortion protocols, cross-domain tables, pristine false-alarm test, and limitations charted | Promote to Include — Component evidence |
| REC-042 Gardella et al. | ICCV 2025 Workshops / VisionDocs full PDF | Full PDF inspected; SUPATLANTIQUE sample, word-level metrics, noise/chromatic methods, and limitations charted | Include — Component evidence |
| REC-043 Qu et al. / DanceText | CVPR 2026 full PDF and supplement | Full paper and supplement inspected; dataset construction, language list, eight test subsets, cross-language/cross-generator results, generator-count inconsistency, and limitations charted | Include — Close evidence; no Arabic wallet subset claim |
| REC-044 Guan et al. / FR³ | CVPR 2026 Workshops full PDF | Full paper inspected; receipt dataset construction, 200 validation groups, 1,000 test images, restoration/financial QA tasks and limitations charted | Include as adjacent receipt-processing component; not a forgery detector |
| REC-050 Ketaba-OCR | ACL Anthology full PDF | Full paper inspected; Arabic historical manuscript HTR design, dataset, metrics, and domain identified | Exclude from core receipt/financial evidence; retain contextual HTR note |
| REC-051 Mubsir OCR | ACL Anthology full PDF | Full paper inspected; NAKBA corpus, validation/blind splits, metrics, and metadata/PDF author-name discrepancy recorded | Exclude from core receipt/financial evidence; retain contextual HTR note |

All six full-text assessments above are based on the linked primary PDFs, not merely abstract pages. The ACL handwriting papers are not used to infer receipt-OCR performance.


| REC-053 — GPT4o-Receipt | arXiv v1 full PDF | Full paper inspected: two-stage generation pipeline, 935 AI receipts / 300 authentic, 159 merchant categories, five MLLM evaluators, 30 annotators, detection results, calibration and limitations charted | Include — Close evidence; not Arabic/wallet or post-capture screenshot tampering |


| REC-020 LogicLens | arXiv v1 full PDF | Full 11-page paper inspected; RealText construction, PR² annotation pipeline, T-SROIE 986-image benchmark, detection/localization results and limitations charted | Include — Close evidence; high detection F1 but low grounding metrics; no Arabic/wallet subset |
| REC-054 DocTwin | arXiv v1 full PDF, supplementary material, project page, GitHub and Hugging Face dataset card | Full paper and supplement inspected; six source corpora, 43,365-image paired dataset, split sizes, two generators, three attack scopes, zero-shot and trained-model results, cross-dataset transfer and limitations charted | Include — Close evidence; no Arabic receipt source or wallet interface |


| REC-015 TruFor | CVPR 2023 full PDF via Zenodo; IEEE record and official project checked | Full paper inspected; training design, 8 evaluation sources, localization/detection results, Facebook/WhatsApp laundering Table 4, and inability to detect fully generated images charted | Include — Component evidence; WhatsApp results are generic image-forgery tests, not Arabic wallet receipts |


| REC-023 Tampered-SROIE | Publisher abstract, DOI metadata and official author GitHub repository | Abstract and repository verified; 986 images, 626/360 train/test, RGB-frequency model, reported class F1 values charted. Full article not inspected and no full-text claims made. | Include — Close/component evidence; abstract-level only |
