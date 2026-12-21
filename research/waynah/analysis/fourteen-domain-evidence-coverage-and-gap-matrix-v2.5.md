# WAYNAH — Fourteen-Domain Evidence Coverage and Research Gap Matrix v2.5
**Date:** 2026-12-21  
**Research ID:** MGHAL-RESEARCH-002  
**Basis:** Cumulative matrix v2.4, Source Retrieval Round 32, Evidence Extraction Round 27, and COD-AB retrieval attempt Round 32.

## 1. Version 2.1 changes
- **L — Consumer redress:** Added two government-published complaint-channel leads: an indexed Ministry complaints portal with reference tracking and the RSD mobile platform announced in Aden on 15 January 2026 for the liberated governorates. No processing or resolution outcomes were retrieved.
- **E — Postal delivery:** Rechecked Yemen Post's published business-shipping page; it advertises 12–48 hours within capital/governorate centres and 24–72 hours between governorates. These are service claims, not measured KPIs.
- **C — Cross-border trade:** Added DHL's January 2019 Yemen customs guide describing broker-mediated clearance and documentation. It is historical provider guidance and not current customs policy.

## 2. Updated fourteen-domain matrix

| Domain | Evidence status | Round 27 contribution | Remaining critical gap |
|---|---|---|---|
| A — Geography, places, addresses | Official ADM1/ADM2 metadata trail; raw GIS unvalidated | No material upgrade | Raw COD-AB geometry, CRS, topology and P-code validation; lower-level gazetteer and address/place ground truth |
| B — Local commerce and markets | Moderate consumer-intention and case evidence; weak transaction-level evidence | No material upgrade | Representative merchant/consumer data, transactions, price/stock accuracy, returns and complaint outcomes |
| C — International trade and assisted purchasing | Moderate institutional/context evidence; weak household parcel and transaction-outcome evidence | CSO/IMF foreign-trade data-lineage metadata; UN Panel S/2025/650 Aden port vessel/cargo context; ACD circular remains bounded to issuing port | Current harmonized customs rules/fees, household parcel journeys, clearance outcomes, assisted-purchase models and success/failure |
| D — Payments and financial services | Moderate localized survey evidence; weak transaction evidence | No material upgrade | Provider/agent coverage, actual transaction logs, failures, refunds, disputes and settlement outcomes |
| E — Orders, delivery and shipping | Moderate contextual/case evidence; weak commercial performance measurement | Yemen Post currently indexed page advertises business-shipping windows of 12–48h within centres and 24–72h between governorates | Independently measured delivery times, route coverage, on-time rates, parcel loss, returns, COD settlement and customer outcomes |
| F — Education and academic resources | Moderate contextual education evidence plus stronger higher-education studies; institutional programme outputs now added | UNICEF 2025 flagship report, Feb 2026 situation article and end-year 2025 programme-output text; no new primary study | Current comparable enrolment/attendance series, school/TVET/adult learning, household digital-resource access, rural/offline access, platform task completion and outcome data |
| G — Travel, tourism and accommodation | Weak to moderate historical/incomplete official statistics | No material upgrade | Current verified accommodation registry, occupancy, booking and service outcomes |
| H — Digital services and virtual products | Weak-to-moderate provider availability/context; payment outcomes weak | No material upgrade | Country-specific billing success, renewals, refunds, payout and service continuity |
| I — Technology, devices and electronics | Weak; local issue signals documented | No material upgrade | Verified product testing, market prevalence, repair quality, warranty fulfilment, spare parts and complaint dataset |
| J — Professional and local services | Weak to moderate category-specific evidence; no comprehensive verified national directory | MOIT individual CPA licensing service describes eligibility/documents and Mobile Money payment method; not proof of completed online licensing or complete register | Record-level directory completeness, licence freshness, practitioner counts, geographic coverage and service outcomes |
| K — Work and economic opportunities | Moderate contextual and sector evidence | No material upgrade | Earnings, paid-work continuity, contracts, payout success and regional labour outcomes |
| L — Trust, governance and consumer protection | Moderate legal/context base; weak enforcement outcomes | Two government-published digital complaint-channel leads; RSD announcement scopes service to liberated governorates | Case-level complaint data, acknowledgement/processing times, resolution, remedies, appeals, enforcement and geographic coverage |
| M — UX and digital inclusion | Stronger construct-level base; online coverage bias persists | Complaint reference tracking is a relevant workflow design pattern, but not evaluated | Offline/non-user testing, low-bandwidth completion, accessibility and representative usability |
| N — Privacy, security and integration | Moderate context/standards; weak local implementation evidence | No material upgrade | Local technical controls, data retention, breach response, interoperability and compliance audits |

## 3. Evidence interpretation rules
1. Ministry portal search-index descriptions do not prove that a complaint workflow is currently operational; test only with authorized, non-sensitive use if field verification is later approved.
2. RSD's January 2026 announcement explicitly describes coverage across liberated governorates; do not generalize to all Yemen.
3. Do not merge separate government portals without verifying authority, jurisdiction, interoperability and shared case records.
4. Complaint-channel existence does not establish case resolution, enforcement or consumer compensation.
5. Yemen Post's published 12–48h/24–72h windows are advertised service claims, not observed delivery performance.
6. DHL customs guide is dated January 2019; its fee bands, thresholds, gateway status and process details must not be treated as current.
7. Humanitarian freight delays remain distinct from commercial parcel outcomes.

## 4. Priority next work
1. Obtain public, aggregate complaint statistics and case-disposition data from the responsible authorities; do not collect personal complainant data.
2. Revalidate current customs requirements with primary Yemeni customs authorities and current carrier documentation before any present-day cost estimate.
3. Seek route-level Yemen Post or courier delivery data, not just published delivery windows.
4. Continue free COD-AB retrieval and document any access failure; raw geometry remains a hard blocker.
5. Formal database exports, deduplication and screening remain prerequisites for PRISMA and exhaustive-review claims.

## 5. Readiness
Matrix v2.1 is a cumulative provisional evidence map. New sources clarify complaint-channel design and provider-published logistics terms but do not establish current operational outcomes or nationwide coverage. Research Completion Gate v0.6 remains open.


## Version 2.2 addendum — Round 28 and parallel workstreams

- **A — Geography:** A third-party CC BY 4.0 administrative dataset contains 22 governorates and 335 districts. In-memory JSON checks found unique IDs/codes, complete bilingual names, all parent references resolving, child counts matching and numeric coordinates for all 357 records. It contains no polygons and no per-district source provenance; it is not official COD-AB. G9 remains blocked.
- **C — Cross-border trade:** The Customs Authority-hosted text of Customs Law 14/1990 as amended in 2010, Article 53, expressly refers postal correspondence/parcels to Arab/international postal agreements and applicable domestic law. The Authority's personal-import page describes a workflow for personal-use goods/packages. Current amendments and the full scope of implementation remain to be checked.
- **D/N — Digital customs:** Articles 55/55 bis/56 and 82 bis in the published customs-law text include provisions for electronic declarations/data exchange and electronic payment, subject to Authority instructions. This is legal permission, not proof of operational consumer-facing services.
- **E — Postal services:** Yemen Post's personal-parcel page advertises tracking, insurance, customs handling and delivery windows. Direct page retrieval was unavailable and no actual shipment KPI data were retrieved; treat as provider statements only.
- **C — ACD:** ACD Yemen portal claims a mandatory advance cargo declaration for containerized shipments; primary legal basis and operator authority remain unverified, so it is not used as a legal finding.

### Updated priority gaps
1. Obtain official COD-AB raw geometry and perform CRS, geometry, topology and P-code checks.
2. Obtain route-level postal/courier shipment records and aggregate customs processing data.
3. Verify current customs amendments and implementing decisions.
4. Complete formal database exports, deduplication and screening before PRISMA accounting.


## Version 2.3 addendum — Round 29

**Basis update:** Round 29 retrieval and evidence extraction; this addendum supplements the earlier Round 27/28 content and does not erase historical notes.

| Domain | New evidence | Revised interpretation | Remaining gap |
|---|---|---|---|
| A — Geography | No new authoritative geometry; Round 30 retrieval retry still failed | Secondary 22/335 point dataset remains structural-only | Official COD-AB raw geometry, CRS, topology and P-code validation |
| B — Local commerce | No new representative transaction evidence | Prior evidence status unchanged | Merchant/consumer transaction and price/stock/returns data |
| C — International trade | Aden Gulf of Aden Ports Corporation circular (24 Sep 2024) establishes ACD scope for its container traffic from 1 Jan 2025 | Primary operational circular, geographically and operationally bounded | Other ports, air freight, postal parcels, compliance, fees paid and clearance outcomes |
| D — Payments | CBY Aden first-half 2025 payment-system graphic reports cards, ATMs, POS, POS transactions, wallet products/subscribers and currency-specific values | Official administrative snapshot; do not equate registered/subscriber counts with active unique users or national access | Definitions, territorial coverage, failures, fees, merchant acceptance, interoperability and transaction-level outcomes |
| E — Orders and delivery | ACD circular adds a container process within Aden corporation ports | Port-container process is distinct from last-mile parcel delivery | Shipment-level delivery, customs delay, failed delivery, loss, returns and COD settlement |
| I — Devices/electronics | Ministry consumer-protection executive regulation includes warranty, maintenance, spare-parts and remedy provisions; advocacy sources identify issue signals | Formal obligations and issue signals only | Compliance, repair turnaround, parts availability, warranty rejection and consumer remedy outcomes |
| L — Trust/consumer protection | More detailed invoice, warranty and after-sales obligations identified in the Ministry-hosted regulation | Legal protections exist in the inspected text; enforcement remains unmeasured | Current consolidated legal text, implementation, complaint outcomes, remedies and appeals |
| Remaining domains F, G, H, J, K, M, N | No material upgrade in Round 29 | Prior evidence classifications remain | Domain-specific empirical gaps in the prior matrix |

### Interpretation controls
1. CBY system counts must retain the report's period, publisher and territorial uncertainty; no active-user rate is inferred.
2. Currency-specific transaction values must not be added or compared without an explicit conversion date and method.
3. The ACD circular is limited to the issuing port corporation and container traffic; do not generalize it to every Yemeni port or postal parcel.
4. The Ministry-hosted regulation is a legal source, not evidence of compliance or remedy outcomes; verify its current consolidated status before legal publication.
5. The ACD operator fee page is not a statutory tariff unless corroborated by a primary tariff instrument.
6. Round 30 COD-AB retry did not retrieve raw bytes; G9 remains blocked.

**Current decision:** Evidence coverage is improved for D, I, L and a bounded part of C/E. No domain is declared fully closed solely on this update.


## Version 2.4 addendum — Round 31 education and official statistics

### F — Education and academic resources
Round 31 adds UNICEF's September 2025 *Building Futures* report (including a reported 3.7 million children aged 5–17 out of school by 2024), UNICEF's 10 February 2026 article (3.2 million, attributed to the 2025 HNRP but without an age denominator in the article), and UNICEF's end-year 2025 humanitarian report with programme/partner-reported education outputs. These are institutional synthesis and programme sources, not new primary surveys.

**Revised assessment:** Contextual evidence on education disruption and institutional programme reach is stronger. Evidence measuring digital access to learning resources, household task completion, online learning continuity, payment success for education services, and inclusion of offline/non-user populations remains weak.

### G — Travel, tourism and accommodation
CSO's arrivals/departures page was revalidated. It describes collection of arrivals/departures through land, sea and air ports, but statistical tables and indicator metadata remain marked “Coming soon”; specialized surveys are described as future work. This confirms a public data-availability limitation, not a new tourism time series.

### Official statistical publication retrieval
CSO announced its 2023 Annual Statistical Book on 3 September 2026 and linked an official PDF. The PDF could not be retrieved through the available interface; no figures are extracted or used. Treat the book as a high-priority retrieval lead only.

### Interpretation controls
1. Do not merge the 3.7m and 3.2m out-of-school estimates into a trend without harmonized age range, reference date, source method and geography.
2. Do not add programme reach counts or infer unique beneficiaries where indicator overlap is unknown.
3. Do not treat humanitarian education reach as proof of digital learning access or platform use.
4. Do not extract figures from the CSO yearbook until the PDF and relevant tables are inspected.


## Version 2.5 addendum — Round 32 trade, professional licensing and port activity

### C — International trade and assisted purchasing
CSO describes a customs-derived foreign-trade data pipeline, with monthly fields for commodity, registration date, quantity, value, origin, customs type and trade type, and quarterly/annual outputs. Its public page displays releases only through 2017–2021. IMF metadata records coverage and methodology differences between Customs and CSO series, including oil-sector exclusions in Customs data and origin-versus-destination treatment. This materially improves understanding of data provenance and comparability risks, but does not provide current parcel-level or transaction-level data.

### E — Orders, delivery and shipping
UN Security Council Panel of Experts report S/2025/650 paragraph 94 reports 187 Aden vessel calls carrying 920,394 tonnes in Jan–Jun 2024 and 265 calls carrying 1,266,896 tonnes in Jan–Jun 2025. The report situates the increase in the context of vessel diversion to Aden after Hudaydah port was affected. This is one-port maritime activity context, not national trade throughput, parcel volumes, courier delivery times or service quality.

### J — Professional and local services
MOIT's individual CPA licensing service page specifies eligibility, documents and a Mobile Money payment method. Duration and fee fields are blank, and the generic portal flow contains a potentially non-specific business-name reservation step. This supports the existence of a published licensing-service description, not a verified live transaction, approved-licence count or comprehensive national directory.

### D — Payments
A government CPA licensing page lists Mobile Money as one payment method. This is an advertised service option, not evidence of transaction completion, adoption, merchant acceptance or payment success.

### Interpretation controls
1. Preserve CSO/Customs series definitions and the IMF's noted methodological differences; do not compare totals without aligning coverage and reference period.
2. CSO's stated monthly form fields do not imply public access to transaction-level data.
3. Aden vessel/cargo data must not be generalized to all Yemeni ports or parcel delivery.
4. A service page listing Mobile Money does not establish actual payment completion or adoption.
5. A licensing-service description is not a professional directory or proof of licence validity.

**Current decision:** Round 32 improves C/E/J context and D service-workflow description; no domain is closed by this evidence.
