# COD-AB Yemen — Validation Execution Status

**Research:** WAYNAH / MGHAL-RESEARCH-002  
**Governing protocol:** comprehensive-research-plan-v2.1.md (unchanged)  
**Gate:** G9 — Partial (strict run completed; residual record-identity and source-attribute limitations remain).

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

- `validate_codab_yem.py`: metric geometry comparison in EPSG:6933; order-independent adminlines matching through shared source attributes plus spatially indexed, unique one-to-one Hausdorff candidates at 0.5 mm; no row-order identity or invented IDs; strict failure on unmatched or ambiguous record groups.
- `requirements-codab.txt`: pinned GeoPandas, Pyogrio, Shapely, PyProj, Pandas and OpenPyXL.
- `.github/workflows/codab-validation-r2.yml`: strict workflow for the branch/PR.
- `analysis/codab-spatial-validation-addendum-v1.0.md`: detailed results and limitations.

## 4. Remaining G9 requirements

## 4. Strict rerun — executed and artifact reviewed

GitHub Actions run `51201521636` completed successfully against commit `69594b02ec38b5b63e612d4a4ecd0b7ddd2d4fa7`. The job installed pinned dependencies, executed the strict validator and uploaded artifact `17607998026` (`codab-yem-validation-strict`). The artifact contains a real `codab_yem_validation_results.json` generated at runtime.

Observed JSON result:
- `overall_status`: `PASS`; zero errors and zero warnings.
- Feature counts: admin0 1; admin1 22; admin2 335; adminlines 920; adminpoints 358 in GeoJSON, SHP, GDB and XLSX.
- CRS: EPSG:4326 for all vector layers.
- Attribute parity: zero mismatches for all compared attributes, using P-code for polygon/point layers.
- Geometry parity: zero mismatches under the implemented 1 m Hausdorff / 100 m² symmetric-difference thresholds; maximum recorded distances were near numerical precision and maximum symmetric differences below 0.002 m².
- P-code uniqueness and parent-child orphan checks passed; topology reported no significant overlaps or partition gaps.
- Two invalid line geometries at row indices 168 and 171 were identified consistently in all three vector formats and match the documented known exceptions.
- Runtime versions: Python 3.11.18, GeoPandas 1.0.1, Shapely 2.1.2, Pyogrio 0.12.1, PyProj 3.7.2, Pandas 2.2.3.

Artifact: https://github.com/mghalaosimi-web/mghal-research/actions/runs/51201521636/artifacts/17607998026
Run: https://github.com/mghalaosimi-web/mghal-research/actions/runs/51201521636

## 5. Remaining limitations — G9 stays Partial

Adminlines no longer depends on row order. The final candidate-graph run uniquely matched 920/920 records for GeoJSON↔SHP and GeoJSON↔GDB, with zero unmatched and zero ambiguous groups. The 0.5 mm Hausdorff tolerance is supported by measured separation from the nearest competing candidate. Two country-level source attributes (`yem_admin0.adm0_name1`, `yem_adminpoints.name1`) remain null; the official crosswalk provides formal and short names without altering source data. These raw omissions remain explicit, so G9 is Partial pending downstream schema disposition. The earlier permissive PASS and the 1 µm failed run remain rejected.

## Order-independent adminlines rerun — 2026-12-23

The validator was revised to remove row-order matching. Composite fingerprints use shared source attributes plus canonical metric line coordinates in EPSG:6933 at a 0.01 m precision grid. Line direction and multipart component order are normalized; the comparison is a multiset, not an invented source ID.

Verified push run [51207006160](https://github.com/mghalaosimi-web/mghal-research/actions/runs/51207006160) at commit \`d1c94fc9c5b7d5ff0dcc27acd563c6ef4365b5a1\` completed successfully. Unit tests: 5/5 passed. JSON artifact [17609498670](https://github.com/mghalaosimi-web/mghal-research/actions/runs/51207006160/artifacts/17609498670) reports \`PASS_WITH_WARNINGS\`, 0 errors, 4 warnings. Adminlines: 920/920 multiset matches for SHP and GDB; 2 duplicate-signature groups with 2 excess indistinguishable records per comparison, so \`record_identity_proven=false\`. Null Arabic-name context: admin0 P-code YEM, level 0; adminpoints P-code YEM, source ID 282, English name Yemen, level 0. No missing values were imputed.

Repeat PR run [51207009776](https://github.com/mghalaosimi-web/mghal-research/actions/runs/51207009776), artifact [17610815425](https://github.com/mghalaosimi-web/mghal-research/actions/runs/51207009776/artifacts/17610815425), produced the same result. G9 remains Partial pending adjudication of duplicate composite records and missing Arabic source attributes.


## Latest strict run — 2026-12-23 UTC

Run [51211626924](https://github.com/mghalaosimi-web/mghal-research/actions/runs/51211626924), artifact [17612263092](https://github.com/mghalaosimi-web/mghal-research/actions/runs/51211626924/artifacts/17612263092), tested code/test commit \`1531eb4b30e735a1bc8d3444bc00b35324fadc72\`. Workflow succeeded; **9 unit tests passed**; JSON \`PASS_WITH_WARNINGS\`, 0 errors, 2 warnings.

Adminlines has 920/920 unique one-to-one order-independent composite correspondences in both GeoJSON↔SHP and GeoJSON↔GDB comparisons using a data-derived 0.0005 m Hausdorff tolerance; 0 unmatched and 0 ambiguous. Maximum accepted same-record Hausdorff distance was 7.8059056e-9 m. All four raw-file sizes and SHA-256 hashes match the manifest; ZIP CRC, counts, CRS, P-code uniqueness, parent-child integrity and polygon topology passed. Two invalid line records (168, 171) remain known source exceptions. Two Arabic source attributes remain null; official formal and short names are documented in the derived crosswalk without modifying source files.

**G9 remains Partial** pending the downstream short/formal Arabic-name schema choice and formal handling of the raw-null source fields. The validator's PASS_WITH_WARNINGS is not proof that the raw fields were populated.


## Final PR-head rerun — 2026-12-23 UTC

Run [51212457616](https://github.com/mghalaosimi-web/mghal-research/actions/runs/51212457616) tested the documentation-updated PR #2 head \`98ee927f79fbf626c85f47418f3dff7bae330467\`; artifact [17612802298](https://github.com/mghalaosimi-web/mghal-research/actions/runs/51212457616/artifacts/17612802298) was downloaded and inspected. Workflow succeeded; 9 unit tests passed; JSON \`PASS_WITH_WARNINGS\`, 0 errors, 2 documented source-null warnings. Both adminlines comparisons again produced 920/920 unique one-to-one matches at 0.5 mm. This is the latest PR-head artifact; it reproduces the results of run 51211626924.
