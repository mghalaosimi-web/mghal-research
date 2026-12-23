# COD-AB Yemen — Spatial Validation Addendum v1.0

**Date:** 2026-12-23  
**Branch evidence:** `main` source files; validation work on `feat/waynah-research-final-evidence-closure`.  
**Gate:** G9 — Partial, not Pass.

## 1. Raw-file integrity

The four repository assets were fetched as base64, decoded to their original bytes and hashed with a verified SHA-256 implementation. Sizes and SHA-256 values match the existing Manifest exactly:

| File | Bytes | SHA-256 |
|---|---:|---|
| `yem_admin_boundaries.geojson.zip` | 3,476,500 | `bf74256250bc6daf1a37de2fe7422c0a3d4a8a3e73aa24bca36eed1511b73d07` |
| `yem_admin_boundaries.shp.zip` | 4,117,920 | `0bf2437679f3190d112ca1ead20ad41e35bd6fe9dca56b689e67d2e5d325ac7d` |
| `yem_admin_boundaries.gdb.zip` | 1,975,190 | `f7a4ead4ecc539f4df0e23e4983417161ddf79e06f496ddee946ec677adf0210` |
| `yem_admin_boundaries.xlsx` | 76,497 | `ba69127c146f46a771c0825715d842b5b3a66fc9b0fb7d87437037c1ca580d63` |

These are SHA-256 hashes of actual bytes, not Git blob IDs.

## 2. First CI execution

GitHub Actions run `51199080586` installed the pinned environment, extracted the three ZIP archives, passed ZIP CRC tests and emitted a JSON artifact. The first script reported:
- GeoJSON/SHP/GDB/XLSX row counts: admin0 1; admin1 22; admin2 335; adminlines 920; adminpoints 358.
- CRS EPSG:4326 for every vector layer.
- No null or empty geometries in vector layers.
- Polygon and point layers: zero invalid geometries.
- `yem_adminlines`: exactly two invalid features at row indices 168 and 171 in GeoJSON, SHP and GDB, matching the documented international-boundary exceptions.
- No P-code duplicates/nulls in admin0/admin1/admin2/adminpoints.
- No parent-child orphan codes.
- No admin1/admin2 pairwise overlaps above 1e-6 km²; admin1 and admin2 union symmetric difference from admin0 was 0.0 km²; admin2-within-admin1 check found no parent gap/overlap exceptions.
- Attribute parity among keyed polygon/point layers and XLSX returned zero mismatches in the first run.

## 3. Why the first PASS is rejected

The first validator used `equals_exact(..., tolerance=1e-8)` and found geometry differences:
- admin1: 16 GeoJSON-vs-SHP and 1 GeoJSON-vs-GDB.
- admin2: 306 GeoJSON-vs-SHP and 5 GeoJSON-vs-GDB.
- adminlines: 2 GeoJSON-vs-SHP.
- admin0 and adminpoints: zero.

These differences may be coordinate precision or substantive geometry changes; the first JSON did not report metric distances or symmetric-difference areas. Therefore its overall PASS is a false-positive acceptance criterion and is not accepted as evidence of cross-format geometry parity.

The first parity routine also collapsed the 920 adminlines to only two unique composite keys, leaving 914 null keys. Its reported line attribute parity was therefore not a valid 920-record comparison.

## 4. Corrective validator

The branch now contains `validate_codab_yem.py` with:
- metric geometry comparison in EPSG:6933, reporting Hausdorff distance and symmetric-difference area;
- a 1 metre / 100 m² tolerance explicitly recorded in JSON;
- row-order comparisons for adminlines because no stable unique join key was established, with that limitation exposed;
- hard failure on attribute/geometry mismatches and unusable joins;
- ZIP CRC and safe-path extraction checks;
- pinned dependencies and JSON output.

A strict rerun of this revised script has **not yet been verified**. The GitHub Actions artifact from the first run is not the strict rerun result. Do not copy it into the repository as the final `codab_yem_validation_results.json`.

## 5. Newly observed attribute completeness issue

The first JSON shows one missing Arabic name in `yem_admin0.adm0_name1` and one missing Arabic name in `yem_adminpoints.name1`. The latter matches the manifest; the former was not called out in the manifest and needs an explicit explanation (country-level label may be intentionally absent, but that is not assumed).

## 6. Gate decision

G9 remains **Partial**. The following are supported by the first actual run: raw-file integrity, ZIP CRC, layer counts, vector CRS, polygon validity, known line exceptions, P-code uniqueness, parent-child integrity and polygon coverage/overlap checks. G9 cannot pass until the corrected script is actually rerun, its JSON is reviewed, geometry parity is adjudicated, and the adminlines row-order limitation and missing Arabic names are documented.

**First-run artifact:** https://github.com/mghalaosimi-web/mghal-research/actions/runs/51199080586/artifacts/17606708355

## Post-execution correction — 2026-12-23

This section supersedes the pre-run statements above that the strict rerun had not yet been verified. Strict GitHub Actions run [51201521636](https://github.com/mghalaosimi-web/mghal-research/actions/runs/51201521636) completed successfully and produced artifact [17607998026](https://github.com/mghalaosimi-web/mghal-research/actions/runs/51201521636/artifacts/17607998026). The artifact JSON reports `overall_status=PASS`, zero errors and warnings, all five layers across GeoJSON/SHP/GDB/XLSX, matching counts, EPSG:4326, no attribute mismatches and no metric geometry mismatches within the implemented tolerances.

G9 nevertheless remains **Partial**, not Pass: `yem_adminlines` is compared by row order rather than an order-independent feature identity, and `yem_admin0.adm0_name1` plus one `yem_adminpoints.name1` value are null. The strict run is a successful execution of implemented checks, not proof beyond those limitations. The old permissive run's PASS remains rejected.
