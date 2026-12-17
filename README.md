# M.GH.AL Academic Research Repository

A structured workspace for planning, conducting, documenting, writing, validating, and preparing academic research projects.

**Maintainer:** M.GH.AL — Mohammed Ghaleb Alaosimi

## Research integrity
- Never fabricate sources, DOIs, screening counts, datasets, experiments, or findings.
- Distinguish planned methods from methods actually executed.
- Preserve search strategies, dates, screening decisions, extraction records, and protocol changes.
- Verify bibliographic metadata against authoritative records before submission.
- Follow each target journal's current author, ethics, disclosure, formatting, and data policies.
- A successful document build is not evidence of scientific validity or submission readiness.

## Structure
```text
research/<project-slug>/
  README.md
  manuscript/
  protocol/
  search/
  screening/
  extraction/
  analysis/
  references/
  figures/
  tables/
  output/
templates/
tools/
docs/
```

Keep credentials, confidential correspondence, identifiable participant data, and private financial records out of Git. Use approved secure storage for restricted materials.

## Workflow
1. Define the question, scope, and intended contribution.
2. Develop and freeze a protocol when appropriate.
3. Design and record database-specific search strategies.
4. Run searches and preserve exports and dates.
5. Deduplicate records and document screening decisions.
6. Extract evidence using a predefined schema.
7. Synthesize findings with limitations and provenance.
8. Draft and independently verify citations and claims.
9. Validate the manuscript and build output formats.
10. Check the target journal's current instructions before submission.

## Build
Install dependencies with `python -m pip install -r requirements.txt`.

Build DOCX and HTML:
`python tools/build_document.py research/<project-slug>/manuscript/main.md --out-dir research/<project-slug>/output`

Validate manuscript:
`python tools/validate_manuscript.py research/<project-slug>/manuscript/main.md`

Validate BibTeX syntax:
`python tools/validate_references.py research/<project-slug>/references/references.bib`

PDF export is optional and requires Pandoc and a LaTeX engine.

## Initial project
The first planned project concerns forensic detection of manipulated Arabic mobile-wallet receipt screenshots. Protocol, search log, screening, evidence extraction, and manuscript are kept separate. PRISMA-ScR flow counts must not be reported until searches and screening have actually been performed.
