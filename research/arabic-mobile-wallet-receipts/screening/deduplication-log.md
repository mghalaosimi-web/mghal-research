# Deduplication Log

**Status:** Source-level identity reconciliation expanded; export-level deduplication not performed  
**Updated:** 2026-12-18

## Rules to apply to database exports

1. Preserve each original database export unchanged.
2. Normalize DOI by lowercasing and removing `https://doi.org/`, `http://dx.doi.org/`, whitespace, and trailing punctuation.
3. Exact DOI match is a duplicate candidate; confirm title and publication identity.
4. If DOI is absent, normalize title (Unicode normalization, lowercase, punctuation/whitespace normalization), then compare first author and year.
5. Manually review conference-to-journal extensions, preprint-to-publication pairs, dataset paper-to-dataset-card pairs, and translated titles.
6. Retain the most complete canonical bibliographic record; preserve all source-database provenance in a separate field.
7. Do not deduplicate distinct studies merely because they use the same dataset.

## Identity decisions already supported by inspected records

| Canonical record | Related record/page | Treatment |
|---|---|---|
| Abdallah et al. (2024), CORU / ReceiptSense | GitHub and Hugging Face dataset cards | One research work; repository cards are resource locations, not additional papers |
| Mesabah et al. (2026), GAIDA | AraReceipt dataset card | One research work plus one dataset artifact |
| Martínez Tornés et al. (2023), Find it again! | Project page and DOI/publisher metadata | One research work/dataset, multiple verification sources |
| Gowtham et al. (2026), FORENSIQ | IEEE Xplore and proceedings/author metadata | One publication, multiple metadata sources |
| Nandanwar et al. (2020) | ICPR 2018 contest dataset | One paper using a benchmark subset; benchmark is not a second publication by the same authors |

## Additional identity decisions from 2026-12-18 supplementary discovery

| Candidate record family | Treatment | Rationale |
|---|---|---|
| Yu et al. (2023), STFD paper, official GitHub repository, and Hugging Face dataset card | One study/dataset family | Repository and dataset card are artifacts for the ICASSP paper, not separate studies |
| Martínez Tornés et al. (2023), “Detecting Forged Receipts…” (DOI ending _12) and “Receipt Dataset for Document Forgery Detection” (DOI ending _28) | Keep as two distinct publications; investigate shared dataset provenance | Distinct titles and DOIs, one focused on ontology-based receipt fraud and the other on dataset construction; overlapping authors do not make them duplicates |
| Kasem et al. Arabic OCR survey, arXiv version and ACM Computing Surveys version | One publication family | Preprint and version of record must be linked, not counted as separate studies |
| Anwar et al. WhatsApp PNG article, journal page, institutional repository and Garuda metadata | One publication | Multiple records/pages identify the same DOI 10.35671/telematika.v14i1.1114 |
| Al-Wesabi Arabic zero-watermarking article and secondary bibliographic pages | One candidate publication family, pending metadata confirmation | Secondary pages are metadata sources, not independent studies |
| STFD Hugging Face dataset-card versions and repository mirrors | One dataset artifact | Different hosting pages point to the same STFD resource |

## Current counts

- Initial topic bibliography records: 19, plus the grey-literature payment disclosure added as reference [20].
- Supplementary screening candidates added: 8 (N1–N8), including grey literature, a model card, screenshot forgery, ontology-based receipt fraud, Arabic OCR, and Arabic text-integrity candidates.
- Confirmed duplicate pairs within a database export: **not available**.
- Database-export records processed: **0**.
- PRISMA duplicates removed: **not reportable**.

- Current manuscript bibliography: 23 numbered references; BibTeX has 23 entries with unique keys.\n- Public discovery interface returned 56 ranked result items across nine queries; these are not export records and were not exhaustively deduplicated.\n\nDo not use the count of identity relationships above as a PRISMA duplicate-removal count.


## Additional research-family reconciliation — 18 December 2026

| Records | Relationship | Counting decision |
|---|---|---|
| REC-004 AIForge-Doc v1 paper; REC-031 AIForge-Doc v2 paper | Same author/research family and shared source specifications, but distinct measurement questions and generators | Retain as two distinct papers if eligibility criteria include AI-generated document forgery; analyze as one linked research family to avoid treating shared datasets as independent replications |
| REC-032 AIForge-Doc v1.0.2/v2.0.2 dataset cards | Versioned release documentation for REC-004/REC-031, including corrections and known properties | Dataset artifacts, not independent studies; do not count in included-study totals |
| REC-033 EviForensics; REC-034 SC-RF; REC-035 SEED | Distinct 2026 studies/systems on evidence-grounded forensic reasoning or text-centric forgery localization | Retain as component evidence subject to critical appraisal; no direct Arabic-wallet evidence |
| REC-008 STFD and REC-003 FSTS | FSTS evaluates STFD; STFD is an underlying screenshot dataset, not a separate independent paper in addition to its ICASSP publication | Count papers and dataset artifacts separately; avoid counting STFD dataset release as an independent study |

These additions do not resolve database-export deduplication across Scopus, Web of Science, IEEE Xplore, ACM DL, or other sources.


| REC-036 — MLLM-Edit | NeurIPS 2026 benchmark paper and its official dataset repository/card | Distinct benchmark family from AIForge-Doc, though both study MLLM-based document/text-image editing | Retain as one peer-reviewed benchmark study; repository/card are linked artifacts, not independent studies |


| REC-037 | JASTE-hosted WhatsApp screenshot workflow technical review | Distinct conceptual review; no empirical dataset identified | Keep separate as contextual review pending venue verification; not an independent empirical experiment |
| REC-038 | Arabic OCR in the UAE technical benchmark/repository | Technical evaluation resource, not a peer-reviewed paper | Map as contextual OCR resource; no independent study count |
| REC-039 | Egyptian Receipts OCR Dataset | Synthetic dataset artifact | Resource only; do not count as a study |
| REC-040 | Alhazen-OCR dataset | Arabic OCR dataset artifact | Resource only; do not count as a study |


| REC-041 | Seetharaman & Bulusu, “Payment Screenshot Verification for Fraud Prevention” | Defensive technical disclosure with direct payment screenshot verification concept; no empirical dataset/results | Retain as direct conceptual evidence, not a peer-reviewed empirical study; do not count as a detector evaluation |


## Cross-batch deduplication and supplementary source decisions — 18 December 2026

| Candidate ID | Canonical record / treatment | Reason |
|---|---|---|
| REC-045 = REC-036 | Merge into REC-036 (MLLM-Edit) | Exact same NeurIPS 2026 paper and OpenReview source. |
| REC-046 | Link to REC-032 and REC-004 | AIForge-Doc v1.0.2 dataset card already represented in the existing versioned release record. |
| REC-047 | Link to REC-032 and REC-031 | AIForge-Doc v2.0.2 dataset card already represented in the existing versioned release record. |
| REC-048 = REC-037 | Merge into REC-037 (Simanjuntak JASTE) | Exact same article title and article URL. |
| REC-049 = REC-041 | Merge into REC-041 (Seetharaman & Bulusu) | Exact same Technical Disclosure Commons defensive publication, article 7477. |
| REC-052 = REC-038 | Merge into REC-038 (Ribeaud Arabic OCR benchmark) | Same arelion.dev technical benchmark; grey literature, not peer-reviewed. |

REC-042 (Gardella), REC-043 (Qu/DanceText), and REC-044 (Guan/FR³) are distinct publications with different research questions and are retained in separate evidence roles. REC-050 (Ketaba-OCR) and REC-051 (Mubsir OCR) are distinct workshop system papers, but both are excluded from the core receipt/financial-document evidence set because they evaluate historical handwriting recognition rather than receipts or screenshot forensics.

The AIForge-Doc dataset cards REC-046/047 and DocTamper companion artifact REC-007 remain linked resources, not independent studies. No PRISMA totals are derived from these identity decisions.


REC-053 (GPT4o-Receipt) is a distinct preprint/dataset from AIForge-Doc (REC-004/REC-031/REC-032). Both are from an overlapping research group but examine different generation mechanisms and questions: full-image receipt synthesis versus inpainting-based document tampering. Do not merge them as duplicates.


REC-020 (LogicLens) is a distinct text-centric forgery-analysis preprint with its own RealText/PR² design and a 986-image T-SROIE evaluation. REC-054 (DocTwin) is a distinct paired/factorized generative-document benchmark. DocTwin uses AIForge-Doc only as an external transfer test; it is not a duplicate or companion release of AIForge-Doc.
