# Global Findex — Yemen Data Retrieval and Analysis Status v1.0

**Date:** 2026-12-23  
**Status:** Source identified; raw microdata not located in repository; no weighted estimates recalculated in this run.

## 1. Official source record

World Bank Microdata Library catalog: https://microdata.worldbank.org/catalog/5862

The catalog record identifies the Yemen Global Findex 2021 microdata file as `micro_yem.dta`, with 1,000 cases and 113 variables. The catalog exposes a data dictionary and related survey documentation. Repository searches for `micro_yem.dta`, `globalfindex` and `Global Findex 2021` did not locate a raw DTA file or a local codebook file.

## 2. Variables relevant to WAYNAH

The catalog's variable listing includes:
- `female`: respondent sex.
- `wgt`: survey weight.
- `mobileowner`: mobile-phone ownership.
- `internetaccess`: internet access.
- `anydigpayment`: any digital payment.
- `merchantpay_dig`: digital merchant payment.
- account ownership and account-type fields, including `account` / `account_fin` and related variables.

These variables must be checked against the original codebook and questionnaire before analysis. The presence of a variable name is not a definition or a validated estimate.

## 3. Required analysis once the official file is retrieved

1. Verify file checksum, release/vintage, country and sample design.
2. Read the codebook/questionnaire and confirm population, age eligibility, response codes, missing/refused values, and exact reference periods.
3. Use the official weight `wgt`; do not calculate unweighted sample proportions as national estimates.
4. Calculate weighted overall, female and male estimates for account ownership, mobile ownership, internet access, any digital payment and digital merchant payment.
5. Report valid denominator, weighted denominator, missing cases, unweighted n, confidence intervals if supported by the design metadata, and the exact survey year.
6. Keep account ownership, mobile ownership, internet access and digital-payment use as distinct constructs.
7. Reconcile results against the published Global Findex country tables; do not treat a discrepancy as an error until release/vintage and denominator are matched.

## 4. Current conclusion

No female/male estimates are reported here because the raw microdata were not available to this analysis runtime. The catalog source is identified and publicly discoverable; no upload request is made for an existing repository file. If the catalog requires registration or access approval for the data file, record that exact gate rather than substituting unweighted or secondary values.
