# Preliminary Title/Abstract Triage — Supplementary Discovery Set

**Date:** 2026-12-18  
**Reviewer:** Single-reviewer AI-assisted preliminary triage; requires independent human review by the author team.  
**Scope:** Only records surfaced in the supplementary public-web discovery log. This is not screening of the full search universe and cannot be used as the final PRISMA selection record.

## Operational definitions

- **Advance to full-text assessment:** The title/abstract or official record appears directly or methodologically relevant to at least one review question. This is not a final inclusion decision.
- **Context-only / grey literature:** Useful for framing or implementation context but not eligible as a peer-reviewed empirical study under a strict primary-study subset.
- **Pending:** Metadata or full text is insufficient for a reliable decision.
- **Duplicate control:** No global deduplication has been performed. Each record must be matched against the master reference library by DOI, arXiv ID, title, and dataset identifier.

## Preliminary triage

| ID | Record | Evidence class | Preliminary decision | Rationale / next action |
|---|---|---|---|---|
| S01 | CORU / ReceiptSense, arXiv:2406.04493 | Arabic-English receipt dataset and research preprint | Advance / existing ref [10] | Directly relevant to receipt OCR and key-information extraction; retail receipt domain, not wallet transaction authenticity. Verify exact versioned title and paper metadata. |
| S02 | KITAB-Bench, DOI 10.18653/v1/2025.findings-acl.1135 | Peer-reviewed Arabic OCR benchmark | Advance / existing ref [3] | Directly relevant to Arabic OCR evaluation; document-domain coverage does not establish wallet-specific accuracy. |
| S03 | Arabic Documents OCR Dataset, Humans in the Loop | Open dataset record | Advance as dataset resource / existing ref [18] | Includes receipts and invoices with Arabic transcription; assess provenance, annotation scope, access terms, and whether actual receipt samples are available. Do not treat as a peer-reviewed study. |
| S04 | FIDD-6000, DOI 10.3390/jsan15030040 | Peer-reviewed social-media image-forensics benchmark | Advance / existing ref [13] | Directly relevant to post-processing degradation and forgery localization; not receipt-specific and not Arabic-wallet-specific. |
| S05 | Payment Screenshot Verification for Fraud Prevention (2024) | Technical disclosure / grey literature | Context-only; retain separately as ref [20] | Directly concerns payment screenshots, but the source is a defensive technical disclosure, not an empirical peer-reviewed validation study. |
| S06 | A Survey on JPEG Image Forensics, DOI 10.1016/j.cose.2026.104864 | Peer-reviewed journal survey | Advance / new ref [47] | Relevant synthesis of JPEG compression detection, quantization estimation, and forensic features; does not test a particular messaging app or wallet receipt. Retrieve and chart full text. |
| S07 | CAT-Net, WACV 2021 | Peer-reviewed image-splicing localization method | Advance to full-text assessment | Compression-artifact tracing is methodologically relevant; assess assumptions, datasets, and robustness to uniform platform recompression. Check for an existing duplicate citation. |
| S08 | Dual JPEG Compatibility, arXiv:2408.17106 | Preprint / JPEG forensics method | Advance to full-text assessment | Studies JPEG pipeline compatibility and localization after recompression under specific assumptions; preprint status and experimental scope must be recorded. |
| S09 | Detection of Operation Chain: JPEG-Resampling-JPEG, DOI 10.1016/j.image.2017.04.008 | Peer-reviewed journal article | Advance / existing ref [9] | Directly relevant to sequential compression/resampling histories; already present in the manuscript. |
| S10 | Revealing the Traces of Nonaligned Double JPEG Compression, DOI 10.1016/j.ijleo.2020.164196 | Peer-reviewed journal short note | Advance to full-text assessment | Relevant to nonaligned double-compression traces; assess whether findings transfer to screenshot and messaging-app pipelines. |

## Reviewer cautions

1. These are provisional title/abstract triage decisions by one reviewer only. They must not be represented as independent duplicate screening.
2. A source may be relevant to one evidence layer but not another. Keep separate tags for wallet-specific evidence, receipt-domain evidence, Arabic OCR, image forensics, and platform transformation.
3. A dataset card is a data resource, not automatically an independent research study.
4. A technical disclosure or vendor guidance must not be pooled with peer-reviewed empirical findings.
5. The same work may appear under a paper title, dataset name, repository name, and preprint version. Deduplicate at the work level while preserving version and dataset provenance.
6. Do not convert this pilot set into PRISMA counts. The full database search, deduplication, independent screening, and full-text eligibility process remain outstanding.

## Required human review

- Reviewer 1 and Reviewer 2 independently assess titles/abstracts against the approved criteria.
- Resolve conflicts by discussion; record the decision and reason.
- Retrieve full text for all records advanced.
- For every full-text exclusion, record one primary exclusion reason.
- Freeze the final eligible source set only after the team signs off on the reconciliation log.
