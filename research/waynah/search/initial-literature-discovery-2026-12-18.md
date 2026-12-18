# Initial Literature Discovery Log — WAYNAH

**Date:** 2026-12-18  
**Stage:** Preliminary web-based discovery only  
**Status:** Candidate-source identification; not a completed systematic or scoping review.

## Scope of this discovery

The research protocol focuses on:
1. volunteered/crowdsourced geospatial information quality and trust;
2. provenance and metadata quality;
3. Arabic place-name retrieval and normalization;
4. spatial validation and administrative boundary assignment;
5. web-map performance and data transfer.

The searches below were exploratory web discovery queries. They are not Scopus, Web of Science, IEEE Xplore, ACM Digital Library, or other bibliographic database exports. Their result counts must not be used as PRISMA identification counts.

## Queries executed

- `geospatial data quality framework volunteered geographic information provenance trust local place discovery GIS systematic review`
- `Arabic geographic information retrieval place name normalization fuzzy search evaluation Arabic NLP geospatial`
- `PostGIS spatial data quality validation point in polygon ST_Covers geographic administrative boundaries research`
- `offline first low bandwidth web GIS mobile mapping performance evaluation constrained networks research`
- `Arabic place name search toponym normalization fuzzy matching evaluation paper DOI`
- `geospatial data provenance quality assessment crowdsourced local place data framework review DOI`
- `mobile web mapping performance network bandwidth vector tiles smartphone geospatial web application study DOI`

## Candidate sources identified

| ID | Source | Relevance to WAYNAH | Initial note |
|---|---|---|---|
| LIT-001 | Goodchild, M. F., & Li, L. (2012). *Assuring the quality of volunteered geographic information*. Spatial Statistics, 1, 110–120. DOI: 10.1016/j.spasta.2012.03.002 | VGI quality assurance | Discusses crowdsourcing, social, and geographic approaches to quality assurance. |
| LIT-002 | *A taxonomy of quality assessment methods for volunteered and crowdsourced geographic information*. Transactions in GIS. DOI: 10.1111/tgis.12329 | Quality dimensions and methods | Candidate framework source; verify complete metadata and full text. |
| LIT-003 | *Data trustworthiness and user reputation as indicators of VGI quality* (2018). International Journal of Digital Earth. DOI/metadata to verify from publisher record. | Trust and provenance | Proposes trustworthiness/reputation measures using geometric, qualitative, and semantic edit characteristics. |
| LIT-004 | *Assessing the internal quality of PPGIS data: development and testing of a quality assessment framework* (published online 2026). DOI: 10.1080/15230406.2026.2616453 | Recent spatial data quality framework | Candidate criteria include geometric precision and spatial autocorrelation; notes limits in assessing subjective thematic accuracy. |
| LIT-005 | *A System-Oriented Framework for Reliability Assessment of Crowdsourced Geospatial Data Using Unsupervised Learning* (2026). Systems, 14(2), 129. DOI: 10.3390/systems14020129 | Crowdsourced geospatial reliability | Recent candidate; assess whether its data assumptions transfer to local-place records. |
| LIT-006 | *Enhancing Spatial Information Extraction from Arabic Text: A Hybrid Approach with Ontology and Rule-Based* (2024). DOI: 10.18280/isi.290402 | Arabic spatial language processing | Reports an Arabic spatial extraction approach; adjacent to, but not equivalent to, Arabic place-name search. |
| LIT-007 | *A Fuzzy Search Algorithm for Transcriptions of Arabic Place Names* (2018 conference paper; exact bibliographic metadata to verify) | Arabic toponym matching | Candidate work reports MAP evaluation on Syrian/region-specific toponym dictionaries; dataset and method transferability require appraisal. |
| LIT-008 | Zunino et al. (2020). *Evaluating the Performance of Three Popular Web Mapping Libraries: A Case Study Using Argentina's Life Quality Index*. ISPRS International Journal of Geo-Information, 9(10), 563. DOI: 10.3390/ijgi9100563 | Web-map performance and bandwidth | Compares mapping libraries, devices, rendering and network usage; results are context- and implementation-dependent. |
| LIT-009 | Netek et al. (2020). *Performance Testing on Vector vs. Raster Map Tiles—Comparative Study on Load Metrics*. ISPRS International Journal of Geo-Information, 9(2), 101. DOI: 10.3390/ijgi9020101 | Map delivery performance | Useful for designing fair raster/vector load tests; does not establish which approach is best for WAYNAH. |
| LIT-010 | Balla, D., & Gede, M. (2025). *Vector Data Rendering Performance Analysis of Open-Source Web Mapping Libraries*. ISPRS International Journal of Geo-Information, 14(9), 336. DOI: 10.3390/ijgi14090336 | Current map rendering benchmark | Compares four open-source libraries and multiple feature types/volumes. |
| LIT-011 | *Assessing Crowdsourced POI Quality: Combining Methods Based on Reference Data, History, and Spatial Relations* (2017). ISPRS International Journal of Geo-Information, 6(3), 80. | POI data quality | Combines intrinsic and extrinsic quality methods and highlights schema-matching challenges. |
| LIT-012 | *Characterizing collaborative mapping projects. A methodological framework for analyzing volunteered geographic information and spatial data infrastructure convergence* (2024). Transactions in GIS. DOI: 10.1111/tgis.13210 | Collaborative mapping governance | Candidate comparative framework for VGI/SDI characteristics. |

## Technical references (not counted as academic studies)

- PostGIS documentation for `ST_Covers`: defines whether every point of geometry B lies in geometry A, including the boundary; warns that invalid geometries can produce unexpected results.
- PostGIS spatial query documentation: boundary-point behavior matters. Adjacent polygons can both match a shared boundary point, so a deterministic assignment policy is needed when the application requires a single administrative result.

## Preliminary synthesis

The initial discovery supports four separate evidence strands rather than one broad “low-bandwidth GIS” claim:

1. **Quality and trust:** VGI quality cannot be inferred from contribution volume alone; quality assurance can combine geographic, social, and crowdsourcing approaches. Newer work proposes explicit multidimensional assessment.
2. **Arabic toponyms:** orthographic normalization and fuzzy matching are relevant, but a WAYNAH evaluation needs its own representative Yemen Arabic place-name query set and human-adjudicated relevance labels.
3. **Spatial correctness:** point-in-polygon operations require valid geometries, careful boundary semantics, and deterministic handling of points matching multiple polygons.
4. **Performance:** web-map performance depends on feature volume, device, renderer, data representation, and network conditions; no benchmark result from another system can be presented as WAYNAH's result.

## Current limitations and next actions

- No formal database-specific searches have yet been recorded in this log.
- Candidate metadata and DOI fields marked for verification must be checked against publisher/Crossref records.
- Full-text eligibility and methodological appraisal have not been completed.
- No novelty or research-gap claim is established by this preliminary discovery.
- Next: verify bibliographic records, retrieve eligible full texts, expand Arabic and regional sources, and define the search protocol before formal screening.
