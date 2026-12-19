# WAYNAH — Source Retrieval Round 28
**Date:** 2026-12-20 | **Research ID:** MGHAL-RESEARCH-002 | **Access:** Free public sources only.

## R28-001 — Yemen Post: Personal Postal Parcel Service
URL: https://www.post.ye/web/index.php/postal-services/personal/postal-parcel-service
Official postal-operator page surfaced through public indexing; direct open failed in this environment. Indexed description: parcels up to 50 kg; domestic/international service through post offices; delivery to nearest post office or geographic address label; general/optional insurance; parcel-code tracking; customs clearance on incoming dutiable postal parcels with charges collected at delivery; exemption for non-commercial parcels; advertised delivery windows of 12–84 hours domestically, 12–96 hours to Arab countries and 96–120 hours to other foreign destinations, subject to flight schedules.
**Limit:** advertised service terms only. No actual route coverage, tracking records, on-time rate, loss/damage, claims outcomes, current tariffs or uptake data.

## R28-002 — Yemen Customs Authority: Dutiable Personal Imports
URL: https://www.yemen-customs.net/services-2/passengers/
Official Customs Authority service page directly inspected, section 2.4 (lines 140–160). It describes personal-use goods/packages, delivery order and airway bill/bill of lading for air/sea imports, invoice when needed, personal import declaration, registration/valuation, calculation and payment of duties/taxes, then release order and signed/stamped receipt.
**Limit:** page is under the Passengers service menu and describes personal imports; it is not a complete universal postal-parcel or commercial-import workflow. "Service fees: None" does not mean duties/taxes are zero.

## R28-003 — Customs Law No. 14/1990 and amendment No. 12/2010
URL: https://www.yemen-customs.net/wp-content/uploads/2023/07/Ar-YE-Customs-Law_2010-Amendments.doc.pdf
Authority-hosted legal text identifies Law 14/1990 and amendment 12/2010. Article 53 says import/export through correspondence or postal parcels is governed by Arab/international postal agreements and applicable domestic law. Articles 55, 55 bis and 56 describe customs declarations and electronic/computerized procedures, including electronic manifests and data exchange subject to Authority instructions. Article 82 bis permits electronic payment and other methods subject to Authority instructions.
**Limit:** later amendments, current implementing decisions, jurisdictional application and actual digital-service availability were not independently verified. Legal permission does not prove a live consumer-facing service.

## R28-004 — Open Admin Data: Yemen Administrative Divisions
Repository: https://github.com/open-admin-data/yemen-administrative-divisions
README claims 22 governorates, 335 districts, WGS84 point coordinates and CC BY 4.0; last updated 2026-09-08. Retrieved Git blob SHAs: README f2e8407ce03ca8d4ace163de3a7c1b0797875ebd; LICENSE 10f443544a236a841a885a12259dda793e6c5ec1; governorates JSON c29482b317c917f9f37315d40fb964f4988bd7e4; districts JSON e884e01f4d7e261469e3344bd54783f09ca766af; schema 6f14809c628d7fef56999fe254b439c68ad74f57; hierarchy JSON 75f5a4d3e5b8f633e2d1744c6da02d3b7d001a3b.
Structural checks on retrieved JSON: 22 governorate and 335 district records; unique IDs/codes; no missing IDs or Arabic/English names; all district parent IDs resolve to one of 22 governorates; child counts agree for all 22 governorates; all 357 records have numeric latitude/longitude; coordinate extent 12.498–17.916 N and 42.591–54.086 E.
**Limit:** third-party dataset, not OCHA/CSO COD-AB. No polygons, geometry topology, authoritative crosswalk, independent coordinate accuracy test or per-record source lineage (source/metadata objects empty for all district records). Git blob SHAs are not SHA-256 archive checksums. Retain as secondary candidate only.

## R28-005 — ACD Yemen portal
URL: https://acdyemen.com/
Portal claims ACD is mandatory for containerized shipments unloaded in Yemen and for departures on/after 1 February 2025. The authority relationship and primary legal basis were not independently established.
**Disposition:** verification lead only; do not state as confirmed law or apply to postal/air parcels.

## Round 28 synthesis
- Article 53 directly links postal parcels to relevant postal agreements and domestic law.
- The Customs Authority page provides a published personal-import process, not all parcel classes.
- Yemen Post advertises tracking, insurance, customs handling and delivery windows; performance remains unmeasured.
- A secondary CC BY 4.0 dataset passes internal JSON hierarchy checks but cannot replace official COD-AB geometry.
- ACD portal claims require primary legal corroboration.
No paid tools or subscriptions were used. This is targeted retrieval, not a formal database search or final inclusion decision.
