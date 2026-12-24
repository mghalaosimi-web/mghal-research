# WAYNAH — Research Completion Gate v1.4

**Reference protocol:** `protocol/comprehensive-research-plan-v2.1.md` (unchanged).  
**Assessment date:** 2026-12-23.  
**Rule:** A file's existence is not a pass; every Pass requires a verifiable test/result.

| Gate | Original criterion | Evidence currently present / checks actually performed | Result | Remaining requirement |
|---|---|---|---|---|
| G1 Protocol freeze | Approved protocol version fixed and unchanged | v2.1 fetched/read; no protocol edit made in this branch | Pass | Keep v2.1 immutable |
| G2 Formal database searches | Formal, reproducible searches appropriate to approved review design | Existing search logs and open discovery work exist; researcher has not approved MR-01 design; no complete formal exports from all planned databases | Blocked | Approve MR-01; then complete justified formal searches and save raw exports |
| G3 Search completeness | Search strategy and coverage complete, traceable | Existing search logs/inventories and new open discovery; no complete OpenAlex/Crossref raw API export or final search-completeness check | Partial | Execute documented queries through approved sources and preserve raw exports, dates and counts |
| G4 Deduplication | Reconciled unique records with retained provenance | 64-row evidence register, Unicode-aware corrections and known duplicate clusters exist; remaining relationships unresolved; first-run line parity is not relevant to G4 | Partial | Complete pairwise DOI/title/author/year reconciliation and preserve original IDs |
| G5 Screening | Eligibility decisions and reasons at required stages | Pilot/partial screening and 41-item Aleryani bibliographic audit exist; no complete screening of all 64 + 41 + new records | Partial | Screen records after MR-01 approval; distinguish backward-citation leads from eligible studies |
| G6 Full-text retrieval | Full texts retrieved or documented unavailable | Existing full-text inventory and retrieved reports/laws exist; no complete per-record full-text status | Partial | Resolve each included candidate to full text or a documented unavailable status |
| G7 Quality appraisal | Design-appropriate appraisal of final corpus | Preliminary appraisal v1.6 and supplemental appraisal exist; final corpus not yet determined | Partial | Appraise final eligible corpus with design-appropriate tools |
| G8 Claim verification | Material claims trace to exact passages and current sources | Consumer Protection Law 46/2008 and Electronic Payments Law 40/2006 passages verified. New official Yemen Customs Authority Arabic/English consolidated texts contain Customs Law 14/1990 Art. 53 and identify amendment by Law 12/2010; later amendments 5/2020 and 1/1445 references were identified but full primary texts were not obtained. A 2019 letter's Law 33/2006 repeal claim conflicts with legislative catalogues identifying Law 33/2006 as the 2007 budget law; not legally adjudicated. | Partial | Obtain full official amendment/Gazette texts for Laws 5/2020 and 1/1445, reconcile the 2019 letter's cited instrument, and map every material legal manuscript claim |
| G9 Spatial data validation | Raw spatial data, integrity, CRS, geometry, topology, attribute completeness and reproducible cross-format validation | Post-merge main run 51213558188 / artifact 17613445850 on merge commit b56901224c19bc7bdc81ba45eeddc82fcf63579e: workflow success, 9/9 unit tests, JSON PASS_WITH_WARNINGS (0 errors/2 documented source-null warnings). Final main after documentation-only PR #4 retains identical validator/test/requirements/workflow blobs. All four raw assets match manifest sizes/SHA-256; ZIP CRC passes; counts 1/22/335/920/358; vector CRS EPSG:4326; P-code uniqueness, parent-child integrity and polygon topology pass. Adminlines has 920/920 unique one-to-one order-independent composite correspondences in both GeoJSON↔SHP and GeoJSON↔GDB comparisons using a data-derived 0.5 mm Hausdorff threshold; 0 unmatched and 0 ambiguous. Two invalid source line records (168,171) remain consistently documented across formats. Two country-level Arabic source attributes remain null; official Yemen Parliament formal and short name variants are recorded in a derived sidecar without modifying originals. | Partial | Confirm downstream schema choice for formal/short Arabic name variants and disposition of the two raw-null exceptions; retain original files unchanged |
| G10 Fourteen-domain closure | Evidence and limitations assessed for A-N | Existing matrix v2.8 and search/evidence registers exist; this pass updates A/C/D/E/L/M/N only; no complete final domain closure | Partial | Reconcile each domain with final corpus, evidence strengths and explicit residual gaps |
| G11 Synthesis | Defensible integrated synthesis | Manuscript v0.7 and prior synthesis exist; new ITU/MICS/gender/legal evidence adds constraints; corpus and legal status still incomplete | Partial | Rebuild synthesis after G3-G8 and G10 close |
| G12 PRISMA accounting | Accurate flow accounting consistent with chosen review | 64 and 41 are discovery/lead inventories, not eligible unique study counts; review design not approved; no final PRISMA flow | Blocked | MR-01 decision, actual exports, deduplication and screening counts |
| G13 Ethics and fieldwork | Ethics/fieldwork decision and approval as applicable | MR-17 decision record created; no fieldwork performed and no ethics approval claimed | Blocked | Researcher selects secondary-only or requests a separate fieldwork protocol; institution confirms ethics requirements |
| G14 Manuscript audit | Scientific/reference audit, clean version and reproducibility package | Draft v0.7, quality audit v0.2 and reference audit v0.7 exist; legal corrections identified; no final 1:1 reference audit or clean submission copy | Partial | Close G2-G13 dependencies, then complete final manuscript and reproduction audit |

## Gate decisions

- G2, G12 and G13 remain Blocked pending personal decisions.
- G9 remains Partial. The first permissive PASS and the 1 µm failed run are rejected. Latest PR-head run 51212457616 / artifact 17612802298 succeeded with 9/9 tests and JSON PASS_WITH_WARNINGS (0 errors/2 source-null warnings); adminlines has 920/920 unique order-independent composite matches in both comparisons. The two raw Arabic-name fields remain null and require downstream schema disposition; the official short/formal crosswalk is preserved separately.
- No gate is promoted solely because a document was created.
- Product implementation/testing is excluded as academic evidence.


## MR-20 — framework validation scope
Decision record: \`research/waynah/decisions/MR-20_FRAMEWORK_VALIDATION_SCOPE_DECISION.md\`. Status: **Pending researcher approval**. Recommended staged scope: documentary requirements-to-evidence traceability first; desk-based model review only after the requirement catalogue stabilizes; expert, user and operational validation require separate approved protocols and are not authorized by this record.


Latest PR-head run: [51213014358](https://github.com/mghalaosimi-web/mghal-research/actions/runs/51213014358) · [Artifact 17611862941](https://github.com/mghalaosimi-web/mghal-research/actions/runs/51213014358/artifacts/17611862941). G9 remains Partial for the two source-null Arabic-name fields only; all implemented spatial checks and unique adminlines correspondence pass.


Latest post-merge main validation: [run 51213558188](https://github.com/mghalaosimi-web/mghal-research/actions/runs/51213558188) · [artifact 17613445850](https://github.com/mghalaosimi-web/mghal-research/actions/runs/51213558188/artifacts/17613445850). G9 remains Partial because the two source-null Arabic-name fields remain unchanged and require downstream schema disposition; all implemented spatial and cross-format record checks pass.


## Dated gate evidence update — bibliographic Round 36 (2026-12-23 UTC)

**New evidence artifact:** `research/waynah/search/source-retrieval-round-36-2026-12-23.md` (13 discovery candidates; 8 known-overlap checks).

| Gate | Status after this round | Evidence actually added / reason unchanged |
|---|---|---|
| G1 | Pass | Protocol v2.1 remained unchanged. |
| G2 | Blocked | Direct OpenAlex/Crossref API retrieval was not available through the current retrieval interface; no formal export. MR-01 remains pending. |
| G3 | Partial | 13 public-web discovery candidates and bilingual concept coverage; no complete source-level search exports, totals, pagination or coverage audit. |
| G4 | Partial | Eight known overlap/duplicate checks recorded; no complete pairwise reconciliation across all existing records. |
| G5 | Partial | Candidates staged for screening; no final title/abstract/full-text decisions or reason codes. |
| G6 | Partial | Most new records remain metadata/abstract only; full-text status unresolved. |
| G7 | Partial | Preliminary design-aware sorting only; no formal quality appraisal of Round 36 candidates. |
| G8 | Partial | Legal scholarship and IMF/UN customs/trade context leads added; primary-law currentness and manuscript claim mapping remain incomplete. |
| G9 | Partial | No spatial data/code change; prior COD-AB evidence and two source-null Arabic fields remain as recorded. |
| G10 | Partial | New candidates affect domains C, D, E, H, I, K, L, M and N; domains A–N not closed. |
| G11 | Partial | No final synthesis revision; new records require retrieval, screening and appraisal first. |
| G12 | Blocked | No reproducible search/deduplication/screening totals; no PRISMA flow generated. |
| G13 | Blocked | MR-17/institutional determination remains pending; no participant activity. |
| G14 | Partial | Bibliographic evidence expanded, but final citation-reference audit and clean manuscript remain incomplete. |

**No gate is promoted by Round 36.** Public-web discovery is not represented as an OpenAlex, Crossref, Semantic Scholar or DOAJ export. No full-text eligibility decisions or PRISMA counts are inferred from this candidate list.

**Researcher decisions:** MR-01, MR-17 and MR-20 remain pending; no decision is made on the researcher's behalf.


## Dated gate evidence update — Round 37 full-text extraction (2026-12-23 UTC)

**Evidence artifact:** `research/waynah/extraction/evidence-extraction-round-37-2026-12-23.md` (seven full texts retrieved and inspected).

| Gate | Status | Evidence update |
|---|---|---|
| G1 | Pass | No protocol change. |
| G2 | Blocked | Formal database/API exports still incomplete; MR-01 pending. |
| G3 | Partial | Seven full texts retrieved from the Round 36 candidates; overall search completeness not established. |
| G4 | Partial | Candidate overlaps noted, but no corpus-wide pairwise duplicate reconciliation. |
| G5 | Partial | Full texts support future screening; no final eligibility decisions or exclusion reasons assigned. |
| G6 | Partial | Full texts inspected for R36-003, R36-005–R36-010 (seven records). R36-001, R36-002, R36-004 and R36-013 remain metadata/abstract only; R36-011/012 are institutional sources needing deeper verification. |
| G7 | Partial | Preliminary design-aware appraisals added; not a standardized appraisal of the final eligible corpus. |
| G8 | Partial | Four legal papers extracted; their conclusions still require primary-law and amendment-chain verification. The 2020 legal-status statement is treated as historical only. |
| G9 | Partial | No COD-AB code/data change. |
| G10 | Partial | Detailed evidence for C, D, L and N increased; A–N closure not complete. |
| G11 | Partial | Bounded synthesis recorded; full corpus and appraisal remain open. |
| G12 | Blocked | No reproducible identification/deduplication/screening totals. |
| G13 | Blocked | MR-17 pending; no human-participant activity. |
| G14 | Partial | Manuscript/reference audit not final. |

**No gate is promoted.** Full-text retrieval is not equivalent to eligibility or quality approval.


## Dated gate evidence update — Round 38 journal identity/indexing checks (2026-12-23 UTC)

- Added ISSN Portal provenance for JHS (2958-8677) and JAST (2958-9568); JHS's ISSN record lists Crossref/OpenAlex at journal level. This does not satisfy item-level database export requirements.
- Corrected R36-005 full bibliographic metadata and DOI 10.59628/jast.v4i7.2763.
- DOAJ status for both journals remains unverified because official journal-record pages were inaccessible; third-party OpenJR assertions are not used as final indexing determinations. Semantic Scholar and article-level Crossref/OpenAlex checks remain outstanding.
- Gate status unchanged: G1 Pass; G2 Blocked; G3 Partial; G4–G11 Partial; G12 Blocked; G13 Blocked; G14 Partial.
- No inclusion decisions, quality approvals or PRISMA totals are inferred from indexing metadata.


## Dated gate evidence update — Round 39 spatial accessibility and tourism (2026-12-23 UTC)

**Evidence:** `extraction/spatial-accessibility-and-tourism-extraction-round-39-2026-12-23.md`; four new candidates, three full texts retrieved; existing WYN-ADD-001 tourism record updated in place.

| Gate | Status | Round 39 evidence / limitation |
|---|---|---|
| G1 | Pass | Protocol v2.1 unchanged. |
| G2 | Blocked | Formal approved database exports still incomplete; MR-01 pending. |
| G3 | Partial | Four new records, with three full texts; no exhaustive source-level search coverage. |
| G4 | Partial | R39-001/R39-002 possible same-author/data family flagged; full corpus duplicate adjudication incomplete. |
| G5 | Partial | No final eligibility decisions. |
| G6 | Partial | Full texts for R39-001, R39-003, R39-004; R39-002 remains abstract only. Existing Aden tourism PDF retrieved and catalogued in place. |
| G7 | Partial | Preliminary design-aware appraisals only; no standardized corpus-wide assessment. |
| G8 | Partial | No new legal source in this round. |
| G9 | Partial | No COD-AB changes or reruns. |
| G10 | Partial | A and G coverage strengthened; healthcare analogues are not counted as commercial market outcomes; all A–N remain open. |
| G11 | Partial | Bounded cross-source synthesis recorded, not final synthesis. |
| G12 | Blocked | No reproducible PRISMA counts. |
| G13 | Blocked | MR-17 pending; no participant activity. |
| G14 | Partial | Manuscript/reference audit not final. |

**No gate is promoted.** The 2026 market study measures point distribution, the 2010/2020 studies measure healthcare access, and the 2019 tourism study measures agency-worker perceptions. They are not interchangeable evidence constructs.


## Dated gate evidence update — MR-01/MR-17/MR-20 recommendations (2026-12-23 UTC)

- Reviewed all three pending decision records and saved reasoned recommendations in `analysis/MR-01-MR-17-MR-20_RECOMMENDATIONS_2026-12-23.md`.
- MR-01 recommendation: Scoping Review with PRISMA-ScR for literature mapping, distinct evidence streams; remains Pending researcher approval.
- MR-17 recommendation: secondary-only current manuscript; no participant activity; remains Pending researcher/institution record.
- MR-20 recommendation: Scope A documentary traceability, optional Scope B desk-based consistency only; empirical validation remains unmeasured; remains Pending researcher approval.
- Gate status unchanged: G1 Pass; G2 Blocked; G3–G11 Partial; G12 Blocked; G13 Blocked; G14 Partial.
- No decision was approved or signed; protocol v2.1 remains unchanged.


## Dated gate evidence update — A–N matrix and claim/gap reconciliation (2026-12-23 UTC)

- Matrix Addendum v2.10 now records new bounded evidence for A/B/C/D/G/L/M/N; E/F/H/I/J/K retain prior evidence and unresolved gaps. No domain is closed.
- Claim-verification Addendum v1.6 records units, periods, evidence classes and inference limits for R36/R39 claims.
- Master gap register Addendum v1.2 records partial progress on MR-05/07/09/10/11/12/16/23/27; none are marked Closed.
- Gate snapshot remains: G1 Pass; G2 Blocked; G3–G11 Partial; G12 Blocked; G13 Blocked; G14 Partial.
- This update adds traceability; it does not create formal screening counts, PRISMA totals or gate completion.


## Dated gate evidence update — Round 40 provisional critical appraisal (2026-12-23 UTC)

**Evidence artifact:** `extraction/provisional-quality-appraisal-round-40-2026-12-23.md`.

- Design-specific preliminary appraisal recorded for seven full empirical/spatial texts plus existing WYN-ADD-001; four legal/doctrinal papers assessed separately.
- Missing full texts remain not appraisable. Preliminary qualitative judgments are not final standardized risk-of-bias scores.
- G7 remains **Partial**: final eligible corpus and formal design-specific appraisal remain incomplete.
- All other gate statuses unchanged: G1 Pass; G2 Blocked; G3–G6 Partial; G8–G11 Partial; G12 Blocked; G13 Blocked; G14 Partial.
- No gate promoted and no PRISMA counts generated.
