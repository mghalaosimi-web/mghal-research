# WAYNAH — Official COD-AB Retrieval Attempt Round 33
**Date:** 2026-12-21 | **Research ID:** MGHAL-RESEARCH-002

## Objective
Test direct outbound HTTPS access to the official HDX/CKAN metadata endpoint and the previously identified official GeoJSON resource URL, using a standard Python URL client in the research container.

## Exact requests
1. `https://data.humdata.org/api/3/action/package_show?id=cod-ab-yem`
2. `https://data.humdata.org/dataset/6b2656e2-b915-4671-bfed-468d5edcd80a/resource/c79a3728-44cd-4d20-8ea4-ecfab88c1450/download/yem_admin_boundaries.geojson.zip`

## Exact outcomes
Both requests raised:
`urllib.error.URLError: <urlopen error [Errno -3] Temporary failure in name resolution>`

No HTTP request reached the publisher; no HTTP status, response headers, body, metadata JSON, archive bytes, byte length or checksum were obtained.

## Result and disposition
- Official CKAN package metadata remains unavailable through this environment.
- Official GeoJSON archive remains unavailable through this environment.
- No SHA-256, extraction, CRS, geometry validity, topology, administrative code or parent-child validation was performed.
- Secondary Open Admin Data point JSON checks remain separate and cannot substitute for official COD-AB polygon geometry.

**G9 remains blocked.** This is a DNS/network-egress limitation of the current research container, not evidence that the dataset is removed or that the publisher is unavailable globally.

## Reproducible next step
From a network-enabled research workstation or browser, request the CKAN endpoint and preserve the exact response, timestamp, headers and SHA-256. Download the current resource URL returned by the CKAN response, then run the protocol's GIS checks. Do not claim G9 passed until those artifacts and tests are stored.

No paid tools or services were used.
