# WAYNAH — Official COD-AB Retrieval Attempt Round 31
**Date:** 2026-12-21 | **Research ID:** MGHAL-RESEARCH-002

## Objective
Retry the official OCHA/CSO COD-AB package metadata and raw GeoJSON archive using only free public access.

## Attempts and exact outcomes
1. Opened the official CKAN endpoint:
   `https://data.humdata.org/api/3/action/package_show?id=cod-ab-yem`
   The web retrieval interface returned an internal “URL not accessible” error. No CKAN JSON body or HTTP status code was exposed.
2. Opened the official resource download URL previously recorded for GeoJSON:
   `https://data.humdata.org/dataset/6b2656e2-b915-4671-bfed-468d5edcd80a/resource/c79a3728-44cd-4d20-8ea4-ecfab88c1450/download/yem_admin_boundaries.geojson.zip`
   The web retrieval interface again returned an internal “URL not accessible” error.
3. Attempted to hand the exact CKAN URL to the container download facility after the open attempt. The container rejected the download before making a network request because it did not recognize the URL as successfully viewed. Therefore this is not an HTTP 403/404/5xx result and must not be described as a server-side download failure.

## Result
- No official metadata JSON body acquired.
- No official raw archive bytes acquired.
- No byte length or SHA-256 checksum.
- No extraction, CRS inspection, geometry validity, topology, P-code, parent-child or boundary comparison tests.
- No change to the secondary Open Admin Data JSON-only validation; it is not a substitute for official COD-AB geometry.

## Disposition
**G9 remains blocked.** The failure is an access limitation of the available retrieval tools in this run, not proof that the publisher has withdrawn the dataset or that the source server is down.

## Next reproducible route
Use a standard browser or public HTTP client outside this restricted retrieval interface to request the CKAN endpoint; preserve the complete JSON response, exact timestamp, response headers, byte count and SHA-256; then download only the current resource URL returned by that response. If raw files are obtained, perform the CRS, geometry and topology checks listed in the protocol and prior Round 30 report.

No paid services were used.
