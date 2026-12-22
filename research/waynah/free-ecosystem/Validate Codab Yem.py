#!/usr/bin/env python3
"""
Reproducible COD-AB Yemen (OCHA/CSO via HDX) Validation Script — WAYNAH TASK-01 / Gate G9.
Validates all 4 official archives (GeoJSON, SHP, GDB, XLSX):
  - Full SHA-256 checksums & exact byte sizes
  - CRS, geometry types, feature counts, bounding boxes
  - Geometry validity (shapely.is_valid / explain_validity — PostGIS ST_IsValid equivalent)
  - Null/empty geometries
  - Pairwise overlaps (> 1e-6 km^2) inside admin1 & admin2
  - Geodesic WGS84 areas (pyproj.Geod) & union difference vs admin0
  - P-code uniqueness, nulls, and parent-child hierarchy (admin2 -> admin1 -> admin0)
  - Arabic name completeness
  - Cross-format parity (GeoJSON vs SHP vs GDB vs XLSX)
  - Isolated diagnostic of invalid rows in yem_adminlines

Usage:
  python3 validate_codab_yem.py --input-dir <dir_containing_4_files> --output-json codab_yem_validation_results.json
"""
import argparse
import hashlib
import json
import os
import platform
import shutil
import tempfile
import zipfile
from datetime import datetime, timezone

import geopandas as gpd
import openpyxl
import pandas as pd
import pyogrio
import pyproj
import shapely
from pyproj import Geod
from shapely.ops import unary_union
from shapely.validation import explain_validity

EXPECTED_FILES = [
    "yem_admin_boundaries.geojson.zip",
    "yem_admin_boundaries.shp.zip",
    "yem_admin_boundaries.gdb.zip",
    "yem_admin_boundaries.xlsx",
]


def sha256_file(path: str) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def geod_area_km2(geod: Geod, geom) -> float:
    if geom is None or geom.is_empty:
        return 0.0
    area, _ = geod.geometry_area_perimeter(geom)
    return abs(area) / 1e6


def main():
    parser = argparse.ArgumentParser(description="Validate Yemen COD-AB archives (TASK-01 / Gate G9).")
    parser.add_argument("--input-dir", required=True, help="Directory containing the 4 raw COD-AB files.")
    parser.add_argument("--output-json", required=True, help="Path to write JSON validation results.")
    args = parser.parse_args()

    geod = Geod(ellps="WGS84")
    results = {
        "audit_metadata": {
            "task_id": "TASK-01",
            "gate_id": "G9",
            "dataset_name": "Yemen - Subnational Administrative Boundaries (COD-AB)",
            "source_page": "https://data.humdata.org/dataset/cod-ab-yem",
            "hdx_dataset_id": "6b2656e2-b915-4671-bfed-468d5edcd80a",
            "license": "CC BY-IGO",
            "contributor": "OCHA Yemen / FISS (Primary source: CSO Yemen)",
            "run_utc": datetime.now(timezone.utc).isoformat(),
            "environment": {
                "python": platform.python_version(),
                "platform": platform.platform(),
                "shapely": shapely.__version__,
                "geopandas": gpd.__version__,
                "pyogrio": pyogrio.__version__,
                "pyproj": pyproj.__version__,
                "pandas": pd.__version__,
                "openpyxl": openpyxl.__version__,
            },
        },
        "files": {},
        "geojson_layers": {},
        "topology_checks": {},
        "pcode_and_hierarchy_checks": {},
        "invalid_adminlines_diagnostics": [],
        "governorates_summary": [],
        "cross_format_parity": {},
    }

    # 1. File hashes, sizes, zip inventories
    for fn in EXPECTED_FILES:
        path = os.path.join(args.input_dir, fn)
        if not os.path.exists(path):
            raise FileNotFoundError(f"Missing expected archive: {path}")
        entry = {
            "filename": fn,
            "size_bytes": os.path.getsize(path),
            "sha256": sha256_file(path),
        }
        if fn.endswith(".zip"):
            with zipfile.ZipFile(path, "r") as z:
                entry["contents"] = [
                    {
                        "name": info.filename,
                        "file_size": info.file_size,
                        "date_time": f"{info.date_time[0]:04d}-{info.date_time[1]:02d}-{info.date_time[2]:02d}T{info.date_time[3]:02d}:{info.date_time[4]:02d}:{info.date_time[5]:02d}",
                    }
                    for info in z.infolist()
                ]
        results["files"][fn] = entry

    tmp_dir = tempfile.mkdtemp(prefix="codab_validate_")
    try:
        for fn in EXPECTED_FILES[:3]:
            out_sub = os.path.join(tmp_dir, fn.replace(".zip", ""))
            os.makedirs(out_sub, exist_ok=True)
            with zipfile.ZipFile(os.path.join(args.input_dir, fn), "r") as z:
                z.extractall(out_sub)

        # 2. GeoJSON full validation
        gj_dir = os.path.join(tmp_dir, "yem_admin_boundaries.geojson")
        gjs = {}
        for fn in sorted(os.listdir(gj_dir)):
            if not fn.endswith(".geojson"):
                continue
            gdf = gpd.read_file(os.path.join(gj_dir, fn))
            layer_name = fn.replace(".geojson", "")
            gjs[layer_name] = gdf
            invalid_details = []
            for idx, geom in enumerate(gdf.geometry):
                if geom is None:
                    invalid_details.append({"row_index": idx, "reason": "NULL"})
                elif geom.is_empty:
                    invalid_details.append({"row_index": idx, "reason": "EMPTY"})
                elif not geom.is_valid:
                    info = {"row_index": idx, "reason": explain_validity(geom)}
                    for c in ("a_pcode", "b_pcode", "a_name", "b_name", "line_code", "line_type", "level", "adm0_pcode", "adm1_pcode", "adm2_pcode", "pcode"):
                        if c in gdf.columns:
                            val = gdf[c].iloc[idx]
                            info[c] = None if pd.isna(val) else (val.item() if hasattr(val, "item") else val)
                    invalid_details.append(info)
            results["geojson_layers"][layer_name] = {
                "rows": int(len(gdf)),
                "crs": str(gdf.crs),
                "geom_types": {str(k): int(v) for k, v in gdf.geom_type.value_counts().items()},
                "bounds_wgs84": [round(float(x), 6) for x in gdf.total_bounds.tolist()],
                "null_geometries": int(gdf.geometry.isna().sum()),
                "empty_geometries": int(gdf.geometry.is_empty.sum()),
                "invalid_geometries": int(len(invalid_details)),
                "columns": list(gdf.columns),
            }
            if layer_name == "yem_adminlines" and invalid_details:
                results["invalid_adminlines_diagnostics"] = invalid_details

        # 3. Topology: pairwise overlaps & geodesic area conservation
        overlap_summary = {}
        for lyr, pcol in [("yem_admin1", "adm1_pcode"), ("yem_admin2", "adm2_pcode")]:
            gdf = gjs[lyr]
            sindex = gdf.sindex
            overlaps = []
            for i, geom_i in enumerate(gdf.geometry):
                for j in sindex.intersection(geom_i.bounds):
                    if j <= i:
                        continue
                    geom_j = gdf.geometry.iloc[j]
                    if geom_i.intersects(geom_j):
                        inter = geom_i.intersection(geom_j)
                        if inter.area > 0:
                            a_km2 = geod_area_km2(geod, inter)
                            if a_km2 > 1e-6:
                                overlaps.append({
                                    "pcode_a": str(gdf[pcol].iloc[i]),
                                    "pcode_b": str(gdf[pcol].iloc[j]),
                                    "overlap_km2": round(a_km2, 6),
                                })
            overlap_summary[lyr] = {"count_gt_1e-6_km2": len(overlaps), "overlaps": overlaps}

        a0 = geod_area_km2(geod, gjs["yem_admin0"].geometry.iloc[0])
        a1 = geod_area_km2(geod, unary_union(gjs["yem_admin1"].geometry))
        a2 = geod_area_km2(geod, unary_union(gjs["yem_admin2"].geometry))
        results["topology_checks"] = {
            "pairwise_overlaps": overlap_summary,
            "geodesic_area_km2": {
                "admin0": round(a0, 4),
                "union_admin1": round(a1, 4),
                "union_admin2": round(a2, 4),
                "diff_admin1_minus_admin0_km2": round(a1 - a0, 6),
                "diff_admin2_minus_admin0_km2": round(a2 - a0, 6),
                "admin0_attr_area_sqkm": round(float(gjs["yem_admin0"]["area_sqkm"].iloc[0]), 6),
                "sum_admin1_attr_area_sqkm": round(float(gjs["yem_admin1"]["area_sqkm"].sum()), 6),
                "sum_admin2_attr_area_sqkm": round(float(gjs["yem_admin2"]["area_sqkm"].sum()), 6),
            },
        }

        # 4. P-code uniqueness, nulls, parent-child hierarchy, Arabic names
        adm0_set = set(gjs["yem_admin0"]["adm0_pcode"].dropna())
        adm1_set = set(gjs["yem_admin1"]["adm1_pcode"].dropna())
        adm2_set = set(gjs["yem_admin2"]["adm2_pcode"].dropna())
        pts_set = set(gjs["yem_adminpoints"]["pcode"].dropna())

        results["pcode_and_hierarchy_checks"] = {
            "adm0_unique": len(adm0_set),
            "adm0_nulls": int(gjs["yem_admin0"]["adm0_pcode"].isna().sum()),
            "adm1_unique": len(adm1_set),
            "adm1_nulls": int(gjs["yem_admin1"]["adm1_pcode"].isna().sum()),
            "adm2_unique": len(adm2_set),
            "adm2_nulls": int(gjs["yem_admin2"]["adm2_pcode"].isna().sum()),
            "adminpoints_unique": len(pts_set),
            "adminpoints_nulls": int(gjs["yem_adminpoints"]["pcode"].isna().sum()),
            "adm1_orphans_not_in_adm0": sorted(list(set(gjs["yem_admin1"]["adm0_pcode"].dropna()) - adm0_set)),
            "adm2_orphans_not_in_adm1": sorted(list(set(gjs["yem_admin2"]["adm1_pcode"].dropna()) - adm1_set)),
            "adm2_orphans_not_in_adm0": sorted(list(set(gjs["yem_admin2"]["adm0_pcode"].dropna()) - adm0_set)),
            "adminpoints_exact_union_match": (pts_set == (adm0_set | adm1_set | adm2_set)),
            "arabic_name_nulls": {
                "adm1_name1": int(gjs["yem_admin1"]["adm1_name1"].isna().sum()),
                "adm2_name1": int(gjs["yem_admin2"]["adm2_name1"].isna().sum()),
                "adminpoints_name1": int(gjs["yem_adminpoints"]["name1"].isna().sum()),
            },
        }

        # Governorate summary
        dc = gjs["yem_admin2"].groupby("adm1_pcode").size().rename("districts_count")
        gov_df = gjs["yem_admin1"][["adm1_pcode", "adm1_srcid", "adm1_name", "adm1_name1", "area_sqkm"]].merge(dc, on="adm1_pcode")
        results["governorates_summary"] = [
            {
                "adm1_pcode": r["adm1_pcode"],
                "adm1_srcid": r["adm1_srcid"],
                "name_en": r["adm1_name"],
                "name_ar": r["adm1_name1"],
                "districts_count": int(r["districts_count"]),
                "area_sqkm": round(float(r["area_sqkm"]), 2),
            }
            for _, r in gov_df.iterrows()
        ]

        # 5. Cross-format parity (SHP, GDB, XLSX)
        shp_dir = os.path.join(tmp_dir, "yem_admin_boundaries.shp")
        gdb_path = os.path.join(tmp_dir, "yem_admin_boundaries.gdb", "yem_admin_boundaries.gdb")
        xlsx_path = os.path.join(args.input_dir, "yem_admin_boundaries.xlsx")
        parity = {}
        for lyr in ["yem_admin0", "yem_admin1", "yem_admin2", "yem_adminlines", "yem_adminpoints"]:
            shp_gdf = gpd.read_file(os.path.join(shp_dir, f"{lyr}.shp"))
            gdb_gdf = gpd.read_file(gdb_path, layer=lyr)
            xlsx_df = pd.read_excel(xlsx_path, sheet_name=lyr)
            shp_inv = sum(1 for g in shp_gdf.geometry if g is None or g.is_empty or not g.is_valid)
            gdb_inv = sum(1 for g in gdb_gdf.geometry if g is None or g.is_empty or not g.is_valid)
            cpg_path = os.path.join(shp_dir, f"{lyr}.cpg")
            cpg = open(cpg_path, "r", encoding="utf-8").read().strip() if os.path.exists(cpg_path) else None
            gj_rows = results["geojson_layers"][lyr]["rows"]
            gj_inv = results["geojson_layers"][lyr]["invalid_geometries"]
            parity[lyr] = {
                "geojson_rows": gj_rows,
                "shp_rows": int(len(shp_gdf)),
                "gdb_rows": int(len(gdb_gdf)),
                "xlsx_rows": int(len(xlsx_df)),
                "rows_all_equal": (gj_rows == len(shp_gdf) == len(gdb_gdf) == len(xlsx_df)),
                "geojson_invalid": gj_inv,
                "shp_invalid": int(shp_inv),
                "gdb_invalid": int(gdb_inv),
                "invalid_counts_all_equal": (gj_inv == shp_inv == gdb_inv),
                "shp_cpg": cpg,
                "shp_crs": str(shp_gdf.crs),
                "gdb_crs": str(gdb_gdf.crs),
            }
        results["cross_format_parity"] = parity

    finally:
        shutil.rmtree(tmp_dir, ignore_errors=True)

    os.makedirs(os.path.dirname(os.path.abspath(args.output_json)), exist_ok=True)
    with open(args.output_json, "w", encoding="utf-8") as f:
        json.dump(results, f, ensure_ascii=False, indent=2)
    print(f"Wrote validation results to: {args.output_json}")


if __name__ == "__main__":
    main()