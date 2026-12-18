# WAYNAH — Fourteen-Domain Evidence Coverage and Research Gap Matrix v1.4
**Research ID:** MGHAL-RESEARCH-002  
**Assessment date:** 2026-12-18  
**Basis:** Matrix v1.3; retrieval round 20; evidence extraction rounds 1–18; preliminary methodological appraisal v0.5; source-claim verification log v0.2.  
**Purpose:** Update the research-management view of evidence coverage without presenting the candidate inventory as an exhaustive literature search.

## 1. Version 1.4 changes

- **A — Geography:** COD-AB catalogue metadata is now traceable to OCHA/CSO with ADM1 22 governorates and ADM2 335 districts, source geometry created 2023-10-09 and catalogue review date 2024-12-23. Raw geometry is still not downloaded or validated. No change to the lower-level geography gap.
- **G — Tourism:** A CSO statistical bulletin table for operating hotel beds by governorate/star category for 2020–2021 has been located. It is a historical data lead, not current inventory. CSO arrivals/departures methodology is described, but tables/metadata are still marked forthcoming on the inspected page.
- **H — Digital services:** A commercial OTT market-report page was found, but the underlying report was not accessed. No independent empirical evidence on subscription activation, payment completion, account eligibility, renewals, refunds or digital-content access was added. Critical gap remains.
- **I — Devices:** ITU-T Q.5054 provides consumer/device-authenticity and after-sales constructs. Yemen-specific consumer complaints remain qualitative/advocacy leads, not prevalence data.
- **J — Professional services:** Official Medical Council and Ministry of Public Works portals describe practitioner directories and contractor/engineering-office classification services. This improves the institutional-source base but does not establish directory completeness, licence validity across providers, actual activity or service quality.

## 2. Updated domain status

| Domain | Status at v1.4 | Evidence change in round 20 | Remaining principal gap |
|---|---|---|---|
| A — Geography, places, addresses | Stronger for ADM1/ADM2 metadata and methods; weak for lower-level place/address truth | Official COD-AB metadata trail clarified | Raw geometry, CRS/topology/P-code validation, ADM3+ and authoritative gazetteer |
| B — Local commerce and markets | Stronger preliminary empirical base with sample/overlap caveats | No material change | Representative non-user/merchant evidence, transactions, stock and price data |
| C — International trade and assisted purchasing | Weak to moderate | No material change | Current legal/customs journey, parcel costs/delays, consumer-level evidence |
| D — Payments and financial services | Stronger legal and Sana'a-focused empirical base | No material change | Provider licence-to-service mapping, national agent coverage, observed transactions and complaints |
| E — Orders, delivery, shipping | Moderate road/context evidence; critical commercial-performance gap | No material change | Independently measured commercial last-mile performance |
| F — Education and academic resources | Stronger higher-education evidence; weak school/TVET/adult coverage | No material change | Current national and offline learner evidence |
| G — Travel, tourism, accommodation | Weak to moderate historical/contextual base | CSO hotel-bed table lead (2020–2021); CSO arrivals/departures method page | Full bulletin extraction, current registry/inventory, occupancy and digital booking evidence |
| H — Digital services and virtual products | Critical gap | Paid OTT report lead only; no report data retrieved | Yemen-specific access, payment, platform eligibility, subscription and refund evidence |
| I — Technology, devices and electronics | Weak | ITU device-authenticity/after-sales framework; local advocacy lead | Representative authenticity/repair/warranty/inspection and complaint data |
| J — Professional and local services | Weak, with stronger official portal leads | Medical practitioner directory and contractor/engineering classification portals | Register completeness, current credential verification, provider activity, quality and complaint outcomes |
| K — Employment and economic opportunities | Moderate macro/SME/livelihood context | No material change | Platform-mediated work, remote hiring and actual payout evidence |
| L — Trust, governance, consumer protection | Stronger formal rules; weak outcomes | Medical professional complaint routes described; not measured | Enforcement, complaint resolution, compensation and consumer awareness |
| M — UX and digital inclusion | Stronger survey/intent evidence; weak observed task completion | New portal/directory use cases and device variables identified | Low-bandwidth, accessibility, disability, offline/non-user task testing |
| N — Privacy, security and integration | Sectoral legal/technical evidence; cross-sector implementation gap | Device-identity and official directory data risks made more explicit | Private-sector privacy scope, retention, access control, breach response and interoperability evidence |

## 3. Important distinctions preserved

1. Official portal presence is not proof of complete or current provider records.
2. A licence directory is not proof of provider activity, quality or complaint resolution.
3. Hotel-bed counts from 2020–2021 are not current 2026 hotel capacity.
4. A market-research product page is not the underlying dataset or an independently appraised finding.
5. An international technical recommendation defines constructs; it does not measure Yemen prevalence or implementation.
6. COD-AB catalogue metadata is not raw geometry validation or a legal determination of current boundaries.
7. No empirical inference is made from absence of a publicly accessible dataset alone.

## 4. Updated next priorities

### Priority 1 — raw spatial data
- Obtain COD-AB raw files from HDX in a network-enabled environment.
- Preserve archive, URL, access date, licence text and SHA-256.
- Validate feature counts, CRS, geometry validity, ADM0/1/2 identifiers, P-codes, duplicates, parent-child joins and topology.
- Compare with a second boundary source only after licensing and vintage review; retain disagreements rather than silently replacing geometry.

### Priority 2 — official tourism statistics
- Download the complete CSO 2020–2021 culture/tourism bulletin.
- Extract all accommodation tables with page, table, unit, reference year, governorate and missing-value conventions.
- Seek later annual bulletins and metadata; do not extrapolate 2021 values to 2026.

### Priority 3 — professional registries
- Test Medical Council and contractor/engineering portals using a predeclared sample.
- Record query terms, timestamp, returned fields, licence status/date, location coverage, duplicates, broken records and accessibility.
- Do not publish identifiable personal practitioner data; use aggregated audit results and ethics review.

### Priority 4 — critical domains
- H: pursue platform terms and country eligibility, payment/payout, refund and subscription evidence; no market-size claim without underlying data.
- I: seek customs/inspection/standards and consumer complaint datasets; separate counterfeit prevalence from reported complaints.
- C/E: pursue customs and commercial shipment data rather than converting humanitarian corridor information into courier performance.

### Priority 5 — formal literature search and appraisal
- Execute database-specific searches and preserve original exports.
- Deduplicate using DOI/title/author/year and manually resolve near-duplicates.
- Complete title/abstract and full-text screening with exclusion reasons.
- Apply design-specific quality tools only after inclusion set is established.

## 5. Readiness

The evidence map is more developed, but the study is **not ready for final results or a complete manuscript**. Formal database exports, deduplication, screening, full-text eligibility, comprehensive appraisal, raw spatial validation and direct evidence in H/I/J/C/E remain incomplete.

**Integrity statement:** v1.4 is a cumulative evidence-management update, not a final systematic review, not a completed PRISMA flow and not proof of literature absence.
