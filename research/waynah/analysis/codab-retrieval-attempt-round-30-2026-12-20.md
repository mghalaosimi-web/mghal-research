# WAYNAH — Official COD-AB Retrieval Attempt Round 30
**Date:** 2026-12-20 | **Research ID:** MGHAL-RESEARCH-002
**Purpose:** Retry official OCHA/CSO COD-AB metadata and raw-resource retrieval without paid services.

## 1. Target and expected provenance
Official HDX dataset: https://data.humdata.org/dataset/cod-ab-yem
Expected CKAN metadata route:
https://data.humdata.org/api/3/action/package_show?id=cod-ab-yem

The HDX CKAN API cookbook documents package_show as the metadata method and explains that actual file retrieval must use the resource URLs returned by the package metadata. Dataset catalogue metadata identifies OCHA as publisher and CSO as source; published ADM1/ADM2 inventory is described as 22 governorates and 335 districts. Catalogue descriptions and mirrors are not substitutes for the publisher's raw archive.

## 2. Retrieval performed in this run
- Re-read the existing repository GIS report and prior retrieval log before retrying.
- Issued a direct open request to the exact HDX CKAN package_show endpoint through the available public web retrieval interface.
- Result: the retrieval interface returned **Internal Error / URL not accessible** for that endpoint. This is a tool-access failure; it is not evidence that HDX itself is down or that the dataset has been withdrawn.
- Fresh public search results continued to surface the HDX COD-AB catalogue and its listed GeoJSON/Shapefile/GDB resources. A third-party catalogue page says it redirects downloads to OCHA FISS and does not host the files. This confirms a discoverable metadata trail, not successful file acquisition.

## 3. Raw-file and GIS evidence status
No official archive bytes were returned in this run. Therefore:
- no downloaded raw archive or extracted shapefile/GeoJSON/GDB is present;
- no byte size or SHA-256 checksum can be recorded;
- no CRS inspection of official geometry was performed;
- no geometry validity, ring, self-intersection, overlap/gap, topology, area or point-in-polygon tests were performed;
- no authoritative P-code crosswalk or version-to-version boundary comparison was performed.

Do not infer any of these tests from the secondary Open Admin Data JSON hierarchy checks. That dataset has points and administrative names/IDs but no polygon geometries; its own report already limits its use to a secondary candidate.

## 4. Existing secondary-data checks retained separately
The prior report research/waynah/analysis/codab-alternative-open-data-structural-validation-v0.1.md documents structural checks on a third-party CC BY 4.0 JSON dataset: 22 governorates, 335 districts, unique IDs/codes, resolved parent references and numeric coordinates. It explicitly reports no polygons, no complete per-record source provenance and no authoritative P-code crosswalk. Those results remain unchanged and do not clear official COD-AB G9.

## 5. Reproduction and next free route
1. Retry the CKAN package_show endpoint from a standard public HTTP client when one is available.
2. Save the complete JSON response unchanged; record retrieval timestamp, response URL, byte length and SHA-256.
3. Extract resource id, name, format, URL/download_url, last_modified, size, checksum and licence from the response; do not reuse stale resource IDs without comparing current metadata.
4. Download the official resource URL returned by CKAN, not a third-party mirror; preserve the archive unchanged and hash it before extraction.
5. Inspect extracted layer metadata, declared and actual CRS, feature count, geometry types, null/empty geometries, validity, administrative code uniqueness, parent-child consistency, overlaps/gaps and comparison with an independently documented reference version. Record software and exact commands.
6. If download access remains blocked, preserve the HTTP status/error and leave G9 blocked.

## 6. Disposition
**G9 remains blocked.** This run confirms the official metadata path remains discoverable but did not acquire raw publisher files. No GIS validation claim is made.

## 7. Sources
- HDX COD-AB: https://data.humdata.org/dataset/cod-ab-yem
- HDX CKAN API cookbook: https://data.humdata.org/dataset/2048a947-5714-4220-905b-e662cbcd14c8/resource/3b675846-d01c-4fc9-b577-b7d426d2a598/download/hdx-ckan-api-cookbook.pdf
- FindGIS catalogue summary (secondary metadata display): https://findgis.com/datasets/ocha/yemen-subnational-administrative-boundaries-cod-ab
- Glitchdata catalogue (states it redirects to OCHA FISS and does not host data): https://glitchdata.com/datasets/ocha-field-information-services-section/yemen-subnational-administrative-boundaries

No paid tools or services were used.