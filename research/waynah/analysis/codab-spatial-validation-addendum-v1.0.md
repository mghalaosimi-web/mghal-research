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

## Order-independent adminlines validation — 2026-12-23

### Corrected matching method

The validator no longer uses row position as an identity for \`yem_adminlines\`. It now creates a composite fingerprint from:
1. All shared, non-ignored source attributes.
2. Metric geometry reprojected to EPSG:6933.
3. Canonicalized line coordinate components, with direction normalized, multipart components sorted, and coordinates quantized to a documented 0.01 m grid.

The comparison uses multiset counts, so input row order is irrelevant and repeated records retain their multiplicity. No source ID was invented. A synthetic unit test also verifies that a \`LineString\` and an equivalent single-part \`MultiLineString\` match when reversed and shuffled.

### Actual CI result

- Push run: [51207006160](https://github.com/mghalaosimi-web/mghal-research/actions/runs/51207006160), commit \`d1c94fc9c5b7d5ff0dcc27acd563c6ef4365b5a1\`.
- Artifact: [17609498670](https://github.com/mghalaosimi-web/mghal-research/actions/runs/51207006160/artifacts/17609498670).
- Workflow and all steps: Success.
- Unit tests: 5 passed, 0 failed.
- JSON: \`overall_status=PASS_WITH_WARNINGS\`, errors 0, warnings 4.
- All 920 adminlines records are present in both sides of the GeoJSON/SHP and GeoJSON/GDB composite comparisons; 920/920 multiset records match in each comparison; no records are left unmatched.
- Two duplicate-signature groups remain, containing two excess indistinguishable records in total on each side. Consequently \`record_identity_proven=false\`: the multiset is equivalent, but individual identity cannot be uniquely assigned to the duplicate records. This is explicitly not treated as a clean unique-record match.
- Attribute-only adminlines matching contains 37 duplicate-signature groups; adding canonical geometry reduces the ambiguity to two composite groups.
- Geometry-only parity: 920/920 multiset matches for SHP and GDB at 0.01 m precision.
- The same result was independently repeated by PR run [51207009776](https://github.com/mghalaosimi-web/mghal-research/actions/runs/51207009776), artifact [17610815425](https://github.com/mghalaosimi-web/mghal-research/actions/runs/51207009776/artifacts/17610815425).

### Null Arabic-name investigation

The JSON now exposes context for both missing values:
- \`yem_admin0.adm0_name1\`: feature \`adm0_pcode=YEM\`, \`level=0\`.
- \`yem_adminpoints.name1\`: \`pcode=YEM\`, \`srcid=282\`, English \`name=Yemen\`, \`level=0\`.

Both are country-level records. No Arabic replacement was inserted. The source attribute remains null and is explicitly warned in JSON. A separate authoritative crosswalk would be needed before any derived Arabic label could be attached.

### G9 decision

G9 remains **Partial**. The previous row-order dependency is removed and the four-format adminlines multisets match, but two composite duplicate records remain individually indistinguishable and the two Arabic-name source values remain null. The current evidence is stronger and order-independent, but does not satisfy unique record identity and attribute completeness without further source adjudication.

The first permissive PASS remains rejected. The post-merge run 51204620201 validates the prior version on the merge commit; this new strict validation is on the COD-AB fix branch and must be merged only after PR review.


## Precision-grid reassessment — 2026-12-23 (supersedes the provisional 1 cm duplicate interpretation)

The first order-independent implementation used a 0.01 m grid. Its diagnostic output found two composite duplicate groups:
- Yemen–Saudi Arabia international-boundary records at source row positions 168 and 169.
- Yemen–Oman international-boundary records at source row positions 170 and 171.

These paired records share the same non-geometry attributes and their geometries fell into the same 1 cm quantization cells. However, the original geometry-validity audit identifies rows 168 and 171 as invalid while rows 169 and 170 are not listed as invalid. This is a warning that the 1 cm grid may have collapsed distinct near-coincident geometries, rather than proving exact source duplicates. Therefore the prior two-group interpretation is **not accepted as a final duplicate finding**.

The validator precision grid has been tightened to 0.000001 m (1 micrometre), which is substantially larger than the near-numerical metric discrepancies measured in the earlier row-wise parity checks, but much finer than 1 cm. The duplicate diagnostic now additionally records source WKB SHA-256, canonical metric WKB SHA-256, metric length, geometry validity and validity reason. A new unit test verifies that a 5 mm geometry change is not collapsed by the new grid.

Latest strict PR validation run [51207982717](https://github.com/mghalaosimi-web/mghal-research/actions/runs/51207982717) is pending at this addendum revision. Its JSON must be inspected before deciding whether composite duplicate ambiguity remains. G9 stays **Partial** until that result is reviewed and the two null Arabic source fields are adjudicated or formally retained as documented source omissions.


## Official Arabic country-name crosswalk — 2026-12-23

The null-name context identifies both affected features as country-level Yemen records. An official Yemen Parliament page identifies the country as «الجمهورية اليمنية» and describes «اليمن» as the short name: https://yemenparliament.gov.ye/Yemen.

A derived, provenance-tracked sidecar was added at:
\`research/waynah/free-ecosystem/codab_yem_derived_name_crosswalk.csv\`

It maps the two null records (admin0 P-code YEM; adminpoints P-code YEM / source ID 282) to the formal Arabic country name. The original COD-AB files and original null values remain unchanged. This is an explicit derived crosswalk, not a claim that the source attribute was populated. The short-vs-formal label choice remains a schema decision; the crosswalk records that limitation. G9 remains Partial until the 1 micrometre adminlines rerun is reviewed and the derived-name convention is accepted for the analysis output.


## 1 micrometre run rejected; candidate-graph method adopted — 2026-12-23

The 1 micrometre run [51208156938](https://github.com/mghalaosimi-web/mghal-research/actions/runs/51208156938), artifact [17611285312](https://github.com/mghalaosimi-web/mghal-research/actions/runs/51208156938/artifacts/17611285312), failed cross-format adminlines parity: 830/920 candidate signature matches and 90 unmatched records per side for both SHP and GDB. The JSON had zero warnings for geometry identity but four failures, so this run is explicitly rejected as a valid parity result. It demonstrated that a 1 micrometre coordinate grid is too strict for the observed cross-format serialization differences.

The validator now uses an order-independent, attribute-grouped bipartite candidate comparison:
- Group records by all shared non-ignored source attributes.
- Reproject line geometries to EPSG:6933.
- Build candidate edges where Hausdorff distance is at most 0.01 m.
- Accept a record match only where the candidate graph is one-to-one (degree 1 on both sides).
- Report groups with multiple candidates as ambiguous, groups with no candidate as unmatched, and retain the full distance matrix for diagnostics.
- Do not use row order or fabricate IDs.

The geometry-only multiset remains a separate 1 cm canonical diagnostic; the composite candidate graph is the decision-bearing comparison. The test suite now includes a 5 cm mutation test and duplicate ambiguity checks. Six unit tests are expected in the next run.

Latest candidate-graph code and tests are on PR #2. The next Actions artifact must be reviewed before any claim of adminlines parity. G9 remains **Partial**.


## Final order-independent adminlines validation — 2026-12-23 UTC

- GitHub Actions run [51211626924](https://github.com/mghalaosimi-web/mghal-research/actions/runs/51211626924), artifact [17612263092](https://github.com/mghalaosimi-web/mghal-research/actions/runs/51211626924/artifacts/17612263092), branch code/test commit \`1531eb4b30e735a1bc8d3444bc00b35324fadc72\`.
- Workflow conclusion: Success. Unit tests: **9 passed**. Actual validator JSON: \`PASS_WITH_WARNINGS\`, **0 errors / 2 warnings**.
- Raw-file size and SHA-256 checks passed for all four original assets; ZIP CRC and safe extraction passed.
- Feature counts match in GeoJSON/SHP/GDB/XLSX: admin0 1, admin1 22, admin2 335, adminlines 920, adminpoints 358. All vector layers are EPSG:4326.
- P-code uniqueness, parent-child integrity and polygon topology passed. Two invalid adminlines features (rows 168 and 171) occur in all three vector formats with the same reason, “Too few points in geometry component [52 19]”; they remain explicit source exceptions and were not repaired.
- **Adminlines has unique, order-independent composite correspondence:** 920/920 GeoJSON↔SHP and 920/920 GeoJSON↔GDB; 0 unmatched; 0 ambiguous groups; 0 unmatched records. Matching uses shared non-ignored source attributes plus EPSG:6933 Hausdorff candidates and one-to-one degree checks. It does not use row order or invent source IDs.
- Final candidate tolerance: **0.0005 m (0.5 mm)**. The preceding sensitivity run [51210696740](https://github.com/mghalaosimi-web/mghal-research/actions/runs/51210696740) measured competing cross-pair distances of 0.000994649 m and 0.001153626 m, while same-record differences were at most 7.8059056e-9 m. A 1 mm threshold introduced a competing edge in one group; 0.5 mm remains below the nearest competing geometry while above observed same-record serialization noise. At 0.5 mm all 920 matches are unique in both comparisons.
- Two source Arabic-name fields remain null: \`yem_admin0.adm0_name1\` and \`yem_adminpoints.name1\`. The provenance sidecar records formal «الجمهورية اليمنية» and short «اليمن» names from the Yemen Parliament page. The sidecar is derived reference only; no original value was inserted or overwritten.
- **G9 remains Partial** pending confirmation of the downstream short/formal Arabic-name schema choice and explicit representation of the two raw-null exceptions.

The 1 micrometre run 51208156938 remains rejected. The 1 cm candidate run exposed ambiguous near-coincident pairs; the final 0.5 mm threshold resolves those pairs using the measured separation gap and a unique one-to-one test.
