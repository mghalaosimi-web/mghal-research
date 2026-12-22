# COD-AB Yemen — Validation Execution Status

**Research:** WAYNAH / MGHAL-RESEARCH-002  
**Governing protocol:** comprehensive-research-plan-v2.1.md  
**Scope:** Reproducible verification of the four preserved COD-AB resources.  
**Status:** Raw-byte integrity verified; GIS execution pending CI result.

## 1. Preserved source resources

All four original files were fetched from the repository branch `main`. Their exact byte lengths and SHA-256 values were independently recomputed from the base64-decoded file bytes and match the existing manifest:

| File | Bytes | SHA-256 |
|---|---:|---|
| yem_admin_boundaries.geojson.zip | 3,476,500 | bf74256250bc6daf1a37de2fe7422c0a3d4a8a3e73aa24bca36eed1511b73d07 |
| yem_admin_boundaries.shp.zip | 4,117,920 | 0bf2437679f3190d112ca1ead20ad41e35bd6fe9dca56b689e67d2e5d325ac7d |
| yem_admin_boundaries.gdb.zip | 1,975,190 | f7a4ead4ecc539f4df0e23e4983417161ddf79e06f496ddee946ec677adf0210 |
| yem_admin_boundaries.xlsx | 76,497 | ba69127c146f46a771c0825715d842b5b3a66fc9b0fb7d87437037c1ca580d63 |

These are SHA-256 values of the actual file bytes, not Git blob object IDs.

## 2. Existing validation report — limitations

The legacy script `Validate Codab Yem.py` is useful for initial counts, CRS inspection, polygon overlap checks, area conservation and parent-code orphan checks. It does **not** establish cross-format parity: its parity fields compare row counts and invalid-geometry counts, not keyed attribute or geometry equality. It also does not explicitly fail on duplicate P-codes, does not compare XLSX attributes to vector attributes, and does not perform a full archive CRC/path-safety audit.

The legacy command examples reference `validate_codab_yem.py` and `requirements-codab.txt`, whereas the uploaded files use names containing spaces and capital letters. Those commands therefore do not run unchanged against the uploaded filenames.

## 3. Reproducibility remediation

A canonical script and pinned requirements file are added with a GitHub Actions workflow. The script emits a structured JSON report containing file integrity, SHA-256, archive integrity, layer inventory, feature counts, CRS, geometry validity, topology, P-code uniqueness, parent-child checks, attribute completeness, keyed cross-format attribute/geometry parity, known exceptions, warnings, errors and execution metadata.

## 4. Known line-layer exceptions

The two manifest exceptions in `yem_adminlines` (rows 168 and 171) must remain isolated as line-layer exceptions. They do not invalidate the separate polygon-layer assessment. The rerun must confirm whether these are the only invalid line features in each vector format.

## 5. Gate decision

G9 is **not yet Pass**. Raw-file existence, byte sizes and SHA-256 are verified. Archive CRC, actual layer inventories, feature-level parity, topology and the upgraded script's execution must be confirmed by the workflow JSON artifact. A CI failure or missing artifact leaves G9 Partial/Blocked; no narrative claim substitutes for the JSON output.
