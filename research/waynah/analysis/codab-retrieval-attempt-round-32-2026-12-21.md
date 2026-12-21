# WAYNAH — Official COD-AB Retrieval Attempt Round 32
**Date:** 2026-12-21  
**Research ID:** MGHAL-RESEARCH-002

## Objective
Retry the official OCHA/CSO Yemen COD-AB metadata and resource using the publisher CKAN route, with free public access only.

## Exact requests and observed outcomes

### 1. Publisher CKAN package metadata
Requested:
`https://data.humdata.org/api/3/action/package_show?id=cod-ab-yem`

- Web retrieval attempt: returned **“Internal Error — URL is not accessible”**; no HTTP status or response body was exposed.
- Python standard-library HTTPS request from the available execution environment: `urllib.error.URLError: <urlopen error [Errno -3] Temporary failure in name resolution>`.
- Therefore no CKAN JSON response, current resource metadata, or publisher-provided download URL was received.

### 2. Previously recorded official GeoJSON resource URL
Requested:
`https://data.humdata.org/dataset/6b2656e2-b915-4671-bfed-468d5edcd80a/resource/c79a3728-44cd-4d20-8ea4-ecfab88c1450/download/yem_admin_boundaries.geojson.zip`

- Container download attempt returned: `ERROR: download failed`.
- Web retrieval interface also reported the URL was not accessible.
- No HTTP response code, response headers, redirect target, or response body was exposed. Do not characterize this as an HTTP 403/404/5xx or as evidence the publisher server is down.

## Independent metadata context (not a substitute for raw publisher data)
A public catalogue search result describes the Yemen COD-AB as version 01, with ADM1=22 governorates and ADM2=335 districts, and reports a review date of 2024-12-23. This is third-party catalogue metadata and is not proof of the current publisher resource contents. See https://findgis.com/datasets/ocha/yemen-subnational-administrative-boundaries-cod-ab.
A World Bank reproducibility catalogue also points to the HDX COD-AB dataset URL as a source used in a Yemen analysis, but does not supply the required raw archive bytes in this run: https://reproducibility.worldbank.org/index.php/catalog/159.

## Data integrity and GIS checks
- Raw archive acquired: **No**.
- Byte length: **Not available**.
- SHA-256: **Not available**.
- Archive extraction: **Not performed**.
- Actual vector CRS inspection: **Not performed**.
- Geometry validity: **Not performed**.
- Topology (gaps, overlaps, boundary consistency): **Not performed**.
- Administrative codes/P-code uniqueness and format: **Not performed**.
- Parent-child consistency and feature counts: **Not performed**.
- Licence and embedded metadata verification against the downloaded resource: **Not performed**.

Point-coordinate JSON or secondary administrative listings are not a substitute for the authoritative COD-AB polygon archive and cannot pass G9.

## Gate decision
**G9 remains BLOCKED.** The present blocker is reproducible name-resolution failure in the available execution environment plus inaccessible publisher URLs in the web/container retrieval interfaces. No evidence supports a claim that the official server withdrew the data or returned a specific HTTP error.

## Next reproducible action
From a network-enabled standard client, request the CKAN package endpoint; preserve the complete JSON response, timestamp, response headers and SHA-256; obtain the resource URL from that response rather than assuming it is unchanged; download and preserve the raw archive unchanged; record byte length and SHA-256; then inspect the extracted vector using free tools (GDAL/OGR, QGIS, GeoPandas/Shapely) and save command versions, logs and test outputs.

No paid tools or services were used.
