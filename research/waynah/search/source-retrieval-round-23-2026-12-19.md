# WAYNAH — Source Retrieval Round 23
**Date:** 2026-12-19  
**Research ID:** MGHAL-RESEARCH-002  
**Scope:** Revalidation of the official Yemen COD-AB dataset through the HDX CKAN API after catalogue resource IDs changed.  
**Status:** API metadata verified; archive bytes remain inaccessible; no geometry validation is claimed.

## 1. Official dataset identity and latest metadata

- Dataset: **Yemen - Subnational Administrative Boundaries**
- Catalogue: https://data.humdata.org/dataset/cod-ab-yem
- CKAN package ID: `6b2656e2-b915-4671-bfed-468d5edcd80a`
- API endpoint: https://data.humdata.org/api/3/action/package_show?id=cod-ab-yem
- API response: `success: true`
- Metadata modified: **2026-12-18 16:19:38 UTC** (package metadata; not necessarily boundary source vintage).
- Source organisation: OCHA Field Information Services Section; dataset source attributed to Yemen Central Statistical Organization (CSO).
- License recorded by HDX: **CC BY-IGO 3.0**.
- Dataset notes: ADM1 = 22 governorates; ADM2 = 335 districts.
- Dataset description says the boundaries were created 2023-10-09, last edited before publication 2023-10-09, and reviewed for accuracy/completeness 2026-09-30. The dataset notes also identify 2019-11-22 as the date it was valid for humanitarian use. These are distinct metadata dates and must not be collapsed into one “updated boundary date”.
- The package reports `isopen=false` despite a CC BY-IGO license field. Treat access/licensing interpretation cautiously and verify the license terms and any restrictions before redistribution.

## 2. Current resources (IDs supersede the older Round 22 links)

The package API currently lists four active resources:

| Format | Current resource ID | File | Size | Resource last modified |
|---|---|---|---:|---|
| Geodatabase | `0374be70-374c-4ecc-a591-b2d1f2644f06` | `yem_admin_boundaries.gdb.zip` | 1,975,190 bytes | 2026-12-18 |
| Shapefile | `7639c397-47d4-4918-a134-b792528c8ed3` | `yem_admin_boundaries.shp.zip` | 4,117,920 bytes | 2026-12-18 |
| GeoJSON | `5111a5a4-9f4d-4af1-af57-9ef779af287e` | `yem_admin_boundaries.geojson.zip` | 3,476,500 bytes | 2026-12-18 |
| XLSX | `32df9602-a962-4002-ab2d-e6afe22e9431` | `yem_admin_boundaries.xlsx` | 76,497 bytes | 2026-12-18 |

Current resource API endpoints:
- https://data.humdata.org/api/3/action/resource_show?id=5111a5a4-9f4d-4af1-af57-9ef779af287e
- https://data.humdata.org/api/3/action/resource_show?id=32df9602-a962-4002-ab2d-e6afe22e9431

Current direct downloads:
- GeoJSON: https://data.humdata.org/dataset/6b2656e2-b915-4671-bfed-468d5edcd80a/resource/5111a5a4-9f4d-4af1-af57-9ef779af287e/download/yem_admin_boundaries.geojson.zip
- XLSX: https://data.humdata.org/dataset/6b2656e2-b915-4671-bfed-468d5edcd80a/resource/32df9602-a962-4002-ab2d-e6afe22e9431/download/yem_admin_boundaries.xlsx

The Round 22 resource IDs for shapefile and GeoJSON are stale and must not be reused for future download attempts.

## 3. Workbook structure reported by HDX file-structure inspection

The XLSX resource's HDX file-structure check reports successful structural inspection and these sheets:

| Sheet | Reported data rows (including header row in the HDX count) | Columns | Notes |
|---|---:|---:|---|
| `yem_admin0` | 2 | 17 | National level |
| `yem_admin1` | 23 | 24 | 22 governorates plus header |
| `yem_admin2` | 336 | 31 | 335 districts plus header |
| `yem_adminlines` | 921 | 17 | Administrative boundary line records |
| `yem_adminpoints` | 359 | 8 | Administrative point records |

The reported workbook headers include P-codes, names, source IDs, parent-level codes/names, version, updated/validity dates, language variants, area and administrative level. The ADM2 sheet includes `adm1_pcode` and `adm0_pcode` parent keys. This is useful schema evidence, not independent validation of row uniqueness, code integrity, geographic correctness, or the underlying geometry.

The GeoJSON preview metadata reports a successful import and a bounding box of approximately:
`BOX(41.814785358999984 12.106649996999977,54.53819993299999 19)`.
The preview layer fields include ADM2 P-code/name fields and parent ADM1/ADM0 identifiers. This is provider-side preview metadata, not a local raw-file inspection.

## 4. Historical level-3 caveat

The package's `caveats` field says an Admin Level 3 layer was added in November 2019, then later says “Admin Level 3 removed” and notes that the Admin Level 3 shapefile did not contain a full set of boundaries for all governorates. The current package title and notes explicitly describe ADM0–ADM2 only.

**Decision:** Do not claim that the current official package supplies a complete national Admin3/uzlah layer. Any lower-level hierarchy requires a separate source inventory, version/provenance audit, and coverage validation.

## 5. Retrieval outcome and integrity boundary

The HDX CKAN `package_show` and `resource_show` API calls succeeded and returned current package/resource metadata. Attempts to retrieve the actual GeoJSON ZIP and XLSX file through the web-fetch route returned `target_unreachable`. The prior direct-download route also failed.

Therefore:
- Metadata and workbook structure are verified from HDX API responses.
- No raw XLSX/GeoJSON/GDB bytes have been saved in the research workspace.
- No SHA-256 checksum has been calculated.
- No local GIS inspection, CRS confirmation, geometry validity check, topology check, P-code uniqueness test, parent-child join test, or spatial coverage validation has been performed.
- HDX's successful preview import is not a substitute for these tests.

## 6. Required next actions

1. Retry the current XLSX and GeoJSON resource URLs using an approved network-enabled download route.
2. Save original bytes read-only and calculate SHA-256 before opening or transforming them.
3. Record the exact retrieval timestamp, final URL, byte size and response headers.
4. Inspect workbook row counts, duplicate P-codes, null keys, language/name fields, parent-child referential integrity and admin-line/point linkage.
5. Inspect GeoJSON CRS, feature counts, geometry types, invalid geometries, empty geometries, overlaps/gaps and spatial extents.
6. Compare the local raw-file results with HDX preview metadata and document discrepancies.
7. Do not claim lower-level administrative coverage beyond ADM2 until an authoritative, complete source is independently verified.

## 7. Evidence classification

This round strengthens **source discoverability and metadata/schema evidence** for domain A. It does not close the raw-data validation gap and does not upgrade the evidence to validated spatial data.
