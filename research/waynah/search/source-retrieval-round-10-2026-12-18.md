# WAYNAH — Source Retrieval and Verification Round 10

**Research ID:** MGHAL-RESEARCH-002  
**Date:** 2026-12-18  
**Scope:** Sana’a Center 2024 women's economic empowerment report; OCHA/CSO Yemen COD-AB boundaries; ROWAD survey citation trace.  
**Status:** Full report retrieved; dataset metadata retrieved from a secondary catalogue and source URL corrected; raw geographic download failed.

## 1. Retrieved and inspected sources

### WEB7-011 — Sana’a Center (2024), *Every Day Brings a New Livelihood: Women’s Economic Empowerment in Yemen*
- Landing page: https://sanaacenter.org/publications/policy-research/23122
- Full 57-page PDF: https://sanaacenter.org/files/Everyday_Brings_a_New_Livelihood_Womens_Economic_Empowerment_in_Yemen_en.pdf
- Retrieval: Full PDF opened; methodology section 1.2 inspected.
- Methods: literature review; 60 semi-structured interviews involving 64 individuals; 60 household-level surveys listed across Aden, Hadramawt, Hudaydah, Marib, Shabwa and Taiz; March validation session (13 people); April ecosystem-model session (11 people).
- Source inconsistency: household survey count is written as 60 while the gender breakdown is 45 women + 20 men = 65. Later text refers to 65 respondents. Record as unresolved; do not silently choose one denominator.
- Limitations stated by the report: paucity of data, no interviews with government officials, interview recruitment challenges and sensitivity of the subject.
- Sampling method is not established as probability sampling in the methodology inspected; do not claim representativeness.
- Relevance: M, K, F, with contextual relevance to D/B/E.

### WEB7-012 — Yemen COD-AB (OCHA, source CSO)
- Correct HDX page: https://data.humdata.org/dataset/cod-ab-yem
- Metadata mirror: https://findgis.com/datasets/ocha/yemen-subnational-administrative-boundaries-cod-ab
- Retrieval: HDX page challenged by anti-bot verification; Find GIS metadata page opened; linked File Geodatabase download URL identified.
- Metadata: ADM0–ADM2, 22 governorates and 335 districts; CSO version 01 created 9 October 2023; review date 23 December 2024; formats include GDB, SHP and GeoJSON.
- Secondary technical catalogue reports the ADM3/sub-district layer was dropped because incomplete. This needs confirmation against original OCHA/CSO metadata.
- Licence: metadata mirrors list Attribution / CC BY 3.0 IGO; verify the current exact resource licence from HDX before redistribution.
- Direct download attempt of the File Geodatabase archive failed. No file was saved and no GIS validation was run.
- Relevance: A, N.

### WEB7-013 — World Bank Joint Food Security Monitor P-code catalogue
- Catalogue: https://microdata.worldbank.org/catalog/8026/data-dictionary/F3?file_name=YEM_JMR_pcodes
- Retrieval: search result inspected.
- Reports 335 Yemen ADM2 areas and variables for ADM0/ADM1/ADM2 names and P-codes, with COD-AB standard identified.
- Research use: corroborates practical reuse of P-codes in another dataset; not a substitute for official OCHA geometry or code registry.
- Relevance: A, N.

### WEB7-014 — ROWAD Annual Report 2020
- PDF: https://rowad.org/media/299/annual-report-2020-sep-adjustments5.pdf
- Retrieval: full PDF text opened.
- Confirms ROWAD's four hubs (Sana'a, Mukalla, Marib, Taiz) and entrepreneurship support activities.
- It is not established as the original survey source for the 68-startup survey cited by Al-Ahnomi (2022). The original survey report remains unlocated.
- Relevance: K; contextual only.

## 2. Corrections to previous records

1. Correct the COD-AB HDX dataset slug to cod-ab-yem. The earlier URL /dataset/yemen-administrative-boundaries returned 404 and must not be used.
2. Replace the earlier unqualified note that the Sana’a Center 2024 household survey was a simple “60 surveys” description with the precise source inconsistency: 60 reported surveys versus 45 women + 20 men = 65, with later text referring to 65 respondents.
3. Keep the 68-startup ROWAD survey as a secondary citation lead only until its original source is retrieved.
4. Do not claim the COD-AB raw file has been downloaded or validated; the direct download failed.
5. Do not treat ADM2 P-codes as point-of-interest IDs or as evidence of village-level coverage.

## 3. Next actions

- Obtain the COD-AB source archive through an accessible official HDX download/API route, then run a reproducible GIS audit (CRS, geometry validity, feature counts, code uniqueness, parent-child relations, Arabic/English names, metadata and licence).
- Locate official CSO administrative code/gazetteer sources for levels below district, if any, and document gaps rather than extrapolating.
- Trace the original ROWAD 68-startup survey cited by Al-Ahnomi (2022).
- Extract the full report's ICT/digitization section and distinguish its recommendations from observed outcomes.
- Use the Sana’a Center 2024 survey only as a small mixed-method contextual source with the denominator inconsistency explicitly disclosed.

**Integrity statement:** This round documents full-text retrieval and metadata review, not a successful geographic file download, GIS validation or discovery of the original ROWAD survey.
