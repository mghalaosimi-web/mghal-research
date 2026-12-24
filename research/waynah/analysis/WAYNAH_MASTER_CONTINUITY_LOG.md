# WAYNAH — Master Continuity Log

> **Single source of truth for resuming work.** Update this file after each material task. Read this file first, then follow `WAYNAH_RESUME_HERE.md`.

## A. Project identity

- Repository: `mghalaosimi-web/mghal-research`
- Default branch: `main`
- Working branch: `feat/waynah-research-final-evidence-closure`
- Current PR: [#1](https://github.com/mghalaosimi-web/mghal-research/pull/1) — open/Draft at last verified snapshot; re-check live state.
- Research root: `research/waynah/`
- Analysis: `research/waynah/analysis/`
- Protocol: `research/waynah/protocol/comprehensive-research-plan-v2.1.md` — immutable for this work.
- Product/research separation: research repository only; do not treat WAYNAH product implementation as research evidence.
- Last verified main SHA at recovery: `2246c78e980066c014687f5a0c12b721d5be0876`.
- Branch SHA at recovery start: `69594b02ec38b5b63e612d4a4ecd0b7ddd2d4fa7`. Latest feature branch SHA checked before this continuity update: `490d63edc5ef705009d6feb26d054141d80e6d54`. At that snapshot PR #1 contained 60 commits and 31 changed paths; it was open, ready for review (not Draft), unmerged and mergeable=true. Main remained at `2246c78e980066c014687f5a0c12b721d5be0876`. This log update creates the next branch head; fetch it live when resuming.
- Last updated: 2026-12-23.

## B. Last completed work and evidence

| Task | Completed work | Evidence / output | Test or result | Commit |
|---|---|---|---|---|
| Repository recovery | Re-read live repository, branch, PR, protocol and key records; verified main/head and PR state | `WAYNAH_CONTINUATION_RECOVERY_REPORT.md` | PR open/Draft/unmerged at initial snapshot; 41 commits, 27 files | Recovery commits to be recorded after commit |
| COD-AB strict run | Executed strict validator through GitHub Actions; downloaded and inspected JSON artifact | Run 51201521636; artifact 17607998026 | Workflow success; JSON PASS, 0 errors/0 warnings; G9 still Partial for line matching and null names | Source run at `69594b02ec38b5b63e612d4a4ecd0b7ddd2d4fa7` |
| Gate correction | Reconciled G9 status with actual strict run and residual limitations | `research-completion-gate-v1.4.md` | G9 remains Partial | `95cfda73ec6229732afb4ec8a2b8c825233f631d` |
| Closure report correction | Updated strict-run evidence, inventory completion and run references | `WAYNAH_FINAL_EXECUTION_AND_CLOSURE_REPORT.md` | Stale strict-run-not-verified claims corrected | `294062af8f637efb1e45f7befc0f44ace4565312` |
| Remaining tasks correction | Replaced stale COD-AB pending task with line identity/null-name remediation | `WAYNAH_FINAL_REMAINING_TASKS_AND_EVIDENCE_REQUEST.md` | Next step reflects actual strict run | See branch history |
| COD-AB status correction | Added strict execution results and exact residual limitations | `free-ecosystem/CODAB_VALIDATION_EXECUTION_STATUS.md` | Artifact details and run linked | See branch history |

- Workflow cleanup: removed duplicate `.github/workflows/codab-validation.yml`; constrained `.github/workflows/codab-validation-r2.yml` push and PR triggers to COD-AB inputs/script/requirements/workflow changes. Several runs queued before the path-scope change remain in progress; the latest head's PR check must finish before merge.

## C. Current task

**Task:** Finish recovery documentation, reconcile PR files and decide merge boundary.

- Last successful operation: downloaded artifact 17607998026 and parsed `codab_yem_validation_results.json`.
- Current verified strict-run result: PASS for implemented checks; zero errors/warnings.
- What is still running: no active workflow has been confirmed running; re-check Actions.
- Not yet executed: order-independent adminlines feature matching, full API search exports, complete screening, Findex weighted analysis, HOTOSM GIS validation, corpus-wide appraisal, complete A–N/traceability closure and final manuscript/reference audit.
- Do not claim G9 or research closure complete.

## D. Remaining task register

| ID | Task | Priority | Status | Dependency | Last point | Next action |
|---|---|---:|---|---|---|---|
| CONT-01 | Recheck PR diff, latest head, commits and checks | P0 | In progress | Recovery docs | PR #1 open/Draft at initial check | Fetch PR, files and runs after final continuity commit |
| CODAB-01 | Replace row-order-only adminlines pairing | P0 | Partial | None | Strict run reports 920 rows, 0 row-order mismatches | Build order-independent normalized-geometry fingerprint and attribute multiset comparison or find authoritative ID crosswalk |
| CODAB-02 | Adjudicate two null Arabic name fields | P1 | Partial | Original source metadata | admin0 and adminpoints each have one null | Identify source entity/manifest note; preserve null if no authoritative value |
| SEARCH-01 | Formal bilingual OpenAlex search and raw exports | P0 | Not complete | MR-01 design approval for final method | Query JSON includes A–N Arabic/English; current script uses English only | Update script, save raw responses/query manifest, run free API |
| SEARCH-02 | Crossref search with pagination/raw JSON | P0 | Not complete | MR-01 | Existing script limited to 50 English results/domain | Implement pagination, raw response retention, counts and errors |
| SCREEN-01 | Deduplicate and screen all 64 + 20 + 41 leads | P0 | Partial | Review design and raw exports | IDs retained; duplicate flags incomplete | Pairwise DOI/title/author/year reconciliation; screen each source with explicit reasons |
| LEGAL-01 | Complete legal claim-to-passage and currentness audit | P1 | Partial | Official consolidated customs text | Laws 46/2008 and 40/2006 passages checked | Map manuscript claims; resolve customs status only from official text |
| DATA-01 | Global Findex weighted analysis | P1 | Blocked by missing source file | Official microdata/codebook | Catalog variables identified; DTA absent locally | Obtain micro_yem.dta and survey design/weight docs; run weighted analysis |
| DATA-02 | HOTOSM roads/buildings GIS audit | P2 | Not started locally | Raw HDX assets; scope decision | Official dataset pages known | Download and validate only if claims require it |
| QUALITY-01 | Final corpus-wide design-specific appraisal | P1 | Partial | Final screened corpus | One new source appraised; prior preliminary appraisals exist | Apply correct tools to every included study |
| DOMAIN-01 | Close A–N evidence matrix | P1 | Partial | Corpus and claim reconciliation | Matrix v2.9 addendum | Record question, sources, findings, limitations and unsupported claims for every domain |
| FRAME-01 | Requirement-to-evidence traceability | P1 | Partial | Domain synthesis | Full final matrix absent | Link each requirement to source IDs or mark unsupported/proposed |
| MR-01 | Approve review design | P0 | Awaiting researcher | Owner decision | Decision record says protocol doesn't mandate named design | Researcher chooses Scoping Review/PRISMA-ScR reporting or Integrative Review |
| MR-17 | Decide secondary-only vs fieldwork protocol | P1 | Awaiting researcher | Owner/institution decision | No fieldwork conducted | Researcher/institution decides; no participant contact before approval |
| MAN-01 | Final manuscript/reference audit and output | P1 | Partial | Corpus, domains, legal review | Draft v0.7; audits v0.2/v0.7 | Reconcile every in-text citation and reference; clean copy only after evidence closure |
| REPRO-01 | Complete reproduction package | P1 | Partial | Final scripts/data permissions | COD-AB workflow + pinned requirements + artifact | Add retrieval instructions, raw exports, scripts, manifests and validated outputs |

## E. Decisions requiring researcher approval

- **MR-01:** Named review design/reporting framework. The protocol v2.1 does not itself mandate Scoping Review, Integrative Review or PRISMA-ScR.
- **MR-17:** Secondary evidence only versus preparation of a separate fieldwork/ethics protocol. No data collection or participant contact has occurred.
- **MR-20:** Scope and validation claims of the proposed framework; no proposed feature may be presented as a market fact.

## F. Errors, limitations and blockers

| Issue | Location | Cause / evidence | Tried | Next action |
|---|---|---|---|---|
| Old COD-AB false-positive PASS | Run 51199080586 | Geometry parity not included in verdict; adminlines key join collapsed records | Rejected old artifact; added strict validator | Keep old result explicitly rejected |
| Adminlines record identity | `validate_codab_yem.py` | No stable unique line feature ID; current strict script uses row order | Strict run passed row-order comparison | Add order-independent surrogate matching or authoritative crosswalk |
| Missing Arabic names | `yem_admin0.adm0_name1`; `yem_adminpoints.name1` | One null in each source layer | Nulls detected and reported | Do not invent; trace to source or retain as gap |
| Search API incompleteness | OpenAlex/Crossref scripts | Arabic queries/raw JSON/pagination/error records incomplete | Code audit completed | Implement auditable raw-response pipeline |
| Findex unavailable locally | Findex data status | `micro_yem.dta` absent from repository | Official catalog identified | Retrieve official data and documentation |
| HOTOSM not validated | HOTOSM status | Raw assets not staged | Official HDX pages identified | Download only if within scope |
| Customs law currentness | Legal matrix | Conflicting secondary claims; official consolidated version not verified | Official authority and legal pages reviewed | Avoid current-status claim pending primary legal text |

## G. File ledger

**Created/updated in this recovery segment**
- `analysis/WAYNAH_CONTINUATION_RECOVERY_REPORT.md`
- `analysis/WAYNAH_MASTER_CONTINUITY_LOG.md`
- `analysis/WAYNAH_RESUME_HERE.md`
- `analysis/WAYNAH_EXECUTION_SESSION_LOG.md`
- `analysis/WAYNAH_FINAL_HANDOVER_REPORT.md`
- Updated `analysis/research-completion-gate-v1.4.md`
- Updated `analysis/WAYNAH_FINAL_EXECUTION_AND_CLOSURE_REPORT.md`
- Updated `analysis/WAYNAH_FINAL_REMAINING_TASKS_AND_EVIDENCE_REQUEST.md`
- Updated `free-ecosystem/CODAB_VALIDATION_EXECUTION_STATUS.md`

**Previously verified key assets**
- Original COD-AB ZIP/XLSX files and manifest.
- `free-ecosystem/validate_codab_yem.py`, `requirements-codab.txt`.
- `free-ecosystem/unified-evidence-register-v1.2.csv`.
- `gender_yem.csv`.
- Legal, Findex, HOTOSM, search, source-quality, domain and manuscript audit documents listed above.

No original data asset was deleted or overwritten. Protocol v2.1 remains unchanged.

## H. Test register

| Test | Date | Commit / ref | Result | Run / artifact | Output |
|---|---|---|---|---|---|
| Initial permissive COD-AB | 2026-12-22 | Older script | Rejected false-positive PASS | [Run 51199080586](https://github.com/mghalaosimi-web/mghal-research/actions/runs/51199080586) | Artifact 17606708355 — historical only |
| Strict COD-AB | 2026-12-22 | `69594b02ec38b5b63e612d4a4ecd0b7ddd2d4fa7` | Workflow success; JSON PASS for implemented checks; G9 remains Partial | [Run 51201521636](https://github.com/mghalaosimi-web/mghal-research/actions/runs/51201521636) · [Artifact 17607998026](https://github.com/mghalaosimi-web/mghal-research/actions/runs/51201521636/artifacts/17607998026) | Artifact contains `codab_yem_validation_results.json` |
| Post-recovery checks | 2026-12-23 | Latest branch SHA to be re-fetched | Not yet recorded | Recheck GitHub Actions | Update this table |

## I. Merge state and stop condition

- PR #1 was open, Draft and unmerged at the recovery start.
- Do not merge solely because a strict workflow says success: inspect the full diff and ensure no stale or false completion claims remain.
- Merge only the valid reviewed portion; keep unresolved work in branch/PR follow-up if it cannot be safely represented.
- After merge, re-check main SHA, files, protocol blob and Actions from main, then update this log with the merge commit and post-merge test.

## J. Merge and post-merge verification — 2026-12-23

- PR #1 was squash-merged successfully.
- Merge commit and current main head at merge verification: `1c5315e3fe4d5544953419ce388f5b2633fdb626`.
- PR state: closed, merged=true; 31 changed files; 62 source commits consolidated.
- Protocol v2.1 blob SHA remains `6055ba1a7100125c8aea3fa7d9eb8cb177a09a4e`, matching the pre-merge main/feature comparison.
- Continuity log, resume file and handover report are present on main.
- Post-merge strict COD-AB run 51204620201 is still reported in progress against the merge commit (last checked 2026-12-23). Do not mark post-merge validation complete until its result JSON is downloaded and reviewed.
- The latest completed strict artifact before merge is run 51203924224 / artifact 17608776713; it reported PASS for implemented checks, but G9 remains Partial for the same line-record identity and missing-name limitations.
- Post-merge documentation corrections were committed to main: execution report `150ffc9720d50acfb6a724661291d6735ca5b9e1`; recovery report `b96ab4a89153e7aed20f537702de440ff4fc0649`; handover `83c31dc749d0453619ab024018c09b6f65a5d6e5`; resume file `e31dbfc0e9304190a5b7bac5b2ee368f90c8184f`; remaining tasks `87aaf8781f32c93d2367aa6fd3282752f2e26194`.
- Latest main SHA checked before this continuity update: `87aaf8781f32c93d2367aa6fd3282752f2e26194`. The main-branch test run 51204620201 is still in progress. Next: inspect its JSON artifact when available and record final result. Keep G9 Partial unless an order-independent line-record comparison and source-name adjudication are completed.


## Continuation checkpoint — COD-AB order-independent validation (2026-12-23 UTC)

### Live repository state at checkpoint
- Repository: \`mghalaosimi-web/mghal-research\`.
- Base/main SHA for current continuation PRs: \`503f2d68e703bff4a5afe33958d06c4cee4f3b0c\`.
- PR #1 is merged; merge commit \`1c5315e3fe4d5544953419ce388f5b2633fdb626\`.
- COD-AB fix branch: \`fix/codab-order-independent-line-parity\`; PR #2: https://github.com/mghalaosimi-web/mghal-research/pull/2.
- Independent legal evidence branch: \`research/legal-customs-source-update-2026-12-23\`; PR #3: https://github.com/mghalaosimi-web/mghal-research/pull/3.
- The governing protocol v2.1 blob was verified identical across main and the legal update branch; it has not been edited.

### COD-AB execution verified
- Run [51204620201](https://github.com/mghalaosimi-web/mghal-research/actions/runs/51204620201) passed on the PR #1 merge commit using the previous strict validator.
- The new order-independent validator was tested on push run [51207006160](https://github.com/mghalaosimi-web/mghal-research/actions/runs/51207006160), branch commit \`d1c94fc9c5b7d5ff0dcc27acd563c6ef4365b5a1\`; artifact [17609498670](https://github.com/mghalaosimi-web/mghal-research/actions/runs/51207006160/artifacts/17609498670).
- The repeated PR run [51207009776](https://github.com/mghalaosimi-web/mghal-research/actions/runs/51207009776), artifact [17610815425](https://github.com/mghalaosimi-web/mghal-research/actions/runs/51207009776/artifacts/17610815425), produced the same result.
- Both verified JSON files report \`overall_status=PASS_WITH_WARNINGS\`, zero errors and four warnings. Five unit tests passed.
- Adminlines now compare order-independent attribute + canonical EPSG:6933 line-geometry multisets at 0.01 m coordinate precision. All 920/920 records match across GeoJSON/SHP and GeoJSON/GDB; there are no unmatched records. Two duplicate-signature groups leave two excess indistinguishable records, so individual record identity is not fully proven.
- Two null Arabic name fields remain: \`yem_admin0.adm0_name1\` for \`adm0_pcode=YEM\`, and \`yem_adminpoints.name1\` for \`pcode=YEM, srcid=282\` (English name Yemen, level 0). No values were imputed.
- Therefore G9 remains **Partial**.

### Changes saved in PR #2
- Validator: \`52e00dfb349a4bdec28ddd1cd0c09a2dfd114d21\`.
- Unit tests: \`a8ee6db9e816a2aeff07a2858d2cf1cd2546c379\`.
- Workflow deduplication/concurrency: \`57b6abcbb9b5a814c0903759f5d5d7d352046f33\`.
- Addendum: \`a2fa72664540ce35844c3c8bc1c5f8f2b809cec0\`.
- COD-AB execution status: \`3b452280c74c48fb7fd37e8f3efe794f37eff82f\`.
- G9 gate update: \`da74d8a8725db61181da3d7a46ddc69b1782770f\`.
- Additional duplicate-context diagnostics are now included in the validator output. The latest workflow run [51207695973](https://github.com/mghalaosimi-web/mghal-research/actions/runs/51207695973) is the deduplicated PR check and must be reviewed before merge.

### Other work and remaining tasks
- Legal update PR #3 adds official Yemen Customs Authority Arabic/English consolidated texts and the Article 53 passage. Law 5/2020 and Law 1/1445 amendment references were identified; full primary amendment texts remain unavailable. The 2019 Law 33/2006 letter conflict is narrowed but not legally adjudicated. G8 remains Partial.
- Existing Findex, gender and HOTOSM findings remain as previously documented: no local \`micro_yem.dta\`, no direct Yemen sex-disaggregated digital-use series in \`gender_yem.csv\`, and no locally validated HOTOSM raw assets.
- OpenAlex/Crossref raw bilingual exports, complete deduplication/screening, corpus-wide appraisal, A–N/framework traceability and manuscript/reference 1:1 audit remain incomplete.
- MR-01, MR-17 and MR-20 remain researcher decisions. No fieldwork or participant contact occurred.

### Exact next action
1. Inspect the latest PR #2 run 51207695973 and download/review its generated JSON artifact, including duplicate-signature context.
2. Review PR #2 diff and merge only if the latest checks pass and the resulting JSON matches the reviewed evidence; keep G9 Partial.
3. Review PR #3 separately and merge only after checking its documentation diff and unchanged protocol.
4. Refresh main SHA, then update the continuity files on main after merge.


## Continuation checkpoint — final COD-AB candidate validation (2026-12-23 UTC)

- Main base SHA: \`503f2d68e703bff4a5afe33958d06c4cee4f3b0c\`; PR #2: [fix/codab-order-independent-line-parity](https://github.com/mghalaosimi-web/mghal-research/pull/2); PR #3: [customs-law source update](https://github.com/mghalaosimi-web/mghal-research/pull/3).
- Latest verified code/test commit: \`1531eb4b30e735a1bc8d3444bc00b35324fadc72\`.
- Latest Actions run [51211626924](https://github.com/mghalaosimi-web/mghal-research/actions/runs/51211626924) succeeded; artifact [17612263092](https://github.com/mghalaosimi-web/mghal-research/actions/runs/51211626924/artifacts/17612263092) was downloaded and inspected. 9 unit tests passed. JSON PASS_WITH_WARNINGS, 0 errors/2 warnings.
- Adminlines: unique composite correspondence 920/920 for GeoJSON↔SHP and GeoJSON↔GDB, 0 unmatched, 0 ambiguous, 0.5 mm data-derived Hausdorff threshold; maximum accepted same-record distance 7.8059056e-9 m. No row-order identity.
- Two known invalid line records remain at rows 168 and 171 across all vector formats. Two source Arabic-name values remain null; official formal and short variants are recorded in the derived crosswalk. Raw sources are unchanged.
- G9 remains Partial pending downstream schema choice for Arabic name variants and disposition of the two raw-null exceptions.
- MR-01, MR-17 and MR-20 remain Pending researcher decisions. No fieldwork or participant contact was performed.
- Next: verify the current PR #2 head/checks after this documentation checkpoint, review the complete diff and artifacts, then decide on safe squash merge. After merge, re-run COD-AB on main and update this log with the main SHA. PR #3 remains a separate legal-source review.


## PR-head verification after continuity update — 2026-12-23 UTC

- Latest PR #2 head: \`98ee927f79fbf626c85f47418f3dff7bae330467\`.
- Latest run: [51212457616](https://github.com/mghalaosimi-web/mghal-research/actions/runs/51212457616); artifact [17612802298](https://github.com/mghalaosimi-web/mghal-research/actions/runs/51212457616/artifacts/17612802298).
- Workflow success; 9 tests passed; JSON PASS_WITH_WARNINGS, 0 errors/2 warnings. Both adminlines comparisons are 920/920 unique one-to-one; 0 unmatched/ambiguous.
- G9 remains Partial for the two source-null Arabic-name fields; derived official short/formal crosswalk exists and raw source remains unchanged.
- Main SHA is still \`503f2d68e703bff4a5afe33958d06c4cee4f3b0c\`; PR #2 has not been merged. Next: final PR diff review and squash merge if safe, then post-merge run on main.


## Post-merge continuity checkpoint — 2026-12-23 UTC

### Verified GitHub state
- Final main SHA: \`d39d2aa64db741bb3d8fc2d4d3c92bd8f7828db3\`.
- PR #1 merged earlier at \`1c5315e3fe4d5544953419ce388f5b2633fdb626\`.
- PR #2 (COD-AB validator, tests, crosswalk and continuity corrections) squash-merged at \`b56901224c19bc7bdc81ba45eeddc82fcf63579e\`.
- PR #4 (re-based customs-law source update) squash-merged at \`d39d2aa64db741bb3d8fc2d4d3c92bd8f7828db3\`.
- PR #3 was closed as superseded by PR #4; it was not merged.
- No active PR remains from this execution before the current continuity-only PR.
- Protocol v2.1 blob SHA remains \`6055ba1a7100125c8aea3fa7d9eb8cb177a09a4e\`; unchanged.

### Post-merge COD-AB proof
- Main push run [51213558188](https://github.com/mghalaosimi-web/mghal-research/actions/runs/51213558188), artifact [17613445850](https://github.com/mghalaosimi-web/mghal-research/actions/runs/51213558188/artifacts/17613445850), ran on main merge commit \`b56901224c19bc7bdc81ba45eeddc82fcf63579e\`.
- Workflow: Success. Unit tests: **9 passed**. Actual JSON: \`PASS_WITH_WARNINGS\`, 0 errors, 2 source-null warnings.
- Both adminlines comparisons: 920/920 unique composite one-to-one correspondences; 0 unmatched, 0 ambiguous; 0.5 mm data-derived Hausdorff threshold.
- All four source-file size/SHA checks, ZIP CRC, feature counts, CRS, P-code uniqueness, parent-child and polygon topology checks passed.
- Two invalid source line geometries remain documented at rows 168 and 171 across GeoJSON/SHP/GDB. Two raw Arabic-name values remain null; the derived sidecar carries formal and short official Yemen names without changing originals.
- PR #4 changed only legal matrix/gate documentation after the COD-AB run. Final main d39 therefore retains the exact same tested validator/test/requirements/workflow blobs as the post-merge run; their blob SHAs were compared and matched. No COD-AB code or data asset changed in PR #4.

### Gate status
- G1 Pass.
- G2 Blocked pending MR-01.
- G3 Partial; bilingual raw API exports and complete search execution remain.
- G4 Partial; full deduplication reconciliation remains.
- G5 Partial; full screening and reasons remain.
- G6 Partial; full-text retrieval status remains.
- G7 Partial; final-corpus quality appraisal remains.
- G8 Partial; official Customs Authority text found, but later amendment/Gazette chain and full manuscript claim mapping remain.
- G9 Partial; spatial validation and record correspondence pass, but two raw source Arabic-name fields require downstream schema disposition. Do not mark Pass until this is resolved.
- G10 Partial; full A–N closure remains.
- G11 Partial; final synthesis depends on evidence closure.
- G12 Blocked pending MR-01 and valid screening counts.
- G13 Blocked pending MR-17/institutional ethics decision.
- G14 Partial; final manuscript/reference/reproduction audit remains.

### Researcher decisions
- MR-01: Pending.
- MR-17: Pending.
- MR-20: Pending. Documentary traceability is recommended first; expert/user/operational validation is not authorized by the decision record.
- No fieldwork, participant contact, survey, interview, or pilot was conducted.

### Next exact work
1. Continue G3–G7 with actual bilingual raw search exports, deduplication and screening after MR-01 approval.
2. Resolve official customs amendment texts and complete legal claim mapping for G8.
3. Decide short/formal Arabic name mapping for the two country-level COD-AB nulls; preserve raw data.
4. Complete A–N and requirement-to-evidence traceability.
5. Finish manuscript/reference 1:1 audit and reproduction package.


## Bibliographic evidence checkpoint — Round 36 (2026-12-23 UTC)

### Work completed
- Executed a focused bilingual public-web discovery pass using the existing A–N query asset; did not modify the search strategy or protocol.
- Saved `search/source-retrieval-round-36-2026-12-23.md` (13 new candidates; 8 known overlaps; DOI/title checks against repository index).
- New candidate clusters: e-wallet readiness; financial-service awareness; electronic payment panel data; government cybersecurity; cybersecurity governance; cybercrime law; privacy of communications; electronic evidence; e-commerce data protection; customs valuation; trade-facilitation indicators; IMF customs diagnostic; displaced women's digital inclusion.
- Explicitly excluded from the new batch as duplicates/known records: Erokhin 2026, Al-Azazi & Al-Rafeeq 2024, Qatran & Al-Omari 2026 (WYN-FT-011), Alhariry 2025, Al-Azam et al. 2023, Alrajawy 2017/Aleryani-33 title variant, Isaac et al. 2019, and Al-Kumaim 2025.

### Search-method boundary
- Direct OpenAlex Works and Crossref REST endpoints were attempted but were not retrievable through the available retrieval interface. No API execution, total-results count, pagination, or raw JSON export is claimed.
- Semantic Scholar and DOAJ exports remain outstanding. Public-web discovery is not substituted for formal database searching.
- No code or independent software pipeline was developed. Existing script audit remains the source for OpenAlex/Crossref script limitations.

### Gate state after Round 36
- G1 Pass; G2 Blocked; G3 Partial; G4 Partial; G5 Partial; G6 Partial; G7 Partial; G8 Partial; G9 Partial; G10 Partial; G11 Partial; G12 Blocked; G13 Blocked; G14 Partial.
- No gate advanced: this round is discovery, not full-text screening, appraisal, legal primary-source verification, or synthesis.

### Decisions and safeguards
- MR-01: pending. Existing recommendation favors a scoping review with PRISMA-ScR reporting for literature mapping, while treating legal, spatial and secondary-statistical evidence as distinct streams. No approval recorded.
- MR-17: pending; no interviews, surveys, participant contact or human-data collection.
- MR-20: pending; documentary requirement-to-evidence traceability is recommended as first stage only; no empirical validation authorized.
- Protocol v2.1 unchanged. No COD-AB rerun or product-repository work performed.

### Exact next research work
1. Retrieve accessible full texts for R36-001–R36-010 and R36-013 and record per-record access status.
2. Verify DOI, journal identity and DOAJ status; retrieve Crossref/OpenAlex/Semantic Scholar metadata when endpoints permit, preserving raw responses and run metadata.
3. Compare candidates against existing registers, assess publication families/sample overlap, and only then create canonical records.
4. Complete bilingual search coverage, deduplication, staged screening and design-specific quality appraisal; do not calculate PRISMA totals before counts are reproducible.


## Full-text extraction checkpoint — Round 37 (2026-12-23 UTC)

- Retrieved and inspected seven full-text PDFs from publisher/official pages: Al-Maleh 2026 (45 pp.; 28-observation balanced panel, 4 units × 7 quarters, 2018 Q2–2019 Q4); Al-Hakimi & Al-Shaibany 2026 (12 pp.; MCIT population 70, n=30, response 42.8%, post-hoc power .42, single-ministry self-report); Al-Amdi 2026 (41 pp., doctrinal legal analysis); Al-Walidi 2026 (21 pp., doctrinal legal analysis); Al-Mhbashi 2025 (26 pp., descriptive/comparative legal analysis); Al-Ghushami 2020 (13 pp., historical legal analysis); Alammar 2026 (28 pp.; 230 distributed, 185 returned, 5 excluded, n=180, stated response 74% uses the final analytic denominator).
- Detailed source-by-source extraction, limits and preliminary appraisal are in `extraction/evidence-extraction-round-37-2026-12-23.md`.
- Important interpretation controls: Al-Maleh's positive panel coefficient is an association, not causality/current adoption; MCIT results are exploratory and underpowered; Alammar measures employee survey constructs rather than actual customs clearance times/transactions; legal authors' conclusions are not primary law. The 2020 article's bill-status statement is historical only.
- G6 remains Partial (six candidates unresolved/metadata only); G7 remains Partial (preliminary notes, not full standardized appraisal). All other gate states remain as previously recorded.
- No final eligibility decisions or PRISMA counts. No interviews, surveys, participant contact or human-data collection performed by this research task.


## Journal identity/indexing checkpoint — Round 38 (2026-12-23 UTC)

- Confirmed JHS ISSN 2958-8677 and JAST ISSN 2958-9568 via ISSN Portal.
- JHS ISSN record lists Crossref/OpenAlex at journal level; do not represent this as complete item-level API retrieval.
- Normalized R36-005 author names, DOI 10.59628/jast.v4i7.2763, issue/pages/date and CC BY 4.0 from its PDF.
- DOAJ status remains unverified for both journals. Direct DOAJ pages were inaccessible; third-party claims were not promoted to authoritative evidence. Semantic Scholar and article-level Crossref/OpenAlex checks remain open.
- No gate advanced; G2 remains Blocked and G3/G6/G7 remain Partial.


## Spatial accessibility and tourism evidence checkpoint — Round 39 (2026-12-23 UTC)

- Added R39-001 Al-Nowaira & Ghazwan (2026) market distribution in Sana'a, full text: 209 markets across 10 districts, fieldwork 2024, ArcGIS 10.4/SPSS 22, nearest-neighbour ratio 0.552341, z=12.469427, p<0.001. It measures point distribution, not travel-time access, open/stocked status or digital transactions.
- Added R39-002 companion market-site suitability article by the same authors, DOI 10.66026/e4zbxy38; abstract only. Its AHP/weighted-overlay report states CR=4.8; confirm whether percentage/ratio before accepting as a valid consistency ratio. Potential overlap with R39-001 must be checked.
- Added R39-003 Al-Taiar et al. (2010) Taiz health-service accessibility study, full text: n=1,044 from case-control groups; GPS, odometer road distances and stopwatch travel times; 209/1,044 vaccination cards located. It is a methodological/health-service analogue, not national commercial access.
- Added R39-004 Garber et al. (2020) Lancet Global Health national geospatial health-access model (OpenAlex W3092671884), full text. Uses 2018 HeRAMS, OSM/satellite/Logistics Cluster roads, population surface and conflict adjustments; modelled 30.6% >30 min from primary care and 42.4% >1 h from hospital. Keep year, sector and model assumptions explicit; not commercial access.
- Existing tourism WYN-ADD-001/WYN-UN-045 full-text status updated in place: 47 frame, 42 returned, 3 excluded, n=39, seven dimensions/33 items; online payment mean 2.59 and virtual-service elements weak. No duplicate record.
- Detailed evidence: `extraction/spatial-accessibility-and-tourism-extraction-round-39-2026-12-23.md`.
- G10 now has stronger A/G evidence but remains Partial; no other gate promoted. No formal screening/PRISMA totals.


## MR decision recommendation checkpoint — 2026-12-23 UTC

- Reviewed the actual MR-01, MR-17 and MR-20 decision records and prepared reasoned recommendations in `analysis/MR-01-MR-17-MR-20_RECOMMENDATIONS_2026-12-23.md`.
- MR-01: recommend Scoping Review with PRISMA-ScR for literature mapping and distinct synthesis streams for legal, statistical, spatial and operational sources. Pending researcher approval.
- MR-17: recommend secondary-evidence-only for current manuscript; no interviews, surveys, participant contact or user testing. Institutional determination still belongs to researcher/supervisor.
- MR-20: recommend Scope A documentary traceability; optional Scope B desk-based consistency review only. Expert/user/operational validation deferred and unclaimed.
- No decision was checked, signed or applied. Protocol v2.1 remains unchanged.


## A–N evidence matrix and claim verification checkpoint — 2026-12-23 UTC

- Matrix `fourteen-domain-evidence-coverage-and-gap-matrix-v2.9.md` now has Addendum v2.10: A/B/C/D/G/L/M/N updated with bounded new evidence; E/F/H/I/J/K unchanged; no domain closed.
- Source claim log `source-claim-verification-log-v1.5.md` now has Addendum v1.6 with exact units, periods, evidence classes, permitted inferences and limitations for R36/R39 claims.
- Master gap register v1.1 now has Addendum v1.2; MR-05/07/09/10/11/12/16/23/27 remain Partial; MR-01/17/20 pending researcher decision.
- No PRISMA counts or final inclusion/exclusion decisions.


## Provisional quality appraisal checkpoint — Round 40 (2026-12-23 UTC)

- Added `extraction/provisional-quality-appraisal-round-40-2026-12-23.md` with design-specific appraisal for seven empirical/spatial full texts, four legal/doctrinal papers and existing Aden tourism record WYN-ADD-001.
- R39-004 judged moderate–high for its bounded 2018 healthcare network model; R39-003 moderate for distance-measure relationships in Taiz; R39-001 moderate for market-point distribution in Sana'a; small institutional surveys/panel receive cautious low to low–moderate judgments.
- These are preliminary qualitative appraisals, not standardized final risk-of-bias scores. Missing full texts remain not appraisable.
- G7 remains Partial; no gate promoted.
