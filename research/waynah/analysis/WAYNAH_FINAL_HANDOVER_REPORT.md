# WAYNAH — Final Handover Report (Recovery Checkpoint)

**Date:** 2026-12-23  
**Repository:** `mghalaosimi-web/mghal-research`  
**Working branch:** `feat/waynah-research-final-evidence-closure`  
**PR:** [#1](https://github.com/mghalaosimi-web/mghal-research/pull/1)  
**Protocol:** `research/waynah/protocol/comprehensive-research-plan-v2.1.md` (unchanged)

> This is a handover of the verified checkpoint, not a claim that the full WAYNAH research is complete or ready for journal submission.

## 1. Execution summary

Recovered the current repository/PR state, inspected the strict COD-AB Actions artifact, corrected stale reports and created durable continuation files. The strict validator workflow passed its implemented checks. G9 remains Partial because adminlines identity comparison is row-order based and two Arabic-name attributes are null. The other research gates remain at their evidence-based statuses.

## 2. Recovery and repository state

At recovery start:
- Main SHA: `2246c78e980066c014687f5a0c12b721d5be0876`.
- Feature branch SHA: `69594b02ec38b5b63e612d4a4ecd0b7ddd2d4fa7`.
- PR #1: open, Draft, unmerged, mergeable=true.
- PR snapshot at recovery start: 41 commits, 27 changed files. After recovery documentation, it showed 50 commits and 32 changed paths before the final workflow cleanup.
- Main tree inventory: 258 files and 15 nested directories (273 paths excluding root); 49 priority paths/items content-reviewed, not all file contents.

Re-fetch all refs and PR metadata before merge; subsequent recovery commits have changed the feature branch head.

## 3. COD-AB result

Strict workflow: [run 51201521636](https://github.com/mghalaosimi-web/mghal-research/actions/runs/51201521636).  
Artifact: [17607998026](https://github.com/mghalaosimi-web/mghal-research/actions/runs/51201521636/artifacts/17607998026).

The artifact contains a runtime-generated `codab_yem_validation_results.json` with:
- `overall_status=PASS`, zero errors and zero warnings.
- All five layers read across GeoJSON/SHP/GDB and the XLSX attribute workbook.
- Matching feature counts: admin0 1; admin1 22; admin2 335; adminlines 920; adminpoints 358.
- EPSG:4326 for all vector layers.
- Zero reported attribute mismatches; zero geometry mismatches under the script's 1 m Hausdorff / 100 m² symmetric-difference thresholds.
- P-code uniqueness, parent-child integrity and topology checks passed.
- Two known invalid line geometries at rows 168 and 171 appeared consistently in the three vector formats.
- Runtime: Python 3.11.18; GeoPandas 1.0.1; Shapely 2.1.2; Pyogrio 0.12.1; PyProj 3.7.2; Pandas 2.2.3.

**G9 is still Partial.** The line layer is compared by row order, not by a stable ID or order-independent feature match. Also, `yem_admin0.adm0_name1` and one `yem_adminpoints.name1` are null. These limitations must remain visible; do not invent replacements or treat row-order equality as independent identity.

The first permissive run 51199080586 remains rejected; its PASS must not be reused.

## 4. Gate status G1–G14

| Gate | Status | Evidence / next action |
|---|---|---|
| G1 | Pass | Protocol v2.1 frozen and unchanged |
| G2 | Blocked | MR-01 decision and complete formal searches |
| G3 | Partial | Search logs exist; raw OpenAlex/Crossref exports incomplete |
| G4 | Partial | 64-row register and duplicate crosswalk; full reconciliation incomplete |
| G5 | Partial | 20 supplemental and 41 Aleryani leads not fully screened |
| G6 | Partial | Full-text retrieval statuses incomplete |
| G7 | Partial | Preliminary appraisal exists; final corpus not established |
| G8 | Partial | Consumer and payment law passages verified; customs currentness and complete manuscript claim mapping remain |
| G9 | Partial | Strict run successful, but adminlines record identity and null-name limitations remain |
| G10 | Partial | A–N matrix exists; complete domain closure not achieved |
| G11 | Partial | Synthesis constrained by incomplete corpus/legal evidence |
| G12 | Blocked | MR-01, deduplication and screening counts |
| G13 | Blocked | MR-17 and institutional ethics determination as applicable |
| G14 | Partial | Manuscript/reference 1:1 audit, clean output and reproduction package incomplete |

## 5. Research and data status

- **Open search:** Query assets include Arabic and English, but current OpenAlex/Crossref scripts do not execute and preserve a complete bilingual raw-export trail. The 64 evidence records, 20 supplemental leads and 41 Aleryani leads are not counts of eligible unique studies.
- **Legal:** Consumer Protection Law 46/2008 and Electronic Payments Law 40/2006 passages were verified. Customs Law currentness remains unresolved; no current legal claim should be made from conflicting secondary references.
- **Findex:** Official catalog and variables identified; `micro_yem.dta` is not in the repository/runtime; no weighted estimates computed.
- **Digital gender:** `gender_yem.csv` parsed; educational/economic indicators are not proxies for internet use. No Yemen sex-disaggregated internet-use estimate is claimed.
- **HOTOSM:** Official roads/buildings pages identified; raw assets not locally present or validated.
- **Quality appraisal:** WYN-ADD-013 was appraised; no final corpus-wide appraisal because the final eligible corpus is not established.
- **A–N / framework:** Coverage matrix v2.9 addendum exists; complete claim-to-domain and requirement-to-evidence traceability remains unfinished. Proposed framework features are not evidence of market availability.
- **Manuscript:** Draft v0.7 and audits v0.2/v0.7 exist; no final clean journal submission copy, complete DOI/reference 1:1 audit or journal-fee audit.

## 6. MR-01 and MR-17

- **MR-01:** Awaiting researcher decision. Protocol v2.1 requires reproducible literature searching, screening, extraction and quality appraisal, but does not mandate a named review design or PRISMA-ScR. Scoping Review with PRISMA-ScR reporting is a recommendation only.
- **MR-17:** Awaiting researcher/institution decision. Fieldwork is conditional on a justified need; no participants were contacted and no human data collected. Secondary-only work may be appropriate if claims remain bounded, subject to institutional ethics requirements.

## 7. New/updated files in this recovery checkpoint

New:
- `analysis/WAYNAH_CONTINUATION_RECOVERY_REPORT.md`
- `analysis/WAYNAH_MASTER_CONTINUITY_LOG.md`
- `analysis/WAYNAH_RESUME_HERE.md`
- `analysis/WAYNAH_EXECUTION_SESSION_LOG.md`
- `analysis/WAYNAH_FINAL_HANDOVER_REPORT.md`

Updated:
- `analysis/research-completion-gate-v1.4.md`
- `analysis/WAYNAH_FINAL_EXECUTION_AND_CLOSURE_REPORT.md`
- `analysis/WAYNAH_FINAL_REMAINING_TASKS_AND_EVIDENCE_REQUEST.md`
- `free-ecosystem/CODAB_VALIDATION_EXECUTION_STATUS.md`

No original evidence was deleted. Protocol v2.1 was not edited.

## 8. GitHub Actions, PR and merge

- Strict COD-AB run 51201521636: successful.
- Strict artifact 17607998026: inspected.
- PR #1 was open/Draft/unmerged at recovery start; subsequent commits must be rechecked.
- Duplicate workflow removed and strict workflow scoped to relevant COD-AB paths; post-cleanup Actions runs must complete successfully.
- PR #1 was subsequently squash-merged into `main` at `1c5315e3fe4d5544953419ce388f5b2633fdb626`. Post-merge strict COD-AB run 51204620201 is executing on the merge commit; see section 11 for the current checkpoint.
- Post-merge tests have not been run because merge has not occurred.

## 9. Remaining tasks and researcher decisions

1. Fix or formally justify order-independent adminlines record comparison; adjudicate two null names without fabrication.
2. Finish bilingual OpenAlex/Crossref raw exports and search logs.
3. Reconcile duplicates, screen all records, record full-text and exclusion reasons.
4. Complete legal claim-to-passage matrix and resolve customs currentness.
5. Obtain Findex DTA/codebook and calculate weighted estimates if retained in scope.
6. Obtain HOTOSM raw files and validate if geographic coverage claims are retained.
7. Appraise the final corpus with design-appropriate instruments.
8. Complete A–N evidence and framework traceability.
9. Complete manuscript/reference/DOI/journal fee audit and reproduction package.
10. Obtain MR-01 and MR-17 decisions.

## 10. Last saved point and next action

The continuity source of truth is `analysis/WAYNAH_MASTER_CONTINUITY_LOG.md`; the quick start is `analysis/WAYNAH_RESUME_HERE.md`.

**Next exact action:** fetch the latest feature branch SHA and PR #1 changed files/checks after these documentation commits; then implement order-independent adminlines matching before deciding G9 or merging. No full research closure or journal readiness is claimed.

## 11. Merge checkpoint update — 2026-12-23

PR #1 was successfully squash-merged into `main`. Merge commit: `1c5315e3fe4d5544953419ce388f5b2633fdb626`. The main branch was verified at this commit; protocol v2.1 remained unchanged. The PR is closed/merged with 31 changed files and 62 source commits consolidated.

A post-merge strict COD-AB GitHub Actions run (51204620201) was started on `main` at the merge commit. At this report update it remained in progress; post-merge test completion and artifact review are pending. The previous completed strict run 51203924224 and artifact 17608776713 were reviewed successfully. G9 remains Partial due adminlines row-order matching and two null Arabic-name fields.


## Continuation update — 2026-12-23

Live state was refreshed after PR #1 integration. Main base for the current independent changes is 503f2d68e703bff4a5afe33958d06c4cee4f3b0c. PR #2 is the COD-AB order-independent matching fix; PR #3 is a separate customs-law source update. Neither PR is merged at this checkpoint.

The post-merge run 51204620201 completed successfully on the PR #1 merge commit. The new strict validator's push run 51207006160 and repeated PR run 51207009776 both succeeded, with 5/5 unit tests and runtime JSON status PASS_WITH_WARNINGS (0 errors, 4 warnings). Adminlines now compare order-independent attribute + canonical metric-geometry multisets: 920/920 records match across GeoJSON/SHP and GeoJSON/GDB, with no unmatched records. Two composite duplicate-signature groups leave two excess indistinguishable records; unique individual identity is therefore not proven. The two country-level Arabic-name fields remain null and were not imputed. G9 remains Partial.

The latest deduplicated PR workflow run 51207695973 must be reviewed, including its artifact, before PR #2 can be merged. PR #3 adds the Yemen Customs Authority's consolidated Customs Law 14/1990 Article 53 source; later amendment chain and the 2019 Law 33/2006 letter conflict remain unresolved, so G8 remains Partial.

Other research status is unchanged: formal bilingual OpenAlex/Crossref raw exports, full deduplication/screening, corpus-wide appraisal, Findex microdata analysis, HOTOSM validation, complete A–N traceability and G14 manuscript/reference audit remain incomplete. MR-01, MR-17 and MR-20 remain owner decisions. Protocol v2.1 is unchanged; no fieldwork was conducted.


## Final checkpoint update — 2026-12-23 UTC

COD-AB's latest strict run is [51211626924](https://github.com/mghalaosimi-web/mghal-research/actions/runs/51211626924), artifact [17612263092](https://github.com/mghalaosimi-web/mghal-research/actions/runs/51211626924/artifacts/17612263092). It ran on the PR #2 candidate branch; 9 unit tests passed; JSON status is PASS_WITH_WARNINGS with 0 errors and 2 documented source-null warnings. The new order-independent matcher establishes 920/920 unique composite correspondences for GeoJSON↔SHP and GeoJSON↔GDB, with zero unmatched or ambiguous records. The 0.5 mm Hausdorff tolerance is supported by measured separation from the nearest competing geometry.

All four source-file integrity checks, ZIP CRC, feature counts, CRS, P-code uniqueness, parent-child integrity and polygon topology passed. Two invalid line features at rows 168 and 171 remain known exceptions across all vector formats. Two source Arabic-name attributes remain null; the derived sidecar records formal and short country-name variants from the Yemen Parliament source without changing originals. G9 remains Partial until the downstream schema choice/representation of these raw-null fields is confirmed.

PR #2 remains open pending final review and merge. PR #3 remains open for customs-law source update. No merge into main has occurred in this checkpoint. MR-01, MR-17 and MR-20 remain pending researcher approval. No fieldwork was performed. The manuscript is not declared publication-ready.


## 12. Latest PR #2 validation checkpoint — 2026-12-23 UTC

- Main SHA remains \`503f2d68e703bff4a5afe33958d06c4cee4f3b0c\`; PR #2 is open on branch \`fix/codab-order-independent-line-parity\`; PR #3 is a separate customs-law source update.
- Latest PR-head run [51212457616](https://github.com/mghalaosimi-web/mghal-research/actions/runs/51212457616), artifact [17612802298](https://github.com/mghalaosimi-web/mghal-research/actions/runs/51212457616/artifacts/17612802298), completed successfully. Nine unit tests passed. JSON: PASS_WITH_WARNINGS, 0 errors, 2 source-null warnings.
- Adminlines: 920/920 unique composite one-to-one matches in GeoJSON↔SHP and GeoJSON↔GDB, 0 unmatched, 0 ambiguous; 0.5 mm data-derived Hausdorff threshold. All four source assets match the manifest; CRC, counts, CRS, P-codes, parent-child and polygon topology passed.
- Two invalid line records (168,171) remain documented source exceptions. Two Arabic source fields remain null; official formal/short variants are preserved in a derived sidecar. Raw files are unchanged.
- G9 remains Partial pending downstream schema disposition of the two raw-null fields. MR-01, MR-17 and MR-20 remain Pending.
- PR #2 is ready for final content review and possible squash merge; after merge, rerun COD-AB on main. No PR #2 merge has yet occurred at this checkpoint.


## Final main handover — 2026-12-23 UTC

Main is now \`d39d2aa64db741bb3d8fc2d4d3c92bd8f7828db3\`. PR #2 was squash-merged at \`b56901224c19bc7bdc81ba45eeddc82fcf63579e\`; PR #4 customs-law documentation was squash-merged at \`d39d2aa64db741bb3d8fc2d4d3c92bd8f7828db3\`. PR #3 was closed as superseded. Protocol v2.1 is unchanged.

Post-merge main COD-AB run [51213558188](https://github.com/mghalaosimi-web/mghal-research/actions/runs/51213558188), artifact [17613445850](https://github.com/mghalaosimi-web/mghal-research/actions/runs/51213558188/artifacts/17613445850), succeeded on merge commit b56901224c19bc7bdc81ba45eeddc82fcf63579e. Nine tests passed. JSON is PASS_WITH_WARNINGS, 0 errors, 2 source-null warnings. Adminlines is 920/920 uniquely matched in both format comparisons at a 0.5 mm threshold; all integrity, CRC, counts, CRS, P-code, parent-child and polygon topology checks passed. The final main d39 has identical validator/test/requirements/workflow blobs; PR #4 changed only legal documentation.

G9 remains Partial because two raw Arabic source fields are null and their downstream schema representation is not yet selected. Two invalid line geometries at rows 168/171 remain documented source exceptions. G8 remains Partial because later customs-law amendment texts and complete manuscript claim mapping remain outstanding. G1 Pass; G2 Blocked; G3–G8 partial/blocked as recorded in the gate; G10–G11 Partial; G12 Blocked; G13 Blocked; G14 Partial. MR-01, MR-17 and MR-20 remain Pending. No fieldwork or participant contact occurred. The research is not complete or publication-ready.
