# WAYNAH — Spatial Accessibility, Market Distribution and Tourism Full-text Round 39
**Date:** 2026-12-23 UTC  
**Research ID:** MGHAL-RESEARCH-002  
**Protocol:** v2.1 unchanged  
**Scope:** Fill A (spatial availability/access) and G (tourism services) evidence gaps using Yemen-specific sources; update an already-catalogued tourism record rather than create a duplicate.

## 1. New candidate records

| ID | Record | Domains | Retrieval | Initial status |
|---|---|---|---|---|
| R39-001 | Al-Nowaira, K. A. A. & Ghazwan, A. A. M. (2026), *Spatial Analysis of the Geographical Distribution of Markets in the Capital, Sana'a*, Sana'a University Journal of Human Sciences 5(4), 259–285, DOI 10.59628/jhs.v5i4.2465. https://journals.su.edu.ye/index.php/jhs/ar/article/view/2465 | A, B, C | Full text retrieved (27 pp.) | Candidate; full text inspected |
| R39-002 | Al-Nowaira, K. A. A. & Ghazwan, A. A. M. (2026), *Spatial Suitability for Determining the Most Appropriate Locations for Establishing Markets and Commercial Center in the Capital City (Sana'a) – Yemen Using GIS*, Journal of Babylon Center for Humanities Studies 16(2), DOI 10.66026/e4zbxy38. https://bcchj.uobabylon.edu.iq/index.php/bcchj/en/article/view/1989 | A, B, C | Abstract/metadata only; PDF link surfaced but retrieval failed | Candidate; full text unresolved |
| R39-003 | Al-Taiar, A. et al. (2010), *Physical accessibility and utilization of health services in Yemen*, International Journal of Health Geographics 9:38, DOI 10.1186/1476-072X-9-38. https://link.springer.com/article/10.1186/1476-072X-9-38 | A (methodological/health-service analogue) | Full text retrieved and inspected | Candidate; full text inspected |
| R39-004 | Garber, K. et al. (2020), *Estimating access to health care in Yemen, a complex humanitarian emergency setting: a descriptive applied geospatial analysis*, The Lancet Global Health 8(11), e1435–e1443, DOI 10.1016/S2214-109X(20)30359-4. https://www.thelancet.com/article/S2214109X20303594/pdf | A (methodological/health-service analogue) | Full text retrieved and inspected; OpenAlex record W3092671884 surfaced | Candidate; full text inspected |

**Known related records:** Garber et al. (2025) mobile vaccination access (DOI 10.1038/s43856-025-00762-5) and Erokhin (2026) road-closure stress testing (DOI 10.1007/s12061-026-10012-3) already exist in the repository. R39-004 is a distinct 2020 paper and is not a duplicate of the 2025 or 2026 works; treat them as a related geospatial research lineage and compare datasets/methods rather than collapsing them.

## 2. Full-text extraction — R39-001 market distribution in Sana'a

**Data and design**
- Descriptive, analytical and quantitative GIS study of commercial markets in the Capital Secretariat, Sana'a.
- Study reports 209 commercial markets across ten districts in 2024; Al-Sabeen contains 68 (32.5%).
- Three broad market types and subtypes are catalogued (traditional, popular, strip markets, central markets, malls and qat markets).
- Data provenance is described as the Capital Secretariat's Office of Public Works and Roads, population projections, and 2024 fieldwork.
- GIS work uses ArcGIS 10.4; statistical work uses SPSS 22.
- Reported nearest-neighbour ratio = 0.552341, z-score = 12.469427, p-value printed as 0.000000 (report as p < 0.001, never p=0).
- The article reports an association between population/area and market count (reported correlation 0.86; F=10.3, p=0.008).

**What this supports**
A localized inventory and spatial-distribution description of 209 mapped commercial markets in Sana'a for 2024. It can support claims about the distribution and concentration of mapped markets within the ten districts in that study.

**What it does not support**
- It does not calculate actual travel-time or road-network accessibility from household origins to markets.
- It does not establish market opening status, stock availability, prices, service quality, consumer use, transaction success, delivery performance or online discovery.
- It cannot be generalized to Yemen nationally.
- The population/area regression appears to use district-level aggregates (ten districts); the small number of spatial units and unclear model diagnostics limit inferential strength.
- The full article's descriptive text says the study created a market database, but the actual reusable geospatial dataset/coordinate file was not found in the article package.
- Field-survey completeness, positional accuracy, duplicate-market treatment, classification reliability and update frequency require scrutiny before any reuse.

**Preliminary appraisal:** Moderate value for local supply-point distribution; low value for direct accessibility or platform/service outcomes. Keep the year (2024), geography (Sana'a), unit (mapped market) and source limitations attached to every statement.

## 3. Full-text extraction — R39-003 physical accessibility and health-service utilization

**Design and data**
- Open-access empirical study in Taiz, Yemen; case-control study subjects were children aged 6 months to 10 years.
- Three groups: 334 severe-malaria cases, 437 mild-malaria cases and 308 community controls; 17 could not be traced and were excluded, and another 35 had missing/erroneous GPS coordinates. Final analysis n=1,044; some subjects came from the same household.
- 80.7% of participants were from rural areas; study area was within a 40 km radius of the main referral hospital in Taiz.
- GPS coordinates were taken at household and health-facility locations; road distance was measured by vehicle odometer; driving time by stopwatch.
- Vaccination history was reported by parents and checked against vaccination cards. Only 209/1,044 (20.0%) vaccination cards were physically found during home visits.
- Correlations: straight-line vs road distance r=0.92; straight-line vs travel time r=0.75; road distance vs travel time r=0.83 (all p<0.001).
- Distance measures were associated with child vaccination after adjustment for socioeconomic status.

**Limits**
- The sample derives from a malaria case-control design, not a probability sample of all Yemeni households.
- Geography is Taiz and the study is historical (published 2010); it is not a current national accessibility estimate.
- Vaccination-card verification was limited; most histories relied on parental report.
- The article assumes the selected groups reasonably represent the study area, that families used the nearest health facility, and that socioeconomic status did not change since vaccination.
- This is a health-service access analogue and methodological reference, not evidence of market access or commercial delivery.

**Preliminary appraisal:** Strong methodological value for comparing Euclidean distance with measured road distance/time in a Yemeni context; bounded external validity.

## 4. Full-text extraction — R39-004 national geospatial health-access model

**Design and data**
- Descriptive applied national geospatial network analysis, published in The Lancet Global Health in November 2020.
- Facility locations, functionality and service availability from the 2018 WHO/Ministry of Public Health and Population HeRAMS assessment; discrepancies cross-checked with third-party monitoring.
- 5,042 health facilities identified (275 hospitals and 4,767 primary health-care facilities). Coordinates were verified for 3,806 of 4,314 facilities classified as functional or partially functional (88%).
- Population surface modeled at 100 m using UN OCHA 2018 district estimates, 2004 census settlement points, satellite-derived built-up footprints and WorldPop methods; population origins aggregated to 1 km grid cells, over 500,000 origins.
- Road network combined OpenStreetMap, satellite digitization and UN Yemen Logistics Cluster data; conflict lines and road closures/restrictions were incorporated.
- Basic route model includes walk-to-network, drive-on-network and walk-to-facility segments. Off-road walking speed capped at 4 km/h with slope/elevation adjustment; road driving assumed speed-limit travel. Closed roads were impassable; restricted roads had speeds reduced by 50%.
- Main national estimates are explicitly for 2018 and assume motorised transport for the headline estimates.

**Reported results**
- 30.6% (8.8 million) of the estimated 2018 population lived more than 30 minutes from the nearest functional/partially functional public primary-care facility.
- 42.4% (12.1 million) lived more than one hour from the nearest functional/partially functional public hospital.
- Access varied markedly by district and service type; the article reports that almost 40% lived more than two hours from comprehensive emergency obstetric and surgical care.

**Limits**
- These are modelled 2018 healthcare accessibility estimates, not 2026 market, logistics or e-commerce accessibility.
- Results depend on facility functionality/service availability data, road-network completeness, conflict-line assumptions, walking speeds, road speed limits, population surfaces and 2018 population distribution.
- The paper itself identifies data scarcity and uncertainty as central constraints; it should be used as a methodological precedent, not as a current baseline for WAYNAH's commercial domains.
- The 2025 Garber et al. vaccination-access study and this 2020 paper share authors/institutions and geospatial lineage; compare input vintages and reuse rather than treating them as independent national population estimates.

**Preliminary appraisal:** High methodological relevance for network accessibility in conflict-affected Yemen; temporal and sectoral transfer to markets must be explicit.

## 5. Existing tourism candidate WYN-ADD-001 — full text retrieved (not a new record)

**Citation:** Mahfouz, Ibtihal Awad Ahmed (2019). *The role of the Internet in marketing tourism at travel and tourism agencies in Aden governorate from the point of view of tourist employees*. Journal of Economics, Finance and Business (JFBE), 3(3), 44–70. ASJP PDF: https://asjp.cerist.dz/en/downArticle/109/3/3/102252.

**Extracted design and findings**
- Descriptive-analytical questionnaire study of travel and tourism agencies in Aden.
- Population/census frame: 47 workers; 47 questionnaires distributed; 42 returned (89%); three excluded; final n=39 (83% of the population/distributed).
- Seven dimensions and 33 questionnaire items; SPSS analysis.
- Worker-reported views indicate internet use contributes to tourism-service marketing and booking/response processes.
- Important contrary/limiting findings: online payment item mean = 2.59 (moderate); virtual/fully virtual service environment is weak; some virtual-reality-related items are weak; agencies mainly rely on Facebook/WhatsApp and conventional channels rather than fully digital service delivery.
- The study measures agency-worker perceptions, not consumer booking completion, online payment logs, cancellation rates, customer trust or actual service fulfillment.

**Preliminary appraisal:** Useful historical Aden tourism-sector source for G, but small census-style workforce sample and self-report; not a measure of current digital booking maturity. Existing ID WYN-ADD-001 / WYN-UN-045 is retained; no duplicate record created.

## 6. Cross-study synthesis, limited to supported claims

1. Yemen-specific spatial research exists at multiple levels: Taiz field measurements (2010), national healthcare network modelling (2018 data, published 2020), Sana'a market mapping (2024 data, published 2026), and newer market-site suitability modelling (2026).
2. These studies use different units and outcomes: child-level health-service utilization, population-grid travel time to healthcare, point-pattern distribution of commercial markets, and weighted suitability for potential market sites. They must not be pooled as if they measured one construct.
3. The strongest methodological transfer for the WAYNAH research question is the use of verified service points, population origins, road-network data, travel-time impedance and conflict/access restrictions. The 2020/2025/2026 health studies offer methodological precedent, not commercial service findings.
4. The 2026 Sana'a market inventory is a supply-location description. It does not demonstrate that markets are reachable, open, stocked, affordable or discoverable online.
5. The 2019 Aden tourism study suggests a gap between online promotion/booking claims and fully digitized payment/service fulfillment, but the evidence is self-reported by a small group of agency workers and is temporally dated.

## 7. Duplicate and publication-family controls

- R39-001 and R39-002 have the same authors and Sana'a market geography, with publication dates 2026-04-28 and 2026-02-26 respectively. They are distinct titles/DOIs and different analytical objectives, but possible shared field data must be checked before treating them as independent datasets.
- R39-003 and R39-004 are distinct studies, different years/designs and distinct datasets.
- R39-004 is distinct from the already catalogued Garber et al. (2025) vaccination-access article and Erokhin (2026) road-closure stress-test; treat as a research lineage and check input/dataset reuse.
- The Aden tourism article is already WYN-ADD-001/WYN-UN-045. Its full-text status is updated in place; no new candidate ID is created.
- MICS 2022–2023, Garber et al. 2025, and the 2019 Aden tourism paper were not added again as new records.

## 8. Screening, quality and gate disposition

No final Include/Exclude decisions are made in this round. No PRISMA counts are generated. R39-001, R39-003 and R39-004 have full texts and preliminary appraisals; R39-002 remains abstract/metadata only. Existing tourism record WYN-ADD-001 now has full text retrieved.

- G1 Pass — protocol unchanged.
- G2 Blocked — no complete formal database exports or approved MR-01 design.
- G3 Partial — four new records identified and full-text work completed for three; no exhaustive search coverage.
- G4 Partial — publication-family links identified; corpus-wide duplicate adjudication remains incomplete.
- G5 Partial — no final eligibility decisions.
- G6 Partial — full texts for three new candidates plus existing tourism record; R39-002 unresolved and full corpus not retrieved.
- G7 Partial — preliminary appraisals only, no standardized full-corpus quality assessment.
- G8 Partial — no new legal evidence in this round.
- G9 Partial — no COD-AB change.
- G10 Partial — A and G evidence expanded; all 14 domains remain open.
- G11 Partial — bounded synthesis only.
- G12 Blocked — no reproducible PRISMA flow counts.
- G13 Blocked — no participant activity; MR-17 pending.
- G14 Partial — manuscript/reference audit not final.

**Next:** retrieve R39-002 full text if openly accessible, compare the two 2026 market papers for overlapping survey/market inventories, and map the new spatial findings against the existing COD-AB source and domain A claims without rerunning COD-AB.
