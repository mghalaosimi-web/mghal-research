# WAYNAH — Independent Methodology and Consistency Audit v1.0

**Audit date:** 2026-12-22  
**Repository scope:** `mghalaosimi-web/mghal-research/research/waynah/` only  
**Audit type:** Independent repository-document review, count reconciliation, bounded primary-source spot-check, methodology and manuscript-structure audit.  
**Governing protocol:** `protocol/comprehensive-research-plan-v2.1.md` (read; not modified).  
**Decision:** **OPEN — NOT READY FOR SUBMISSION.**

## 1. Executive decision

The repository contains a substantial body of research planning, public-source retrieval, extraction, preliminary appraisal, claim verification, screening-pilot and manuscript work. It does not yet contain the complete reproducible corpus or execution evidence required to call the study a completed systematic/scoping review, a field study, a validated GIS study, or a fully evaluated design-science project.

This audit is independent at the document and consistency level. It does not claim to have re-opened every linked PDF, re-run every search, or independently validated every source row. Public primary-source spot checks were performed for selected headline indicators (Section 5). All unverified claims remain bounded.

## 2. Repository documents inspected

The audit read the governing protocol and these current work products:
- `analysis/research-completion-gate-v1.2.md`
- `analysis/fourteen-domain-evidence-coverage-and-gap-matrix-v2.7.md`
- `analysis/preliminary-methodological-quality-appraisal-v1.6.md`
- `analysis/source-claim-verification-log-v1.3.md`
- `screening/pilot-eligibility-and-deduplication-log-v0.6.md`
- `search/database-execution-status-log-v0.4.md`
- `manuscript/manuscript-quality-audit-v0.2.md`
- `manuscript/reference-audit-v0.7.md`
- `analysis/master-research-gap-register-v1.0.md`
- `free-ecosystem/free-research-master-index-v1.1.md`
- `free-ecosystem/free-research-transition-report-v1.1.md`
- `free-ecosystem/free-fulltext-source-inventory-v1.0.csv`
- `free-ecosystem/free-search-execution-log-v1.0.csv`
- `free-ecosystem/free-evidence-coverage-matrix-v1.0.md`
- `free-ecosystem/aleryani-41-crosswalk-reconstruction-v1.0.csv`
- `free-ecosystem/free-ecosystem-audit-v1.0.md`
- `free-ecosystem/free-ecosystem-reconciliation-v1.1.md`
- `screening/yemen-egov-2020-review-41-records-crosswalk-v0.1.md`
- `README.md`

The v2.1 plan path is `protocol/comprehensive-research-plan-v2.1.md`; it was read successfully and left unchanged.

## 3. Count and status reconciliation

| Repository artifact | Directly observed count/status | What the count means — and does not mean |
|---|---:|---|
| Free-source inventory | 40 data rows | Heterogeneous records, not 40 verified peer-reviewed articles or 40 proven legal full texts |
| Search execution log | 26 rows | Logged search actions, not 26 exhaustive database searches or 26 reproducible exports |
| Paywalled/unavailable register | 12 rows | Mixed classifications (paywalled, metadata-only, unavailable, mixed-access and excluded); not 12 uniformly paywalled papers |
| Aleryani (2020) review tables | 41 backward-citation leads | Historical leads, not current-study inclusions or independent samples |
| New Aleryani reconstruction | 41 transcribed rows | Transcription only; canonical metadata, full text, eligibility and sample independence remain unresolved |
| Historical Aleryani audit | 1 parent + 6 candidates + 35 placeholders | Must not be represented as completed audit |
| Candidate register pilot | 39 candidate rows | Narrow register-integrity check only; not the full search corpus |
| Pilot dispositions | Six named Round 29 records plus other bounded entries | Source-level pilot, not full title/abstract/full-text screening |
| Domains | A–N (14) | All domains are mapped; mapping does not mean evidence closure |
| Academic elements | 14 | All are specified in protocol; manuscript status varies by element |

The v1.1 index and transition report correctly distinguish row counts from verified evidence. The v1.0 figures 35 sources and 18 searches are historical snapshot values and should remain preserved as history, not reused as current counts. The v1.0 domain matrix remains a historical artifact and must not be described as recalculated simply because the index was corrected.

## 4. Methodology and reproducibility findings

### 4.1 Review type and search
The protocol leaves the exact systematic-versus-scoping review decision conditional on the question and evidence landscape. That is appropriate as a planning decision, but the final manuscript must select and justify one design before presenting review-flow results.

The execution-status log explicitly says Scopus, Web of Science, IEEE Xplore and ACM Digital Library formal exports are not documented. ScienceDirect, SpringerLink, Google Scholar, Crossref, Semantic Scholar and repositories are described as targeted retrieval or public-web discovery, not complete database-wide searches. OpenAlex bulk export is not documented as complete. Therefore:
- do not say those databases were systematically searched;
- do not report a comprehensive database corpus;
- preserve exact query, date/time/timezone, fields, filters, displayed results, exported rows, raw export and hash for every future formal run;
- ensure Arabic and English query coverage is actually executed, not merely present in a query JSON file.

### 4.2 Deduplication and screening
The 39-row check is limited to unique IDs and normalized exact titles in one candidate-register section. It does not resolve DOI variants across the corpus, translations, preprint/published pairs, companion papers or shared samples. The pilot log flags Murshed (2023) and Murshed & Ugurlu (2023) as a likely shared-sample family (both n=395 and overlapping fieldwork periods); retain a dependency flag until the underlying methods establish independence.

The 41 Aleryani leads are backward-citation leads and must undergo separate identity matching, relevance screening and sample-family checks. Do not add all 41 to an inclusion count.

No complete title/abstract and full-text screening record exists in the inspected evidence. The screening pilot itself explicitly disclaims completed corpus screening and PRISMA readiness.

### 4.3 Quality appraisal and synthesis
Appraisal v1.6 is preliminary and source-specific. It appropriately distinguishes official pages, legal texts, provider claims, historical carrier guidance, advocacy leads and peer-reviewed studies. It is not a final risk-of-bias assessment of a frozen included corpus. Before final synthesis, choose design-appropriate appraisal tools and report judgments at the study/source level, including reasons and reviewer process.

The manuscript must not pool unlike evidence types as if they were comparable measurements. Separate empirical studies, administrative statistics, official indices, legal provisions, programme outputs, provider claims, advocacy signals and proposed requirements.

### 4.4 PRISMA
The completion gate records PRISMA accounting as not started because original exports and the full screening workflow are incomplete. No PRISMA flow diagram or numerical flow should be created from the 40/26/41 repository counts. PRISMA may be used only if the final review design and actual record-level workflow support it.

### 4.5 Fieldwork
The completion gate states no WAYNAH interviews or surveys have been conducted. The protocol's questionnaire/interview instruments and sampling descriptions are plans, not executed fieldwork. No participant count, response rate, perception finding or national prevalence may be reported. If fieldwork is later selected, establish ethics review, consent, sampling frame, instrument validation, secure data handling and analysis before collection.

### 4.6 GIS and spatial evidence
The completion gate records COD-AB raw-resource retrieval attempts through Round 33, with DNS name-resolution failure and no raw bytes/checksum. No authoritative raw geometry, CRS, topology, P-code or boundary validation is evidenced. The Open Admin Data secondary JSON structural checks (22 governorates and 335 districts) are not polygon validation and do not substitute for official COD-AB. No GIS accessibility, routing or spatial-statistical analysis should be claimed unless the input data, code, parameters, outputs and validation are retained. If raw official data remain inaccessible, narrow spatial claims explicitly.

### 4.7 Design-science and evaluation
The protocol proposes Design Science Research and multi-criteria evaluation, but the inspected completion and manuscript gates do not establish a completed artifact evaluation with participants, expert panel, usability tests or measured outcomes. Keep architecture, workflows, requirements and evaluation criteria labelled as proposed design outputs until an evaluation protocol is executed and results are documented.

## 5. Primary-source spot checks of headline numerical claims

The following checks were made against public primary or originating sources on 2026-12-22. They are spot checks, not a full audit of all 40 inventory records.

| Claim | Primary-source result | Required manuscript treatment |
|---|---|---|
| UN DESA Yemen EGDI 2024 | Score **0.2317**, rank **185 of 194** on current UN DESA country page | Correct any 0.2318 value; state year and edition. Rank denominator is 194 on the currently surfaced page. |
| UN DESA Yemen EGDI 2026 | Current country page displays **0.2473**, rank **185 of 194** | As of 2026-12-22 this is a newer edition than 2024; do not call 2024 the latest index. Keep editions separate. |
| UN DESA 2024 component values | Technical appendix table: EGDI 0.2317; OSI 0.1377; TII 0.2905; HCI 0.2670; EPI 0.1507 | Correct TII 0.2904 to 0.2905. Identify EPI separately from EGDI. |
| DataReportal Digital 2027 Yemen | 7.65m internet users at end-2026 (17.7%); 25.1m cellular connections late-2026; 8.95m social-media user identities in Oct 2026 | Keep measurement dates and publication edition explicit. Cellular connections and social identities are not unique persons; DataReportal warns revisions may affect comparability. |
| World Bank Yemen Financial Sector Diagnostics | Account ownership: 3.7% (2011), 6.4% (2014); a 2022 study estimated about 8.8% with any account type, including e-wallet/digital account | Do not present as a single continuous comparable time series; preserve definitions, source year and denominator. |

Primary-source URLs:
- UN DESA Yemen 2024: https://ekap.desa.un.org/DataCenter/Country/YEM?year=2024
- UN DESA Yemen 2026: https://ekap.desa.un.org/DataCenter/Country/YEM?year=2026
- UN DESA 2024 technical appendix: https://desapublications.un.org/sites/default/files/publications/2024-10/Technical%20Appendix%20%28Web%20version%29%2030102024.pdf
- DataReportal Digital 2027 Yemen: https://datareportal.com/reports/digital-2027-yemen
- World Bank P177631: https://documents1.worldbank.org/curated/en/099102324070011985/pdf/P177631-d18a7ee4-3fcf-4393-9665-77f98b3e43a7.pdf

## 6. Fourteen-domain review (A–N)

All fourteen domains appear in the governing plan and the current matrix. The matrix v2.7 itself reports significant remaining gaps in every domain. The following is the audit disposition, not a claim that every source in each domain was independently re-opened.

| Domain | What the repository currently supports | Critical acceptance evidence still required |
|---|---|---|
| A — Geography, places and addressing | Official ADM1/ADM2 metadata trail; secondary JSON structural checks | Official raw geometry, checksum, CRS/topology/P-code checks, lower-level place/address ground truth |
| B — Local commerce | Contextual and consumer-intention/case evidence | Representative merchant/consumer and transaction data; price/stock accuracy, returns and complaint outcomes |
| C — International trade and assisted purchasing | Institutional trade context and bounded port/customs documents | Current jurisdiction-specific rules/fees and household parcel/clearance journeys with outcomes |
| D — Payments and finance | Localized survey and administrative snapshots | Provider/agent coverage, active-vs-registered definitions, transaction failures, refunds, disputes and settlement |
| E — Orders, delivery and shipping | Provider descriptions and contextual logistics evidence | Independently sampled route/time/on-time/loss/return/COD outcome data |
| F — Education and learning | Institutional reports and higher-education studies | Comparable attendance/enrolment, household digital access, rural/offline access and learning outcomes |
| G — Travel, tourism and accommodation | Historical/incomplete official statistics and contextual leads | Current accommodation registry, occupancy, booking/service outcomes; search evidence before asserting a literature gap |
| H — Digital services and virtual products | Provider availability/context leads | Yemen-specific billing success, renewals, refunds, payouts and continuity |
| I — Technology and electronics | Issue signals, guidance and limited context | Product testing, prevalence, warranty fulfilment, repair quality and spare-parts evidence |
| J — Professional/local services | Category-specific and licensing leads | Verified registry completeness, licence freshness, geographic coverage and service outcomes |
| K — Work and economic opportunities | Contextual and sector evidence | Earnings, paid-work continuity, contracts, payout success and regional labour outcomes |
| L — Trust, governance and consumer protection | Legal/context evidence and announced complaint channels | Complaint-level processing, remedy, appeals, enforcement and jurisdiction data |
| M — UX and digital inclusion | Construct-level evidence and online-coverage caveats | Representative offline/non-user, low-bandwidth, accessibility and task-completion evaluation |
| N — Privacy, security and integration | Standards/legal context and limited local implementation leads | Local control, retention, breach response, interoperability and compliance audit evidence |

**Domain G ruling:** The old matrix's G=0 is a classification count in a specific inventory snapshot, not proof of no tourism literature in Yemen. Accept only a bounded statement about what the documented search found, with date, queries, platforms, source types and screening decisions.

## 7. Fourteen academic elements

| # | Element | Audit status | Required closure evidence |
|---:|---|---|---|
| 1 Title | Present provisionally | Final title must match actual design and must not imply implemented/evaluated product |
| 2 Introduction | Drafted | Claim-level citations and national/local scope boundaries |
| 3 Research problem | Drafted | Problem-to-evidence traceability and bounded inferences |
| 4 Hypotheses/questions | Partial | Decide testable hypotheses versus review/design questions; define constructs and measures |
| 5 Significance | Drafted | Contribution-to-gap mapping |
| 6 Objectives | Drafted | Objective–method–source–output mapping |
| 7 Methodology | Partial | Final review type, actual search protocol, exports, eligibility, screening, appraisal and synthesis |
| 8 Research tools | Incomplete | Actual tools, versions and settings; do not invent unadministered survey/interview tools |
| 9 Population/sample | Incomplete | Source-population definition and final corpus accounting; field sample separate if applicable |
| 10 Scope/boundaries | Present, needs final alignment | Frozen temporal/geographic/conceptual/source limits; Yemen institutional fragmentation |
| 11 Previous studies | Partial | Full-text verification and comparative synthesis; distinguish review, article, report, dataset and thesis |
| 12 Operational definitions | Drafted | Source-backed definitions mapped to observable indicators and measurement rules |
| 13 Research structure | Present | Final article structure and removal of editorial/version notes |
| 14 References | Incomplete | Every in-text citation matched to verified full metadata and accessible source |

This is consistent with manuscript-quality-audit v0.2. That document reviews structure and evidence status, not peer review, plagiarism, statistical validation or acceptance.

## 8. Ranked defect register

| Priority | ID | Defect / risk | Acceptance evidence |
|---|---|---|---|
| P0 | AUD-M01 | Formal academic database exports absent | Original Scopus/WoS/IEEE/ACM exports with exact run metadata, or documented scope decision excluding them |
| P0 | AUD-M02 | No complete corpus-level deduplication and screening | Raw records, duplicate clusters/adjudications, title/abstract and full-text decisions with reasons |
| P0 | AUD-M03 | PRISMA accounting unsupported | Only create flow counts from the complete real search/export/screening ledger |
| P0 | AUD-M04 | Bibliographic identity/full-text/legal basis incomplete across 40 inventory rows and 41 historical leads | Record-by-record canonical publisher/repository match, full-text file/page check, licence/legal basis and claim passage |
| P0 | AUD-M05 | No official raw COD-AB geometry or GIS validation | Downloaded official raw archive, SHA-256, CRS, geometry/topology and code-based validation; otherwise formally bound spatial claims |
| P0 | AUD-M06 | No WAYNAH fieldwork or validated participant sample | Ethics decision/approval as applicable, instruments, sampling frame, consent, raw anonymized data and analysis; or explicitly retain document-only design |
| P0 | AUD-M07 | Manuscript sample/corpus and methods not final | Design-consistent corpus accounting and complete method narrative |
| P1 | AUD-M08 | Quality appraisal is preliminary, not a final included-corpus assessment | Appraisal tool matched to each design, complete record-level judgments and reasons |
| P1 | AUD-M09 | Fourteen-domain coverage remains uneven and outcome evidence weak | Deduplicated domain evidence tables, jurisdiction/vintage/denominator and explicit gap rationale |
| P1 | AUD-M10 | 41 Aleryani rows are transcribed but not bibliographically resolved | Canonical title/author/year/DOI/venue resolution, work-type classification and sample-family adjudication |
| P1 | AUD-M11 | Domain G gap wording risks overclaim | Reproducible Arabic/English search and source-type coverage before bounded gap statement |
| P1 | AUD-M12 | Current-law and provider-service claims can become stale or overgeneralized | Current primary legal texts, jurisdiction/date and provider claims clearly labelled as claims |
| P1 | AUD-M13 | Data vintage and index edition mix | Every number records reference period, publication date, edition, unit and denominator |
| P2 | AUD-M14 | Free-ecosystem catalogues and scripts have unverified operational claims and duplicate copies | Official platform documentation, safe versioned scripts, no-overwrite outputs, duplicate-copy comparison |
| P2 | AUD-M15 | Reproducibility package incomplete | Query files, raw exports, extraction dictionary, analysis scripts, environment/version notes and checksums |
| P2 | AUD-M16 | Final academic language/journal formatting not independently reviewed | Independent subject-method review, language edit and target-journal checklist |

## 9. Acceptance gates and next execution order

1. Freeze final review/design choice and eligibility rules; record a protocol decision without rewriting v2.1.
2. Complete formal database/platform searches that are actually available to the team; retain raw exports and hashes.
3. Deduplicate and screen the complete corpus; keep the 41 Aleryani leads as a separate backward-citation stream.
4. Verify full texts, bibliographic identity, legal access and exact claim-support passages.
5. Complete design-appropriate appraisal and domain synthesis.
6. Resolve COD-AB raw data or formally bound spatial claims.
7. Make an explicit fieldwork decision; if no fieldwork, remove language implying participant findings.
8. Complete the fourteen academic elements and independent reference/manuscript review.
9. Generate PRISMA only if the chosen review design and actual workflow qualify.
10. Close submission gate only when all applicable P0 items have evidence.

## 10. Preservation and non-claims

- The governing plan v2.1 was read and **not modified**.
- No file was deleted or silently rewritten during this audit.
- The separate WAYNAH software repository was not accessed or modified.
- No script was run; no API credentials were used.
- No fieldwork, participant analysis, official COD-AB geometry validation, or PRISMA flow was performed by this audit.
- The 40 inventory rows, 26 search-log rows, 12 mixed-access rows and 41 backward-citation leads remain distinct units.
- This audit is a new independent assessment document, not a replacement for source records or a claim that the research is complete.

## 11. Primary-source references checked

1. United Nations DESA, Yemen country data, 2024 edition: https://ekap.desa.un.org/DataCenter/Country/YEM?year=2024
2. United Nations DESA, Yemen country data, 2026 edition: https://ekap.desa.un.org/DataCenter/Country/YEM?year=2026
3. United Nations DESA, E-Government Survey 2024 Technical Appendix: https://desapublications.un.org/sites/default/files/publications/2024-10/Technical%20Appendix%20%28Web%20version%29%2030102024.pdf
4. DataReportal, Digital 2027: Yemen: https://datareportal.com/reports/digital-2027-yemen
5. World Bank, Yemen Financial Sector Diagnostics (P177631): https://documents1.worldbank.org/curated/en/099102324070011985/pdf/P177631-d18a7ee4-3fcf-4393-9665-77f98b3e43a7.pdf

---
**Final status: OPEN — NOT READY FOR SUBMISSION.**
