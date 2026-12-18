# WAYNAH — Targeted Source Retrieval and Verification Round 7

**Research ID:** MGHAL-RESEARCH-002  
**Date:** 2026-12-18  
**Scope:** Retrieval of full-text legal and policy documents, World Bank Fall 2026 monitor, and official Yemen administrative-boundary dataset metadata.  
**Status:** Targeted retrieval and preliminary extraction; not database searching, formal screening, or final inclusion.

## 1. Sources newly retrieved or advanced

### R7-001 — Yemen Consumer Protection Law No. 46/2008
- Official Ministry record: https://www.moit.gov.ye/node/158
- Official Arabic PDF: https://www.moit.gov.ye/sites/default/files/2026-02/قانون%20حماية%20المستهلك.pdf
- Retrieval: Full official 27-page Arabic PDF opened and text inspected.
- Key verified provision: Article 4(a) explicitly applies the law to transactions/contracts involving goods and services offered through traditional and modern trade methods, including electronic commerce and internet-based/electronic data transfer. Article 4(b) excludes transactions between suppliers.
- Additional relevant provisions: Articles 5–9 establish consumer rights and supplier disclosure/identity/invoice obligations; Article 7 expressly mentions electronic documents.
- Legal significance: Corrects any blanket statement that Yemen has no consumer-law coverage for electronic commerce. It does not establish that Yemen has a complete standalone e-commerce law or effective enforcement.
- Status: Full text retrieved; detailed legal analysis and amendment/enforcement review pending.

### R7-002 — Executive Regulation of Consumer Protection Law 46/2008
- Official Ministry record: https://moit.gov.ye/node/175
- Official Arabic PDF: https://moit.gov.ye/sites/default/files/2026-02/اللائحة%20التنفيذية%20لقانون%20حماية%20المستهلك_0.pdf
- Retrieval: Full official 9-page Arabic PDF opened and text inspected.
- Relevant provisions observed: Article 3 addresses supplier identity in correspondence and documents, including electronic documents; Article 4 details invoice contents; subsequent provisions address complaints and defective/harmful goods/services.
- Status: Full text retrieved; article mapping and current implementation review pending.

### R7-003 — Sana'a Center, Women's Economic Empowerment in Yemen (2024)
- Landing page: https://sanaacenter.org/publications/policy-research/23122
- Full PDF: https://sanaacenter.org/files/Everyday_Brings_a_New_Livelihood_Womens_Economic_Empowerment_in_Yemen_en.pdf
- Retrieval: Full 57-page PDF opened; methodology section inspected.
- Methods reported: five-person research team; literature review; 60 semi-structured interviews involving 64 individuals; 60 household-level surveys across Aden, Hadramawt, Hudaydah, Marib, Shabwa and Taiz; two virtual group sessions (13 and 11 participants).
- Critical data-quality flag: The report states that the 60 household-level surveys included 45 women and 20 men, which totals 65 respondents. This is an internal inconsistency and must not be silently corrected. The report also says 60 interviews with 64 individuals; listed stakeholder categories may not account for all 64.
- Limitations stated: limited data availability, no government official interviews, difficulty securing interviews, and topic sensitivity.
- Status: Full text retrieved; structured extraction recorded; quality appraisal pending.

### R7-004 — OCHA/CSO Yemen Subnational Administrative Boundaries (COD-AB)
- Official HDX page: https://data.humdata.org/dataset/cod-ab-yem
- Retrieval: Official page metadata and resource list inspected.
- Publisher/source: OCHA Field Information Services / OCHA Yemen; source data credited to Yemen's Central Statistical Organization.
- Version/coverage: Version 01; Admin 1 lists 22 governorates; Admin 2 lists 335 districts.
- Source dates: source boundaries created/edited 9 October 2023; review for accuracy/completeness recorded 30 September 2026; metadata modified 18 December 2026.
- Licence: CC BY 3.0 IGO as listed in dataset metadata.
- Resource names found: yem_admin_boundaries.gdb.zip, yem_admin_boundaries.shp.zip, yem_admin_boundaries.geojson.zip, yem_admin_boundaries.xlsx.
- Retrieval boundary: Metadata and resource links were inspected, but the raw geometry files were not successfully downloaded/opened in this session. Therefore no geometry validation, feature count check, CRS verification, P-code validation or spatial topology assessment is claimed.
- Status: Official metadata inspected; raw data retrieval pending.

### R7-005 — World Bank Yemen Economic Monitor, Fall 2026
- Announcement: https://www.worldbank.org/en/news/press-release/2026/12/16/renewed-conflict-deepens-economic-strain-in-yemen
- Full PDF: https://documents1.worldbank.org/curated/en/099845012092620806/pdf/IDU-bf846931-9252-4108-9bba-9aebed05941f.pdf
- Retrieval: Full 38-page PDF opened; executive-summary and trade/logistics sections inspected.
- Selected report statements: 2026 real GDP contraction estimate of 1.5%; Bab el-Mandeb ship transits reported as 797 in September 2026; transport costs reported as increasing from about 1% of goods cost before the war to about 15%; LPI rank comparison 63/139 (2012) to 133/139 (2023); Al Wadiah cold-chain and customs-clearance constraints.
- Source-quality cautions: These are claims/estimates in a World Bank monitor. Some transport/cold-chain claims cite internal reports and field consultations. The report itself notes that the 2023 LPI was the latest LPI used in its comparison and mentions publication of LPI 2.0 in April 2026. Do not repeat the 2023 rank as the latest available LPI without checking LPI 2.0.
- Relevance: trade, market access, transport and macroeconomic context; not evidence of consumer platform use or commercial courier performance.
- Status: Full text retrieved; selected evidence extracted; source tracing and quality appraisal pending.

## 2. Important corrections and safeguards

1. The legal landscape must not be described as having zero coverage of e-commerce. Law 46/2008 Article 4(a) expressly includes electronic commerce within its scope.
2. Distinguish statutory coverage from a standalone e-commerce regulatory regime, digital-payment regulation, privacy/data protection, platform liability, cross-border disputes and actual enforcement.
3. Preserve the numerical inconsistency in the Sana'a Center 2024 methods description (60 surveys vs 45 women + 20 men = 65). Do not choose one figure without clarification.
4. COD-AB's 22 governorate / 335 district metadata does not establish lower-level settlement, neighbourhood or street coverage. Raw files remain unvalidated.
5. World Bank trade/logistics estimates are macro/sector context and do not measure Yemen's commercial last-mile parcel services.
6. Do not combine LPI 2023, LPI 2.0 2025 and other logistics measures without explaining methodology and vintage.

## 3. Next actions

- Download and validate the COD-AB GeoJSON or GDB file; record checksum, CRS, feature counts, P-code uniqueness, parent-child relationships, geometry validity and metadata.
- Review all articles of Law 46/2008 and the 2010 executive regulation; trace amendments and related statutes (electronic transactions, payments, telecom, data protection/cybercrime, customs and trade).
- Clarify Sana'a Center report count discrepancy if possible; otherwise retain it as a reporting limitation.
- Trace World Bank claims to their underlying references and compare the 2023 LPI series with LPI 2.0 2025.
- Continue retrieval of Resonate! Yemen 2022 e-commerce report, full World Bank CPF/project documents, official customs/trade statistics and missing scholarly full texts.
- Continue to distinguish public-web discovery from actual exports from Scopus, Web of Science, IEEE Xplore, ACM Digital Library and ScienceDirect.

**Integrity statement:** This round records what was retrieved and inspected. It does not claim raw boundary data validation, database execution, final study inclusion, completed quality appraisal or final research results.
