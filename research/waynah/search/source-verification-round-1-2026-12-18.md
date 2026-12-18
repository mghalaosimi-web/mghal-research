# WAYNAH — Source Verification Round 1

**Date:** 2026-12-18  
**Research ID:** MGHAL-RESEARCH-002  
**Stage:** Preliminary scholarly-source verification  
**Status:** Completed for the records listed below only. This is not a completed systematic/scoping review and is not a bibliographic-database search export.

## 1. Search purpose

This round verifies candidate literature for four protocol themes: (1) volunteered/crowdsourced geographic information quality and trust, (2) Arabic name retrieval and toponym matching, (3) POI data validation, and (4) web-map performance. Official PostGIS documentation is recorded separately as technical documentation, not as scholarly literature.

## 2. Search queries recorded

Exploratory web searches executed on 2026-12-18:

1. `"Assuring the quality of volunteered geographic information" Goodchild Li 2012 DOI full text`
2. `Arabic place name toponym fuzzy matching search evaluation Arabic geographic information retrieval research`
3. `volunteered geographic information quality assessment taxonomy provenance trust crowdsourced geographic data systematic review DOI`
4. `PostGIS spatial data quality point in polygon boundary ST_Covers geospatial validation research`
5. `web mapping performance vector raster tiles bandwidth mobile devices benchmark ISPRS DOI`
6. `("Arabic" OR "Arabic-language") toponym retrieval place names fuzzy matching geographic information search research`
7. `Arabic place names normalization search geographic information retrieval transliteration toponym matching paper`
8. `Yemen geographic place names gazetteer Arabic toponym GIS research`
9. `geospatial data provenance trust quality crowdsourced points of interest POI assessment framework`

These are web-discovery queries, not Scopus, Web of Science, IEEE Xplore, ACM Digital Library, or other database exports. No PRISMA identification count is derived from them.

## 3. Verified scholarly records

| ID | Verified bibliographic record | DOI / persistent URL | Relevance and appraisal note |
|---|---|---|---|
| V-001 | Goodchild, M. F., & Li, L. (2012). Assuring the quality of volunteered geographic information. *Spatial Statistics, 1*, 110–120. | https://doi.org/10.1016/j.spasta.2012.03.002 | Foundational discussion of crowdsourcing, social, and geographic approaches to VGI quality assurance. Supports the need for explicit quality mechanisms; does not validate WAYNAH. |
| V-002 | Degrossi, L. C., de Albuquerque, J. P., Rocha, R. dos S., & Zipf, A. (2018). A taxonomy of quality assessment methods for volunteered and crowdsourced geographic information. *Transactions in GIS, 22*(2), 542–560. | https://doi.org/10.1111/tgis.12329 | Systematic-literature-derived taxonomy of 11 methods for quality assessment where reference data may be unavailable. Important for selecting intrinsic and extrinsic assessment approaches. |
| V-003 | *Data trustworthiness and user reputation as indicators of VGI quality* (2018). *International Journal of Digital Earth*, 213–233. | https://doi.org/10.1080/10095020.2018.1496556 | Publisher record describes a trustworthiness/reputation model based on geometric, qualitative, and semantic edit characteristics. Author names, volume/issue, and complete pagination must be verified from the publisher/Crossref before final bibliography export. |
| V-004 | *Assessing Crowdsourced POI Quality: Combining Methods Based on Reference Data, History, and Spatial Relations* (2017). *ISPRS International Journal of Geo-Information, 6*(3), 80. | https://www.mdpi.com/2220-9964/6/3/80 | Demonstrates complementary intrinsic and extrinsic approaches for POI quality, including history and spatial relations. Dataset/schema matching limitations matter for WAYNAH. |
| V-005 | Yeow, L. W., Low, R., Tan, Y. X., & Cheah, L. (2021). Point-of-Interest (POI) Data Validation Methods: An Urban Case Study. *ISPRS International Journal of Geo-Information, 10*(11), 735. | https://doi.org/10.3390/ijgi10110735 | Reviews 23 validation methods and implements a subset on four POI datasets. Useful for completeness, commission/omission, positional and thematic quality indicators. Its urban Singapore context limits direct transfer. |
| V-006 | Aqeel, S. U., Beitzel, S., Jensen, E., Grossman, D., & Frieder, O. (2006). On the development of name search techniques for Arabic. *Journal of the American Society for Information Science and Technology, 57*(6), 728–739. | https://doi.org/10.1002/asi.20323 | Directly relevant Arabic name-search research; describes a collection of 7,939 Arabic names and evaluates algorithms with training/test queries. Not a geographic toponym dataset, so use as language/search-method evidence, not geographic ground truth. |
| V-007 | *Learning to combine multiple string similarity metrics for effective toponym matching* (2017). | https://doi.org/10.1080/17538947.2017.1371253 | Publisher abstract confirms evaluation of string-similarity metrics and supervised combinations for toponym matching. Full author, journal, volume, issue, pages, and dataset details remain to be verified before final citation. |
| V-008 | Zunino, A., Velázquez, G., Celemín, J. P., Mateos, C., Hirsch, M., & Rodriguez, J. M. (2020). Evaluating the Performance of Three Popular Web Mapping Libraries: A Case Study Using Argentina's Life Quality Index. *ISPRS International Journal of Geo-Information, 9*(10), 563. | https://doi.org/10.3390/ijgi9100563 | Compares mapping libraries, data representations, devices, performance and network use. Findings are implementation- and device-dependent; no result should be transferred to WAYNAH without testing. |
| V-009 | Netek, R., Masopust, J., Pavlicek, F., & Pechanec, V. (2020). Performance Testing on Vector vs. Raster Map Tiles—Comparative Study on Load Metrics. *ISPRS International Journal of Geo-Information, 9*(2), 101. | https://doi.org/10.3390/ijgi9020101 | Relevant to defining comparable vector/raster tile-load experiments. Does not establish a universally superior representation. |
| V-010 | *A review of volunteered geographic information quality assessment methods* (2016). *International Journal of Geographical Information Science*. | https://doi.org/10.1080/13658816.2016.1189556 | Review of VGI quality measures and indicators; publisher/repository record confirms an open accepted-manuscript copy. Complete author and pagination metadata must be checked before final bibliography. |

## 4. Technical documentation — not counted as scholarly studies

- PostGIS documentation, `ST_Covers`: https://postgis.net/docs/ST_Covers.html  
  The predicate includes polygon boundaries and requires valid geometries for reliable results.
- PostGIS spatial-query documentation: https://postgis.net/docs/using_postgis_query.html  
  Shared boundaries or overlapping polygons can yield multiple matches. If the application requires one administrative assignment, a deterministic tie-breaking policy must be specified and tested.

## 5. Yemen-specific gazetteer lead

- UK Permanent Committee on Geographical Names (PCGN), *Toponymic Factfile: Yemen* (May 2024): https://assets.publishing.service.gov.uk/media/6672f2ccd427ab249955ce95/Yemen_Toponymic_Factfile.pdf  
  Candidate authoritative reference for country-level name conventions and selected features. It is not yet established as a complete gazetteer or a sufficient reference dataset for Hajjah's district/uzlah/place hierarchy. Its coverage, administrative nomenclature, licence, and suitability must be appraised before use.

## 6. Findings from this verification round

1. The VGI quality literature provides multiple quality-assurance perspectives; trust cannot be reduced to a single unexamined score.
2. Arabic name-search research exists, but the directly verified 2006 name-search dataset is not a Yemen place-name benchmark. A local, adjudicated toponym test set is still needed.
3. POI quality research supports combining reference-based checks with intrinsic/history/spatial checks, while warning that schema matching and dataset heterogeneity matter.
4. Spatial boundary predicates require explicit semantics. A point on a shared boundary may match multiple administrative polygons; deterministic assignment is a research design requirement, not an automatic property of the predicate.
5. Web-map benchmarks justify controlled tests across devices, data representations and network profiles, but do not supply WAYNAH performance results.

## 7. Items requiring further verification

- Retrieve full texts for eligible studies and record access status.
- Verify complete metadata for V-003, V-007, and V-010 using publisher and Crossref records.
- Identify and appraise recent Arabic toponym/geocoding studies, Arabic gazetteers, and Yemen/Hajjah authoritative administrative datasets.
- Search bibliographic databases with reproducible database-specific strategies and export all results.
- Define inclusion/exclusion criteria, deduplication rules, and screening fields before formal screening.
- Do not mark any study as included in the final review until full-text eligibility is assessed.

## 8. Integrity statement

This file records only sources and technical documentation located in this preliminary discovery/verification round. It does not claim comprehensive coverage, database searching, full-text screening, a completed review, a proven research gap, or any empirical finding from the WAYNAH system.
