# COD-AB Yemen — Validation Execution Status

**Research:** WAYNAH / MGHAL-RESEARCH-002  
**Governing protocol:** comprehensive-research-plan-v2.1.md (unchanged)  
**Gate:** G9 — Partial.

## 1. Source-file integrity — verified

The four original files exist in `research/waynah/free-ecosystem/`. Their actual byte sizes and independently recomputed SHA-256 hashes match the original Manifest exactly:

| File | Bytes | SHA-256 |
|---|---:|---|
| yem_admin_boundaries.geojson.zip | 3,476,500 | bf74256250bc6daf1a37de2fe7422c0a3d4a8a3e73aa24bca36eed1511b73d07 |
| yem_admin_boundaries.shp.zip | 4,117,920 | 0bf2437679f3190d112ca1ead20ad41e35bd6fe9dca56b689e67d2e5d325ac7d |
| yem_admin_boundaries.gdb.zip | 1,975,190 | f7a4ead4ecc539f4df0e23e4983417161ddf79e06f496ddee946ec677adf0210 |
| yem_admin_boundaries.xlsx | 76,497 | ba69127c146f46a771c0825715d842b5b3a66fc9b0fb7d87437037c1ca580d63 |

These values are SHA-256 of raw file bytes, not Git Blob SHA.

## 2. First actual execution — artifact exists, overall PASS rejected

GitHub Actions run `51199080586` installed the pinned environment, passed ZIP CRC checks and emitted a JSON artifact. The first run verified:
- counts across GeoJSON/SHP/GDB/XLSX: admin0 1, admin1 22, admin2 335, adminlines 920, adminpoints 358;
- EPSG:4326 for all vector layers;
- no null/empty geometries; no invalid admin0/admin1/admin2/adminpoints geometries;
- exactly two invalid `yem_adminlines` features (indices 168,171) in all three vector formats;
- unique/non-null P-codes for admin0/admin1/admin2/adminpoints;
- no parent-child orphan P-codes;
- no admin1/admin2 overlaps above 1e-6 km² and zero admin0-union symmetric difference;
- zero parent partition differences in the first topology run.

However, the first JSON also showed geometry parity differences under a strict 1e-8-degree comparison: admin1 16 GeoJSON/SHP and 1 GeoJSON/GDB; admin2 306 GeoJSON/SHP and 5 GeoJSON/GDB; adminlines 2 GeoJSON/SHP. The old script still returned overall PASS because it did not use these mismatches as a failure condition. Its adminlines attribute join collapsed 920 rows to two composite keys, so line parity was not valid.

Therefore, the first artifact's overall PASS is explicitly rejected.

Artifact: https://github.com/mghalaosimi-web/mghal-research/actions/runs/51199080586/artifacts/17606708355

## 3. Corrective work added

- `validate_codab_yem.py`: revised metric geometry comparison in EPSG:6933; records Hausdorff distance and symmetric-difference area; applies explicit 1 m / 100 m² tolerances; uses row-order comparison for adminlines only while disclosing lack of stable unique key; fails on parity mismatches or unusable joins.
- `requirements-codab.txt`: pinned GeoPandas, Pyogrio, Shapely, PyProj, Pandas and OpenPyXL.
- `.github/workflows/codab-validation-r2.yml`: strict workflow for the branch/PR.
- `analysis/codab-spatial-validation-addendum-v1.0.md`: detailed results and limitations.

## 4. Remaining G9 requirements

A strict rerun of the corrected validator has not yet been verified in this session. The JSON artifact above belongs to the first, permissive validator and must not be represented as the final strict result. G9 stays Partial until the strict JSON is produced and reviewed, metric differences are adjudicated, and the two missing Arabic-name fields (one in admin0, one in adminpoints) are explained.
