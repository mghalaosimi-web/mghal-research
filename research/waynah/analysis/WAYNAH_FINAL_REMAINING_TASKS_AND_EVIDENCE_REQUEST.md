# WAYNAH — FINAL REMAINING TASKS AND EVIDENCE REQUEST

**Assessment:** 2026-12-23  
**Protocol:** v2.1 unchanged  
**Branch:** `feat/waynah-research-final-evidence-closure`  
**Principle:** Do not re-upload COD-AB or gender_yem.csv. No paid sources, fieldwork or participant contact are requested.

## A. Decisions required from the researcher

| ID | Priority | Decision | Why it matters | Recommendation / acceptance |
|---|---|---|---|---|
| MR-01 | P0 | Choose Scoping Review with PRISMA-ScR reporting, or Integrative Review with approved protocol amendment | Search, screening, appraisal and PRISMA accounting depend on the design | Recommend Scoping Review for the fourteen-domain evidence-mapping objective; researcher must approve and sign the decision record |
| MR-17 | P1 | Approve secondary-evidence-only design, or authorize preparation of a separate fieldwork protocol | The current manuscript cannot make user-level operational claims without primary data | Recommend secondary-only for this manuscript if claims remain bounded; researcher and institution must confirm ethics applicability |
| MR-20 | P2 | Approve the framework traceability scope and any claims requiring empirical validation | Framework requirements must not be treated as evidence that a service exists | Accept only evidence-linked requirements and explicit limitations |

## B. Files or data to obtain

| ID | Priority | Exact file / format | Official source | Why / gate | Required? |
|---|---|---|---|---|---|
| DATA-01 | P1 | `micro_yem.dta` plus original codebook, questionnaire and weighting/design documentation | World Bank Microdata Library Yemen Global Findex 2021: https://microdata.worldbank.org/catalog/5862 | Needed to calculate weighted female/male account, mobile ownership, internet access and digital-payment estimates (G10/G11; domains D/M) | Required for sex-disaggregated Findex analysis; source is online and is not a repository re-upload request |
| DATA-02 | P2 | HOTOSM roads and buildings current GeoPackage or GeoParquet resources, with metadata JSON, licence and data-quality reports | https://data.humdata.org/dataset/hotosm_yem_roads ; https://data.humdata.org/dataset/hotosm_yem_buildings | Needed for actual road/building GIS validation and spatial coverage analysis (G9/G10; domains A/E) | Required only if the research will make road/building coverage claims; optional for a bounded framework paper |
| DATA-03 | P2 | Current official consolidated Customs Law text and all amendments (PDF/official gazette), plus Law 33/2006 original text if it is asserted to repeal Law 14/1990 | Yemen Customs Authority official law page: https://www.yemen-customs.net/regulations/customs-law/ ; request/verify against competent authority or Official Gazette | Resolves conflict over Law 14/1990, Law 12/2010, possible Law 5/2020 and the 2019 letter referring to Law 33/2006 (G8; domain C) | Required before claiming current legal effect of Customs Law 14/1990 Art. 53 |
| DATA-04 | P3 | Official gazette / original image copy of Consumer Protection Executive Regulation 2010 | Ministry record https://www.moit.gov.ye/node/175 | Verify the scan's issuing-decision number/date where OCR appears ambiguous (G8; domain L) | Required only if citing the regulation's exact number/date or detailed articles |

No request is made to re-upload COD-AB archives, Manifest, requirements, validator or `gender_yem.csv`; those files are already in the repository.

## C. Analytical work still to execute

A full recursive inventory is complete: 258 files and 15 nested directories (273 paths excluding the root); see `analysis/REPOSITORY_FILE_INVENTORY_MAIN_2026-12-23.csv`. Content review remains targeted and is recorded separately.

| ID | Priority | Work | Existing evidence | Acceptance criterion |
|---|---|---|---|---|
| ANALYSIS-01 | P0 | Resolve COD-AB adminlines record identity and source-name omissions | Four original files, Manifest, strict run 51201521636 and artifact 17607998026 | Replace row-order-only line pairing with an order-independent record fingerprint/multiset comparison or authoritative crosswalk; adjudicate null Arabic names; rerun. Current strict run passes implemented tests but G9 remains Partial |
| ANALYSIS-02 | P0 | Complete formal OpenAlex/Crossref queries and raw exports after MR-01 | Existing query plans, search logs, 64-row register | Query/date/database/raw-export log with reproducible counts; no fabricated PRISMA numbers |
| ANALYSIS-03 | P0 | Complete 64-row duplicate reconciliation and 20 supplemental + 41 Aleryani screening | Existing Unicode-aware crosswalk, 64-row register, Aleryani audit and 41-record crosswalk | Every original ID retained; DOI/title/author/year adjudication; screening decision/reason/full-text state for each lead |
| ANALYSIS-04 | P0 | Finish legal Claim-to-Passage matrix and currentness audit | Manuscript v0.7, Law 46/2008, Law 40/2006, customs sources, regulation record | Every material legal claim mapped to exact article/passage; unresolved claims narrowed or removed |
| ANALYSIS-05 | P1 | Findex weighted estimates by sex and overall | Catalog record and variables identified; raw data not in repository | Reproducible weighted tables with denominator, missingness, weights, year and codebook references |
| ANALYSIS-06 | P1 | Complete HOTOSM raw-file GIS checks if DATA-02 is used | Official dataset pages and HOT documentation | SHA-256, licence, date, CRS, counts, geometry/topology, coverage and reproducible scripts |
| ANALYSIS-07 | P1 | Final corpus quality appraisal | Preliminary appraisal v1.6 and supplemental appraisal | Design-appropriate tool for every eligible included source; strengths, limitations and relevance separate |
| ANALYSIS-08 | P2 | Close A-N and framework traceability matrix | Matrix v2.8 and current evidence registers | Every framework requirement maps to a source ID or explicit evidence limitation |
| ANALYSIS-09 | P3 | Final manuscript, references 1:1, clean output and reproduction package | Draft v0.7, quality audit v0.2, reference audit v0.7 | All claims supported, citations/references reconcile, final copy and reproducible outputs retained separately |

## D. Work not completed / constraints

| ID | Priority | What could not be completed | Reason | Alternative |
|---|---|---|---|---|

| BLOCK-02 | P0 | Adminlines row-order limitation and two null Arabic-name fields | Strict run 51201521636 passed implemented checks, but line features have no stable unique ID and `adm0_name1` / `yem_adminpoints.name1` each contain one null | Implement order-independent matching using normalized geometry fingerprints plus attribute multiset comparison; retain and explain nulls rather than fabricating values; rerun before G9 Pass |
| BLOCK-03 | P1 | HOTOSM download and local GIS validation | Direct download attempt from the analysis container failed; no raw asset was staged locally | Download official HDX GeoPackage/GeoParquet on a connected GIS workstation or GitHub runner |
| BLOCK-04 | P1 | Findex weighted recalculation | Raw `micro_yem.dta` was not present in the repository/runtime | Retrieve from World Bank Microdata Library catalog; do not substitute unweighted values |

## E. Items not required by the protocol / not requested

- No fieldwork merely to fill every evidence gap; the protocol makes it conditional and the researcher must decide.
- No new user survey, interviews or human testing before an approved fieldwork protocol and institutional ethics determination.
- No paid Scopus/Web of Science/IEEE/ACM subscription; document access limits and use free sources.
- No use of regional ITU gender averages as Yemen estimates.
- No use of literacy, education or firm ownership as a proxy for internet use.
- No use of product implementation/tests as research evidence.
- No actual delivery-time/cost claims from published provider estimates or road-network geometry alone.
- No re-upload of COD-AB originals or gender CSV.

## F. Current decision

The research is **not ready for journal submission**. Main blockers are MR-01/G2/G12, incomplete screening and full-text decisions, G9 strict rerun and geometry parity, Findex weighted analysis, legal currentness reconciliation, G7 final corpus appraisal, G10/G11 synthesis and G14 reference/manuscript audit.


## Repository integration update — 2026-12-23

PR #1 has been squash-merged into `main` at `1c5315e3fe4d5544953419ce388f5b2633fdb626`. The 31 reviewed change paths are integrated. This does not close the research tasks listed above. Post-merge strict COD-AB run 51204620201 is executing on the merge commit; review its artifact before marking post-merge validation complete. G9 remains Partial until order-independent adminlines record matching and the two null source-name fields are adjudicated.
