# WAYNAH — Source-Claim Verification Log v0.3
**Date:** 2026-12-19  
**Research ID:** MGHAL-RESEARCH-002  
**Supersedes:** v0.2 for cumulative claim tracking; historical versions retained.

## New claim-level records

| Claim | Source | Verified scope | Required handling | Status |
|---|---|---|---|---|
| 273 Yemeni consumers in online-purchase-intention model | Al-Hattami et al. 2023 | University lecturers/students; online questionnaire; 277 received, 273 retained; stratified sampling claimed but frame/strata/allocation not fully reported | Do not describe as all Yemeni consumers or actual purchasers; outcome is interaction intention | Verified with scope |
| 395 respondents in Yemen online-shopping study | Murshed 2023 | Social-media users recruited online Aug–Oct 2022; 80.3% male; 37.2% Taiz and 29.1% Sana'a; 93.7% mobile-device access | Treat as online connected-user sample, not national probability sample | Verified with scope |
| Two Murshed 2023 papers as two independent samples | Murshed and Murshed & Ugurlu related 2023 papers | Public metadata describes identical n=395 and overlapping 2022 survey periods; likely same dataset family, definitive overlap not confirmed | Count one dataset family until author/source confirmation | Potential duplicate dataset |
| 646 women using/not using mobile financial technology | Al-Azazi & Al-Rafeeq 2024 | Title identifies Al Amanah/Sana'a case study; journal abstract and abstract PDF report n=646; full paper not yet inspected | Do not generalize nationally; full text required for sampling and ethics appraisal | Verified abstract-level |
| 77% explained variance in mobile financial technology use | Al-Azazi & Al-Rafeeq 2024 | Abstract reports model-level explained variance, not national adoption rate or percentage of women using services | Label as model R²/explained variance only; inspect full model and diagnostics | Verified abstract-level |
| Expert-ranked Yemen e-commerce barriers and strategies | Al-Harazi et al. 2023 | Grey AHP/TOPSIS expert prioritization; industry/academia/government professionals; exact panel count/composition not transparent in inspected text | Do not interpret as consumer prevalence or observed service performance | Verified with transparency caveat |
| COD-AB raw GeoJSON archive downloaded/validated | OCHA/CSO COD-AB | Official catalogue and exact resource URL found; browser resource returned inaccessible error; direct download attempt failed | Do not claim file possession, checksum, geometry checks or GIS validation | Not retrieved |
| 22 governorates / 335 districts | OCHA/CSO COD-AB metadata | Catalogue metadata for ADM1/ADM2; raw archive not inspected | Metadata-only statement; no lower-level or legal-boundary inference | Metadata only |
| Open Admin Data Yemen 22/335 hierarchy | Open Admin Data public GitHub project | Secondary/derived open-data lead; source provenance not yet independently reconciled with COD-AB | Use only as a comparison candidate after provenance and code reconciliation | Lead only |

## New methodological cautions
1. Online questionnaire recruitment introduces coverage bias for people with no internet, limited data, low digital literacy or no social-media presence.
2. A large sample does not correct a non-representative sampling frame.
3. Explained variance in SEM is not a population prevalence rate and is not, by itself, a causal effect.
4. Studies sharing the same respondent count and field period may be multiple publications from one dataset.
5. A catalogue resource link is not evidence that the raw file was downloaded or validated.
6. A failed download attempt is a tooling/access limitation, not proof of public unavailability.

## Integrity
This log does not replace source-level appraisal. All claims retain geography, time, population, unit and retrieval status. Conflicting or incomplete records remain visible rather than being silently repaired.
