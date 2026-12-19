# WAYNAH — Fourteen-Domain Evidence Coverage and Research Gap Matrix v1.7
**Date:** 2026-12-19  
**Research ID:** MGHAL-RESEARCH-002  
**Basis:** Matrix v1.6; Source Retrieval Round 23 (HDX COD-AB API revalidation).  
**Purpose:** Update the geography evidence trail without overstating raw-data validation.

## 1. Version 1.7 changes

- **A — Geography:** HDX CKAN package and resource APIs were successfully queried. The current resource IDs, file sizes, metadata dates, license field and workbook structure were captured. HDX reports 22 ADM1 governorates and 335 ADM2 districts; workbook schema inspection reports ADM0/ADM1/ADM2, administrative lines and administrative points. Actual archive bytes remain inaccessible; no SHA-256 or local GIS validation exists.
- The older Round 22 GeoJSON and shapefile resource IDs are superseded by the current IDs in Round 23.
- The current package is described as ADM0–ADM2. A historical Admin3 layer was added and later removed; the historical caveat explicitly warns that the Admin3 shapefile was incomplete across governorates.
- No changes to domains B–N are inferred from this metadata-only round.

## 2. Domain status table

| Domain | Evidence status | Main evidence base | Remaining gap |
|---|---|---|---|
| A — Geography, places, addresses | Stronger official metadata/schema trail; raw geometry still unvalidated | HDX CKAN metadata; 22 ADM1/335 ADM2; workbook schema | Download original files; checksums; CRS, geometry, topology, P-code and parent-child validation; authoritative lower-level gazetteer |
| B — Local commerce and markets | Moderate consumer-intention/online behavior evidence; weak transaction evidence | Yemen online surveys and expert prioritization | Representative online/offline consumers and merchants; verified transaction, stock and price data |
| C — International trade and assisted purchasing | Weak to moderate | Contextual trade/logistics and policy evidence | Current customs/parcel journey, fees, delays, legal procedures and user-level evidence |
| D — Payments and financial services | Moderate localized adoption evidence; weak national transaction evidence | Sana'a women’s mobile-money case study (abstract-level methods pending); e-payment studies | Full methods, provider/agent coverage, actual transaction success/failure, refunds and disputes |
| E — Orders, delivery, shipping | Moderate infrastructure context; weak commercial performance evidence | Road/access studies and institutional logistics context | Commercial last-mile observations, cost, reliability, coverage and failed-delivery rates |
| F — Education and academic resources | Stronger higher-education evidence; incomplete broader coverage | Yemen e-learning studies and official education context | School, TVET, adult, rural/offline learner evidence |
| G — Travel, tourism, accommodation | Weak to moderate historical/incomplete official statistics | CSO and institutional tourism evidence | Current complete registry, verified operating inventory, occupancy and booking outcomes |
| H — Digital services and virtual products | Critical empirical gap | Limited indirect infrastructure/payment context | Country eligibility, subscriptions, payment/payout, renewal, refund, access and service continuity |
| I — Technology, devices and electronics | Weak | Technical standards and limited consumer-protection guidance | Yemen-specific device authenticity, repair, warranty, parts and complaint data |
| J — Professional and local services | Weak | Official portal leads and market-scan candidates | Register completeness, license validity, activity, coverage, quality and consumer outcomes |
| K — Employment and economic opportunities | Moderate macro/qualitative context; limited digital-work outcome evidence | Labour context, youth/SME studies, localized mobile-money evidence | Actual earnings, continuity, payout success and regional differences |
| L — Trust, governance, consumer protection | Moderate formal-law/context base; weak enforcement outcomes | Consumer protection law, legal sources, trust constructs | Awareness, complaint resolution, compensation, enforcement and incident data |
| M — UX and digital inclusion | Stronger construct-level evidence; online recruitment bias remains | MICS, infrastructure and online consumer studies | Offline/non-user testing, accessibility, low-bandwidth task completion and representative samples |
| N — Privacy, security and integration | Moderate contextual/technical evidence; weak local implementation evidence | Laws, technical standards and trust/privacy constructs | Technical controls, retention, breach response, legal compliance and interoperability audits |

## 3. Cross-study validity rules

1. Do not count potentially overlapping Murshed 395-person papers as independent samples.
2. Do not infer national behavior from online social-media or university-linked samples.
3. Do not generalize a Sana'a case study to all Yemeni women or governorates.
4. Do not equate purchase intention/adoption scales with completed purchases or payment transactions.
5. Do not treat expert rankings or platform descriptions as prevalence or performance measures.
6. Do not interpret explained variance as causal effect without a defensible causal design.
7. Do not treat HDX metadata or preview import as local geometry validation.
8. Do not infer complete Admin3/uzlah coverage from a historical, explicitly incomplete Admin3 layer.
9. Distinguish dataset metadata modification date, source boundary creation/edit date, humanitarian validity date and review date.

## 4. Priority retrieval and validation queue

1. Obtain official COD-AB XLSX and GeoJSON bytes through a network-enabled route; checksum and validate locally.
2. Retrieve the complete Al-Azazi & Al-Rafeeq (2024) article, pp. 30–72, and inspect sampling, response rate, instrument, model diagnostics and ethics.
3. Resolve overlap between the two Murshed 2023 publications using the 395-person survey.
4. Verify Al-Harazi et al. expert panel composition, participant count and selection process.
5. Strengthen domains C, E, H, I and J with primary and independently verifiable sources.
6. Obtain actual Scopus, Web of Science, IEEE Xplore and ACM DL exports before deduplication and PRISMA accounting.

## 5. Readiness

The evidence matrix remains preliminary and cumulative. Round 23 improves the official geography metadata trail but does not validate raw spatial data. The review is not ready for final results, PRISMA flow, exhaustive-coverage claims or a final manuscript.
