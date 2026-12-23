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
| G8 Claim verification | Material claims trace to exact passages and current sources | Legal matrix v1.0 created; Consumer Protection Law 46/2008 and Electronic Payments Law 40/2006 passages verified; customs-law currentness conflict remains | Partial | Finish claim extraction for all legal claims, resolve customs law chain and verify remaining claims |
| G9 Spatial data validation | Raw spatial data, integrity, CRS, geometry, topology and reproducible validation | Original four assets still match SHA/Manifest; post-merge run 51204620201 passed the prior validator on merge commit. New fix-branch run 51207006160 (artifact 17609498670) completed all jobs and unit tests 5/5; JSON overall_status=PASS_WITH_WARNINGS, 0 errors/4 warnings. Adminlines now compares order-independent attribute+canonical metric geometry multisets: 920/920 matches for SHP and GDB, no unmatched records; two composite duplicate-signature groups contain two excess indistinguishable records, so individual identity is not proven. Two source Arabic-name values remain null at country-level records (YEM). | Partial | Adjudicate the two duplicate composite groups with authoritative source evidence or retain as unresolved ambiguity; obtain authoritative Arabic labels or explicitly retain source nulls with a justified completeness exception; then re-evaluate G9 criteria |
| G10 Fourteen-domain closure | Evidence and limitations assessed for A-N | Existing matrix v2.8 and search/evidence registers exist; this pass updates A/C/D/E/L/M/N only; no complete final domain closure | Partial | Reconcile each domain with final corpus, evidence strengths and explicit residual gaps |
| G11 Synthesis | Defensible integrated synthesis | Manuscript v0.7 and prior synthesis exist; new ITU/MICS/gender/legal evidence adds constraints; corpus and legal status still incomplete | Partial | Rebuild synthesis after G3-G8 and G10 close |
| G12 PRISMA accounting | Accurate flow accounting consistent with chosen review | 64 and 41 are discovery/lead inventories, not eligible unique study counts; review design not approved; no final PRISMA flow | Blocked | MR-01 decision, actual exports, deduplication and screening counts |
| G13 Ethics and fieldwork | Ethics/fieldwork decision and approval as applicable | MR-17 decision record created; no fieldwork performed and no ethics approval claimed | Blocked | Researcher selects secondary-only or requests a separate fieldwork protocol; institution confirms ethics requirements |
| G14 Manuscript audit | Scientific/reference audit, clean version and reproducibility package | Draft v0.7, quality audit v0.2 and reference audit v0.7 exist; legal corrections identified; no final 1:1 reference audit or clean submission copy | Partial | Close G2-G13 dependencies, then complete final manuscript and reproduction audit |

## Gate decisions

- G2, G12 and G13 remain Blocked pending personal decisions.
- G9 remains Partial. The first run's overall PASS is rejected. A strict run subsequently passed its implemented checks (run 51201521636; artifact 17607998026), but line-layer identity is still based on row order and two Arabic-name fields are missing; therefore this is not yet a complete G9 closure.
- No gate is promoted solely because a document was created.
- Product implementation/testing is excluded as academic evidence.
