#!/usr/bin/env python3
"""Reproducible COD-AB Yemen validation. Emits machine-readable JSON; never silently promotes warnings to passes."""
from __future__ import annotations
import argparse, hashlib, json, os, platform, re, shutil, tempfile, zipfile
from datetime import datetime, timezone
from pathlib import Path

import geopandas as gpd
import pandas as pd
import pyogrio, pyproj, shapely
from pyproj import Geod
from shapely.ops import unary_union

EXPECTED = {
 "yem_admin_boundaries.geojson.zip": (3476500, "bf74256250bc6daf1a37de2fe7422c0a3d4a8a3e73aa24bca36eed1511b73d07"),
 "yem_admin_boundaries.shp.zip": (4117920, "0bf2437679f3190d112ca1ead20ad41e35bd6fe9dca56b689e67d2e5d325ac7d"),
 "yem_admin_boundaries.gdb.zip": (1975190, "f7a4ead4ecc539f4df0e23e4983417161ddf79e06f496ddee946ec677adf0210"),
 "yem_admin_boundaries.xlsx": (76497, "ba69127c146f46a771c0825715d842b5b3a66fc9b0fb7d87437037c1ca580d63"),
}
LAYERS = ["yem_admin0","yem_admin1","yem_admin2","yem_adminlines","yem_adminpoints"]
IGNORED = {"fid","objectid","ogc_fid","shape_length","shape_area","geometry","geom"}
LINE_PRECISION_GRID_M = 0.01
LINE_HAUSDORFF_TOLERANCE_M = 0.0005
KEYS = {
 "yem_admin0":["adm0_pcode"], "yem_admin1":["adm1_pcode"], "yem_admin2":["adm2_pcode"],
 "yem_adminpoints":["pcode"], "yem_adminlines":["a_pcode","b_pcode","line_code","level"]
}

def sha256(path):
 h=hashlib.sha256()
 with open(path,"rb") as f:
  for chunk in iter(lambda:f.read(1024*1024),b""): h.update(chunk)
 return h.hexdigest()

def json_value(v):
 if pd.isna(v): return None
 if hasattr(v,"item"): v=v.item()
 if isinstance(v,(int,float,str,bool)) or v is None: return v
 return str(v)

def norm(v):
 if pd.isna(v): return None
 if isinstance(v,float): return round(v,10)
 return str(v).strip()

def key_for(row, cols):
 vals=[norm(row.get(c)) for c in cols]
 if any(v is None for v in vals): return None
 return "|".join(map(str,vals))

def safe_extract(zf, dest):
 root=Path(dest).resolve()
 for info in zf.infolist():
  target=(root/info.filename).resolve()
  if target != root and root not in target.parents:
   raise ValueError("Unsafe archive path: "+info.filename)
 zf.extractall(root)

def inspect_geometries(gdf):
 nulls=int(gdf.geometry.isna().sum())
 empties=int(gdf.geometry.is_empty.sum())
 invalid=[]
 for idx, geom in enumerate(gdf.geometry):
  if geom is not None and not geom.is_empty and not geom.is_valid:
   invalid.append({"row_index":idx,"reason":shapely.is_valid_reason(geom)})
 return {"rows":int(len(gdf)),"crs":str(gdf.crs),"epsg":gdf.crs.to_epsg() if gdf.crs else None,
         "geometry_types":{str(k):int(v) for k,v in gdf.geom_type.value_counts(dropna=False).items()},
         "null_geometries":nulls,"empty_geometries":empties,"invalid_geometries":len(invalid),
         "invalid_details":invalid[:100],"bounds":list(map(float,gdf.total_bounds)) if len(gdf) else [],"columns":list(gdf.columns)}

def keyed_rows(df, layer):
 cols=KEYS[layer]
 missing=[c for c in cols if c not in df.columns]
 if missing: return {}, {"missing_key_columns":missing,"duplicate_keys":[],"null_keys":int(len(df))}
 keys=[key_for(row,cols) for _,row in df.iterrows()]
 valid=[k for k in keys if k is not None]
 dup=sorted({k for k in valid if valid.count(k)>1})
 out={}
 for i,k in enumerate(keys):
  if k is not None: out[k]=df.iloc[i]
 return out, {"missing_key_columns":[],"duplicate_keys":dup[:100],"duplicate_key_count":len(dup),"null_keys":len(keys)-len(valid)}

def _multiset_report(left, right, basis):
 from collections import Counter
 lc, rc = Counter(left), Counter(right)
 left_only = list((lc-rc).items())
 right_only = list((rc-lc).items())
 duplicates_left = [(k,v) for k,v in lc.items() if v > 1]
 duplicates_right = [(k,v) for k,v in rc.items() if v > 1]
 return {
  "match_basis": basis,
  "left_records": sum(lc.values()),
  "right_records": sum(rc.values()),
  "matched_records": sum((lc & rc).values()),
  "left_only_record_count": sum(v for _,v in left_only),
  "right_only_record_count": sum(v for _,v in right_only),
  "left_only_signatures": [{"signature":k,"count":v} for k,v in left_only[:50]],
  "right_only_signatures": [{"signature":k,"count":v} for k,v in right_only[:50]],
  "duplicate_signature_groups_left": len(duplicates_left),
  "duplicate_signature_groups_right": len(duplicates_right),
  "duplicate_records_left": sum(v-1 for _,v in duplicates_left),
  "duplicate_records_right": sum(v-1 for _,v in duplicates_right),
  "multiset_equal": not left_only and not right_only,
  "record_identity_proven": not left_only and not right_only and not duplicates_left and not duplicates_right,
 }

def _attribute_signature(row, common):
 values=[]
 for col in common:
  value=norm(row[col])
  values.append((col, value))
 return json.dumps(values, ensure_ascii=False, separators=(",",":"), default=str)

def _line_coordinate_components(geom):
 if geom is None or geom.is_empty:
  return []
 if geom.geom_type=="LineString":
  parts=[geom]
 elif geom.geom_type=="MultiLineString":
  parts=list(geom.geoms)
 elif geom.geom_type=="GeometryCollection":
  parts=[]
  for child in geom.geoms: parts.extend(_line_coordinate_components(child))
 else:
  raise ValueError("Unexpected adminlines geometry type: "+geom.geom_type)
 canonical_parts=[]
 for part in parts:
  coords=[(int(round(float(x)/LINE_PRECISION_GRID_M)),int(round(float(y)/LINE_PRECISION_GRID_M))) for x,y,*_ in part.coords]
  forward=tuple(coords); reverse=tuple(reversed(coords))
  canonical_parts.append(min(forward,reverse))
 return sorted(canonical_parts)

def _metric_geometry_signatures(df):
 # Reproject the full layer once. Coordinate-sequence canonicalization avoids
 # false mismatches when SHP serializes a single-part line as MultiLineString.
 metric=gpd.GeoSeries(df.geometry,crs=df.crs).to_crs("EPSG:6933")
 signatures=[]
 for geom in metric:
  if geom is None or geom.is_empty:
   signatures.append(None); continue
  parts=_line_coordinate_components(geom)
  signatures.append(hashlib.sha256(json.dumps(parts,separators=(",",":")).encode("utf-8")).hexdigest())
 return signatures

def _line_signatures(df, common, include_geometry):
 signatures=[]
 geometry_signatures=_metric_geometry_signatures(df) if include_geometry else None
 for pos, (_, row) in enumerate(df.iterrows()):
  attrs=_attribute_signature(row, common)
  if include_geometry:
   geom_sig=geometry_signatures[pos]
   if geom_sig is None:
    signatures.append(None)
   else:
    signatures.append(hashlib.sha256((attrs+"|"+geom_sig).encode("utf-8")).hexdigest())
  else:
   signatures.append(hashlib.sha256(attrs.encode("utf-8")).hexdigest())
 return signatures

def attrs_parity(a,b,layer):
 common=[c for c in a.columns if c in b.columns and c.lower() not in IGNORED]
 if layer=="yem_adminlines":
  left=_line_signatures(a,common,False); right=_line_signatures(b,common,False)
  report=_multiset_report(left,right,"order_independent_attribute_multiset")
  report.update({"common_fields":common,"mismatch_count":report["left_only_record_count"]+report["right_only_record_count"]})
  return report
 mismatches=[]
 ka,qa=keyed_rows(a,layer); kb,qb=keyed_rows(b,layer)
 if qa.get("duplicate_key_count",0) or qb.get("duplicate_key_count",0) or qa.get("null_keys",0) or qb.get("null_keys",0):
  return {"match_basis":"stable_pcode","left_records":len(ka),"right_records":len(kb),"key_sets_equal":False,
          "common_fields":common,"mismatch_count":1,"mismatches":[{"reason":"non_unique_or_null_join_keys"}],
          "left_key_quality":qa,"right_key_quality":qb}
 for k in sorted(set(ka)&set(kb)):
  diff=[col for col in common if norm(ka[k][col])!=norm(kb[k][col])]
  if diff: mismatches.append({"key":k,"fields":diff[:30]})
 return {"match_basis":"stable_pcode","left_records":len(ka),"right_records":len(kb),"key_sets_equal":set(ka)==set(kb),
         "common_fields":common,"mismatch_count":len(mismatches),"mismatches":mismatches[:100],
         "left_key_quality":qa,"right_key_quality":qb}

def geom_parity(a,b,layer):
 # Compare polygon/point geometries by stable P-code. Lines have no reliable unique
 # source ID, so compare order-independent geometry multisets with canonical metric WKB.
 if layer=="yem_adminlines":
  left=_metric_geometry_signatures(a)
  right=_metric_geometry_signatures(b)
  report=_multiset_report(left,right,"order_independent_metric_geometry_multiset_1cm")
  report.update({"geometry_mismatch_count":report["left_only_record_count"]+report["right_only_record_count"],
                 "precision_grid_m":LINE_PRECISION_GRID_M})
  return report
 mismatches=[]; max_hd=0.0; max_area=0.0
 ka,qa=keyed_rows(a,layer); kb,qb=keyed_rows(b,layer)
 if qa.get("duplicate_key_count",0) or qb.get("duplicate_key_count",0) or qa.get("null_keys",0) or qb.get("null_keys",0):
  return {"match_basis":"stable_pcode","key_sets_equal":False,"geometry_mismatch_count":1,"mismatch_keys":[],
          "left_key_quality":qa,"right_key_quality":qb}
 if set(ka)!=set(kb):
  return {"match_basis":"stable_pcode","key_sets_equal":False,"geometry_mismatch_count":1,
          "missing_right_keys":sorted(set(ka)-set(kb))[:100],"missing_left_keys":sorted(set(kb)-set(ka))[:100]}
 for k in sorted(ka):
  ga,gb=ka[k].geometry,kb[k].geometry
  if ga is None or gb is None or ga.is_empty or gb.is_empty:
   mismatches.append(k); continue
  ga_m=gpd.GeoSeries([ga],crs=a.crs).to_crs("EPSG:6933").iloc[0]
  gb_m=gpd.GeoSeries([gb],crs=b.crs).to_crs("EPSG:6933").iloc[0]
  hd=float(ga_m.hausdorff_distance(gb_m)); area=float(ga_m.symmetric_difference(gb_m).area)
  max_hd=max(max_hd,hd); max_area=max(max_area,area)
  if hd>1.0 or area>100.0: mismatches.append({"key":k,"hausdorff_m":hd,"symmetric_difference_m2":area})
 return {"match_basis":"stable_pcode","geometry_mismatch_count":len(mismatches),"mismatch_keys":mismatches[:100],
         "max_hausdorff_m":max_hd,"max_symmetric_difference_m2":max_area,
         "tolerance":{"hausdorff_m":1.0,"symmetric_difference_m2":100.0}}

def _duplicate_line_context(df, common):
 from collections import Counter
 signatures=_line_signatures(df,common,True)
 counts=Counter(signatures)
 details=[]
 for signature,count in counts.items():
  if count<=1: continue
  rows=[]
  for pos,value in enumerate(signatures):
   if value==signature:
    row=df.iloc[pos]
    metric_geom=gpd.GeoSeries([row.geometry],crs=df.crs).to_crs("EPSG:6933").iloc[0]
    canonical_geom=shapely.normalize(metric_geom)
    rows.append({"source_row_position_for_diagnostics_only":int(pos),
                 "attributes":{c:norm(row[c]) for c in common},
                 "geometry_type":row.geometry.geom_type if row.geometry is not None else None,
                 "source_wkb_sha256":hashlib.sha256(row.geometry.wkb).hexdigest() if row.geometry is not None else None,
                 "canonical_metric_wkb_sha256":hashlib.sha256(shapely.to_wkb(canonical_geom,byte_order=1)).hexdigest() if metric_geom is not None else None,
                 "geometry_length_m":float(metric_geom.length) if metric_geom is not None else None,
                 "geometry_is_valid":bool(metric_geom.is_valid) if metric_geom is not None else None,
                 "geometry_validity_reason":shapely.is_valid_reason(metric_geom) if metric_geom is not None else None})
  details.append({"signature":signature,"count":count,"rows":rows})
 return details

def line_record_parity(a,b):
 from collections import defaultdict
 from shapely.strtree import STRtree
 common=[c for c in a.columns if c in b.columns and c.lower() not in IGNORED]
 left_groups=defaultdict(list); right_groups=defaultdict(list)
 for pos,(_,row) in enumerate(a.iterrows()): left_groups[_attribute_signature(row,common)].append(pos)
 for pos,(_,row) in enumerate(b.iterrows()): right_groups[_attribute_signature(row,common)].append(pos)
 left_metric=list(gpd.GeoSeries(a.geometry,crs=a.crs).to_crs("EPSG:6933"))
 right_metric=list(gpd.GeoSeries(b.geometry,crs=b.crs).to_crs("EPSG:6933"))
 unique_matches=[]; ambiguous_groups=[]; unmatched_groups=[]; unmatched_left=[]; unmatched_right=[]
 candidate_matched=0; max_unique_distance=0.0
 for signature in sorted(set(left_groups)|set(right_groups)):
  li=left_groups.get(signature,[]); ri=right_groups.get(signature,[])
  if len(li)!=len(ri):
   unmatched_left.extend(li); unmatched_right.extend(ri)
   unmatched_groups.append({
    "attribute_signature_sha256":hashlib.sha256(signature.encode("utf-8")).hexdigest(),
    "left_count":len(li),"right_count":len(ri),
    "reason":"attribute_group_cardinality_mismatch"
   })
   continue
  if not li: continue
  right_geometries=[right_metric[rp] for rp in ri]
  valid_right_local=[j for j,g in enumerate(right_geometries) if g is not None and not g.is_empty]
  tree=STRtree([right_geometries[j] for j in valid_right_local]) if valid_right_local else None
  left_edges=[[] for _ in li]
  edge_distances={}
  full_distance_matrix=None
  if len(li)*len(ri)<=100:
   full_distance_matrix=[]
   for lp in li:
    lg=left_metric[lp]
    row=[]
    for rg in right_geometries:
     if lg is None or lg.is_empty or rg is None or rg.is_empty:
      row.append(float("inf"))
     else:
      row.append(float(lg.hausdorff_distance(rg)))
    full_distance_matrix.append(row)
   for i,row in enumerate(full_distance_matrix):
    for j,distance in enumerate(row):
     if distance<=LINE_HAUSDORFF_TOLERANCE_M:
      left_edges[i].append(j); edge_distances[(i,j)]=distance
  else:
   for i,lp in enumerate(li):
    lg=left_metric[lp]
    if lg is None or lg.is_empty or tree is None: continue
    # STRtree dwithin is a conservative candidate filter; the decision uses
    # exact Hausdorff distance, not minimum distance or row order.
    candidate_local=tree.query(lg,predicate="dwithin",distance=LINE_HAUSDORFF_TOLERANCE_M)
    for local_j in candidate_local:
     j=valid_right_local[int(local_j)]; rg=right_geometries[j]
     distance=float(lg.hausdorff_distance(rg))
     if distance<=LINE_HAUSDORFF_TOLERANCE_M:
      left_edges[i].append(j); edge_distances[(i,j)]=distance
  right_edges=[[i for i,edges in enumerate(left_edges) if j in edges] for j in range(len(ri))]
  candidate_matched+=sum(1 for edges in left_edges if edges)
  if all(len(edges)==1 for edges in left_edges) and all(len(edges)==1 for edges in right_edges):
   for i,edges in enumerate(left_edges):
    j=edges[0]; distance=edge_distances[(i,j)]
    unique_matches.append({"left_row_position_diagnostic":int(li[i]),"right_row_position_diagnostic":int(ri[j]),"hausdorff_m":distance})
    max_unique_distance=max(max_unique_distance,distance)
  elif any(left_edges) or any(right_edges):
   unmatched_left.extend(li[i] for i,edges in enumerate(left_edges) if not edges)
   unmatched_right.extend(ri[j] for j,edges in enumerate(right_edges) if not edges)
   ambiguous_groups.append({
    "attribute_signature_sha256":hashlib.sha256(signature.encode("utf-8")).hexdigest(),
    "left_count":len(li),"right_count":len(ri),
    "left_row_positions_diagnostic":[int(x) for x in li],
    "right_row_positions_diagnostic":[int(x) for x in ri],
    "candidate_degrees_left":[len(x) for x in left_edges],
    "candidate_degrees_right":[len(x) for x in right_edges],
    "candidate_edges":[{"left":int(li[i]),"right":int(ri[j]),"hausdorff_m":d}
                       for (i,j),d in sorted(edge_distances.items())],
    "hausdorff_distance_matrix_m":full_distance_matrix,
    "tolerance_sensitivity":(
      {str(t):{
       "candidate_edges":sum(1 for row in full_distance_matrix for d in row if d<=t),
       "unique_one_to_one":(
        all(sum(1 for d in row if d<=t)==1 for row in full_distance_matrix)
        and all(sum(1 for i in range(len(full_distance_matrix)) if full_distance_matrix[i][j]<=t)==1
                for j in range(len(ri)))
       )
      } for t in (0.0001,0.0005,0.0009,0.001,0.01)}
      if full_distance_matrix is not None else None
    ),
    "tolerance_m":LINE_HAUSDORFF_TOLERANCE_M
   })
  else:
   unmatched_left.extend(li); unmatched_right.extend(ri)
   unmatched_groups.append({
    "attribute_signature_sha256":hashlib.sha256(signature.encode("utf-8")).hexdigest(),
    "left_row_positions_diagnostic":[int(x) for x in li],
    "right_row_positions_diagnostic":[int(x) for x in ri],
    "candidate_edge_count":0,
    "candidate_filter":"STRtree dwithin; no geometry pair within tolerance",
    "tolerance_m":LINE_HAUSDORFF_TOLERANCE_M
   })
 unmatched_count=len(unmatched_left)+len(unmatched_right)
 multiset_equal=unmatched_count==0 and len(a)==len(b)
 return {
  "match_basis":"order_independent_attribute_groups_plus_strtree_filtered_unique_metric_hausdorff_candidates",
  "common_fields":common,
  "left_records":len(a),"right_records":len(b),
  "unique_matched_records":len(unique_matches),
  "candidate_matched_left_records":candidate_matched,
  "unmatched_left_record_count":len(unmatched_left),
  "unmatched_right_record_count":len(unmatched_right),
  "unmatched_left_row_positions_diagnostic":[int(x) for x in unmatched_left[:100]],
  "unmatched_right_row_positions_diagnostic":[int(x) for x in unmatched_right[:100]],
  "ambiguous_attribute_group_count":len(ambiguous_groups),
  "ambiguous_record_count":sum(g["left_count"]+g["right_count"] for g in ambiguous_groups),
  "ambiguous_attribute_groups":ambiguous_groups[:50],
  "unmatched_attribute_groups":unmatched_groups[:50],
  "unique_matches_diagnostic":unique_matches[:100],
  "max_unique_match_hausdorff_m":max_unique_distance,
  "geometry_precision_grid_m":LINE_PRECISION_GRID_M,
  "hausdorff_candidate_tolerance_m":LINE_HAUSDORFF_TOLERANCE_M,
  "multiset_equal":multiset_equal,
  "unique_composite_correspondence_proven":multiset_equal and not ambiguous_groups,
  "duplicate_signature_details_left":_duplicate_line_context(a,common),
  "duplicate_signature_details_right":_duplicate_line_context(b,common)
 }
def main():
 p=argparse.ArgumentParser()
 p.add_argument("--input-dir",required=True); p.add_argument("--output-json",required=True)
 args=p.parse_args(); root=Path(args.input_dir); errors=[]; warnings=[]
 result={"file_integrity":{},"sha256_verification":{},"archive_integrity":{},"layer_inventory":{},
 "feature_counts":{},"crs_validation":{},"geometry_validity":{},"topology_checks":{},
 "pcode_uniqueness":{},"parent_child_integrity":{},"attribute_completeness":{},
 "cross_format_attribute_parity":{},"cross_format_geometry_parity":{},"cross_format_line_record_parity":{},"known_exceptions":[],
 "warnings":warnings,"errors":errors,"execution_metadata":{"started_utc":datetime.now(timezone.utc).isoformat(),
 "python":platform.python_version(),"platform":platform.platform(),"github_sha":os.getenv("GITHUB_SHA"),"geopandas":gpd.__version__,
 "shapely":shapely.__version__,"pyogrio":pyogrio.__version__,"pyproj":pyproj.__version__,"pandas":pd.__version__},
 "overall_status":"NOT_RUN"}
 for name,(size,expected_hash) in EXPECTED.items():
  f=root/name
  if not f.is_file():
   errors.append("Missing file: "+name); result["file_integrity"][name]={"exists":False}; continue
  actual_size=f.stat().st_size; actual_hash=sha256(f)
  result["file_integrity"][name]={"exists":True,"size_bytes":actual_size,"expected_size_bytes":size,"size_match":actual_size==size}
  result["sha256_verification"][name]={"actual_sha256":actual_hash,"expected_sha256":expected_hash,"match":actual_hash==expected_hash}
  if actual_size!=size: errors.append("Size mismatch: "+name)
  if actual_hash!=expected_hash: errors.append("SHA-256 mismatch: "+name)
  if name.endswith(".zip"):
   try:
    with zipfile.ZipFile(f) as z:
     bad=z.testzip()
     with tempfile.TemporaryDirectory(prefix="codab_probe_") as probe:
      safe_extract(z, probe)
     result["archive_integrity"][name]={"is_zip":True,"crc_test":"PASS" if bad is None else "FAIL","bad_member":bad,"members":[{"name":i.filename,"size":i.file_size} for i in z.infolist()]}
     if bad: errors.append("ZIP CRC failure: "+name)
   except Exception as e:
    result["archive_integrity"][name]={"is_zip":False,"error":str(e)}; errors.append("Archive error "+name+": "+str(e))
 # Extract to one controlled workspace and inspect all actual files/layers.
 with tempfile.TemporaryDirectory(prefix="codab_full_") as td:
  td=Path(td)
  extracted={}
  for name in list(EXPECTED)[:3]:
   try:
    dest=td/name.replace(".zip",""); dest.mkdir()
    with zipfile.ZipFile(root/name) as z: safe_extract(z,dest)
    extracted[name]=dest
   except Exception as e: errors.append("Extraction failed "+name+": "+str(e))
  gj_dir=extracted.get("yem_admin_boundaries.geojson.zip")
  shp_dir=extracted.get("yem_admin_boundaries.shp.zip")
  gdb_root=extracted.get("yem_admin_boundaries.gdb.zip")
  gdbs=list(gdb_root.rglob("*.gdb")) if gdb_root else []
  gdb_path=gdbs[0] if gdbs else None
  result["layer_inventory"]["gdb"]={"geodatabases":[str(x.relative_to(gdb_root)) for x in gdbs],
    "layers":pyogrio.list_layers(str(gdb_path)).tolist() if gdb_path else []}
  gj,shp,gdb={}, {}, {}
  for layer in LAYERS:
   paths=list(gj_dir.rglob(layer+".geojson")) if gj_dir else []
   if paths:
    try: gj[layer]=gpd.read_file(paths[0])
    except Exception as e: errors.append("GeoJSON read failed "+layer+": "+str(e))
   else: errors.append("GeoJSON layer missing: "+layer)
   paths=list(shp_dir.rglob(layer+".shp")) if shp_dir else []
   if paths:
    try: shp[layer]=gpd.read_file(paths[0])
    except Exception as e: errors.append("SHP read failed "+layer+": "+str(e))
   else: errors.append("SHP layer missing: "+layer)
   if gdb_path:
    try: gdb[layer]=gpd.read_file(gdb_path,layer=layer)
    except Exception as e: errors.append("GDB layer missing/read failed "+layer+": "+str(e))
   else: errors.append("GDB archive contains no .gdb directory")
   result["feature_counts"][layer]={fmt:int(len(d[layer])) for fmt,d in (("geojson",gj),("shp",shp),("gdb",gdb)) if layer in d}
   for fmt,d in (("geojson",gj),("shp",shp),("gdb",gdb)):
    if layer not in d: continue
    inv=inspect_geometries(d[layer]); result["geometry_validity"].setdefault(layer,{})[fmt]=inv
    epsg=inv["epsg"]; result["crs_validation"].setdefault(layer,{})[fmt]={"crs":inv["crs"],"epsg":epsg,"is_epsg_4326":epsg==4326}
    if epsg!=4326: errors.append("CRS is not EPSG:4326: "+layer+"/"+fmt)
    if layer in ("yem_admin0","yem_admin1","yem_admin2","yem_adminpoints") and (inv["null_geometries"] or inv["empty_geometries"] or inv["invalid_geometries"]):
     errors.append("Invalid polygon/point geometry: "+layer+"/"+fmt)
  # XLSX is attribute-only: inspect workbook sheets and compare all shared non-geometry attributes.
  xlsx=root/"yem_admin_boundaries.xlsx"
  try:
   xl=pd.ExcelFile(xlsx); result["layer_inventory"]["xlsx_sheets"]=xl.sheet_names
   xlsx_data={layer:pd.read_excel(xlsx,sheet_name=layer) for layer in LAYERS if layer in xl.sheet_names}
   for layer in LAYERS:
    if layer not in xlsx_data: errors.append("XLSX sheet missing: "+layer); continue
    result["feature_counts"].setdefault(layer,{})["xlsx"]=int(len(xlsx_data[layer]))
    if layer in gj:
     result["cross_format_attribute_parity"].setdefault(layer,{})["geojson_vs_xlsx"]=attrs_parity(gj[layer].drop(columns="geometry"),xlsx_data[layer],layer)
  except Exception as e: errors.append("XLSX inspection failed: "+str(e))
  # Cross-format row/key/attribute/geometry checks.
  for layer in LAYERS:
   if layer not in gj: continue
   for fmt,d in (("shp",shp),("gdb",gdb)):
    if layer in d:
     result["cross_format_attribute_parity"].setdefault(layer,{})["geojson_vs_"+fmt]=attrs_parity(gj[layer].drop(columns="geometry"),d[layer].drop(columns="geometry"),layer)
     result["cross_format_geometry_parity"].setdefault(layer,{})["geojson_vs_"+fmt]=geom_parity(gj[layer],d[layer],layer)
     if layer=="yem_adminlines":
      result["cross_format_line_record_parity"]["geojson_vs_"+fmt]=line_record_parity(gj[layer],d[layer])
  # Reject parity mismatches and unusable join keys rather than returning a false PASS.
  for layer, comparisons in result["cross_format_attribute_parity"].items():
   for fmt, check in comparisons.items():
    if check.get("mismatch_count",0)>0 or check.get("key_sets_equal") is False or check.get("row_counts_equal") is False:
     errors.append("Cross-format attribute mismatch/unverifiable join: "+layer+"/"+fmt)
  for layer, comparisons in result["cross_format_geometry_parity"].items():
   for fmt, check in comparisons.items():
    if check.get("geometry_mismatch_count",0)>0 or check.get("key_sets_equal") is False or check.get("row_counts_equal") is False or check.get("multiset_equal") is False:
     errors.append("Cross-format geometry mismatch/unverifiable join: "+layer+"/"+fmt)
  for fmt, check in result["cross_format_line_record_parity"].items():
   if not check.get("multiset_equal",False): errors.append("Adminlines composite record multiset mismatch: "+fmt)
   elif not check.get("unique_composite_correspondence_proven",False): warnings.append("Adminlines composite records do not have a unique one-to-one correspondence: "+fmt)
  # P-code and parent-child checks use actual records, not counts alone.
  for layer,col in (("yem_admin0","adm0_pcode"),("yem_admin1","adm1_pcode"),("yem_admin2","adm2_pcode"),("yem_adminpoints","pcode")):
   if layer not in gj or col not in gj[layer]: continue
   vals=gj[layer][col]; duplicates=vals[vals.duplicated(keep=False)].dropna().astype(str).unique().tolist()
   result["pcode_uniqueness"][layer]={"field":col,"rows":len(vals),"nulls":int(vals.isna().sum()),"unique_non_null":int(vals.nunique()),"duplicate_values":duplicates[:100],"is_unique":not duplicates and vals.notna().all()}
   if duplicates or vals.isna().any(): errors.append("P-code duplicate/null: "+layer)
  if all(x in gj for x in ("yem_admin0","yem_admin1","yem_admin2")):
   a0,a1,a2=gj["yem_admin0"],gj["yem_admin1"],gj["yem_admin2"]
   p0=set(a0.adm0_pcode.dropna()); p1=set(a1.adm1_pcode.dropna())
   o1=sorted(set(a1.adm0_pcode.dropna())-p0); o2=sorted(set(a2.adm1_pcode.dropna())-p1); o20=sorted(set(a2.adm0_pcode.dropna())-p0)
   result["parent_child_integrity"]={"adm1_to_adm0_orphans":o1,"adm2_to_adm1_orphans":o2,"adm2_to_adm0_orphans":o20}
   if o1 or o2 or o20: errors.append("Parent-child orphan P-codes found")
  # Topology and geodesic coverage.
  if all(x in gj for x in ("yem_admin0","yem_admin1","yem_admin2")):
   geod=Geod(ellps="WGS84"); equal="EPSG:6933"
   p0=gj["yem_admin0"].to_crs(equal).geometry.iloc[0]
   unions={}
   for layer in ("yem_admin1","yem_admin2"):
    projected=gj[layer].to_crs(equal); union=unary_union(projected.geometry); unions[layer]=union
    overlaps=[]
    geoms=list(projected.geometry)
    for i,g in enumerate(geoms):
     for j in range(i+1,len(geoms)):
      if g.intersects(geoms[j]):
       area=g.intersection(geoms[j]).area/1e6
       if area>1e-6: overlaps.append({"i":i,"j":j,"km2":area})
    sym=union.symmetric_difference(p0).area/1e6
    result["topology_checks"][layer]={"pairwise_overlap_count_gt_1e-6_km2":len(overlaps),"overlaps":overlaps[:100],
      "admin0_union_symmetric_difference_km2":sym,"union_area_km2":union.area/1e6}
    if overlaps: errors.append("Administrative polygon overlaps: "+layer)
    if sym>0.01: warnings.append("Admin union differs from admin0 by >0.01 km2: "+layer)
   # Admin2-by-parent coverage.
   p1proj=gj["yem_admin1"].to_crs(equal); p2proj=gj["yem_admin2"].to_crs(equal)
   gaps=[]
   for _,parent in p1proj.iterrows():
    code=parent["adm1_pcode"]; children=p2proj[p2proj["adm1_pcode"]==code]
    if children.empty: gaps.append({"adm1_pcode":str(code),"reason":"no_children"}); continue
    diff=parent.geometry.symmetric_difference(unary_union(children.geometry)).area/1e6
    if diff>0.01: gaps.append({"adm1_pcode":str(code),"symmetric_difference_km2":diff})
   result["topology_checks"]["admin2_within_admin1"]={"parent_gap_or_overlap_count":len(gaps),"exceptions":gaps[:100]}
   if gaps: warnings.append("Admin2 partition differences require review")
   # Two known international line exceptions are isolated and do not affect polygons.
  for fmt,d in (("geojson",gj),("shp",shp),("gdb",gdb)):
   if "yem_adminlines" in d:
    invalid=d["yem_adminlines"]
    invalid_idx=[i for i,g in enumerate(invalid.geometry) if g is not None and not g.is_empty and not g.is_valid]
    if invalid_idx:
     known=set(invalid_idx).issubset({168,171}) and set(invalid_idx)=={168,171}
     result["known_exceptions"].append({"format":fmt,"layer":"yem_adminlines","invalid_row_indices":invalid_idx,"matches_manifest_rows_168_171":known,"impact":"line-layer exceptions only; polygon validity evaluated separately"})
     if not known: errors.append("Unexpected yem_adminlines invalid rows: "+fmt)
 # Attribute completeness for Arabic/English names.
 for layer,fields in {"yem_admin0":["adm0_name","adm0_name1"],"yem_admin1":["adm1_name","adm1_name1"],"yem_admin2":["adm2_name","adm2_name1"],"yem_adminpoints":["name","name1"]}.items():
  if layer in gj:
   result["attribute_completeness"][layer]={}
   for field in fields:
    if field not in gj[layer]: continue
    null_mask=gj[layer][field].isna()
    identifier_fields=[c for c in gj[layer].columns if c!=field and (c in ("adm0_pcode","adm1_pcode","adm2_pcode","pcode","srcid","type","level") or "name" in c.lower())]
    null_records=gj[layer].loc[null_mask,identifier_fields].to_dict(orient="records")
    result["attribute_completeness"][layer][field]={"nulls":int(null_mask.sum()),"rows":len(gj[layer]),"null_record_context":null_records[:20]}
    if null_mask.any():
     warnings.append(f"Missing source attributes: {layer}.{field} has {int(null_mask.sum())} null value(s); no values were imputed.")
 # Summarize test verdicts.
 result["execution_metadata"]["finished_utc"]=datetime.now(timezone.utc).isoformat()
 result["overall_status"]="FAIL" if errors else ("PASS_WITH_WARNINGS" if warnings else "PASS")
 out=Path(args.output_json); out.parent.mkdir(parents=True,exist_ok=True)
 out.write_text(json.dumps(result,ensure_ascii=False,indent=2,default=json_value),encoding="utf-8")
 print(json.dumps({"overall_status":result["overall_status"],"errors":len(errors),"warnings":len(warnings),"output":str(out)},ensure_ascii=False))
 if errors: raise SystemExit(2)

if __name__=="__main__": main()
