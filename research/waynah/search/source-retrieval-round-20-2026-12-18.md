# WAYNAH — Source Retrieval Round 20
**Date:** 2026-12-18  
**Research ID:** MGHAL-RESEARCH-002  
**Scope:** Close selected evidence gaps in professional-service verification (J), tourism/accommodation (G), devices/electronics (I), digital services (H), and administrative-boundary data (A).  
**Method:** Targeted public-web retrieval and inspection of source pages. This is not a formal bibliographic database search or a complete market census.

## 1. Retrieval log

| ID | Source | Class | Retrieval status | What it supports | What it does not support |
|---|---|---|---|---|---|
| R20-001 | Yemen Supreme Medical Council portal, https://ysmc.gov.ye/ysm/ | Official professional regulator portal | Page retrieved; directory functionality described on page | The portal advertises a directory of licensed medical practitioners, search by specialty/location, licence validity information, and formal complaint/grievance routes; remote licence renewal and registration services are described | Does not prove all licensed practitioners are listed, data are current, all regions are covered, complaints are resolved, or that the portal is accessible/usable to all citizens |
| R20-002 | Ministry of Public Works and Roads service directory, https://mpwh-yemen.org/en/services | Official ministry service portal | Page retrieved; seven services described | Registration/classification services for contractors and engineering offices; contractor categories include roads, buildings and electromechanical works; engineering-office services are listed | Does not establish the completeness of the register, current licence status of every provider, national geographic coverage, or service quality |
| R20-003 | CSO, Annual Culture, Tourism and Media Bulletin, 2020–2021 table excerpt, https://cso-ye.org/wp-content/uploads/2024/08/النسخة-الثانية-النهائية-للثقافة-مع-الغلاف_١٠٣٧٤٧-1.pdf | Official statistical publication | PDF table excerpt retrieved via indexed page; full table set not audited | A statistical table reports operating hotel-establishment beds by governorate and star category for 2020 and 2021; demonstrates a historical official data stream exists | The 2020–2021 figures are not current 2026 capacity, do not establish online booking availability, occupancy, quality or operational status now; table coverage and missing cells need full PDF audit |
| R20-004 | CSO Arrivals and Departures, https://cso-ye.org/en/arrivals-and-departures/ | Official statistical methodology page | Page retrieved | CSO describes collection of arrivals/departures through land, sea and air ports and identifies tourism indicators it intends to publish | Statistical tables and indicator metadata are marked “Coming soon” on the page; it is not itself a downloadable time series |
| R20-005 | ITU-T Recommendation Q.5054 (02/2025), https://www.itu.int/epublications/publication/itu-t-q-5054-2025-02-consumer-centric-framework-for-combating-counterfeit-and-stolen-information-and-communication-technology-mobile-devices | International technical recommendation | Page retrieved | Consumer risks around counterfeit/tampered devices include absent warranties, lack of invoices/recourse, and degraded service/experience; useful to define device-authenticity and after-sales variables | Not Yemen-specific prevalence evidence, inspection data or proof of national implementation |
| R20-006 | Dataxis, OTT and Video — Yemen (updated 2025 Q2), https://dataxis.com/product/market-report/ott-and-video-yemen/ | Commercial market-research product page | Product description retrieved; underlying paid report not accessed | A commercial market-research provider identifies Yemen OTT/video as a distinct market and lists subscriber/revenue/transaction analysis as report contents | No numerical market values were retrieved; provider marketing description is not a substitute for independently inspected report data |
| R20-007 | OCHA/CSO Yemen COD-AB dataset, https://data.humdata.org/dataset/cod-ab-yem | Official humanitarian geodata catalogue, source attributed to CSO | Dataset catalogue metadata identified; raw geometry archive not downloaded in this environment | Catalogue identifies ADM1 22 governorates and ADM2 335 districts; version 01 source geometry created 2023-10-09 and reviewed for accuracy/completeness 2024-12-23; attribution licence indicated as CC BY-IGO 3.0 | Catalogue metadata does not validate geometries, current administrative status, lower-level units, P-code uniqueness, parent-child topology or name accuracy; raw file must still be downloaded and tested |
| R20-008 | FindGIS catalogue record for COD-AB, https://findgis.com/datasets/ocha/yemen-subnational-administrative-boundaries-cod-ab | Third-party dataset catalogue | Metadata cross-check retrieved | Independently repeats the catalogue's 22/335 scope, formats and source dates; useful as a discovery cross-check | Not the authoritative publisher and not a substitute for the HDX source or the raw dataset |
| R20-009 | Yemen Consumer Protection Association article on mobile-phone counterfeits, https://yemenconsumer.org/ | Civil-society advocacy | Search result located; historical article requires date/full-page verification | Potential lead for reported consumer complaints about counterfeit devices, spare parts, invoices and remedies | Do not use its prevalence language as a measured national estimate; its legal reference contains a conflicting law number and must not be repeated without primary-text checking |
| R20-010 | Dataxis Yemen OTT report page | Commercial market scan | Metadata only | Identifies a potential source for subscription/video market data | Do not cite as inspected evidence or quote figures until the underlying report is obtained and methodology is assessed |

## 2. Key analytical additions

### Domain J — professional/local services
Two official portals demonstrate that some professional-service verification and registration functions are digitally represented:
- Medical Council portal: practitioner directory, licence-status/validity information, professional classification and complaint/grievance pathways are described.
- Public Works and Roads portal: contractor and engineering-office classification services are described.

These are **institutional capability and service-description observations**, not proof of complete registers or verified provider outcomes. A field audit should test a sample of provider records, licence validity, location, update date, search accuracy and complaint handling.

### Domain G — tourism/accommodation
A CSO publication contains a historical governorate/star-category table of operating hotel beds for 2020–2021. This is more direct than relying only on national tourism macro indicators, but it is too old to describe current 2026 inventory. The CSO arrivals/departures page explains a collection method but currently exposes no tables/metadata on that page. The 2026 hotel-resilience study's lack of a current official four-star hotel registry remains consistent with this data-access problem.

### Domain I — devices/electronics
ITU-T Q.5054 provides an international consumer-centric framework for counterfeit/stolen ICT devices. It helps specify variables (invoice, warranty, device identity, after-sales support and remedy), but it cannot estimate Yemen's counterfeit prevalence. Yemen-specific complaint reports remain advocacy/qualitative leads, not representative market measurements.

### Domain H — digital services
The Dataxis OTT page is a paid-report lead only. No direct Yemen-specific dataset was obtained in this round for subscription activation, payment success, account eligibility, renewals, cancellations, refunds or digital-content access. Domain H therefore remains a critical empirical gap.

### Domain A — administrative boundaries
The COD-AB catalogue gives a defensible source trail for ADM1/ADM2 and a stated source review date. However, the raw geometry has not been downloaded or validated. No analysis should claim a completed GIS validation or treat 22/335 counts as proof of current legal boundaries without further verification.

## 3. Next actions

1. Download the original COD-AB GeoPackage/Shapefile/GeoJSON from HDX in a network-enabled environment; preserve the original archive and checksum.
2. Inspect CRS, geometry validity, feature counts, ADM0/1/2 P-codes, duplicates, parent-child joins, topology and name variants; record software versions and all repairs.
3. Obtain the full CSO 2020–2021 culture/tourism bulletin and extract every relevant hotel table with page/table IDs, units, missingness and geographic coverage.
4. Audit the Medical Council and Public Works portals using a defined sample and timestamp; distinguish directory listing, licence status and actual provider activity.
5. Seek an accessible, independently appraisable Yemen OTT/digital-subscription source; otherwise record the evidence gap rather than estimate the market.
6. Retrieve the underlying Dataxis report only if legitimate access is available; do not infer figures from its product page.

## 4. Integrity statement

This round adds official portal descriptions, historical statistical-table evidence, technical guidance and data-catalogue metadata. It does not close the empirical gaps in current tourism inventory, professional-service quality, device authenticity prevalence, digital-service transaction access or validated administrative geometry. No Scopus, Web of Science, IEEE Xplore or ACM Digital Library search/export is claimed.
