# WAYNAH — Fourteen-Domain Evidence Coverage and Research Gap Matrix v2.7
**Date:** 2026-12-21  
**Research ID:** MGHAL-RESEARCH-002  
**Basis:** Cumulative matrix v2.6, Source Retrieval Round 34, Evidence Extraction Round 29, and screening crosswalk v0.1.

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


## Version 2.6 addendum — Round 33 government digital-service maturity and Yemen studies

### L/M/N — Trust, governance, UX and privacy
ESCWA's primary GEMS-2024 report gives Yemen an overall score of 0.04, based on only 4 assessed government services across 7 institutions (3 education services and 1 utilities service). Its pillars are 0.04 for service availability/development, 0.04 for use/user satisfaction and 0.08 for public reach. GEMS covers government services only; it does not measure private-sector transport, tourism, marketplaces or general digital adoption. Treat this as a narrow institutional assessment, not a national citizen survey.

UN DESA's separate EGDI page now displays the 2026 Yemen score 0.2473/rank 185 of 194; 2024 score 0.2317/rank 185; 2022 score 0.2899/rank 178. EGDI is a composite national index and must not be conflated with GEMS. The 2026 score is higher than the 2024 score, while the displayed rank is unchanged.

Bawazir & Ateş (2023) adds a full-text qualitative study of 12 public employees in four ministries, all male, recruited through snowball sampling, with an explicit ethics approval and eight themes of e-government barriers. This improves institutional perspective evidence but not citizen-level service outcomes or national representativeness.

Al-Gori (2024) is a full-text documentary review of studies, reports, indicators and international experiences; it adds synthesis but no original sample. Al-Hawri (2026) is a descriptive comparative secondary analysis and uses ESCWA/UN index material; use the primary ESCWA and UN sources for index figures.

### B/C/D/E — E-commerce ecosystem and service access
Al-Ahnomi (2022) adds nine targeted interviews with entrepreneurs, website/app owners, experts and CSOs, alongside ministry visits and desk review. It is valuable qualitative context, not a representative market survey. Its reported 100 e-marketing commercial registers refer to the Sana'a ministry through 2021, not all Yemen or active online businesses.

### A/F/J/N — Geospatial student information systems
Bazarah (2020) describes a GIS student-data management system case study in Yemen and qualitative focus-group evaluation, but only the abstract was accessible. Al-Aghbari et al. (2015) provides an abstract-level historical e-government readiness study whose data end in 2014. Both remain full-text retrieval issues and are not yet included in full-text synthesis.

### Revised evidence boundaries
1. GEMS 0.04 is not the UN EGDI; the indices measure different constructs and populations/units.
2. GEMS covered 4 services/7 institutions in Yemen; do not infer that all ministries/services were assessed.
3. UN DESA EGDI is a composite index, not a direct service-performance or user-satisfaction rate.
4. Bawazir & Ateş is a 12-person, all-male, snowball sample of public employees from four ministries; it is not representative of all public servants or citizens.
5. Al-Gori and Al-Hawri are secondary/documentary analyses; do not count their cited figures as independent observations.
6. Al-Ahnomi's 100 registration figure is a dated Sana'a-only administrative claim and not a current national count.
7. Abstract-only Bazarah and Al-Aghbari records must not be treated as full-text included studies.

**Current decision:** Domain L/M/N institutional evidence is stronger; direct citizen task completion, private-sector services, service-level performance, accessibility testing and digital exclusion remain unmeasured.


## Version 2.7 addendum — Round 34 prior literature map and backward citation leads

Aleryani (2020) is an existing Yemen-specific narrative thematic review of e-government literature from 2007–2020. It reports 41 works from two search stages and classifies 170 keywords into 72 unique terms and four domains: e-government model; implementation/infrastructure/ICT; readiness/awareness/adoption/participation; and services/challenges/security/transparency.

This source adds an important prior-literature baseline for domains D/F/B/K/J/L/M/N. Its 41 reported records are backward-citation leads, not new current-study inclusions or 41 peer-reviewed independent empirical studies. The review includes at least three PhD theses and two master's dissertations, is English-only and online-accessible, and does not provide raw database exports, per-database counts, complete deduplication or exclusion logs.

### Implications for the fourteen-domain model
- L/M/N: the prior four-domain model covers public-sector governance, readiness, services and security, but not the full cross-sectoral privacy/interoperability and citizen-task evidence needed here.
- D: prior internet/mobile banking studies provide a substantial historical lead set; verify whether related Al-Ajam & Nor papers use overlapping samples.
- F: prior e-learning/mobile-learning studies provide a historical lead set, but many are institution-specific and pre-2020.
- B/K: prior SME e-business and G2C e-commerce studies add leads for enterprise adoption and digital commerce.
- J: telehealth model research is a category-specific service lead.
- A: the review does not constitute evidence for national geospatial address/place coverage.

### Evidence status
No evidence coverage rating is upgraded merely because 41 leads appear in the prior review. Individual sources must be retrieved, checked for canonical metadata and sample dependence, and appraised before they enter the evidence synthesis. The review itself is not a replacement for the current fourteen-domain search protocol.



## Version 2.8 addendum — Tourism and backward-citation verification update (2026-12-23)

### G — Travel, tourism and accommodation: corrected evidence position

The earlier v2.7 assessment of “weak to moderate historical/incomplete official statistics” is supplemented by five Yemen-specific tourism/hospitality records surfaced in the 2026-12-22 supplemental discovery batch and checked against publisher/institutional pages:

1. **Mahfouz (2019), Aden travel agencies:** descriptive-analytical survey of 39 workers; directly addresses internet use in tourism-service marketing. It is the most directly relevant item for digital tourism marketing, but it is localized to Aden and is not evidence of national booking-platform use.
2. **Al-Sanabani (2024), Ibb tourism economy:** descriptive-analytical case study of tourism's possible economic contribution in Ibb. It supports tourism-sector context, not digital booking or platform adoption.
3. **Al-Khazan (2024), tourism-promotion policy:** descriptive-analytical study with a census of 30 Tourism Promotion Council officials in Sana'a. It supports institutional/promotion policy context, not platform functionality.
4. **Qasim (2025), security constraints and tourism:** historical/descriptive/analytical discussion of tourism barriers over 1990–2023. It is context evidence, not digital-service evaluation.
5. **Al-Salemia & Ahmad (2026), hotel resilience:** qualitative case study with semi-structured interviews involving 20 four-star hotel general managers across differing geographic/political contexts. It supports hospitality resilience under conflict, not a digital booking journey unless the full text specifically documents such a construct.

**Revised G status:** Yemen-specific tourism and hospitality literature is present; the prior suggestion of a literature-free domain is rejected. The narrower unresolved gap concerns evidence for an integrated user journey spanning travel discovery, verified accommodation, availability, online booking, digital payment, transport coordination and post-booking support across Yemen. Do not claim that no digital tourism work exists; state that the retrieved set does not establish this integrated national journey.

Primary publisher/source records:
- https://asjp.cerist.dz/en/article/102252
- https://journal.tu.edu.ye/index.php/artsmain/article/view/2100
- https://journals.su.edu.ye/index.php/jhs/ar/article/view/837
- https://journals.su.edu.ye/index.php/jhs/ar/article/view/1537
- https://www.tandfonline.com/doi/full/10.1080/23311975.2026.2731709

### B, D, F, H, I, J, K, M, N — historical evidence leads from Aleryani (2020)

The backward-citation audit v1.2 has improved bibliographic identification for several older Yemen studies. Relevant leads include:
- **B/K:** G2C e-commerce and SME e-business adoption (ALERYANI-13, 30, 31).
- **D:** internet banking and mobile banking adoption (ALERYANI-18, 21, 22, 23, 25, 26, 27, 40, 41).
- **F/M:** e-learning/mobile-learning and student readiness (ALERYANI-24, 28, 33, 35, 36, 37, 38).
- **H/J:** telehealth model literature (ALERYANI-29), category-specific only.
- **I/M/N:** internet use, e-government readiness, information security and employee technology acceptance (ALERYANI-05, 08, 09, 14, 19, 32, 34, 39).

These are backward-citation leads. They do not automatically become included studies or upgrade domain evidence strength. Full-text screening, sample independence, source quality and relevance to the current study's eligibility criteria remain open. Several papers are institution-specific, old, conceptual, or restricted to public-sector settings.

### New controls
1. Keep peer-reviewed articles, conference papers, theses, policy reports, datasets and author-uploaded copies as separate evidence classes.
2. Treat publisher metadata as bibliographic evidence, not proof of methodological quality.
3. Do not count a study's abstract/sample claims as independently verified unless the relevant full text was inspected.
4. Do not infer a current service or platform from historical technology-adoption studies.
5. No domain is declared closed by this addendum.

**Decision:** G's literature-discovery status is corrected; the 14-domain matrix remains provisional and all outcome/data gaps remain open.


---

## Addendum v2.9 — Evidence reconciliation on 2026-12-23

This addendum preserves all prior rows and judgments in v2.8. It records only evidence changes established in this execution pass.

| Domain | New/confirmed evidence | Accepted inference | Limitation / remaining gap | Current status |
|---|---|---|---|---|
| A — Geography, places, addresses | Four COD-AB originals exist; actual SHA-256 matches Manifest; first CI run confirms counts, EPSG:4326, polygon validity, P-code uniqueness, parent-child links and admin0 coverage | COD-AB administrative polygon layers are a real, reproducible source for administrative geography, subject to strict cross-format adjudication | First run's geometry-parity test is invalid as a gate; metric rerun pending. HOTOSM raw files not present in repository | B |
| C — International trade and assisted purchasing | Consumer-protection law verified; customs-law Art. 53 text located | Statutory text can inform the legal context | Current customs-law status/amendment chain unresolved; no transaction sample | C |
| D — Payments and financial services | Law 40/2006 primary text verified; WYN-ADD-013 e-wallet intention study found in existing PDF and appraised | Sana'a sample evidence links perceived usefulness, norms, trust and ease to stated intention | No actual wallet transaction data; Findex weighted microdata not yet analyzed; study not nationally representative | B |
| E — Orders, delivery and shipping | HOTOSM Yemen roads/buildings dataset pages and prior inventory identified | OpenStreetMap-derived layers are available as public sources | No raw HOTOSM file locally validated; no actual delivery cost/time dataset | C |
| I — Technology, devices and electronics | MICS 2022–2023 household mobile-phone ownership 88.4%, computer ownership 5.2% | Household ICT asset context only | Not individual ownership, internet use or sex-disaggregated device ownership | B |
| L — Trust, governance and consumer protection | Law 46/2008 Arts. 4(a), 5, 6, 7 and 9 verified; Ministry lists law In Force | Legal scope includes electronic commerce and consumer disclosure/rights duties | Enforcement and remedies in practice not measured; regulation scan metadata needs visual verification | B |
| M — UX and digital inclusion | ITU Yemen internet use 18% (2022), Yemen female/male values N/A; MICS household ICT data; WYN-ADD-013 intention study | Evidence supports bounded context and intention factors | No Yemen national sex-disaggregated internet/digital-skill/service-use measures in reviewed data | C |
| N — Privacy, security and integration | Law 40/2006 electronic records/payment provisions verified | Statutory electronic-payment/security context can be cited | Comprehensive current data-protection legal position and implementation not verified | C |

Domains B, F, G, H, J and K retain their prior v2.8 evidence and limitations; this pass did not establish a new complete closure for those domains. No domain is promoted to A solely because a source was found.

## G9 evidence status correction — 2026-12-23

This dated correction supersedes earlier statements in this matrix that the strict COD-AB rerun was pending or G9 was blocked solely because no rerun existed. Strict run [51201521636](https://github.com/mghalaosimi-web/mghal-research/actions/runs/51201521636) completed successfully; its runtime-generated JSON is in artifact [17607998026](https://github.com/mghalaosimi-web/mghal-research/actions/runs/51201521636/artifacts/17607998026). The implemented checks report matching feature counts across GeoJSON/SHP/GDB/XLSX, EPSG:4326, zero attribute/metric geometry mismatches under documented tolerances, and successful P-code, parent-child and topology checks.

**Current gate decision remains G9 Partial.** Adminlines record pairing still relies on row order rather than an order-independent feature key, and two Arabic-name fields are null in the source data. These limits prevent a full gate pass. All earlier pre-run descriptions in this matrix should be read as historical snapshots, not the current execution state.


## Addendum v2.10 — Bibliographic and full-text evidence update (2026-12-23)

This addendum extends v2.9 without rewriting prior historical assessments. Evidence IDs and full extraction details are retained in:
- `search/source-retrieval-round-36-2026-12-23.md`
- `extraction/evidence-extraction-round-37-2026-12-23.md`
- `extraction/spatial-accessibility-and-tourism-extraction-round-39-2026-12-23.md`

| Domain | New evidence added | What it supports | What it does not support | Revised evidence position |
|---|---|---|---|---|
| A — Geography, places, addresses | Al-Nowaira & Ghazwan (2026) Sana'a market distribution (209 markets/10 districts; fieldwork 2024; GIS; nearest-neighbour ratio 0.552, z=12.47, p<0.001); companion spatial-suitability abstract (8 criteria/AHP/weighted overlay); Al-Taiar et al. (2010) Taiz physical access study; Garber et al. (2020) national geospatial health-access model | Local commercial-market point distribution and methodological precedent for measuring network travel-time accessibility in Yemen | No commercial market travel-time surface, no verified 2026 market opening/stock status, no current national market accessibility, no validation of COD-AB or WAYNAH product data | Evidence improved for spatial methods and Sana'a market distribution; actual commercial accessibility remains a gap |
| B — Local commerce and markets | Sana'a 2026 market inventory | 209 mapped market points and distribution across ten districts in one city | Does not measure transactions, prices, stock, affordability, consumer usage, online discovery or service quality | Local supply-point context improved; transaction evidence remains weak |
| C — International trade and assisted purchasing | Alammar (2026) customs valuation survey (final n=180); IMF 2026 customs reform diagnostic; UN Global Survey 2025 Yemen paperless-trade profile | Customs employee perceptions and institutional trade-facilitation context; 2025 country profile reports paperless trade indicators | No household parcel journeys, current fees paid, customs clearance duration or shipment-level outcomes; customs employee survey is not customs transaction data | Institutional context improved; parcel-level/consumer evidence remains weak |
| D — Payments and financial services | Al-Maleh (2026) 28-observation balanced panel (4 units × 7 quarters, 2018 Q2–2019 Q4); R36-001 e-wallet readiness assessment (11 wallets); Bodhgire (2025) socio-demographic awareness/use candidate | Historical association between electronic-payment indicator and financial-inclusion indicator; localized provider-readiness and financial-awareness evidence | No causal effect, no current national adoption, no user-level transaction/failure/refund data, no gender-representative usage estimate | Yemen-specific evidence expanded, but actual usage and outcome evidence remains limited |
| E — Orders, delivery and shipping | No new direct commercial delivery dataset | No upgrade beyond existing provider statements and trade context | No measured delivery time, loss, return, route or COD settlement outcomes | Prior status unchanged |
| F — Education and academic resources | No new education outcome study in this round | Prior UNICEF/MICS and e-learning evidence remains available | No new digital-learning task or outcome data | Prior status unchanged |
| G — Travel, tourism and accommodation | Full-text retrieval of existing Mahfouz (2019) Aden tourism-agency survey WYN-ADD-001: population 47, 47 distributed, 42 returned, 3 excluded, n=39; 33 items/seven dimensions; online payment mean 2.59, virtual service elements weak | Localized historical evidence on agency-worker perceptions of internet-based tourism marketing and booking workflows | No customer-level booking completion, online payment logs, national coverage, current platform adoption or service fulfillment | Evidence improved from abstract-only to full-text inspected; localized/historical and self-reported |
| H — Digital services and virtual products | No new direct digital-service provider/outcome evidence | Prior status unchanged | No billing success, renewal, refund, payout or service continuity outcomes | Prior status unchanged |
| I — Technology, devices and electronics | No new device/repair/warranty outcome evidence | Prior status unchanged | No product authenticity, repair turnaround, spare-parts or warranty fulfilment data | Prior status unchanged |
| J — Professional and local services | No new comprehensive directory or service-outcome evidence | Prior licensing-service description remains | No record-level directory completeness, licence freshness or completed service outcomes | Prior status unchanged |
| K — Work and economic opportunities | Bodhgire (2025) financial-service awareness/use candidate may offer subgroup context; not a labour outcome study | Financial-service awareness among selected community groups | No earnings, job continuity, platform work, contracts or payouts | Prior status unchanged; no work outcome upgrade |
| L — Trust, governance and consumer protection | R36-006–009 legal/doctrinal papers on cybercrime, privacy of communications, electronic evidence and e-commerce data; R36-004/005 cybersecurity studies | Legal scholarship and bounded institutional cybersecurity perceptions/governance evidence | Doctrinal conclusions are not primary law; employee questionnaires are not independent technical audits or enforcement outcomes | Yemen-specific legal/organizational literature expanded; primary-law verification and enforcement evidence remain open |
| M — UX and digital inclusion | R36-013 displaced women's digital-gap context source; R36-002 financial-services awareness candidate; R36-005 single-ministry cybersecurity survey | Context-specific inclusion barriers and perceptions in selected groups | No representative current national gender digital-use estimate or user-level task-completion evidence | Context evidence expanded; national gender and UX outcome gaps remain |
| N — Privacy, security and integration | R36-001 e-wallet readiness; R36-004 government cybersecurity questionnaire (n=320); R36-005 MCIT case (n=30/70, 42.8% response, post-hoc power 0.42); R36-006/007 privacy/cybercrime legal scholarship; R36-008 electronic evidence | Local institutional perceptions, a bounded e-wallet security assessment, and doctrinal discussion of cybercrime/privacy/evidence | No independent security audit, incident dataset, breach response outcome, interoperability measurement or user trust outcome | Yemen-specific institutional/legal sources expanded; technical implementation remains unverified |

### Cross-domain quality and inference controls
1. Al-Maleh's 28-observation panel supports an association in 2018–2019, not a causal or current national claim.
2. The MCIT study's n=30, 42.8% response and post-hoc power 0.42 require cautious exploratory interpretation.
3. Alammar's 180 analyzed customs employees are not importers or shipment transactions; the stated 74% denominator differs from returned-questionnaire rate (185/230 = 80.4%).
4. Sana'a's 209 markets are mapped points, not evidence of accessibility, availability, price, stock or digital service use.
5. The 2010 and 2020 health-access papers are methodological analogues; they must not be cited as commercial-market outcomes.
6. Mahfouz's Aden tourism study is a small, historical, self-reported workforce study; do not generalize nationally.
7. Legal papers are secondary legal interpretation. Current law must be traced to official primary texts and amendments.
8. Publisher journal identity/ISSN and Crossref/OpenAlex journal-level indexing are not substitutes for article-level database exports or DOAJ verification.

### Formal status
No domain is closed. A/B/G have new spatial/tourism evidence; C/D/L/M/N have new institutional/legal candidates; E/F/H/I/J/K retain prior gaps. The matrix remains provisional pending full-corpus screening, appraisal and synthesis. No PRISMA counts are derived from this addendum.
