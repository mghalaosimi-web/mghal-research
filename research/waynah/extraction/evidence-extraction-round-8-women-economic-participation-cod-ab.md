# WAYNAH — Evidence Extraction Round 8: Women’s Economic Participation and Yemen Administrative Boundaries

**Research ID:** MGHAL-RESEARCH-002  
**Extraction date:** 2026-12-18  
**Status:** Full report text and dataset metadata inspected. The geographic source page is accessible through a metadata mirror; direct raw download and geometry validation were not completed.

## 1. Sana’a Center (2024) — Every Day Brings a New Livelihood: Women’s Economic Empowerment in Yemen

**Citation:** Sana’a Center for Strategic Studies. (2024, July 31). *Every Day Brings a New Livelihood: Women’s Economic Empowerment in Yemen*.  
**Landing page:** https://sanaacenter.org/publications/policy-research/23122  
**Full PDF (57 pages):** https://sanaacenter.org/files/Everyday_Brings_a_New_Livelihood_Womens_Economic_Empowerment_in_Yemen_en.pdf

### Research objective and design
- Examines implementation challenges facing organizations supporting women's economic participation, livelihoods, microfinance and entrepreneurship, and ways to strengthen interventions beyond short-term income support.
- Collaborative research team of five Yemeni and international members.
- Primary research conducted during the last quarter of 2023 and first quarter of 2024.
- Methods listed in section 1.2:
  1. Literature review of key resources on women's economic empowerment in Yemen.
  2. Sixty semi-structured interviews with 64 individuals; reported composition: 56% female and 75% Yemeni. Stakeholder categories include donors (11), UN agencies (8), local civil society organizations (19), international organizations (7), academics/researchers (3), quasi-governmental authorities (4), husbands of working women (7), and male entrepreneurs (1).
  3. Household-level survey across Aden, Hadramawt, Hudaydah, Marib, Shabwa and Taiz.
  4. Validation session in March 2024 with 13 participants (8 women, 5 men), and a further April 2024 brainstorming session with 11 participants (9 women, 2 men) for the entrepreneurship ecosystem model.
- **Internal numeric inconsistency:** the methodology says “sixty household-level surveys (with 45 women and 20 men)”—the gender counts total 65. Later report text refers to 65 respondents. Record this as a source inconsistency; do not silently normalize the total or calculate survey percentages without verifying the underlying dataset.
- The report identifies limitations: scarcity of data, no interviews with government officials, difficulty securing interviews, and topic sensitivity. The methodology excerpt does not establish probability sampling or national representativeness; therefore treat survey figures as descriptive of this small study sample only.

### Relevant findings (contextual, not nationally representative estimates)
- Respondents and interviews identify constraints involving literacy and skills, identity documents, mobility and security, unpaid care responsibilities, access to finance/collateral, and weak telecommunications/electricity infrastructure.
- The report discusses ICT/digitization and entrepreneurship as potential economic pathways, while emphasizing context-specific constraints and the need for ecosystem support.
- Some reported household survey percentages and interview-based statements are specific to the small six-governorate sample; do not generalize to all Yemeni women or all governorates.
- The report includes both qualitative and household survey material. Separate the evidence source behind each claim and avoid treating an interview theme as a measured prevalence.

### Relevance to WAYNAH domains
- M: access barriers, literacy, mobility, identity, household constraints and differentiated user conditions.
- K: women’s livelihoods, entrepreneurship and access to economic opportunity.
- F: skills and education as related context.
- D/B: credit and business access, but not a direct study of payment adoption or consumer commerce.
- E: mobility/transport and infrastructure constraints, not commercial parcel delivery measurement.

### Do not infer
- A national prevalence rate for any barrier from this report's small sample.
- That digital platforms alone resolve mobility, care, literacy, identity or credit constraints.
- That household attitudes in six governorates represent all Yemen.
- That the inconsistent survey count is resolved.

## 2. Yemen Subnational Administrative Boundaries — COD-AB

**Dataset title:** Yemen – Subnational Administrative Boundaries (COD-AB).  
**Correct HDX dataset URL:** https://data.humdata.org/dataset/cod-ab-yem  
**Publisher/attribution:** UN OCHA, source: Central Statistical Organization (CSO); configured and published by OCHA Field Information Services and HDX.  
**Metadata mirror:** https://findgis.com/datasets/ocha/yemen-subnational-administrative-boundaries-cod-ab

### Metadata extracted
- Dataset describes Yemen administrative boundaries at ADM0–ADM2.
- ADM1: 22 governorates.
- ADM2: 335 districts.
- CSO supplied version 01, created 9 October 2023.
- Metadata lists review for accuracy/completeness on 23 December 2024 and says the boundaries were valid for humanitarian community use from 22 November 2019.
- Available formats listed by the metadata mirror: File Geodatabase, Shapefile and GeoJSON.
- License shown as Attribution / CC BY 3.0 IGO in source-linked catalogues; verify the exact current resource-level licence and attribution statement from HDX before redistribution or derivative publication.
- Dataset geographic extent: approximately 42.6°E–53.11°E and 12.59°N–19°N.

### Critical hierarchy limitation
- This COD-AB version is ADM0–ADM2. It is not a complete administrative hierarchy down to sub-district, village, neighborhood or street.
- A secondary Yemen GIS catalogue reports that a sub-district layer approved in 2019 was dropped from the current release because it was incomplete. Treat this as a secondary-source description until confirmed against the original OCHA/CSO metadata and files.
- Do not infer that all 335 district boundaries, local names or codes are error-free merely because the dataset is a Common Operational Dataset. Validate geometry, codes, parent-child relations, name variants and version history.

### P-code and interoperability implications
- P-codes provide stable administrative identifiers that can support joins across humanitarian, statistical and development datasets.
- The World Bank Joint Food Security Monitor catalogue documents a 335-area Yemen ADM2 dataset using COD-AB P-codes, demonstrating cross-dataset use of administrative identifiers.
- P-codes identify administrative units; they are not unique IDs for individual villages, businesses, buildings or points of interest.

### Retrieval and validation status
- Corrected the HDX URL from the earlier invalid slug to cod-ab-yem.
- The HDX page itself was blocked in the browser session by an anti-bot challenge; the Find GIS metadata page and linked resource URL were inspected.
- Attempted direct retrieval of the linked File Geodatabase archive, but the download failed. No archive was saved, and no geometry/topology/CRS tests were run.
- Therefore this is a metadata extraction, not a completed geospatial data audit.

### Relevance
- A: authoritative baseline for governorate and district hierarchy, subject to raw-file validation.
- N: administrative P-code interoperability and data provenance.
- M/K/E: supports geographic stratification and spatial analysis, but does not describe actual access or service quality.

## 3. ROWAD 2020 — distinction from the 68-startup survey cited by Al-Ahnomi (2022)

**Annual report:** https://rowad.org/media/299/annual-report-2020-sep-adjustments5.pdf

- The ROWAD Annual Report 2020 confirms ROWAD's four operational hubs in Sana'a, Mukalla, Marib and Taiz, and reports activities under its entrepreneurship support programmes.
- The annual report is not, on the evidence inspected, the original survey report of 68 technology startups across six governorates cited second-hand in Al-Ahnomi (2022).
- The original 68-startup instrument/report and its methodology were not located in this retrieval round.
- Keep the 68-startup survey as an unverified secondary citation lead; do not extract its statistics or cite the annual report as if it contained the survey.

## 4. Synthesis implications

1. The Sana’a Center 2024 study supplies useful mixed-method context for women's economic participation and differentiated access barriers, but its household survey contains a 60-versus-65 count inconsistency and is not a national probability sample.
2. The OCHA/CSO COD-AB dataset is a grounded starting point for governorate/district analysis (22/335), but it cannot substantiate the proposed deeper hierarchy without separate official sources.
3. Administrative P-codes should be treated as identifiers for administrative units, not place/business identifiers.
4. A formal geospatial audit still requires the original file geodatabase or equivalent source archive, metadata, licence, CRS, feature counts, geometry validity, P-code uniqueness, parent-child consistency and change-log review.
5. The ROWAD 68-startup survey remains unverified until its original source is found.

**Integrity statement:** This extraction records inspected report text and dataset metadata. It does not claim a successful raw COD-AB download, a GIS validation, representative survey estimates, or retrieval of the original ROWAD 68-startup survey.
