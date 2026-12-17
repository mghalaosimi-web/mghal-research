# Supplementary Full-Text Retrieval and Assessment Log — 2026-12-18

**Important:** This is a record-level audit of the Gemini handoff candidates. “URL available” is not equivalent to “full text read”; “retrieved” is not equivalent to “eligible.” The 12 Awaiting-classification records have not automatically become reports sought.

| Record | Screening status in handoff | Primary-source access located | Retrieval / assessment status after this pass | Next action |
|---|---|---|---|---|
| REC-001 DOCFORGE-BENCH v3 | Include | arXiv HTML | Full text previously reported read; independently rechecked primary metadata | Re-chart full methods/results and verify numeric claims/version |
| REC-003 FSTS | Include | NeurIPS proceedings page and full PDF | Primary proceedings version located; paper/appendix searchable | Complete table-by-table extraction; verify all Gemini metrics |
| REC-004 AIForge-Doc | Include | arXiv HTML and dataset card | Partial extraction only, per handoff | Read full latest version and data card/errata |
| REC-005 ReceiptSense | Include | arXiv record/HTML | Abstract/header-only extraction in handoff | Read full paper; chart dataset definitions and Arabic subset carefully |
| REC-006 DTD / DocTamper | Include | CVF Open Access full PDF | Full paper retrieved; dataset/method/compression sections and core result tables inspected; key F-scores and JPEG-Q IoU values charted | Complete remaining protocol/quality appraisal and verify all secondary tables |
| REC-008 STFD / STFL-Net | Include | IEEE metadata/abstract; official author repository and dataset card; corroborating NeurIPS appendix | Publisher full text not retrieved in this pass; primary project/dataset documentation inspected; cross-source sample counts verified | Retrieve publisher PDF through author/university access and chart original ICASSP paper |
| REC-010 VISION | Include | Springer Open Access PDF URL | URL located; full text not charted in this pass | Retrieve and chart only if retained by protocol |
| REC-011 KITAB-Bench | Include | arXiv record | URL located; full text not charted in this pass | Verify Findings ACL version and chart Arabic OCR relevance |
| REC-012 Baseer | Include | arXiv record | URL located; full text not charted in this pass | Verify title/authors/version and chart |
| REC-013 Invizo | Include | arXiv HTML URL | URL located; full text not charted in this pass | Verify primary record and peer-review status |
| REC-015 TruFor | Include | IEEE record and open Zenodo full-paper copy | **Full text is openly retrievable**; Gemini “paywalled/not retrieved” label corrected; detailed extraction still pending | Read full PDF and chart datasets, protocols, metrics, limitations |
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
- REC-015 is not “unretrieved/paywalled”: an open conference-paper copy exists on Zenodo. Its detailed extraction remains pending.
- REC-007 and REC-023 are related dataset/preprint records; study-family relationships must be resolved before final study counts.
- Do not produce final PRISMA totals from this table until cross-batch duplicate matching and all eligibility decisions are complete.
