# WAYNAH — Evidence Extraction Round 27: Trade, Professional Licensing and Port Activity
**Date:** 2026-12-21 | **Research ID:** MGHAL-RESEARCH-002

## 1. CSO foreign-trade compilation pipeline
- Source: https://cso-ye.org/en/foreign-trade-2/
- CSO states that the Customs Authority is the primary source, with data from customs offices received through the ESCWA system.
- The stated monthly form includes customs item/category, commodity description, registration date, subunit, quantity, value, country of origin, customs type and trade type.
- CSO says it checks and corrects errors with Customs, compiles quarterly and annual tables, and lists monthly, quarterly, semi-annual and annual bulletins.
- Public releases visible on the page: 2008–2013, 2014–2016 and 2017–2021; current statistical tables section is blank.
- **Interpretation:** valuable official description of data lineage and schema, but no current machine-readable transaction data or observed customs clearance KPI was retrieved.

## 2. IMF foreign-trade metadata
- Source: https://dsbb.imf.org/e-gdds/dqaf-base/country/YEM/category/MET00
- Indexed IMF metadata states that Customs Authority data exclude crude-oil exports and imports/re-exports of oil products from comprehensive coverage, while CSO includes oil/oil products supplied by the Ministry of Oil and Minerals.
- It also records a difference between CSO's use of destination and Customs' use of origin for imported commodities, limiting some partner-country cross-checks.
- **Interpretation:** methodological caveats for comparing official trade datasets; not proof of intentional misreporting. Current metadata vintage should be rechecked before present-day use.

## 3. MOIT individual certified public accountant licensing service
- Source: https://moit.gov.ye/licenses-individual-certified-public-accountants
- The service page describes licensing for individual audit/accounting offices, eligibility and supporting documents, and lists Mobile Money as the payment method.
- Processing-time and fee fields are blank; one generic portal step references business-name reservation.
- **Interpretation:** official service description and a digital-payment workflow lead; no evidence of completed applications, payment success, approval rates or a complete current CPA register.

## 4. UN Panel of Experts report S/2025/650
- Official record: https://digitallibrary.un.org/record/4091746
- Report dated 17 October 2025; reporting period 1 August 2024–31 July 2025; paragraph 94, page 20.
- Aden port vessel calls/cargo carried:
  - January–June 2024: 187 vessels; 920,394 tonnes.
  - January–June 2025: 265 vessels; 1,266,896 tonnes.
- The report attributes the increase in calls/cargo to vessel diversion to Aden after air strikes affected Hudaydah port.
- Paragraph 95 discusses customs broker and consignee arrangements in a specific investigation concerning undeclared goods.
- **Interpretation:** one-port, half-year port-activity context, not a national port dataset, parcel volume, delivery KPI or general customs process audit.

## 5. Yemen Mobile annual reports — retrieval lead only
- Page: https://yemenmobile.com.ye/التقارير-السنوية
- 2024 and 2025 annual reports surfaced in search, but files were not retrieved; no extraction made.

## Domain mapping
- C: stronger understanding of foreign-trade data lineage and coverage limitations; current public CSO releases on the inspected page are historical through 2021.
- E: Aden port activity adds maritime context; last-mile and parcel delivery performance remains unmeasured.
- J: CPA licensing page adds one official professional licensing workflow; no complete practitioner directory or coverage audit.
- D: Mobile Money listed as a method on one service page; no actual payment transaction evidence.
