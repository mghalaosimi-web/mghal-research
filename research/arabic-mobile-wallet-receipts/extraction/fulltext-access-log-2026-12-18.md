# Supplementary Full-Text Retrieval and Assessment Log — 2026-12-18

**Important:** This is a record-level audit of the Gemini handoff candidates. “URL available” is not equivalent to “full text read”; “retrieved” is not equivalent to “eligible.” The 12 Awaiting-classification records have not automatically become reports sought.

| Record | Screening status in handoff | Primary-source access located | Retrieval / assessment status after this pass | Next action |
|---|---|---|---|---|
| REC-001 DOCFORGE-BENCH v3 | Include | arXiv v3 full PDF/HTML | Full PDF retrieved; benchmark design, 14 methods/8 datasets, calibration findings, and limitations preliminarily charted; exhaustive result-table extraction pending | Complete per-dataset/per-method table charting and verify version/metrics |
| REC-003 FSTS | Include | NeurIPS proceedings full PDF and appendix | **Full proceedings paper and appendix inspected**; dataset construction, four protocols, Tables 2–3, extended Tables 5–7, and limitations charted | Complete bibliographic reconciliation and quality/transferability appraisal |
| REC-004 AIForge-Doc | Include | arXiv full PDF/HTML and dataset card | Full PDF retrieved; source datasets, 4,061-image construction, numeric-field inpainting pipeline, 80/20 split, and headline baselines preliminarily charted; exhaustive tables/quality appraisal pending | Verify detailed metrics, data release, and all limitations/errata |
| REC-005 ReceiptSense | Include | arXiv record/HTML | Abstract/header-only extraction in handoff | Read full paper; chart dataset definitions and Arabic subset carefully |
| REC-006 DTD / DocTamper | Include | CVF Open Access full PDF | Full paper retrieved; dataset/method/compression sections and core result tables inspected; key F-scores and JPEG-Q IoU values charted | Complete remaining protocol/quality appraisal and verify all secondary tables |
| REC-008 STFD / STFL-Net | Include | IEEE metadata/abstract; official author repository and dataset card; corroborating NeurIPS appendix | Publisher full text not retrieved in this pass; primary project/dataset documentation inspected; cross-source sample counts verified | Retrieve publisher PDF through author/university access and chart original ICASSP paper |
| REC-010 VISION | Include | Springer Open Access PDF URL | URL located; full text not charted in this pass | Retrieve and chart only if retained by protocol |
| REC-011 KITAB-Bench | Include | arXiv record | URL located; full text not charted in this pass | Verify Findings ACL version and chart Arabic OCR relevance |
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
