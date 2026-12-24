# Academic Research Repository

A central, versioned repository for independent academic research projects. Each study has its own directory, documentation, protocol, source records, manuscript, supplementary materials, and outputs.

**Maintainer:** Mohammed Ghaleb Alaosimi

## Featured research | CybIN Submission #59

[![Journal: CybIN](https://img.shields.io/badge/Journal-CybIN-17365D?style=flat-square)](https://cecyf.eu/)
[![Submission: #59](https://img.shields.io/badge/Submission-%2359-17365D?style=flat-square)](research/arabic-mobile-wallet-receipt-forensics/SUBMISSION_STATUS_CYBIN_59.md)
[![Stage: Initial editorial check](https://img.shields.io/badge/Stage-Initial%20Editorial%20Check-9A6B20?style=flat-square)](research/arabic-mobile-wallet-receipt-forensics/SUBMISSION_STATUS_CYBIN_59.md)
[![Type: Preliminary evidence map](https://img.shields.io/badge/Type-Preliminary%20Evidence%20Map-526579?style=flat-square)](research/arabic-mobile-wallet-receipt-forensics/README.md)
[![Template: Official CybIN](https://img.shields.io/badge/Template-Official%20CybIN%20Two--Column-526579?style=flat-square)](research/arabic-mobile-wallet-receipt-forensics/SUBMISSION_LOG.md)
[![References: 47 IEEE](https://img.shields.io/badge/References-47%20IEEE-526579?style=flat-square)](research/arabic-mobile-wallet-receipt-forensics/README.md)
[![Abstract: 188 words](https://img.shields.io/badge/Abstract-188%20words-526579?style=flat-square)](research/arabic-mobile-wallet-receipt-forensics/README.md)
[![Length: 26 pages](https://img.shields.io/badge/Manuscript-26%20pages-526579?style=flat-square)](research/arabic-mobile-wallet-receipt-forensics/README.md)

**Detecting Manipulated Arabic Mobile-Wallet Receipt Screenshots: A Preliminary Evidence Map of Image Forensics, Arabic OCR, and Messaging-App Recompression**

*كشف التلاعب في لقطات شاشة إيصالات المحافظ الإلكترونية العربية: خريطة أدلة أولية لتقنيات الأدلة الجنائية الرقمية والتعرف الضوئي على الحروف وضغط الصور عبر تطبيقات التراسل*

A preliminary evidence map of image manipulation, Arabic text recognition, document structure, and messaging-app transformations in mobile-wallet receipt screenshots. A screenshot captures rendered pixels, not an authoritative settlement record. The mapped literature offers components across screenshot forensics, receipt/document tampering, Arabic OCR, and image-forensics robustness, but the current evidence map does not establish an end-to-end system validated on manipulated Arabic wallet screenshots after messaging transfer and against provider-side settlement records.

**Submission state:** CybIN #59 was initially submitted on 2026-12-21. Corrected sole-author metadata and the anonymised official-template PDF (OJS file #171) were sent through the OJS Pre-Review Discussion and by email on 2026-12-24. The editorial update of Contributors metadata and replacement of legacy file #158 remain pending. This is an initial editorial-check status; it does not confirm that external peer review has begun or concluded.

**Research classification:** Preliminary Evidence Map / Scoping Review Protocol (PRISMA-ScR). Exhaustive subscription-database exports and dual independent human screening remain pending; no completed-review counts or experimental results are claimed.

**[Explore the research repository →](research/arabic-mobile-wallet-receipt-forensics/README.md)** · [Submission timeline](research/arabic-mobile-wallet-receipt-forensics/SUBMISSION_STATUS_CYBIN_59.md) · [Citation metadata](research/arabic-mobile-wallet-receipt-forensics/CITATION.cff)

---

## Research integrity
- Never fabricate sources, DOIs, screening counts, datasets, experiments, approvals, or findings.
- Distinguish planned methods from methods actually executed.
- Preserve search strategies, dates, screening decisions, extraction records, and protocol changes.
- Verify bibliographic metadata against authoritative records before submission.
- Follow each target journal's current author, ethics, disclosure, formatting, and data policies.
- A successful document build is not evidence of scientific validity or submission readiness.
- Keep credentials, confidential correspondence, identifiable participant data, and private financial records out of Git.

## Research projects

| No. | Project | Status | Workspace |
|---:|---|---|---|
| 01 | Detecting Manipulated Arabic Mobile-Wallet Receipt Screenshots | CybIN Submission #59 submitted 2026-12-24; preliminary evidence map / scoping-review protocol, not a completed review | [arabic-mobile-wallet-receipt-forensics](research/arabic-mobile-wallet-receipt-forensics/README.md) |
| 02 | WAYNAH (وَيْنَه؟) — Research Project | Protocol v1.0 drafted; preliminary literature discovery logged; formal searches and artifact evaluation pending | [waynah](research/waynah/README.md) |
| 03 | The Future of Artificial Intelligence: Technological Evolution, Emerging Capabilities, and Long-Term Trajectories Toward 2037 | Pre-submission / Scope Inquiry Pending | [03-ai-futures-2037](research/03-ai-futures-2037/README.md) |

## Standard project structure

Each project should keep its materials independent:

```text
research/<project-slug>/
  README.md
  protocol/
  search/
  screening/
  extraction/
  analysis/
  manuscript/
  references/
  figures/
  tables/
  supplementary/
  output/
  archive/
```

Only create files when there is real content or a useful template. Do not represent empty folders as completed research stages.

## Research workflow
1. Define the research problem, question, scope, and contribution.
2. Select and document an appropriate research design.
3. Develop and version the protocol where appropriate.
4. Design and record database-specific search strategies.
5. Run searches and preserve exports, dates, and exact queries.
6. Deduplicate records and document screening decisions.
7. Extract evidence using a predefined schema.
8. Analyze and synthesize findings with limitations and provenance.
9. Draft and independently verify citations and claims.
10. Validate outputs and check the target journal's current instructions before submission.

## Build tools
Install dependencies with `python -m pip install -r requirements.txt`.

Build DOCX and HTML:
`python tools/build_document.py research/<project-slug>/manuscript/main.md --out-dir research/<project-slug>/output`

Validate manuscript:
`python tools/validate_manuscript.py research/<project-slug>/manuscript/main.md`

Validate BibTeX syntax:
`python tools/validate_references.py research/<project-slug>/references/references.bib`

PDF export is optional and requires Pandoc and a LaTeX engine.

## Project numbering
The numbers in the project table are repository catalogue numbers, not claims about publication order, research quality, or completion. New research projects receive the next available number and a separate directory.
