# WAYNAH_FINAL_EXECUTION_AND_CLOSURE_REPORT

**Project:** WAYNAH — Yemen digital access and service ecosystem research  
**Repository:** `mghalaosimi-web/mghal-research`  
**Reference branch:** `main`  
**Work branch:** `feat/waynah-research-final-evidence-closure`  
**Protocol:** `research/waynah/protocol/comprehensive-research-plan-v2.1.md` (unchanged)  
**Assessment date:** 2026-12-23  
**Status:** Partial execution; not ready for journal submission.

## 1. Task identity and scope

This execution pass focused on the current repository evidence, COD-AB validation, gender indicators, legal claim verification, source retrieval status and gate reassessment. No protocol amendment, destructive change, main-branch commit, paid source access, fieldwork or participant contact was performed.

## 2. Executive summary

A complete recursive path inventory of main is now confirmed: 258 files and 15 nested directories, totaling 273 paths excluding the root. The two similarly named closure reports are identical copies, not independent reports. A previously unindexed full-text Yemen e-wallet study was found in the repository and added as WYN-ADD-013. The four COD-AB raw assets are present and their byte sizes and SHA-256 hashes match the existing Manifest. A real GitHub Actions run successfully extracted the archives and checked CRS, counts, polygon validity, topology, P-codes and parent-child integrity. The first validator's overall PASS was rejected because its cross-format geometry test was inadequate and it returned PASS despite feature-level differences. A stricter validator and workflow have been added to the feature branch, but the strict rerun has not yet been verified. G9 remains Partial.

The gender CSV has 3,657 records and 208 unique indicators, but no direct Yemen sex-disaggregated digital-use indicators. ITU's 2025 report gives Yemen internet use of 18% in 2022 and marks Yemen's female/male internet-use values N/A; MICS reports household ICT ownership, not individual sex-disaggregated use. Global Findex raw microdata is identified online but is not present in the repository and has not been weighted/recalculated.

The manuscript's consumer-protection and electronic-payment legal foundations have been verified to exact statutory passages. Customs-law currentness has a material unresolved conflict. MR-01 and MR-17 decision records are prepared but await the researcher's decision. No complete OpenAlex/Crossref API export, full deduplication/screening, final corpus appraisal, full A-N closure or final manuscript audit is claimed.

## 3. What was actually inspected

The recursive inventory covered 258 files (273 paths excluding the root directory), with extension counts: 225 Markdown, 14 CSV, 7 Python, 6 TXT, 3 ZIP, 1 XLSX, 1 JSON and 1 PDF. The content-review log records 49 priority paths reviewed (including three duplicate script copies). Eight repository CSVs and one JSON query file were parsed; all seven Python paths were reviewed (four distinct script functions); five binary assets were checked at least at the byte/hash or full-text level (four COD-AB originals and one e-wallet PDF). The e-wallet PDF is 757,190 bytes with SHA-256 `8200529fa9c081178ddd14cc77d807ca05e43af9d0126fa53cda7b7b453f089f`; its corresponding 15-page publisher full text was read. Targeted exact-path retrieval and content review covered:
- protocol v2.1;
- gate v1.3, fourteen-domain matrix v2.8, master gap register v1.0, closure reconciliation audit v1.0, claim verification log v1.4, duplicate reconciliation v1.1, preliminary appraisal v1.6 and supplemental addenda;
- COD-AB Manifest, legacy requirements, legacy Python validator, all four binary COD-AB files and gender_yem.csv;
- free research index, source/full-text/evidence/search inventories, 64-record register, duplicate-family crosswalk, Aleryani 41 audit/crosswalk/access files and the Yemen e-government 41-record crosswalk;
- manuscript v0.7, manuscript quality audit v0.2 and reference audit v0.7;
- extraction round 5 and round 9, source retrieval round 29, and previous closure report variants.

**Full recursive inventory:** The GitHub contents API was traversed recursively from `research/waynah/` on `main`. It returned 258 files and 15 nested directories (273 paths excluding the root directory; 16 directories including the root). A file-level inventory CSV with path, extension, byte size and Git blob SHA was added to the feature branch. The inventory is complete for path/metadata discovery; it is not a claim that all 258 file contents were read.

## 4. Work actually executed

1. Recomputed SHA-256 from actual decoded bytes for the four COD-AB originals.
2. Executed a pinned Python GIS validation job through GitHub Actions and downloaded/reviewed its JSON artifact.
3. Rejected the first run's overall PASS after discovering geometry-parity false acceptance and invalid adminlines join coverage.
4. Added a stricter validator, pinned requirements, CI workflow, COD-AB execution status and spatial addendum on the feature branch.
5. Parsed the complete gender CSV and summarized indicator codes, years, rows and missing core values.
6. Retrieved and reviewed ITU and MICS country-level digital-access evidence.
7. Reviewed the manuscript's legal claims and mapped statutory passages from Consumer Protection Law 46/2008 and Electronic Payments Law 40/2006.
8. Prepared MR-01 and MR-17 researcher decision records.
9. Added Global Findex and HOTOSM retrieval-status reports, a legal claim-to-passage matrix, G1-G14 gate v1.4 and a remaining-task register.
10. Opened a draft PR for review; it has not been merged.

## 5. COD-AB and G9 results

### 5.1 Integrity and archive checks

All four original assets exist; sizes and SHA-256 match Manifest:
- GeoJSON ZIP: 3,476,500 bytes.
- SHP ZIP: 4,117,920 bytes.
- GDB ZIP: 1,975,190 bytes.
- XLSX: 76,497 bytes.

The first CI run passed ZIP CRC checks and discovered the actual GDB layers. Feature counts matched the manifest: admin0 1, admin1 22, admin2 335, adminlines 920 and adminpoints 358.

### 5.2 Spatial checks from the first execution

- All vector layers: EPSG:4326.
- Polygons and points: no null/empty/invalid geometries.
- Lines: exactly two invalid features at indices 168 and 171 across GeoJSON/SHP/GDB, consistent with documented international-boundary exceptions.
- P-code uniqueness: passed for admin0/admin1/admin2/adminpoints.
- Parent-child orphan checks: none.
- Admin1/admin2 overlaps above 1e-6 km²: none.
- Admin1/admin2 union symmetric difference from admin0: 0.0 km².
- Admin2 partition check against admin1: no differences in the first execution.
- Arabic names: one missing `adm0_name1` in admin0 and one missing `name1` in adminpoints.

### 5.3 Why G9 is not Pass

The first validator reported exact geometry differences (admin1 16/1; admin2 306/5; adminlines 2) but still returned PASS. Its line-attribute join collapsed 920 features to two keys. The strict validator now compares in a metric CRS with explicit tolerances and fails on mismatches/unverifiable joins. A strict rerun result has not been verified. G9 remains Partial.

## 6. Open search, deduplication and screening

The OpenAlex/Crossref script audit was completed and saved. The OpenAlex script ignores Arabic queries and does not preserve raw JSON/query totals; Crossref is fixed at 50 rows/domain without pagination/raw JSON and requires a mailto value. The DOI-only Aleryani auditor drops non-DOI records and conflates access failures with unverified status. These scripts need revision before formal execution.

The full search execution log v1.0 contains 26 entries: 24 Google Search web-index runs (131 records retrieved and 86 full-text links marked found), one GitHub static browse and one IJSRP static browse. Delta v1.1 adds eight web-search runs (eight records retrieved, seven full-text links marked found). These are discovery-log counts, not formal database result counts; the CSV's visible-result-count field is blank, and 'full text found' does not prove every PDF was downloaded or read.

The unified evidence register has 64 rows (44 primary + 20 supplemental). Its duplicate flags show 59 with no exact/family match recorded, three marked same-publication-family and two marked confirmed-same-record. This is not a complete adjudicated deduplication of the 64 records. The duplicate-family crosswalk contains four relationship rows and preserves original IDs.

The Aleryani audit has 41 backward-citation leads. Legal full-text status counts: 13 Verified, 8 Candidate, 17 Unverified, 2 Unavailable and 1 Candidate author-hosted copy. Canonical metadata is marked not independently verified for all 41, and sample independence is not assessed for all 41. These are not eligible-study counts.

The existing OpenAlex/Crossref scripts were read. OpenAlex currently searches English queries only (ignores the Arabic query field), uses cursor pagination with a bounded page count, and writes CSV only; it does not preserve raw JSON, query-level totals or an execution log. Crossref searches English queries only, retrieves a fixed 50 records per domain without pagination or raw JSON, and requires CROSSREF_MAILTO. The Aleryani auditor extracts DOI strings only and conflates closed access with unverified/error outcomes. No complete raw API exports were generated in this pass. The 64 rows are not fully deduplicated; the 41 Aleryani references are backward-citation leads, not 41 eligible studies. No final PRISMA counts are claimed. G2/G3/G4/G5/G12 remain blocked or partial as shown in gate v1.4.

## 7. Legal verification

### Verified passages
- Consumer Protection Law 46/2008, Art. 4(a): expressly includes electronic commerce in scope.
- Art. 5: consumer rights include accurate information, fair treatment and compensation.
- Art. 6(b),(d), Art. 7 and Art. 9: service information/prices, misleading information, electronic supplier-identification documents and invoice fields including delivery date.
- Ministry legislation register lists Law 46/2008 as in force and was updated 2026-12-17.
- Electronic Payments Law 40/2006, Arts. 4, 10, 26 and 27: scope of electronic transactions/payments, legal effects of qualifying electronic records/signatures, acceptance of electronic money transfer and security/confidentiality duties.

### Unresolved
Customs Law 14/1990 Art. 53 exists in the original published text, and the Yemen Customs Authority page lists it as amended by Law 12/2010. A 2019 legal-affairs letter hosted outside a government domain states that Law 33/2006 repealed Law 14/1990; another secondary legal listing references a 2020 amendment. The complete official consolidated text/repeal chain was not verified. The manuscript must not assert current enforceability of Art. 53 until this is resolved.

The Consumer Protection Executive Regulation's Ministry page lists it as in force (2010-05-12), but OCR of the PDF heading contains apparent number/year ambiguity; visually inspect the original page/gazette before relying on the exact issuing decision number.

## 8. Findex, gender and HOTOSM

### Global Findex
The World Bank Microdata Library catalog identifies Yemen Global Findex 2021 `micro_yem.dta` (1,000 cases, 113 variables). Relevant catalog variables include `female`, `wgt`, `mobileowner`, `internetaccess`, `anydigpayment` and `merchantpay_dig`. The raw DTA file was not found in the repository and no weighted female/male estimates were calculated.

### Gender
`gender_yem.csv`: 3,657 rows, six columns, 208 distinct indicators, years 1960–2025. It contains literacy, education, labour and firm-ownership indicators, not direct sex-disaggregated digital-use measures. ITU 2025 gives Yemen internet use 18% (2022); Yemen female/male internet-use values are N/A. Regional 2024 rates (64% women, 75% men) are not Yemen estimates. MICS 2022–2023 reports household mobile-phone ownership 88.4% and computer ownership 5.2%; these are household-level indicators, not personal or sex-disaggregated internet-use estimates.

### Additional e-wallet empirical evidence
A full-text Yemen e-wallet acceptance study already in the repository was not present in the 64-row unified register or the 20-row supplemental inventory through 2026-12-22. It is now tracked as WYN-ADD-013. It reports a Sana'a-only cross-sectional sample of 159/200, 81.1% male and 18.9% female, and behavioral intention to adopt rather than actual wallet use. The paper is useful for contextual D/M synthesis but cannot support national prevalence or gender-gap estimates. Its quality appraisal records sampling, regression and construct-reporting concerns.

### HOTOSM
Official HDX pages for Yemen roads and buildings are identified. No raw roads/buildings archive was located in the targeted repository search or downloaded to the runtime; no local CRS, count, topology or coverage result is claimed. OSM/HOT coverage is volunteer-mapped and should not be treated as exhaustive or as a measured travel-time/cost dataset.

## 9. Quality appraisal

Preliminary appraisal v1.6 and supplemental appraisal files exist. One newly integrated empirical paper (WYN-ADD-013) has a design-specific JBI cross-sectional appraisal; its evidence is contextual and limited by Sana'a-only sampling, self-reported intention, unclear sampling frame and a regression-reporting inconsistency. The final eligible corpus has not been determined because screening and full-text retrieval are incomplete. Therefore no final corpus-wide G7 appraisal is claimed. Appraisal must remain design-specific and distinguish source quality from relevance.

## 10. Domains A-N

| Domain | Current evidence / new result | Remaining boundary |
|---|---|---|
| A Geography/places | COD-AB raw files and first GIS checks; admin1/admin2 topology and P-codes supported | Strict cross-format geometry review; HOTOSM/low-level place coverage |
| B Local commerce | Existing provider and market evidence | Current availability, actual prices/transactions not inferred from listings |
| C International trade/assisted purchasing | Legal and source inventories; customs Art. 53 text located | Current customs-law status conflict; no actual proxy-purchase transaction sample |
| D Payments/financial services | Law 40/2006 primary text; Findex catalog identified | Weighted Findex analysis and actual service-use outcomes |
| E Orders/delivery/shipping | Prior provider and logistics reports | No representative actual delivery cost/time records; HOTOSM not locally validated |
| F Education/resources | Existing institutional and academic evidence | Direct access/use outcome evidence remains limited |
| G Travel/tourism | Existing source inventory | Booking confirmation/payment/refund outcome evidence incomplete |
| H Digital services | Existing provider/service discovery | Service completion and user-level operational outcomes not measured |
| I Technology/devices | MICS household ICT ownership, gender dataset | Personal ownership/use by sex and current device affordability |
| J Professional services | Existing service-provider discovery | National completeness, licence currency and transaction verification |
| K Work/economic opportunities | Existing policy and institutional reports; women economic empowerment evidence | National representativeness and current individual digital-work outcomes |
| L Trust/governance/consumer protection | Law 46/2008 verified; executive regulation listed in force | Enforcement, complaint outcomes, current legal conflict resolution |
| M UX/digital inclusion | ITU total internet use; MICS household assets; no Yemen ITU sex split | Direct skills, accessibility and user-task outcome evidence |
| N Privacy/security/integration | Law 40/2006 electronic records/payment context; access-to-information sources | Current data-protection and local implementation audit incomplete |

## 11. Framework traceability

A complete final requirement-to-evidence matrix has not been generated. Current evidence supports statutory and contextual requirements only where each claim is mapped to a source passage. Product implementation is excluded as evidence that any proposed framework feature exists or works in the Yemeni market. A full matrix must be produced after the corpus and domains are closed.

## 12. G1-G14 status

See `research/waynah/analysis/research-completion-gate-v1.4.md`. Snapshot:
- G1 Pass.
- G2 Blocked; G3 Partial; G4 Partial; G5 Partial; G6 Partial; G7 Partial; G8 Partial; G9 Partial.
- G10 Partial; G11 Partial; G12 Blocked; G13 Blocked; G14 Partial.

## 13. MR-01, MR-11, MR-12, MR-17 and MR-20

- MR-01: corrected decision record created. Protocol v2.1 requires traceable literature review, reproducible domain searches, screening, extraction and quality appraisal but does not prescribe a named review design or PRISMA-ScR. Recommend Scoping Review with PRISMA-ScR reporting for the broad fourteen-domain mapping component; researcher approval required.
- MR-11/MR-12: legal claim mapping started; customs-law currentness and regulation scan remain unresolved.
- MR-17: fieldwork/ethics decision record created; recommend secondary-only for current manuscript if claims remain bounded; researcher/institution decision required.
- MR-20: framework traceability is not yet complete; no claim that proposed requirements are implemented.

## 14. Manuscript and references

Manuscript v0.7, quality audit v0.2 and reference audit v0.7 exist. This pass identified legal claim corrections and new evidence limits, but did not produce a final clean manuscript, complete 1:1 citation-reference reconciliation, DOI verification or journal-specific submission copy. G14 remains Partial.

## 15. Reproducibility package

Added canonical COD-AB validator, pinned requirements and workflow. First run JSON exists as a GitHub Actions artifact but is rejected for final acceptance. The strict JSON exists as GitHub Actions artifact 17607998026 (run 51201521636); it is not yet committed as a repository file. Findex analysis output, HOTOSM GIS output, final source exports and a complete reproduction package are still absent.

## 16. Decisions waiting for the researcher

- Approve the review design (MR-01).
- Decide secondary-only versus a separate fieldwork protocol (MR-17).
- Confirm whether any manuscript claim requires primary user-level operational evidence.
No participant contact, interviews, survey, testing or ethics approval was performed.

## 17. New files/data still required

No COD-AB or gender CSV re-upload is required. Potential external data inputs are:
- Global Findex `micro_yem.dta` and its codebook/questionnaire from the official catalog, for weighted analysis.
- HOTOSM roads/buildings current resources if the manuscript will make GIS coverage claims.
- Official consolidated customs law/amendments to resolve currentness.
- Official original image/gazette copy of the consumer-protection regulation only if its exact issuing decision metadata is cited.

## 18. Personal decisions and approvals

MR-01 and MR-17 are not decisions for the assistant to make. Institutional confirmation of whether secondary-only work needs ethics review remains outside this technical evidence audit.

## 19. Tasks not executed and reasons

- Full recursive 273-path inventory: completed against main and recorded in `analysis/REPOSITORY_FILE_INVENTORY_MAIN_2026-12-23.csv`; content review remains targeted (49 priority paths/items), not all 258 file bodies.
- Strict COD-AB rerun: completed successfully in run 51201521636; artifact reviewed. G9 remains Partial because adminlines uses row-order matching and two Arabic-name fields are null.
- Formal OpenAlex/Crossref raw API exports and full screening: not executed to completion.
- Findex weighted microdata calculations: raw DTA absent from repository/runtime.
- HOTOSM download and GIS validation: direct download attempt failed.
- Full legal currentness audit, final quality appraisal, A-N closure, framework matrix and final manuscript audit: dependencies remain incomplete.

## 20. Files created or modified on the feature branch

Created:
- `free-ecosystem/validate_codab_yem.py`
- `free-ecosystem/requirements-codab.txt`
- `.github/workflows/codab-validation.yml`
- `.github/workflows/codab-validation-r2.yml`
- `free-ecosystem/CODAB_VALIDATION_EXECUTION_STATUS.md` (created, then corrected after first run)
- `decisions/MR-01_REVIEW_DESIGN_DECISION.md`
- `decisions/MR-17_FIELDWORK_AND_ETHICS_DECISION.md`
- `analysis/codab-spatial-validation-addendum-v1.0.md`
- `analysis/gender-digital-indicator-audit-v1.0.md`
- `analysis/global-findex-data-retrieval-and-analysis-status-v1.0.md`
- `analysis/hotosm-yemen-data-retrieval-status-v1.0.md`
- `analysis/legal-claim-to-passage-matrix-v1.0.md`
- `analysis/research-completion-gate-v1.4.md`
- `analysis/waynah-execution-progress-2026-12-23.md`
- `analysis/WAYNAH_FINAL_REMAINING_TASKS_AND_EVIDENCE_REQUEST.md`
- `analysis/REPOSITORY_FILE_INVENTORY_MAIN_2026-12-23.csv`
- `analysis/REPOSITORY_INVENTORY_SUMMARY_MAIN_2026-12-23.md`
- `analysis/REPOSITORY_CONTENT_REVIEW_LOG_MAIN_2026-12-23.md`
- `analysis/fourteen-domain-evidence-coverage-and-gap-matrix-v2.9.md`
- `analysis/master-research-gap-register-v1.1.md`
- `analysis/source-claim-verification-log-v1.5.md`
- `free-ecosystem/unified-evidence-register-v1.2.csv`
- `search/source-retrieval-round-35-2026-12-23.md`
- `search/openalex-crossref-script-audit-v1.0.md`
- `analysis/source-quality-appraisal-addendum-v1.0.md`
- `free-ecosystem/supplemental-open-evidence-inventory-2026-12-23-delta-v1.0.csv`

Updated:
- `free-ecosystem/CODAB_VALIDATION_EXECUTION_STATUS.md` to reject the first false-positive PASS and state strict rerun status.

No original evidence, protocol or manuscript file was overwritten. No main-branch commit or merge was made.

## 21. GitHub branch, PR and commits

- Branch: https://github.com/mghalaosimi-web/mghal-research/tree/feat/waynah-research-final-evidence-closure
- Draft PR: https://github.com/mghalaosimi-web/mghal-research/pull/1
- First validation workflow: https://github.com/mghalaosimi-web/mghal-research/actions/runs/51199080586
- First validation artifact (rejected false-positive PASS): https://github.com/mghalaosimi-web/mghal-research/actions/runs/51199080586/artifacts/17606708355
- Strict validation run: https://github.com/mghalaosimi-web/mghal-research/actions/runs/51201521636
- Strict validation artifact: https://github.com/mghalaosimi-web/mghal-research/actions/runs/51201521636/artifacts/17607998026
- The PR is draft and unmerged. The strict rerun is verified at run 51201521636; artifact 17607998026. The result passed implemented checks, but G9 remains Partial due documented line-record identity and source attribute limitations.

## 22. Final readiness decision

**Not ready for journal submission.** This is not because the entire evidence base is absent. A meaningful amount of evidence is already present, and COD-AB integrity plus several legal and digital-inclusion findings have been verified. Submission remains blocked by the unapproved review design, incomplete formal search/deduplication/screening/full-text appraisal, unverified strict G9 parity result, Findex weighted analysis, unresolved customs-law status, incomplete domain/framework synthesis and final manuscript/reference audit.

The next executable order is: obtain researcher MR-01 decision; complete strict COD-AB rerun; complete formal open search exports and screening; finish legal reconciliation; retrieve/compute Findex and HOTOSM if retained in scope; finalize quality appraisal and A-N synthesis; then perform G14 and submission checks.


## Post-merge correction — 2026-12-23

The PR and merge state in earlier sections was a pre-merge snapshot. PR #1 has since been squash-merged into `main` at `1c5315e3fe4d5544953419ce388f5b2633fdb626`. The protocol v2.1 blob remains unchanged. Post-merge strict COD-AB run 51204620201 was started on that merge commit and is still being checked; do not claim post-merge validation complete until its generated JSON artifact is reviewed. The latest pre-merge strict run 51203924224 passed implemented checks and its JSON was reviewed. G9 remains Partial due row-order-only adminlines matching and two null Arabic-name fields.
