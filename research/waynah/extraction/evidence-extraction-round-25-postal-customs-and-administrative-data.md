# WAYNAH — Evidence Extraction Round 25
**Date:** 2026-12-20 | **Research ID:** MGHAL-RESEARCH-002

## 1. Yemen Post — Personal Postal Parcel Service
Official postal-operator service description surfaced through public indexing; direct page retrieval unavailable. The page describes parcels up to 50 kg, domestic/international routing through post offices, parcel-code tracking, general/optional insurance, customs clearance on incoming dutiable parcels with charges collected on delivery, and advertised delivery windows: 12–84h domestic, 12–96h Arab countries, 96–120h other foreign destinations subject to flights.
Interpretation: provider-published service scope and advertised terms only. No route coverage audit, shipment-level sample, on-time rate, failed delivery, damage/loss, insurance claims, current tariffs or customer outcomes retrieved.

## 2. Yemen Customs Authority — Personal Imports
Source: https://www.yemen-customs.net/services-2/passengers/
Section 2.4, directly inspected. Published workflow: personal-use goods/packages; delivery order and airway bill/bill of lading for air/sea imports; invoice/other documents when needed; personal import declaration; registration and valuation; calculation/payment of customs duties and taxes; release order and receipt.
The phrase "Service fees: None" is not a duty/tax exemption; the same page explicitly describes calculating and paying customs charges/taxes. Scope is personal imports under the Passengers service menu, not all parcel/commercial-import pathways.

## 3. Customs Law No. 14/1990, amendment No. 12/2010
Source: https://www.yemen-customs.net/wp-content/uploads/2023/07/Ar-YE-Customs-Law_2010-Amendments.doc.pdf
Article 53: postal correspondence/parcels governed by Arab/international postal agreements and applicable domestic law. Articles 55/55 bis/56: customs declaration and electronic/computerized processes, subject to Authority instructions. Article 82 bis: electronic payment and other methods permitted subject to Authority instructions.
This establishes legal provisions in the published text, not proof of live user-facing e-customs functionality. Later amendments and implementation require verification.

## 4. Open Admin Data — Yemen Administrative Divisions
Repository: https://github.com/open-admin-data/yemen-administrative-divisions
Declared licence CC BY 4.0; README claims 22 governorates, 335 districts, WGS84 coordinates, last update 2026-09-08. Retrieved Git blob SHAs: governorates JSON c29482b317c917f9f37315d40fb964f4988bd7e4; districts JSON e884e01f4d7e261469e3344bd54783f09ca766af; schema 6f14809c628d7fef56999fe254b439c68ad74f57.
Structural checks: 22/335 records; unique IDs/codes; complete bilingual names; all district parent IDs resolve; declared governorate child counts match; all 357 records have numeric coordinates. Extent: 12.498–17.916 N; 42.591–54.086 E.
Limits: no polygons, topology or authoritative COD-AB crosswalk; district source/metadata objects empty; coordinate accuracy unverified. Secondary candidate only, not official boundary evidence.

## 5. ACD Yemen portal
Source: https://acdyemen.com/
Portal claims mandatory ACD for containerized shipments unloaded in Yemen, including departures on/after 2025-02-01. Primary legal instrument and authority relationship not established. Hold as unverified lead.

## Domain mapping
A: secondary ADM1/ADM2 names, IDs and point coordinates; official raw geometry remains unvalidated.
C: postal law and personal-import workflow; actual parcel journeys, current costs and customs outcomes remain unknown.
D/N: legal permission for digital customs procedures/payments; no proof of operational consumer access or security implementation.
E: postal tracking/insurance and advertised delivery terms; actual commercial KPIs remain absent.
