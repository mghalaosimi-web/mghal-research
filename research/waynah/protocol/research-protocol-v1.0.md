# WAYNAH Research Protocol — Version 1.0

**Project ID:** MGHAL-RESEARCH-002  
**Protocol status:** Initial protocol draft for research execution; not a completed study.  
**Version date:** 2026-12-18  
**Project:** WAYNAH (وَيْنَه؟)  
**Research repository:** https://github.com/mghalaosimi-web/mghal-research

## 1. Working title

**English:** Design and Evaluation of a Trust-Aware Geospatial Information System for Arabic Local-Place Discovery: A Design Science Case Study in Yemen

**العربية:** تصميم وتقييم نظام معلومات جغرافي واعٍ بالثقة لاكتشاف الأماكن المحلية باللغة العربية: دراسة حالة وفق منهجية علم التصميم في اليمن.

The title is provisional and must be refined after the literature review and confirmation of the implemented artifact, available datasets, and defensible evaluation ground truth.

## 2. Background and problem statement

People seeking local places may encounter fragmented geographic information, inconsistent place names and administrative hierarchies, incomplete location records, and limited connectivity. These constraints can make place discovery difficult in settings where mobile data is expensive, network quality is variable, or connectivity is intermittent.

WAYNAH is a digital geographic guide initiative intended to organize place information in a structured hierarchy and support discovery in Yemen. Its planned geographic model includes Country → Governorate → District → Uzlah → Place. The initial product focus is Hajjah Governorate. These project characteristics define the context for investigation; they are not, by themselves, evidence that the system has achieved geographic completeness, accuracy, usability, or performance.

The research will investigate how geospatial data quality, spatial validation, Arabic place-name search, and explicit trust/provenance states can be combined and evaluated in a local-place discovery platform. Network-constrained performance may be measured as a secondary operational dimension; offline capability is not assumed.

## 3. Research problem

There is a need for a reproducible design and evaluation framework that connects:
- hierarchical administrative and place data;
- geospatial representation and validation;
- low-bandwidth information delivery;
- offline or intermittent-connectivity behavior;
- data provenance, verification status, and update integrity.

The study must determine what existing research and systems already provide, identify the defensible research gap, and evaluate only capabilities that can be demonstrated using documented data and repeatable tests.

## 4. Primary research question

**RQ1:** How can a trust-aware geospatial information system be designed and evaluated to support reliable Arabic local-place discovery in the Yemen context?

## 5. Secondary research questions

- **RQ2:** How effectively do Arabic orthographic normalization and fuzzy matching retrieve intended place names across spelling variants and aliases?
- **RQ3:** How accurately do spatial validation and point-in-polygon rules resolve a place to its administrative context when tested against authoritative reference boundaries?
- **RQ4:** To what extent do source provenance, observation records, conflict handling, and explicit verification states support assessment of place-record trustworthiness?
- **RQ5:** What are the search, spatial-query, and data-delivery performance characteristics under reproducible normal and constrained-network test conditions?

## 6. Aim and objectives

**Aim:** Develop and evaluate a reproducible trust-aware geospatial information design for Arabic local-place discovery, using WAYNAH as the application context.

**Objectives:**
1. Review literature on volunteered geographic information quality, geospatial provenance and trust, Arabic toponym retrieval, spatial validation, and web-map performance.
2. Define the system requirements and research boundaries from documented WAYNAH artifacts.
3. Map the implemented geographic schema, spatial integrity rules, Arabic normalization/search pipeline, and trust/provenance models.
4. Define gold-standard test data and independent reference sources for search and spatial evaluation.
5. Identify a stable research artifact, commit, database schema, and test configuration.
6. Design repeatable experiments for search relevance, spatial correctness, data quality, and query performance.
7. Evaluate the artifact using measured results, suitable baselines, and explicit limitations.
8. Publish the protocol, instruments, scripts, authorized/anonymized data extracts, and results where licensing and privacy permit.

## 7. Research design

Use a **Design Science Research (DSR)** approach, supported by:
- a structured literature review to establish the state of the art and research gap;
- artifact inspection and design documentation;
- a search-relevance evaluation using a human-reviewed query set and gold-standard relevant results;
- spatial correctness tests against authorized authoritative boundary data;
- data-quality and provenance assessment using predefined indicators;
- controlled performance tests using repeatable datasets and network profiles;
- optional usability evaluation only if participants, ethics requirements, consent, and an appropriate instrument are available.

The study must not be presented as a field experiment or user study unless those activities are actually conducted and documented.

## 8. Initial study scope

- **Application context:** WAYNAH.
- **Initial geographic context:** Hajjah Governorate, Yemen.
- **Geographic hierarchy:** Country → Governorate → District → Uzlah → Place.
- **Technical focus:** Arabic local-place search, geospatial integrity, administrative context, data quality, provenance, verification states, and measurable web-map/query performance.
- **Offline behavior:** explicitly outside the implemented-feature claims at protocol stage; the WAYNAH architecture reference lists offline PWA tile caching as exploratory/future work.
- **Out of scope unless separately justified:** marketplace transactions, delivery operations, commercial reservations, recommendation algorithms, and claims about nationwide coverage.

Hajjah's administrative counts and boundaries must be verified against authoritative sources before they are used as study facts or evaluation denominators.

## 9. Candidate evaluation framework

No results are asserted in this protocol. The following are candidate measures to be finalized before testing.

### 9.1 Arabic search quality
- Precision@k, Recall@k, Mean Reciprocal Rank (MRR), and nDCG@k on a documented query set;
- performance across spelling variants, Alef forms, Teh Marbuta/Alef Maksura variants, diacritics, aliases, and ambiguous names;
- comparison against a clearly specified baseline (for example exact matching or unnormalized trigram search), where implemented and fair.

### 9.2 Spatial and administrative correctness
- point-in-polygon agreement with an authoritative reference boundary dataset;
- coordinate validity and SRID consistency;
- boundary-point and overlapping-polygon behavior;
- rate of unresolved, multiply matched, or conflicting administrative assignments.

### 9.3 Data quality and provenance
- completeness of required place attributes;
- duplicate-candidate precision after human adjudication;
- proportion of records with traceable source metadata;
- agreement between verification labels and documented review evidence;
- conflict detection and resolution traceability.

### 9.4 Operational performance
- query latency (median and 95th percentile);
- payload size and request count for defined discovery tasks;
- response behavior under explicitly declared bandwidth and latency profiles.

Offline availability, cache-hit ratios, and synchronization behavior may only be evaluated if a concrete implementation exists and is independently verified.

Each measure must have an operational definition, test fixture, collection procedure, and reproducible calculation before data collection begins.

## 10. Candidate experimental scenarios

1. Evaluate Arabic place-name queries against an adjudicated relevance set, including spelling variants and ambiguous names.
2. Test point-in-polygon resolution using known points inside, outside, and on polygon boundaries, including adjacent or overlapping polygons.
3. Audit a versioned sample of place records for completeness, coordinate validity, duplicate candidates, provenance, and verification evidence.
4. Benchmark search and spatial queries using a declared dataset size and repeatable environment.
5. Measure defined discovery tasks under normal and constrained network profiles; report the environment and do not generalize beyond it.
6. Test offline behavior only if a verified implementation is found in the audited build; otherwise record it as not implemented/not evaluated.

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

The intended contribution is a transparent, reproducible evaluation of how Arabic place-name retrieval, spatial validation, and provenance-aware trust mechanisms can be combined in a Yemen-focused local-place discovery system. Whether this is genuinely novel must be established by the literature review; no novelty claim is considered proven at protocol stage.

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

1. Freeze the exact WAYNAH commit, schema, migrations, and search/spatial services selected as the research artifact.
2. Search academic databases and authoritative sources for VGI quality, geospatial trust/provenance, Arabic toponym retrieval, and spatial validation.
3. Record exact queries, dates, result exports, and screening decisions.
4. Build or identify an independently adjudicated Arabic place-name query set and authoritative geographic reference dataset.
5. Refine the research gap and finalize the evaluation protocol before outcome measurements.

## 18. Protocol change log

| Version | Date | Change |
|---|---|---|
| 1.0 | 2026-12-18 | Initial research question, DSR design, scope, candidate measures, safeguards, and stage gates drafted. |
