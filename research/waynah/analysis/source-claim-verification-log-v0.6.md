# WAYNAH — Source-Claim Verification Log v0.6
**Date:** 2026-12-20  
**Research ID:** MGHAL-RESEARCH-002  
**Supersedes:** v0.5 as the current cumulative claim log; prior versions retained.

## New claim-level records

| Claim | Source | Verified scope | Required handling | Status |
|---|---|---|---|---|
| YACPA homepage displays 83 practicing member companies, 344 practicing individuals and 1,319 non-practicing members | YACPA official homepage, https://yacpa.org/ | Organization-displayed categories/counts at retrieval; no explicit as-of date | Attribute to YACPA; do not present as independently audited or national labour statistics | Self-reported directory snapshot |
| YACPA operates an accountant lookup/member directory | YACPA homepage and linked member pages | Accountancy profession only | Verify individual record freshness and licence validity before asserting active status | Official professional-body portal |
| YACPA's older member page showed 146 pagination pages | YACPA member page, older crawl | Crawl-specific interface state; page marked beta | Do not treat as current directory size or current member count | Historical crawl observation |
| YACPA has professional governance/registry functions | IFAC Yemen member-country profile | Institutional description of professional-body role | Attribute to IFAC; check primary legal instruments before legal claims | Institutional context |
| Yemen Dental Association describes a dentist verification/location network | YDA Doctors' Network page | Association's own description; actual listing records not inspected | Do not treat “official and sole source” wording as independently verified exclusivity | Professional-body service description |
| Dentist contact details may become inaccurate | YDA Doctors' Network page | Association says details are member-supplied and may not remain accurate | Use as a source-specific data-freshness warning | Directly disclosed limitation |
| Sea Import Survey partner use: Aden port 85%, Hodeidah 54%, Aden airport 61.5%, Sana'a airport 53%, road via Shehen/Al-Wadea 31% | Yemen Logistics Cluster minutes, 16 Dec 2024 | Partner-reported survey percentages; denominator and mutual exclusivity not stated in passage | Use only as dated humanitarian partner context; do not infer consumer/importer market shares | Contextual operational report |
| Humanitarian partners reported sea/overland delays of 2–4 months | Yemen Logistics Cluster minutes, 16 Dec 2024 | Partner-reported 2024 delays | Do not convert into commercial courier or consumer parcel delivery times | Contextual operational report |
| Freight/insurance costs increased 190%–220% in Q4 2024 | Yemen Logistics Cluster minutes, 16 Dec 2024 | Partner-reported cost increase; comparison baseline details not fully specified in passage | Attribute to minutes and partner reports; do not generalize to all importers or 2026 costs | Contextual operational report |
| Logistics Cluster GNA had 39 survey responses and 15 follow-up interviews | Yemen Logistics Cluster minutes, 16 Dec 2024 | Partner GNA exercise; draft report awaiting clearance at meeting | Do not describe as a nationally representative survey | Operational survey summary |
| LogIE maps roads/crossings/airports/seaports access constraints with partner input | Logistics Cluster minutes and LogIE Yemen page | Humanitarian access information workflow | Not a consumer address, commercial courier or delivery-time dataset | Platform description |
| COD-AB contains validated local geometries and P-codes | FindGIS/HDX catalogue metadata | Metadata indicates 22 ADM1 governorates and 335 ADM2 districts; raw data unavailable here | Do not claim geometry, CRS, topology or P-code validation | Not verified |

## Additional methodological cautions
1. Professional directories differ in legal mandate, scope, record provenance, update cadence and public accessibility.
2. A displayed member count is not an audited count of currently licensed or actively practicing providers.
3. Directory contact fields can be member-supplied and stale; provenance and last-updated timestamps should be first-class data fields.
4. Humanitarian freight flows and partner surveys are not proxies for household parcels or retail courier performance.
5. A percentage without a disclosed denominator and sampling frame cannot be treated as a population estimate.
6. Raw COD-AB catalogue metadata is not a substitute for downloaded and validated spatial files.

## Integrity
No national directory-completeness, consumer parcel, commercial courier or current freight-cost estimate is introduced in this version.
