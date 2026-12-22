# HOTOSM Yemen — Roads and Buildings Retrieval Status v1.0

**Date:** 2026-12-23  
**Status:** Official dataset pages and report/catalog references identified; no HOTOSM raw archive was found in the targeted repository search or downloaded to the analysis runtime.

## 1. Official datasets

- Roads of Yemen: https://data.humdata.org/dataset/hotosm_yem_roads
- Buildings of Yemen: https://data.humdata.org/dataset/hotosm_yem_buildings
- HOT data exports documentation: https://hotosm.github.io/hot-data-exports/

The HOT documentation states that each country/layer is published as an HDX dataset and in a machine-readable STAC catalog. Dataset pages provide available file formats and links to data-quality reports. HOT exports are OpenStreetMap-derived and reflect volunteer mapping activity; coverage may be sparse in remote areas.

## 2. Available formats and licensing

The indexed dataset metadata identifies GeoPackage, GeoParquet, Shapefile, STAC JSON and PMTiles resources for Yemen roads and buildings. The buildings dataset is listed with ODbL 1.0. Confirm the current licence and resource date on each HDX dataset page before redistribution; do not assume the road and building resources have identical licence metadata without checking both pages.

## 3. Repository / local verification

Targeted searches for HOTOSM filenames, `hotosm_yem`, `roads.parquet`, `buildings.parquet`, GeoPackage and Shapefile resource names did not find raw HOTOSM road/building archives in the repository. The prior extraction round 5 also records that COD-AB raw resources had not yet been retrieved at that earlier date; it does not establish HOTOSM downloads.

A direct retrieval attempt of the HOT production S3 resource from the analysis container failed. No downloaded file, byte size, SHA-256, CRS, feature count, geometry or topology result is claimed here.

## 4. Required reproducible work

When the public resources are accessible:
- download one current roads layer and one current buildings layer from their official HDX dataset pages or STAC item assets;
- preserve original filenames, metadata JSON, licence, version/creation date, resource URL and SHA-256;
- inspect CRS, feature counts, geometry validity, duplicates, coverage by governorate/district and missingness;
- assess road-network connectivity and topology separately from building-footprint coverage;
- document OSM mapping completeness and temporal update caveats;
- do not infer actual travel time, delivery cost, route availability or service access without a validated routing model, impedance data and ground-truth observations.

## 5. Conclusion

The datasets exist as open public sources; they are not established as downloaded or locally validated in this repository. No upload request is made for a file already present. The next blocker is retrieval from the official HDX/STAC assets, not rediscovery of the datasets.
