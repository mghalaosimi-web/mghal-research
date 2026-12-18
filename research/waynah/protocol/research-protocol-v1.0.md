# WAYNAH Research Protocol — Version 1.0

**Project ID:** MGHAL-RESEARCH-002  
**Protocol status:** Initial protocol draft for research execution; not a completed study.  
**Version date:** 2026-12-18  
**Project:** WAYNAH (وَيْنَه؟)  
**Research repository:** https://github.com/mghalaosimi-web/mghal-research

## 1. Working title

**English:** Designing and Evaluating a Low-Bandwidth Hierarchical Geospatial Information System for Local Place Discovery: A Design Science Study in Yemen

**العربية:** تصميم وتقييم نظام معلومات جغرافي هرمي منخفض استهلاك البيانات لاكتشاف الأماكن المحلية: دراسة وفق منهجية علم التصميم في اليمن.

The title is provisional and must be refined after the literature review and confirmation of the implemented artifact and available evaluation data.

## 2. Background and problem statement

People seeking local places may encounter fragmented geographic information, inconsistent place names and administrative hierarchies, incomplete location records, and limited connectivity. These constraints can make place discovery difficult in settings where mobile data is expensive, network quality is variable, or connectivity is intermittent.

WAYNAH is a digital geographic guide initiative intended to organize place information in a structured hierarchy and support discovery in Yemen. Its planned geographic model includes Country → Governorate → District → Uzlah → Place. The initial product focus is Hajjah Governorate. These project characteristics define the context for investigation; they are not, by themselves, evidence that the system has achieved geographic completeness, accuracy, usability, or performance.

The research will investigate how a hierarchical geospatial information architecture can be designed and evaluated for local place discovery under low-bandwidth and intermittent-connectivity conditions.

## 3. Research problem

There is a need for a reproducible design and evaluation framework that connects:
- hierarchical administrative and place data;
- geospatial representation and validation;
- low-bandwidth information delivery;
- offline or intermittent-connectivity behavior;
- data provenance, verification status, and update integrity.

The study must determine what existing research and systems already provide, identify the defensible research gap, and evaluate only capabilities that can be demonstrated using documented data and repeatable tests.

## 4. Primary research question

**RQ1:** How can a hierarchical geospatial information system be designed and evaluated to support reliable local place discovery under low-bandwidth and intermittent-connectivity conditions in Yemen?

## 5. Secondary research questions

- **RQ2:** Which data structures and validation rules best represent the Country–Governorate–District–Uzlah–Place hierarchy while preserving geographic and administrative consistency?
- **RQ3:** Which delivery, caching, and offline-first strategies reduce data transfer and preserve useful place-discovery functionality under constrained connectivity?
- **RQ4:** How can provenance, verification state, and controlled updates be represented so that users can distinguish verified information from incomplete or unverified records?
- **RQ5:** Which measurable technical and data-quality indicators provide a reproducible evaluation of the proposed design?

## 6. Aim and objectives

**Aim:** Develop and evaluate a reproducible design framework for a low-bandwidth hierarchical geospatial information system, using WAYNAH as the application context.

**Objectives:**
1. Review literature on geospatial information systems, hierarchical geographic data, low-bandwidth delivery, offline-first systems, and geographic data quality.
2. Define the system requirements and research boundaries from documented WAYNAH artifacts.
3. Specify a normalized administrative/place data model and geospatial integrity rules.
4. Specify low-bandwidth delivery, caching, and offline behavior appropriate to the research question.
5. Implement or identify a stable research artifact whose version and configuration can be recorded.
6. Design repeatable technical and data-quality experiments.
7. Evaluate the artifact using measured results, baselines, and explicit limitations.
8. Publish the protocol, instruments, scripts, anonymized/authorized data extracts, and results where licensing and privacy permit.

## 7. Research design

Use a **Design Science Research (DSR)** approach, supported by:
- a structured literature review to establish the state of the art and research gap;
- artifact design and implementation documentation;
- controlled technical evaluation using repeatable test scenarios;
- data-quality assessment using explicitly defined rules;
- optional usability evaluation only if participants, ethics requirements, consent, and an appropriate instrument are available.

The study must not be presented as a field experiment or user study unless those activities are actually conducted and documented.

## 8. Initial study scope

- **Application context:** WAYNAH.
- **Initial geographic context:** Hajjah Governorate, Yemen.
- **Geographic hierarchy:** Country → Governorate → District → Uzlah → Place.
- **Technical focus:** data modeling, geospatial integrity, low-bandwidth delivery, caching, offline/intermittent connectivity, and information provenance.
- **Out of scope unless separately justified:** marketplace transactions, delivery operations, commercial reservations, recommendation algorithms, and claims about nationwide coverage.

Hajjah's administrative counts and boundaries must be verified against authoritative sources before they are used as study facts or evaluation denominators.

## 9. Candidate evaluation framework

No results are asserted in this protocol. The following are candidate measures to be finalized before testing.

### 9.1 Geospatial and data integrity
- proportion of records with valid coordinates;
- coordinate reference system validity and consistency;
- parent-child administrative hierarchy validity;
- duplicate place-record rate under a documented matching rule;
- completeness of required fields;
- provenance and verification-status completeness;
- spatial plausibility and boundary-consistency checks where authoritative boundaries are available.

### 9.2 Low-bandwidth performance
- transferred payload size per defined user task;
- time to first useful content;
- median and 95th-percentile response time under declared network profiles;
- number and size of network requests;
- cache hit ratio under a repeatable scenario;
- task completion behavior when the network is unavailable.

### 9.3 Offline and synchronization integrity
- availability of previously cached records while offline;
- preservation of record identity and relationships;
- conflict detection and resolution behavior;
- data loss, duplication, or stale-record behavior after reconnection.

Each measure must have an operational definition, test fixture, collection procedure, and reproducible calculation before data collection begins.

## 10. Candidate experimental scenarios

1. Baseline online browsing under a documented network profile.
2. Constrained mobile network profile with declared latency, bandwidth, and packet-loss settings.
3. Offline access to previously cached geographic and place records.
4. Reconnection after offline changes or interrupted requests.
5. Validation of malformed coordinates, missing hierarchy links, duplicate records, and unverified place records.
6. Comparison of list-first delivery against any alternative delivery strategy only if both are implemented and the comparison is fair.

Record the device/browser, application build, server configuration, dataset version, network-shaping parameters, repetitions, and raw measurements. Do not infer real-world network performance from an undocumented simulation.

## 11. Data sources and eligibility

Potential sources include:
- peer-reviewed studies and authoritative technical literature;
- official or openly licensed administrative boundary datasets;
- documented public geographic datasets;
- WAYNAH source code, schema, migration history, test fixtures, and versioned technical documentation;
- project-owned place records only where provenance, permission, and privacy conditions allow.

For every dataset, record publisher, version, retrieval date, licence, geographic coverage, coordinate reference system, known limitations, and transformation history. Do not treat an unverified user-submitted place record as ground truth.

## 12. Analysis plan

- Use descriptive statistics for data completeness, integrity checks, payload size, and response-time distributions.
- Report medians, percentiles, dispersion, and sample sizes where appropriate.
- Compare scenarios only when test conditions and datasets are controlled.
- Report failures and negative results, not only successful cases.
- Keep raw measurements separate from processed results.
- Publish scripts and configuration files sufficient to reproduce the analysis, subject to security and licensing constraints.

The final analysis methods and any inferential statistics must be selected before inspecting outcome data wherever feasible.

## 13. Ethics, privacy, and research integrity

- Do not expose personal addresses, private user locations, contact details, or sensitive location histories.
- Obtain permission for proprietary or private datasets.
- Use synthetic or properly anonymized fixtures for testing where possible.
- Do not collect participant data without appropriate institutional review, consent, and safeguards.
- Distinguish implemented features from planned features and prototypes.
- Do not claim accuracy, completeness, usability, offline reliability, or performance without corresponding evidence.
- Preserve adverse results, limitations, and protocol deviations.

## 14. Expected scholarly contribution

The intended contribution is a transparent, reproducible design-and-evaluation framework for hierarchical local-place information under constrained connectivity, with a Yemen-focused application context. Whether this is genuinely novel must be established by the literature review; no novelty claim is considered proven at protocol stage.

## 15. Planned outputs

- versioned research protocol and change log;
- literature search strategies and search log;
- screened source register and evidence extraction;
- documented data model and integrity rules;
- experiment specifications and test fixtures;
- analysis scripts and raw/processed result files;
- figures and tables;
- complete manuscript and supplementary materials;
- reproducibility and limitations statement.

## 16. Milestones and stage gates

| Stage | Deliverable | Completion condition |
|---|---|---|
| 1 | Protocol and research question | Scope, RQs, methods, measures, and safeguards approved |
| 2 | Literature review | Search records preserved; gap supported by sources |
| 3 | Artifact specification | Versioned architecture, data model, and requirements |
| 4 | Evaluation preparation | Test fixtures, baselines, scenarios, and scripts validated |
| 5 | Data collection | Raw measurements and dataset provenance archived |
| 6 | Analysis | Reproducible results, limitations, and negative findings |
| 7 | Manuscript | Claims traceable to sources or measured evidence |
| 8 | Publication preparation | Target journal selected; policies and formatting checked |

No stage is complete merely because its folder or template exists.

## 17. Immediate next actions

1. Audit the current WAYNAH repository artifacts and identify the exact build, schema, migrations, tests, and implemented offline/low-bandwidth capabilities relevant to this study.
2. Search academic databases and authoritative sources for the research themes in Section 2.
3. Record exact queries, dates, result exports, and screening decisions.
4. Refine the research gap and finalize the protocol before technical experiments.
5. Confirm which geographic datasets can legally and reliably support evaluation.

## 18. Protocol change log

| Version | Date | Change |
|---|---|---|
| 1.0 | 2026-12-18 | Initial research question, DSR design, scope, candidate measures, safeguards, and stage gates drafted. |
