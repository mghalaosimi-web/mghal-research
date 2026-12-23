# WAYNAH — Master Research Gap Register v1.0

**Date:** 2026-12-21  
**Research ID:** MGHAL-RESEARCH-002  
**Governing protocol:** [Comprehensive Research Plan v2.1](../protocol/comprehensive-research-plan-v2.1.md)  
**Baseline closure decision:** [Research Completion Gate v1.2](research-completion-gate-v1.2.md)  
**Evidence matrix:** [Fourteen-Domain Matrix v2.7](fourteen-domain-evidence-coverage-and-gap-matrix-v2.7.md)  
**Manuscript audit:** [Manuscript Quality Audit v0.2](../manuscript/manuscript-quality-audit-v0.2.md)

## 1. Purpose and authority

This is the single operational register for unresolved research work. It converts existing audit findings into individually traceable tasks with priorities, dependencies, acceptance criteria and closure evidence.

It does not replace the governing protocol, source records, completion gate, evidence matrix or manuscript audit. If this register conflicts with the protocol, the protocol governs. Existing evidence is not upgraded merely because a task is listed here.

**Research–product separation:** this register concerns the independent academic study. WAYNAH software implementation, release status, product tests or product plans are not research evidence and must not be used to close any item.

**No-cost constraint:** use public, institutional, open-access and otherwise already-authorized sources. Do not purchase subscriptions, paywalls, datasets or services. If a source is inaccessible without payment, record the limitation and use a transparent alternative; do not imply that paid access occurred.

## 2. Status vocabulary

- **Open:** work is required and no adequate completion evidence is recorded.
- **In progress:** work has started, but the acceptance criteria are not met.
- **Blocked:** a dependency or access limitation prevents completion.
- **Conditional:** required only if the corresponding design choice is retained (for example, participant fieldwork or systematic-review reporting).
- **Closed:** acceptance criteria are met and the evidence file, data or reproducible output is linked. A written claim alone is insufficient.

Priority: **P0** = critical validity/release blocker; **P1** = high priority; **P2** = important completion work; **P3** = editorial/presentation work.

No item is closed by this initial register. The status below reflects the repository evidence available on 2026-12-21.

## 3. Master work register

| ID | Priority | Work package | Initial status | Dependency | Required closure evidence |
|---|---|---|---|---|---|
| MR-01 | P0 | Freeze final review design and reporting standard | In progress | Protocol v2.1 | Signed decision record specifying narrative/scoping/systematic or mixed evidence review, rationale, reporting standard and implications |
| MR-02 | P0 | Complete reproducible bilingual search strategy | In progress | MR-01 | Database-by-database queries, Arabic/English variants, dates, fields, filters, limits and search log |
| MR-03 | P0 | Obtain/export accessible academic search records | Blocked / alternative required | MR-02 | Original machine-readable exports from accessible sources; source, date and query metadata preserved |
| MR-04 | P0 | Decide treatment of inaccessible subscription databases | Open | MR-01 | Explicit no-cost decision: institutional exports only if already authorized, otherwise documented open-database alternative and limitations |
| MR-05 | P0 | Merge and deduplicate the full candidate corpus | Not started at full-corpus level | MR-03 | Immutable raw exports, normalized master library, duplicate clusters, adjudication log and reproducible counts |
| MR-06 | P0 | Complete title/abstract screening | Partial pilot only | MR-05 | Record-level decisions, eligibility criteria, exclusion reasons and reviewer/adjudication trail |
| MR-07 | P0 | Complete full-text screening | Partial | MR-06 | Full-text decision table, retrieval status and reason for each exclusion |
| MR-08 | P1 | Resolve publication families and shared samples | In progress | MR-05–07 | Relationship table identifying overlapping datasets, companion papers, aliases and independent samples |
| MR-09 | P1 | Retrieve and assess priority full texts | Partial | MR-07 | Full text or documented retrieval attempts, extraction and reasoned inclusion/exclusion decision |
| MR-10 | P1 | Complete design-appropriate quality appraisal | Partial | MR-07 | Appraisal of every included source using design-appropriate criteria; limitations carried into synthesis |
| MR-11 | P0 | Complete claim-to-source verification | Partial | MR-09, MR-10 | Claim ledger with exact source location, date, geography, unit, denominator, definition, evidence class and permitted inference |
| MR-12 | P0 | Resolve legal currency and jurisdiction | Partial | MR-11 | Current primary legal text/amendments/implementing decisions or explicit bounded historical/legal description |
| MR-13 | P0 | Resolve official COD-AB raw geometry access | Blocked | External source access | Original archive bytes, source URL, retrieval date, checksum and licence/provenance |
| MR-14 | P0 | Perform GIS validation if official geometry is obtained | Blocked | MR-13 | Reproducible CRS, geometry validity, topology, P-code, hierarchy and attribute checks with software/version and outputs |
| MR-15 | P1 | Approve bounded spatial scope if geometry remains inaccessible | Open / alternative path | MR-13 outcome | Protocol decision limiting claims to verified metadata/secondary structural evidence; no claim of official geometry validation |
| MR-16 | P1 | Strengthen evidence across domains A–N | Partial | MR-09–12 | Updated domain matrix with evidence class, geography, date, quality, limitations and unresolved questions for every domain |
| MR-17 | P1 | Decide whether participant fieldwork is necessary | Conditional | MR-01, MR-16 | Written justification for no fieldwork or approved fieldwork protocol and ethics pathway |
| MR-18 | P0 if fieldwork chosen | Ethics, consent, safety and data protection | Not started / conditional | MR-17 | Required institutional ethics determination/approval, consent materials, sampling plan, risk protocol and secure data plan |
| MR-19 | P1 | Finalize operational definitions and measurement map | Partial | MR-01, MR-11 | Construct dictionary mapping each term to definition, source/standard, observable indicator and limitations |
| MR-20 | P1 | Complete framework derivation | Preliminary | MR-16, MR-19 | Traceability matrix: evidence → problem → stakeholder need → requirement → proposed component → evaluation criterion |
| MR-21 | P1 | Define evaluation strategy for proposed framework | Preliminary | MR-20 | Explicit theoretical/analytical evaluation criteria; any empirical validation clearly conditional and not claimed as done |
| MR-22 | P0 if systematic review retained | Produce PRISMA flow and counts | Not started | MR-03, MR-05–07 | Counts calculated only from actual exports, deduplication and screening logs; flow diagram and checklist |
| MR-23 | P0 | Reconcile all in-text citations and bibliography | Incomplete | MR-09, MR-11 | One-to-one citation/reference audit; complete author/title/year/venue/pages/DOI/URL and source verification |
| MR-24 | P1 | Complete all fourteen academic elements | Partial | MR-01, MR-16, MR-19–23 | Updated element-by-element audit showing final text and evidence for all fourteen elements |
| MR-25 | P2 | Independent academic language and structure review | Not started | MR-24 | Documented review log and resolved corrections |
| MR-26 | P2 | Journal targeting and formatting | Not started | MR-23–25 | Journal scope/author-guideline match, formatted manuscript and required declarations |
| MR-27 | P2 | Reproducibility and supplementary package | Incomplete | MR-02–11, MR-14 if applicable | Search strategies, extraction schema, screening decisions, appraisal, data dictionary, analysis files and readme |
| MR-28 | P2 | Final release audit | Not started | All applicable P0/P1 | Signed final checklist, versioned manuscript, reference audit, ethics statement and explicit limitations |

## 4. Fourteen-domain gap register

These are evidence requirements, not assumptions that every proposed service or problem exists at national scale. For each domain, document what is supported, where, when, by which source and with what limitations.

| Domain | Priority | Unresolved evidence requirements | Minimum acceptable closure output |
|---|---|---|---|
| A — Geography, places, addresses | P0 | Official raw boundaries; CRS; topology; P-codes; lower-level gazetteer; address/place ground truth | GIS validation report or a formally bounded non-GIS scope decision |
| B — Local commerce and markets | P1 | Representative merchant/consumer evidence; transactions; price/stock accuracy; returns; complaints | Evidence synthesis separating intention, reported behaviour and observed transaction outcomes |
| C — International trade and assisted purchasing | P1 | Current customs rules/fees; household parcel journeys; clearance outcomes; assisted-purchase models | Current source-bounded process map and explicit gaps in parcel-level evidence |
| D — Payments and financial services | P1 | Provider/agent geography; active-use definitions; failures; refunds; disputes; settlement; acceptance/interoperability | Comparable evidence table preserving provider, jurisdiction, currency, period and denominator |
| E — Orders, delivery and shipping | P1 | Independently measured delivery times; route coverage; on-time rates; loss; returns; COD settlement | Performance evidence separated from provider-advertised terms, port traffic and humanitarian freight |
| F — Education and academic resources | P1 | Comparable enrolment/attendance; school/TVET/adult learning; household digital access; offline access; learning outcomes | Education evidence map with age, year, geography and indicator definitions; no inference from programme reach to digital learning |
| G — Travel, tourism and accommodation | P2 | Current verified accommodation registry; occupancy; bookings; transport/service outcomes | Current official/provider source inventory and a clear statement where statistical series are unavailable |
| H — Digital services and virtual products | P1 | Billing success; renewals; refunds; payouts; availability and continuity in Yemen | Country-specific service eligibility and transaction evidence; provider claims labelled separately |
| I — Technology, devices and electronics | P2 | Product authenticity; market prevalence; repair quality; warranties; spare parts; remedies | Evidence synthesis distinguishing legal obligations, reported issues and measured fulfilment |
| J — Professional and local services | P2 | Directory completeness; licence freshness; practitioner counts; geographic coverage; service outcomes | Verifiable registry/source assessment; service-page descriptions not treated as completed transactions |
| K — Work and economic opportunities | P2 | Earnings; paid-work continuity; contracts; payout success; regional labour outcomes | Evidence map distinguishing job postings, participation, earnings and sustained employment |
| L — Trust, governance and consumer protection | P1 | Complaint volumes; acknowledgement/processing/resolution; remedies; appeals; enforcement; jurisdiction | Legal/administrative evidence table plus outcome-data gap statement |
| M — UX and digital inclusion | P1 | Offline/non-user testing; low-bandwidth task completion; accessibility; representative usability | Research evidence and/or explicitly proposed evaluation protocol; no unperformed usability claims |
| N — Privacy, security and integration | P1 | Local controls; retention; breach response; interoperability; compliance audits | Standards/legal mapping and implementation-evidence distinction |

## 5. Fourteen academic elements — closure checklist

| # | Element | Required action | Acceptance evidence |
|---:|---|---|---|
| 1 | Title | Finalize after design/scope decision; avoid implying implementation or impact evaluation | Title aligned to actual research design |
| 2 | Introduction | Strengthen verified citation density and distinguish national from localized evidence | Claim-checked introduction |
| 3 | Research problem | Tie every material problem assertion to a source and bounded inference | Problem-to-evidence matrix |
| 4 | Hypotheses and questions | Decide whether testable hypotheses are appropriate; define constructs or retain research questions | Design-consistent question/hypothesis table |
| 5 | Significance | Tie each contribution to a demonstrated gap | Contribution-to-gap mapping |
| 6 | Objectives | Map each objective to method, source and output | Objective-method-output matrix |
| 7 | Methodology | Name review/design type; report actual search, screening, appraisal and synthesis methods | Reproducible methods section |
| 8 | Research tools | List only tools actually used, versions and settings; do not invent instruments | Tool and version inventory |
| 9 | Population and sample | Define source population and final corpus; keep participant sample separate if fieldwork is added | Eligibility, corpus and sample accounting |
| 10 | Scope and boundaries | Freeze geographic, temporal, conceptual and source boundaries | Explicit scope statement |
| 11 | Previous studies | Complete relevant prior-study retrieval, comparison and quality appraisal | Verified prior-study synthesis |
| 12 | Operational definitions | Map constructs to sourced definitions and observable indicators | Operational-definition dictionary |
| 13 | Research structure | Finalize article order and remove internal version notes from submission body | Submission structure audit |
| 14 | References | Verify metadata and every in-text citation | Citation/reference reconciliation report |

## 6. Priority execution sequence

1. **Design decision:** resolve MR-01 and MR-04 before claiming a systematic/scoping review or starting PRISMA accounting.
2. **Evidence corpus:** execute MR-02–08, preserving raw exports and every screening decision.
3. **Source verification:** complete MR-09–12, including legal currency and source scope.
4. **Spatial path:** pursue MR-13–15. If raw geometry remains inaccessible, formally narrow spatial claims rather than substituting unvalidated secondary points.
5. **Domain synthesis:** complete MR-16 and the A–N evidence requirements.
6. **Fieldwork decision:** resolve MR-17; activate MR-18 only if participant research is chosen.
7. **Framework:** complete MR-19–21 using traceable evidence-to-requirement links.
8. **Manuscript:** complete MR-22 where applicable, then MR-23–27.
9. **Release:** close MR-28 only after all applicable critical items are evidenced.

## 7. Rules for updating this register

For every task update:
- Keep the ID stable.
- Change status only when evidence changes.
- Add an evidence link, source identifier or repository path.
- Record date, responsible workstream and concise decision note.
- Preserve failed retrieval attempts and reasons; do not silently delete blockers.
- Do not count the same study/sample twice.
- Do not convert a provider claim, legal permission, index score or secondary dataset into an observed outcome.
- Do not mark a domain closed merely because it has a paragraph in the manuscript.
- Do not report PRISMA counts until the complete underlying workflow supports them.

## 8. Initial release decision

**Overall status: OPEN — NOT READY FOR SUBMISSION.**

The highest-impact blockers are the reproducible search/corpus, complete screening, claim/reference verification, official spatial-data validation or formal scope limitation, domain-level evidence closure, and manuscript audit. This register is an operational control document; it does not itself complete any of those tasks.


---

## Addendum v1.1 — Execution reconciliation 2026-12-23

### Confirmed evidence corrections
1. COD-AB is not missing: all four raw assets are present and their SHA-256/byte sizes match the Manifest.
2. The first GIS execution verified ZIP CRC, counts, CRS, polygon validity, P-codes, parent-child links and admin0 polygon coverage; however its overall PASS is rejected because cross-format geometry mismatches were not included in the failure logic.
3. A stricter validator exists on the feature branch; its rerun JSON is not yet verified. G9 remains Partial.
4. The gender CSV is present and contains 3,657 rows / 208 indicators, but no direct sex-disaggregated internet/digital-service indicators.
5. A full-text Yemen e-wallet acceptance article already in the repository was not integrated into the 64-row register. It is now assigned WYN-ADD-013 and a design-specific appraisal; it measures intention, not actual use.
6. The two closure-report TXT files have identical content and Git blob SHA; they are one report duplicated, not independent evidence.

### New or clarified gaps
- G2/G12: the protocol v2.1 does not name a review design or PRISMA-ScR; MR-01 researcher decision remains required. OpenAlex/Crossref scripts require changes and no full API exports were generated.
- G3-G5: 64-row register includes 44 primary + 20 supplemental; duplicate flags are not full adjudication; 41 Aleryani items remain backward-citation leads, not eligible studies.
- G8: Consumer Protection Law 46/2008 and Electronic Payments Law 40/2006 primary passages verified; Customs Law 14/1990 currentness conflict remains.
- G10/G11: domains A/C/D/E/I/L/M/N updated in matrix v2.9 addendum; no full A-N closure.
- G13: MR-17 decision remains with researcher; no fieldwork or ethics approval.
- G14: manuscript/reference 1:1 audit and clean output not completed.

### Priority status
P0: strict COD-AB rerun; MR-01 decision; formal database search/exports and complete deduplication/screening; legal customs-currentness resolution.  
P1: Findex weighted analysis; HOTOSM download/validation if used; final-corpus appraisal; MR-17 decision.  
P2: full A-N synthesis and framework traceability.  
P3: final manuscript, citation-reference reconciliation, journal fit and reproduction package.


## Addendum v1.2 — Research progress reconciliation (2026-12-23)

This update records actual research work after the initial 2026-12-21 register. It does not mark any P0/P1 task Closed.

| ID | Updated status | Evidence / remaining acceptance criteria |
|---|---|---|
| MR-01 | Recommendation prepared; Pending researcher | Recommendation memo supports Scoping Review/PRISMA-ScR for literature mapping with separate evidence streams. Researcher decision/signature still required. |
| MR-02 | Partial | Existing bilingual A–N query asset used for targeted discovery rounds 36/39; source-specific reproducible formal queries and execution logs remain incomplete. |
| MR-03 | Blocked/partial alternatives | 13 new candidates plus four spatial candidates identified; direct OpenAlex/Crossref API exports not retrieved; one OpenAlex record (W3092671884) found via public index; Semantic Scholar/DOAJ exports outstanding. |
| MR-05 | Partial | Eight DOI/title overlaps recorded in Round 36; R39-001/R39-002 and Garber research lineage flagged for publication-family review; full-corpus pairwise deduplication not complete. |
| MR-06 | Partial | Candidate sets staged with no final Include/Exclude decisions; no screening totals. |
| MR-07 | Partial | Seven Round 36 full texts and three Round 39 full texts retrieved; remaining candidate full texts unresolved. Existing WYN-ADD-001 tourism full text updated in place. |
| MR-08 | Partial | Known duplicate/companion relations identified; R39-001/R39-002 same authors/geography and Garber 2020/2025/2026 lineage need data-overlap comparison. |
| MR-09 | Partial | Full-text extractions saved in Round 37 and Round 39; source retrieval still incomplete across the corpus. |
| MR-10 | Partial | Preliminary design-aware appraisal notes recorded; no standardized risk-of-bias/quality appraisal of the final eligible corpus. |
| MR-11 | Partial | Claim verification addendum v1.6 records bounded claims for new spatial, payment, customs, cybersecurity, legal and tourism sources; complete manuscript claim ledger still incomplete. |
| MR-12 | Partial | New doctrinal papers added, but primary-law currentness/amendment verification remains open; no current legal status inferred from secondary articles. |
| MR-16 | Partial | Matrix addendum v2.10 updates A/B/C/D/G/L/M/N; E/F/H/I/J/K remain with prior gaps. No A–N closure. |
| MR-17 | Recommendation prepared; Pending researcher/institution | Secondary-only current manuscript recommended; no participants contacted and no fieldwork performed. Formal institutional determination remains. |
| MR-20 | Recommendation prepared; Pending researcher | Scope A documentary traceability recommended; optional Scope B desk-based conceptual review. No empirical validation authorized or claimed. |
| MR-23 | Partial | WYN-ADD-001/WYN-UN-045 citation and full-text metadata updated; R36-005 DOI/authors normalized; final 1:1 citation/reference audit remains incomplete. |
| MR-27 | Partial | New extraction, continuity, gate and matrix files saved; complete reproducibility package remains incomplete. |

### Research-stage boundary
- Protocol v2.1 unchanged.
- No participant activity, interviews, surveys or contact.
- No COD-AB rerun; no product implementation or software engineering work.
- No final PRISMA counts, final eligibility decisions or gate completion claims.
