# COD-AB Yemen Reproducibility Manifest & Validation Report (TASK-01 / Gate G9)

- **Dataset:** Yemen - Subnational Administrative Boundaries (COD-AB)
- **Source Page:** https://data.humdata.org/dataset/cod-ab-yem
- **HDX Dataset ID:** `6b2656e2-b915-4671-bfed-468d5edcd80a`
- **Contributor / Primary Source:** OCHA Yemen / FISS (Primary source: CSO Yemen)
- **License:** CC BY-IGO
- **Validation Run (UTC):** `2026-12-22T22:46:52.794475+00:00`
- **Environment:** Python `3.11.2`, shapely `2.1.2`, geopandas `1.0.1`, pyogrio `0.12.1`, pyproj `3.7.2`, pandas `2.2.3`, openpyxl `3.1.5`

## 1. Raw Archive Checksums (Full SHA-256) & Sizes

| Filename | Size (bytes) | SHA-256 | Source URL |
| --- | ---: | --- | --- |
| `yem_admin_boundaries.geojson.zip` | 3476500 | `bf74256250bc6daf1a37de2fe7422c0a3d4a8a3e73aa24bca36eed1511b73d07` | https://data.humdata.org/dataset/cod-ab-yem |
| `yem_admin_boundaries.shp.zip` | 4117920 | `0bf2437679f3190d112ca1ead20ad41e35bd6fe9dca56b689e67d2e5d325ac7d` | https://data.humdata.org/dataset/cod-ab-yem |
| `yem_admin_boundaries.gdb.zip` | 1975190 | `f7a4ead4ecc539f4df0e23e4983417161ddf79e06f496ddee946ec677adf0210` | https://data.humdata.org/dataset/cod-ab-yem/resource/0374be70-374c-4ecc-a591-b2d1f2644f06 |
| `yem_admin_boundaries.xlsx` | 76497 | `ba69127c146f46a771c0825715d842b5b3a66fc9b0fb7d87437037c1ca580d63` | https://data.humdata.org/dataset/cod-ab-yem/resource/4a17b830-0902-455c-a57d-551392f5a795 |

## 2. How to Reproduce

```bash
pip install -r requirements-codab.txt
python3 validate_codab_yem.py --input-dir <path-to-4-raw-files> --output-json codab_yem_validation_results.json
```

## 3. Cross-Format Parity & Geometry Validity

| Layer | GeoJSON rows | SHP rows | GDB rows | XLSX rows | CRS | Invalid (GJ/SHP/GDB) | Parity |
| --- | ---: | ---: | ---: | ---: | --- | --- | --- |
| `yem_admin0` | 1 | 1 | 1 | 1 | `EPSG:4326` | `0/0/0` | PASS |
| `yem_admin1` | 22 | 22 | 22 | 22 | `EPSG:4326` | `0/0/0` | PASS |
| `yem_admin2` | 335 | 335 | 335 | 335 | `EPSG:4326` | `0/0/0` | PASS |
| `yem_adminlines` | 920 | 920 | 920 | 920 | `EPSG:4326` | `2/2/2` | PASS |
| `yem_adminpoints` | 358 | 358 | 358 | 358 | `EPSG:4326` | `0/0/0` | PASS |

## 4. Topology, Geodesic Area & P-Code Hierarchy

- **Pairwise overlaps (> 1e-6 km²):** `admin1` = **0**, `admin2` = **0**
- **Geodesic Area (WGS84):** `admin0` = **453,080.7867 km²** | `union(admin1)` diff = **`+0.000000 km²`** | `union(admin2)` diff = **`+0.000000 km²`**
- **P-code Uniqueness:** `adm0` = 1, `adm1` = 22, `adm2` = 335, `adminpoints` = 358 (exact union match = `True`)
- **Parent-Child Orphans:** `adm1→adm0` = 0, `adm2→adm1` = 0, `adm2→adm0` = 0
- **Arabic Name Nulls:** `adm1_name1` = 0, `adm2_name1` = 0, `adminpoints.name1` = 1

## 5. Isolated Exceptions in `yem_adminlines` (All 3 Vector Formats Identical)

- Row `168` (`YEM` ↔ `SAU`, `International boundary`, `line_code=1.0`, `level=0`): `Too few points in geometry component[52 19]`
- Row `171` (`YEM` ↔ `OMN`, `International boundary`, `line_code=1.0`, `level=0`): `Too few points in geometry component[52 19]`

These two degenerate international-boundary components at the Yemen–Saudi Arabia–Oman tripoint `[52, 19]` do **not** affect the validity of polygon layers `admin0`, `admin1`, or `admin2` (all 100% valid, 0 overlaps, 0 gaps).
