# MR-20 — Framework Validation Scope Decision Record

**Research ID:** MGHAL-RESEARCH-002  
**Governing document:** `research/waynah/protocol/comprehensive-research-plan-v2.1.md`  
**Decision status:** Awaiting researcher approval. No expert review, participant testing, pilot deployment, or operational validation is authorized by this record.

## 1. Decision required

The protocol's Section 13 explicitly requires separation of theoretical design validity from empirical performance. It lists requirement coverage and evidence traceability, data-model correctness, source quality/freshness, Arabic retrieval accuracy against a documented reference set, geographic matching against an authoritative spatial reference, usability/task completion/time/errors under a test protocol, performance under specified devices/connectivity, security/privacy review, interoperability/scalability/maintainability, and stakeholder suitability/acceptance.

It requires every indicator to have a definition, measurement method, dataset or participants, reference comparison and limitations. It prohibits arbitrary numeric thresholds and requires unmeasured indicators to be identified as unmeasured rather than substituted with opinion.

## 2. Distinct validation scopes

| Scope | What it can establish | What it cannot establish | Dependencies |
|---|---|---|---|
| A. Documentary requirements traceability | Whether each proposed requirement maps to a research question, source, evidence strength, domain A–N, and explicit gap | That a feature exists in Yemen, is implemented, works, or is accepted | Existing repository evidence and a stable requirement catalogue |
| B. Desk-based model/design review | Internal consistency of proposed concepts, data entities, constraints, workflows and stated assumptions | Real-world accuracy, usability, performance or adoption | Defined model and review criteria; independent technical review strengthens it |
| C. Expert review | Structured expert judgement on relevance, clarity, feasibility and completeness | Representative user acceptance or actual operational outcomes | Researcher approval, expert protocol, selection criteria, consent/ethics determination as applicable |
| D. User usability/accessibility evaluation | Observed task completion, errors, time and accessibility issues for the tested sample and conditions | National representativeness or production reliability without suitable sampling and repeated tests | Researcher approval, participant protocol, ethics/institutional approval where required, instruments and sampling |
| E. Operational/pilot validation | Measured real service, data freshness, transaction, delivery, performance and incident outcomes within a defined pilot | Generalization beyond the tested services, regions, periods and users | Actual service, permissions, data access, risk controls, legal review, approvals and independent measurement |

## 3. Recommendation for researcher consideration

Adopt a staged validation plan, subject to approval:

1. Start with Scope A (documentary traceability) using only evidence already present and independently verifiable. Mark each requirement as supported, partially supported, unsupported, proposed, or not assessable; do not translate proposed requirements into market-availability claims.
2. Conduct Scope B (desk-based design consistency review) only after the requirement catalogue and proposed model are stable; label findings as analytical review, not empirical validation.
3. Treat Scopes C–E as separate future protocols requiring explicit researcher authorization and a determination of ethics, legal, privacy, and operational permissions before any experts or participants are contacted or any pilot is run.

This staged recommendation is consistent with protocol Section 13 and the current evidence limitations. It does not claim that any of Scopes C–E have occurred.

## 4. Decision options — researcher to select

- [ ] Approve Scope A only for the current manuscript.
- [ ] Approve Scopes A and B for the current manuscript.
- [ ] Approve preparation (not execution) of an expert-review protocol (Scope C).
- [ ] Approve preparation (not execution) of a user-evaluation protocol (Scope D), subject to ethics approval.
- [ ] Defer framework validation scope pending supervisor/institutional consultation.

**Researcher rationale:**  
[To be completed by the researcher.]

**Decision date:** ____________________  
**Researcher name/signature:** ____________________

## 5. Current evidence boundary

No evidence in this repository, by itself, proves that the proposed integrated platform is deployed, that its proposed workflows exist across Yemen, or that users accept or successfully complete them. The WAYNAH software product repository and its implementation status are outside the evidentiary scope of this independent research repository unless the researcher explicitly approves a separately defined case-study method.

## 6. Gate consequences

- G10–G11 may progress for documentary evidence mapping and analytical synthesis, with limitations stated.
- Empirical framework-validation claims remain unmeasured until a valid approved protocol and actual evidence exist.
- MR-20 remains **Pending** until the researcher records a choice.
- No participant contact, survey, interview, user test, expert recruitment, pilot, or operational data collection was performed or authorized by this record.
