# WAYNAH — Continuation Recovery Report

**Recovery date:** 2026-12-23  
**Repository:** `mghalaosimi-web/mghal-research`  
**Default branch:** `main`  
**Working branch:** `feat/waynah-research-final-evidence-closure`  
**PR:** [#1](https://github.com/mghalaosimi-web/mghal-research/pull/1)  
**Governing protocol:** `research/waynah/protocol/comprehensive-research-plan-v2.1.md` (not modified)

This report is based on live GitHub repository, branch, PR, workflow, artifact and file reads on 2026-12-23, not solely on earlier reports.

| Item | Current state | Evidence | Required action |
|---|---|---|---|
| main | Exists; default branch; latest checked base SHA `2246c78e980066c014687f5a0c12b721d5be0876` | GitHub branch API | Re-fetch before merge; no direct writes to main |
| Working branch | Exists; PR head at recovery start `69594b02ec38b5b63e612d4a4ecd0b7ddd2d4fa7`; subsequent documentation commits added during recovery | GitHub branch and PR API | Keep working on this branch; record latest SHA in continuity log |
| PR #1 | Open, Draft, unmerged, mergeable=true at recovery start; 41 commits and 27 changed files at that snapshot | GitHub PR API: https://github.com/mghalaosimi-web/mghal-research/pull/1 | Correct remaining stale statements, review complete diff and checks; do not merge while unresolved issues could mislead |
| COD-AB | Strict workflow executed successfully; JSON artifact inspected | Run 51201521636; artifact 17607998026 | Preserve run/artifact reference; resolve line record identity and source-name omissions |
| G1–G14 | G1 Pass; G2 Blocked; G3 Partial; G4 Partial; G5 Partial; G6 Partial; G7 Partial; G8 Partial; G9 Partial; G10 Partial; G11 Partial; G12 Blocked; G13 Blocked; G14 Partial | `analysis/research-completion-gate-v1.4.md` updated with strict-run evidence | Continue gates without promoting status absent evidence/owner approval |
| Open research | Existing query strategy and logs; 64-record register plus 20 supplemental leads and 41 Aleryani leads; formal API exports and complete screening absent | `search/openalex-crossref-script-audit-v1.0.md`; unified register v1.2 | Improve search scripts, run bilingual searches, save raw exports and reconcile every original ID |
| Legal evidence | Consumer Protection Law 46/2008 and Electronic Payments Law 40/2006 passages verified; customs-law currentness unresolved | `analysis/legal-claim-to-passage-matrix-v1.0.md` | Map all manuscript legal claims and resolve customs chain from official consolidated texts |
| Findex | Catalog and variable names identified; raw `micro_yem.dta` not in repository; no weighted estimates computed | `analysis/global-findex-data-retrieval-and-analysis-status-v1.0.md` | Obtain data/codebook from official catalog and calculate weighted estimates if retained in scope |
| Digital gender | `gender_yem.csv` parsed; no Yemen-specific direct sex-disaggregated internet-use series identified in that file; ITU/MICS distinctions documented | `analysis/gender-digital-indicator-audit-v1.0.md` | Preserve distinction between individual digital use and household/education/economic proxies |
| HOTOSM | Official HDX datasets identified; raw road/building assets absent locally; no local GIS validation | `analysis/hotosm-yemen-data-retrieval-status-v1.0.md` | Download/validate only if road/building coverage claims remain in scope |
| Manuscript | Draft v0.7, quality audit v0.2 and reference audit v0.7 exist; final 1:1 citation audit and clean submission copy not complete | `manuscript/` and closure report | Complete only after corpus, legal and domain decisions; do not submit yet |
| Reproducibility | COD-AB validator, pinned requirements and workflows exist; strict JSON is retained as Actions artifact, not yet committed as repository output | Run 51201521636 / artifact 17607998026 | Add validated artifact or a reproducible artifact retrieval note; finish Findex/HOTOSM/search reproduction assets as applicable |

## COD-AB strict run review

Run 51201521636 completed successfully at commit `69594b02ec38b5b63e612d4a4ecd0b7ddd2d4fa7`. Its artifact contains an actual generated JSON: `overall_status=PASS`, zero errors and warnings. Five layers were inspected across GeoJSON, SHP, GDB and XLSX; feature counts matched (1, 22, 335, 920, 358), vector CRS was EPSG:4326, attribute parity reported zero mismatches, metric geometry parity stayed within the script's 1 m / 100 m² tolerances, P-code and parent-child checks passed, and two known invalid line features at rows 168/171 were consistently identified.

This does **not** close G9. The line layer is compared by row order rather than stable feature identity, and two source name fields are null: `yem_admin0.adm0_name1` and `yem_adminpoints.name1`. The successful run is evidence for the checks actually executed, not proof beyond those limits.

## PR and merge safety

At the initial live check PR #1 was open, Draft, unmerged and mergeable. The base branch SHA was `2246c78e980066c014687f5a0c12b721d5be0876`. The feature branch had 41 commits and 27 changed files at that snapshot. No merge was performed in this recovery checkpoint. Re-fetch PR, branch, diff and checks after all recovery commits before deciding whether a squash merge is safe.

## Immediate continuation order

1. Inspect latest branch head and PR file/check state after recovery documentation commits.
2. Fix any remaining stale/contradictory text and verify the protocol blob is identical to main.
3. Resolve COD-AB adminlines record identity and document the two null source fields; rerun if code changes.
4. Keep G9 Partial until that review is defensible.
5. Continue independent research tasks (bilingual OpenAlex/Crossref exports, deduplication, legal mapping, corpus appraisal, domain and manuscript work) without waiting for MR-01/MR-17.
6. Merge only the reviewed, non-misleading portion; otherwise keep the PR open and create a precise follow-up boundary.


## Post-merge status correction — 2026-12-23

At the initial recovery snapshot PR #1 was open/Draft. It has since been squash-merged into `main` at `1c5315e3fe4d5544953419ce388f5b2633fdb626`. Post-merge strict COD-AB run 51204620201 is running on the merge commit; its artifact review remains pending. The protocol v2.1 hash is unchanged. G9 remains Partial because adminlines identity is row-order based and two Arabic-name attributes are null.


## Continuation update — 2026-12-23

Live state was refreshed after PR #1 integration. Main base for the current independent changes is 503f2d68e703bff4a5afe33958d06c4cee4f3b0c. PR #2 is the COD-AB order-independent matching fix; PR #3 is a separate customs-law source update. Neither PR is merged at this checkpoint.

The post-merge run 51204620201 completed successfully on the PR #1 merge commit. The new strict validator's push run 51207006160 and repeated PR run 51207009776 both succeeded, with 5/5 unit tests and runtime JSON status PASS_WITH_WARNINGS (0 errors, 4 warnings). Adminlines now compare order-independent attribute + canonical metric-geometry multisets: 920/920 records match across GeoJSON/SHP and GeoJSON/GDB, with no unmatched records. Two composite duplicate-signature groups leave two excess indistinguishable records; unique individual identity is therefore not proven. The two country-level Arabic-name fields remain null and were not imputed. G9 remains Partial.

The latest deduplicated PR workflow run 51207695973 must be reviewed, including its artifact, before PR #2 can be merged. PR #3 adds the Yemen Customs Authority's consolidated Customs Law 14/1990 Article 53 source; later amendment chain and the 2019 Law 33/2006 letter conflict remain unresolved, so G8 remains Partial.

Other research status is unchanged: formal bilingual OpenAlex/Crossref raw exports, full deduplication/screening, corpus-wide appraisal, Findex microdata analysis, HOTOSM validation, complete A–N traceability and G14 manuscript/reference audit remain incomplete. MR-01, MR-17 and MR-20 remain owner decisions. Protocol v2.1 is unchanged; no fieldwork was conducted.


## COD-AB final candidate-graph validation — 2026-12-23 UTC

Latest run [51211626924](https://github.com/mghalaosimi-web/mghal-research/actions/runs/51211626924), artifact [17612263092](https://github.com/mghalaosimi-web/mghal-research/actions/runs/51211626924/artifacts/17612263092), tested code/test commit \`1531eb4b30e735a1bc8d3444bc00b35324fadc72\`. Workflow succeeded; 9 tests passed; actual JSON is PASS_WITH_WARNINGS, 0 errors, 2 warnings.

Adminlines cross-format comparison is now order-independent and unique: 920/920 GeoJSON↔SHP and 920/920 GeoJSON↔GDB; zero unmatched records and zero ambiguous groups. Candidate matching uses shared source attributes and a one-to-one EPSG:6933 Hausdorff graph at 0.0005 m. The threshold is supported by measured separation: same-record distances at most 7.8059056e-9 m; nearest competing pair 0.000994649 m. No row-order matching or invented source IDs are used.

All four raw assets match manifest size/SHA; ZIP CRC passes; feature counts, EPSG:4326, P-code uniqueness, parent-child integrity and polygon topology pass. Two invalid line features at rows 168/171 remain known source exceptions across all vector formats. Two Arabic name fields remain null in the source; the official Yemen Parliament derived crosswalk records both formal and short country-name variants without altering originals.

G9 remains Partial pending the downstream short/formal name schema decision and representation of the raw-null exceptions. PR #2 is open for final review; PR #3 is the separate customs-law source update. MR-01, MR-17 and MR-20 remain Pending. No fieldwork or participant contact occurred. Next: review PR #2 diff and latest Actions evidence, merge only if safe, then rerun strict validation on main.


## Latest PR-head check — 2026-12-23 UTC

The current PR #2 head \`98ee927f79fbf626c85f47418f3dff7bae330467\` was tested by run [51212457616](https://github.com/mghalaosimi-web/mghal-research/actions/runs/51212457616), artifact [17612802298](https://github.com/mghalaosimi-web/mghal-research/actions/runs/51212457616/artifacts/17612802298). Workflow succeeded; 9 tests passed; JSON PASS_WITH_WARNINGS, 0 errors, 2 warnings. Adminlines is 920/920 uniquely matched in both format comparisons at 0.5 mm; no row-order matching, unmatched or ambiguous groups. G9 remains Partial only for the two null Arabic source fields and their downstream schema representation. Raw assets and protocol are unchanged. PR #2 is still open; main SHA remains \`503f2d68e703bff4a5afe33958d06c4cee4f3b0c\`.


## Final recovery verification — 2026-12-23 UTC

Current main SHA: \`d39d2aa64db741bb3d8fc2d4d3c92bd8f7828db3\`. PR #2 merged at b56901224c19bc7bdc81ba45eeddc82fcf63579e; PR #4 merged at d39d2aa64db741bb3d8fc2d4d3c92bd8f7828db3; PR #3 closed as superseded. Latest post-merge COD-AB run 51213558188 and artifact 17613445850 were inspected: workflow success, 9 tests, JSON PASS_WITH_WARNINGS, 0 errors, 2 source-null warnings; 920/920 unique adminlines correspondences in both cross-format comparisons. Main code/test/workflow blobs match the tested commit; PR #4 was documentation-only.

G9 remains Partial for the two raw-null Arabic names and their downstream schema disposition. G8 remains Partial for the incomplete later amendment chain. MR-01/MR-17/MR-20 remain Pending. No participant contact or fieldwork occurred. Next work is the independent research backlog, not repeating COD-AB.
