# WAYNAH — Evidence Extraction Round 19: CSO Tourism Data Quality
**Research ID:** MGHAL-RESEARCH-002  
**Date:** 2026-12-18  
**Source:** CSO, *Report of Media, Culture and Tourism Statistics 2016–2021*, Issue 1.  
**Source-validation record:** Round 21.  
**Status:** Preliminary extraction and quality note.

## 1. Source and collection method
The CSO report identifies annual administrative records from relevant ministries and offices as its data-collection basis and explicitly notes data gaps resulting from national circumstances. It lists hotel establishments, rooms, beds, registered guests, arrivals and tourist nights as tourism indicators.

## 2. Extracted table structure
| Table | Indicator | Reference period | Geography visible |
|---|---|---|---|
| 1 | Operating hotel establishments | 2016–2017 | Aden, Shabwah, Hadramout, Al-Mahrah, Taiz |
| 2 | Rooms in operating hotel establishments | 2018–2019 | Same five governorates |
| 3 | Beds in hotel establishments | 2020–2021 | Same five governorates |
| 4 | Tourism arrivals and tourist nights | 2016–2021 | Same five governorates |

## 3. Directly observed data-quality issues
- The displayed tables cover five named governorates, not all 22 governorates.
- The report's note says an en dash means no data from the source; it must not be recoded as zero.
- Table 3's 2020 category values sum to 9,327, while its published total is 9,927 (difference 600).
- The 2020 governorate values sum to the published 9,927, creating a conflict between category and geographic breakdowns.
- Table 3's 2021 category values sum to 9,581 and match its published total.
- The arrivals/nights table includes values that warrant source-level verification, including Hadramout tourist nights of 473,833 in 2018 and 2,103 in 2019; these are retained as published, not corrected.
- The report explicitly states that data gaps exist.

## 4. Domains and research use
- **G — Travel/tourism/accommodation:** historical official evidence for selected governorates and indicators.
- **A — Geography:** highlights need for explicit coverage metadata and missingness handling.
- **M — UX/information access:** informs how users should see source date, coverage, missingness and confidence labels.
- **L — Governance/data quality:** supports requirements for provenance, correction notices and auditable statistical updates.

## 5. Quality appraisal
- **Source authority:** high for the fact that this is a CSO publication.
- **Geographic completeness:** low/unclear in the inspected tourism tables.
- **Temporal currency:** low for describing the 2026 market; data end in 2021.
- **Internal consistency:** concern due the 2020 600-bed mismatch and unusual arrivals/nights series.
- **Method transparency:** limited in inspected pages; annual administrative records are identified but detailed coverage/validation procedures are not sufficiently reported.
- **Use decision:** retain for historical context and data-quality analysis; exclude from current national hotel-capacity estimates and unqualified rankings.

## 6. No imputation or silent repair
All dashes remain missing; reported zeros remain reported zeros; the 2020 discrepancy is preserved. No missing governorates, hotel counts, arrivals or nights are estimated.
