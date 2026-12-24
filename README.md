# Academic Research Repository

A central, versioned repository for independent academic research projects. Each study has its own directory, documentation, protocol, source records, manuscript, supplementary materials, and outputs.

**Maintainer:** Mohammed Ghaleb Alaosimi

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
