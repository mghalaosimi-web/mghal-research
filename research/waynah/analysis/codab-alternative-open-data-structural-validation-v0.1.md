# WAYNAH — COD-AB Alternative Open Data Structural Validation v0.1
**Date:** 2026-12-20 | **Research ID:** MGHAL-RESEARCH-002

## 1. Dataset identity
Repository: https://github.com/open-admin-data/yemen-administrative-divisions
README states 22 governorates, 335 districts, WGS84 point coordinates, CC BY 4.0 and last update 2026-09-08. LICENSE declares Creative Commons Attribution 4.0 International and names copyright holder jakkrapongt (2026). The repository does not provide a complete per-record source lineage or demonstrated reconciliation with the current OCHA/CSO COD-AB publisher copy. It is a third-party secondary dataset, not official COD-AB.

## 2. Retrieved artefacts
| File | Retrieved text bytes | Git blob SHA |
|---|---:|---|
| README.md | 5,408 | f2e8407ce03ca8d4ace163de3a7c1b0797875ebd |
| LICENSE | 667 | 10f443544a236a841a885a12259dda793e6c5ec1 |
| data/all-governorate.json | 14,309 | c29482b317c917f9f37315d40fb964f4988bd7e4 |
| data/all-district.json | 267,927 | e884e01f4d7e261469e3344bd54783f09ca766af |
| data/schema.json | 1,621 | 6f14809c628d7fef56999fe254b439c68ad74f57 |
| data/hierarchy.json | 94,286 | 75f5a4d3e5b8f633e2d1744c6da02d3b7d001a3b |

Git blob SHAs are source-version identifiers, not SHA-256 checksums of downloaded archive files. No archive or polygon file was downloaded.

## 3. Structural checks on retrieved JSON
| Test | Result |
|---|---:|
| Governorate records | 22 |
| District records | 335 |
| Unique governorate IDs | 22/22 |
| Unique district IDs | 335/335 |
| Unique code IDs within each level | 22/22 and 335/335 |
| Missing IDs | 0 |
| Missing Arabic or English names | 0 |
| Districts without parent ID | 0 |
| District parent IDs resolving to governorate IDs | 335/335 |
| Governorate child counts matching observed districts | 22/22 |
| Records with missing/non-numeric coordinates | 0/357 |
| Coordinate extent | 12.498–17.916 N; 42.591–54.086 E |

The tests were performed by parsing the retrieved JSON text and checking record counts, uniqueness, parent references, child-count agreement and numeric coordinate presence.

## 4. Not validated
No polygon/multipolygon geometry is present in the aggregate JSON files. No geometry validity, ring, self-intersection, topology, overlap/gap, area, point-in-polygon or authoritative boundary comparison was possible. The README labels point coordinates WGS84, but coordinate accuracy is not independently established. No authoritative P-code crosswalk was run. The source and metadata objects are empty for all 335 district records. No complete lower-level gazetteer is supplied.

## 5. Disposition
The dataset is internally coherent at the JSON hierarchy level. This does not establish geographic accuracy, legal boundary currency or official completeness. Retain only as a secondary candidate for administrative names, identifiers and approximate point coordinates after attribution. Do not use as authoritative geometry or promote records to verified. Official COD-AB raw-file retrieval and spatial validation gate G9 remain blocked.

## 6. Reproduction
GitHub file retrieval and in-memory JavaScript JSON parsing on 2026-12-20; no GIS desktop engine or polygon library used. No paid tools or services used.
