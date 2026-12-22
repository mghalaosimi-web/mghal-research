# Yemen — Gender and Digital Access Indicator Audit v1.0

**Date:** 2026-12-23  
**Files analyzed:** `research/waynah/free-ecosystem/gender_yem.csv`; published MICS 2022–2023 and ITU 2025 country/regional tables.  
**Status:** Direct national sex-disaggregated digital-use indicators remain unavailable in the analyzed repository evidence.

## 1. gender_yem.csv — actual structure

The CSV contains 3,657 data rows, six columns, 208 distinct indicator codes/names, and year values spanning 1960–2025. The fields are Country Name, Country ISO3, Year, Indicator Name, Indicator Code and Value. No missing values were found in the core indicator-name, indicator-code or value fields in the parsed records.

The file contains gender-disaggregated indicators on literacy, education, labour-force participation and firm ownership/management. Examples include:
- `SE.ADT.LITR.FE.ZS` / `SE.ADT.LITR.MA.ZS`: female/male adult literacy.
- `SE.ADT.1524.LT.FM.ZS`: literacy gender-parity indicator.
- `SL.TLF.CACT.FE.ZS` / `SL.TLF.CACT.MA.ZS`: female/male labour-force participation.
- `IC.FRM.FEMM.ZS` / `IC.FRM.FEMO.ZS`: women in senior management / female ownership of firms.

The file does **not** contain direct Yemen individual-level indicators for internet use by sex, smartphone ownership by sex, digital-device ownership by sex, digital skills by sex, digital-service use by sex or digital-financial-service use by sex. Literacy, school enrolment and firm ownership are not substitutes for these outcomes.

## 2. ITU — direct national indicators and missing sex breakdown

ITU's January 2025 Arab States report provides country-level Yemen indicators:
- Internet use: 18% (2022).
- Active mobile-broadband subscriptions: 34 per 100 inhabitants (2023).
- Mobile network coverage: 75% of the population covered by at least 3G/above in 2023 (57% 4G plus 18% 3G incremental coverage).

The same report explicitly marks Yemen's female/male internet-use values as N/A. Its 2024 regional averages (64% women, 75% men) are Arab States aggregates and must not be assigned to Yemen. ITU also states that country-level gender estimates cannot be computed for countries without sex-disaggregated data.

Source: https://www.itu.int/dms_pub/itu-d/opb/ind/D-IND-SDDT_ARB-2025-PDF-E.pdf (Internet use, pp. 9–11; mobile broadband, p. 14; network coverage, pp. 16–17). DataHub extraction described in the report: 30 November 2024, based on end-July 2024 release.

## 3. UNICEF / CSO — MICS Yemen 2022–2023

Table SR.9.2 reports household ownership, not personal ownership or individual use:
- Households with at least one mobile phone: 88.4% (n=19,694 households).
- Households with a computer: 5.2%.
- Urban/rural mobile-phone household ownership: 94.3% / 85.6%.
- Urban/rural computer ownership: 11.6% / 2.2%.

These indicators do not show which household member owns or uses the device, do not measure internet use, and are not sex-disaggregated. The report's definition is household-level ICT equipment ownership. Do not infer a women's/men's digital access gap from them.

Official Arabic report: https://cso-ye.org/en/storage/2023/11/Yemen-MICS-2022-2023_Main-Report_National_ARABIC.pdf  
Official UNICEF English report: https://www.unicef.org/yemen/media/9006/file/YEMEN%20MICS%20MULTIPLE%20INDICATOR%20CLUSTER%20SURVEY.pdf

## 4. Required indicator matrix

| Required construct | Direct Yemen sex-disaggregated evidence found? | Available substitute / source | Permissible conclusion |
|---|---|---|---|
| Internet use by sex | No | ITU total 18% (2022); female/male Yemen N/A | National total only; no national gender gap estimate |
| Smartphone ownership by sex | No | MICS household mobile-phone ownership 88.4%; ITU subscriptions | Household access / subscription context only |
| Digital-device ownership by sex | No | MICS household computer 5.2% | Household asset gap by urban/rural, not sex |
| Digital skills by sex | No | No Yemen-specific sex-disaggregated direct series located in analyzed sources | Cannot quantify |
| Digital-service use by sex | No | None in CSV/MICS/ITU report | Cannot quantify |
| Digital financial-service use by sex | No direct calculation yet | Global Findex microdata catalog has sex, weights and digital-finance variables; raw microdata not in repository | Must calculate from microdata; do not infer from literacy or account ownership alone |

## 5. Findex handoff

The World Bank Microdata Library Yemen Global Findex 2021 record identifies the file `micro_yem.dta`, 1,000 cases and 113 variables. Relevant variables exposed in the catalog include `female`, `wgt`, `mobileowner`, `internetaccess`, `anydigpayment`, `merchantpay_dig`, and account-related fields. The repository search found the catalog references but did not find the raw `micro_yem.dta` file or its local codebook copy.

Catalog: https://microdata.worldbank.org/catalog/5862  
The microdata is an online source, so the researcher is **not** being asked to re-upload a file already in the repository. The next step is to retrieve the official file/codebook from the catalog or, if access is gated, record the access condition; then calculate weighted female/male estimates with the documented weights and denominators.

## 6. Decision

The current evidence supports a clear, defensible statement: Yemen has low total internet use in the ITU 2022 series and pronounced household digital-asset disparities by urban/rural residence in MICS 2022–2023, but the reviewed sources do not supply a Yemen-specific female/male internet-use estimate. Regional ITU gender averages cannot fill that gap. Gaps in smartphone ownership, skills, digital-service use and digital financial-service use must remain explicit unless a direct source is retrieved and analyzed.
