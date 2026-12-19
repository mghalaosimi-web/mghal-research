# WAYNAH — Source Retrieval Round 26
**Date:** 2026-12-20  
**Research ID:** MGHAL-RESEARCH-002  
**Access rule:** Free public sources only. No paid databases, subscriptions, or paid browser services used.

## Scope
Targeted retrieval for professional-service verification (Domain J), commercial/logistics context (Domains C/E), and open humanitarian access information (Domains A/E). This is public-source discovery, not a formal bibliographic database search.

## R26-001 — Yemen Association of Certified Public Accountants (YACPA)
- Official site: https://yacpa.org/
- The homepage provides a search prompt for accredited Yemeni chartered accountants and displays 83 practicing member companies, 344 practicing individual members, 1,319 non-practicing members, and 15 international member companies.
- The site also links to a member directory. A separate members page displayed member names and practice status across 146 pagination pages when crawled; that page labels the site as a beta version and its crawl is older than the homepage. Do not treat the pagination total as a current audited membership count.
- IFAC's Yemen member-country profile describes YACPA's role in the profession, licensing/permit arrangements, ethical oversight, professional education, CPA registry and quality assurance: https://www.ifac.org/about-ifac/membership/profile/yemen
- Evidence class: professional-body self-reported directory/counts plus international professional-federation context.
- Limits: no independent audit of member counts, update timestamps, licence validity, geographic completeness, directory search accuracy or complaint outcomes. The directory covers the accountancy profession, not all professional services.

## R26-002 — Yemen Dental Association (YDA) Doctors' Network
- Page: https://yemendental.org/doctors-network/
- The association describes a dentist verification/location directory and states that listed dentists are association members and licensed as of the last data update.
- It explicitly says phone numbers and clinic addresses are member-supplied and may not remain accurate; users are advised to contact clinics to confirm.
- The same page describes a pharmacists/pharmacies directory, but the retrieved page did not expose a verifiable listing, data schema, coverage count or update timestamp for that directory.
- Evidence class: professional association service description.
- Limits: directory records and actual search results were not independently tested; last-update date and completeness remain unknown. Do not present the association's “official and sole source” wording as independently established regulatory exclusivity.

## R26-003 — Yemen Logistics Cluster, Meeting Minutes, 16 December 2024
- PDF: https://logcluster.org/sites/default/files/public/2024-12/logistics-clusteryemenmeetingminutes241216english.pdf
- The minutes report a September 2024 Gaps and Needs Analysis exercise with 39 initial survey responses and 15 follow-up partner interviews; the report was drafted but awaiting clearance/publication at the meeting date.
- A Sea Import Survey is described as finding partner use of Aden seaport (85%), Hodeidah seaport (54%), Aden airport (61.5%), Sana'a airport (53%), and road transport via Shehen/Al-Wadea (31%). The minutes do not state the survey denominator in the cited passage or whether options were mutually exclusive.
- Partners reported sea/overland transport delays of 2–4 months and freight/insurance cost increases of 190%–220% during the final quarter of 2024.
- Evidence class: dated humanitarian logistics coordination minutes and partner-reported operational survey results.
- Limits: humanitarian partner supply chains, not consumer parcel delivery or commercial courier performance; survey frame and denominator are not disclosed in the minutes; figures are historical and should not be treated as current.

## R26-004 — Logistics Information Exchange (LogIE)
- Entry point: https://logie.logcluster.org/?op=yem
- The minutes describe LogIE as a partner-updated access-information tool showing physical road accessibility and operational status of crossing points, airports and seaports. Partner submissions are reviewed by a country logistics officer; the interface supports Arabic and map filters.
- Evidence class: operational humanitarian information platform description.
- Limits: not a commercial courier coverage map, not a public address gazetteer, and not independently validated here for current completeness or update latency.

## R26-005 — Yemen COD-AB catalogue metadata recheck
- Canonical dataset page: https://data.humdata.org/dataset/cod-ab-yem
- Public metadata mirror inspected: https://findgis.com/datasets/ocha/yemen-subnational-administrative-boundaries-cod-ab
- The inspected catalogue record describes Admin 1 = 22 governorates and Admin 2 = 335 districts, with CSO as source and OCHA/HDX as publication/quality-assurance channel. It records source creation on 9 October 2023 and a review for accuracy/completeness on 23 December 2024.
- Resource links remain discoverable, but the raw archive could not be downloaded in this execution environment. No checksum, local copy, CRS inspection, feature count verification, topology check or P-code validation was performed.
- Evidence class: dataset metadata only; raw spatial validation remains blocked.

## Round 26 synthesis
1. Domain J now has multiple professional-category directory examples: medical practitioners (YSMC, Round 25), accountants (YACPA), and dentists (YDA). These are separate bodies and categories; their existence does not establish a unified national registry or complete coverage.
2. YACPA offers the strongest of these directory leads because its homepage exposes member categories/counts and links to a member directory. Counts are organization-displayed snapshots, not independently audited.
3. YDA's own notice is valuable for data-quality design: contact details are member-supplied and may become stale. Actual records and last-update date remain unverified.
4. Logistics Cluster evidence supplies dated humanitarian freight disruption context, not commercial parcel KPIs. It must not be used as a proxy for retail delivery time or courier performance.
5. LogIE is a useful reference for partner-verified access constraints, but its humanitarian operational purpose must remain explicit.
6. COD-AB metadata is reconfirmed; the hard blocker is still raw file access and local GIS validation.

## Reproducibility and status
- Search date: 2026-12-20.
- Retrieval method: public web pages and publicly hosted PDF.
- No paid access used.
- No new Scopus, Web of Science, IEEE Xplore or ACM Digital Library exports were obtained.
- No PRISMA counts, inclusion decisions, national prevalence estimates or commercial delivery performance measures are created by this round.
