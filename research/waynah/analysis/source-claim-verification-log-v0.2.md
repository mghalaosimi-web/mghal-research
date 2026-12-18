# WAYNAH — Source-Claim Verification and Data-Quality Log v0.2

**Research ID:** MGHAL-RESEARCH-002  
**Assessment date:** 2026-12-18  
**Purpose:** Track claims that are repeated in secondary reports, contain denominator/method issues, or could be misinterpreted when synthesized. This is a working audit log, not the final evidence table.

| Claim / statistic | Source and stated period | Verification finding | Manuscript treatment | Status |
|---|---|---|---|---|
| Internet use 17.7% in “2024” | Sana’a Center 2025 brief, citing TS2; DataReportal Digital 2024 | Latest directly retrieved ITU/UNdata observation is 2022 = 17.6948%. DataReportal repeats 17.7% in 2024/2025/2026 and warns estimates may be carried forward where no new data exist. | Cite as ITU 2022 observation; describe later DataReportal values as carried-forward/report estimates, not new annual measurement. | Corrected interpretation |
| MICS household mobile-phone access 88% | Yemen MICS 2022–2023 | Household possession/access indicator; not individual internet use or smartphone ownership. | Keep indicator and denominator explicit; never substitute for internet use. | Verified with scope |
| MICS-EAGLE household internet 54% | UNICEF MICS-EAGLE 2024 factsheet | Household access/availability measure; differs from individual use and survey source/vintage. | Report separately; do not average with ITU 2022 17.7%. | Verified with scope |
| 60 household surveys vs 45 women + 20 men | Sana’a Center 2024 women’s economic empowerment report | Arithmetic mismatch: gender breakdown totals 65; later text refers to 65 respondents. | State unresolved inconsistency; do not silently choose denominator or calculate percentages from it. | Unresolved source error |
| 280 vs 273 e-learning responses | Al-Azam et al. 2023 | Abstract says 280; methods say 273 useful responses. | Preserve both; use n=273 only when clearly referring to usable cases; flag discrepancy. | Unresolved source inconsistency |
| System-quality mean 5.088 on 1–5 scale | Al-Azam et al. 2023 | Reported mean exceeds stated maximum scale. | Do not reuse mean; request correction/raw table. | Critical reporting flag |
| 160 study respondents vs 134 frequency responses | Lakwa & Fadhl 2025 | One table totals 134; missing/valid response handling not explained. | Do not use that table as n=160 without clarification. | Unresolved denominator |
| Purchase-intention mean 3.88 vs 3.66 | Lakwa & Fadhl 2025 | Narrative and Table 4.5 differ; likely transposition but unconfirmed. | Do not choose a corrected value; quote discrepancy only. | Unresolved reporting mismatch |
| 395 responses in Murshed 2023 and 2024 | Same authors/thesis, overlapping Aug–Oct 2022 | Likely same underlying sample; no record-level proof of independence. | Count one sample in evidence totals; use each paper for different analytical contributions. | Potential duplicate sample |
| 65% mobile-money use among women | Al-Azazi & Al-Rafeeq 2024 | 423/646 women in Amanat Al-Asimah; digitally connected sample, 98% smartphone, 99.5% internet. | Report as sample-specific self-reported use, not national female adoption. | Verified with strict scope |
| 375,252 active e-wallet accounts | UNDP FMIIP 2025 baseline | Accounts are not unique people; distinct from 10,761 beneficiaries making/receiving electronic payments. | Preserve indicator definitions and do not compare denominators directly. | Official baseline with scope |
| No clear financial consumer protection framework | OECD report, end-2021 | Historical statement predates CBY Financial Consumer Protection Instructions 2023. | Use as dated baseline, then document post-2023 regulatory change. | Time-bounded |
| 0 ads on Bambaad | Public page snapshot 18 Dec 2026 | Single dynamic-page snapshot; cause unknown. | Market-scan snapshot only; no claim of no classified activity nationally. | Snapshot only |
| 3,006 YemenYP listings | Public page snapshot 18 Dec 2026 | Self-published directory metric; no independent deduplication/active-status audit. | Do not treat as national business census. | Self-reported |
| Done Express 20,000+ shipments / 100+ couriers | Company website snapshot 18 Dec 2026 | Company self-published metrics; no shipment logs or independent verification. | Case-study lead only; request records before quantitative use. | Self-reported |
| Yemen Post 12–48h / 24–72h delivery | Official service pages | Published service specifications; no observed on-time performance or route coverage data. | Cite as stated service windows, not actual delivery performance. | Service terms only |
| 22 governorates / 335 districts | OCHA/CSO COD-AB metadata | ADM1/ADM2 metadata; raw file download and geometry validation not completed. | Use as dataset metadata; do not claim GIS validation or lower-level completeness. | Metadata only |

## Rules for future additions

1. Every quantitative claim must record numerator, denominator, unit, geography, observation period, source vintage and whether it is measured, estimated, self-reported or a programme target.
2. If the source has conflicting values, retain the conflict and seek raw data/author clarification; never silently correct.
3. Never combine individual internet use, household access, device ownership, SIM connections, broadband capability or social-media identities as one “digital access” measure.
4. Never combine account counts, unique users, transaction counts, merchant counts or programme beneficiaries.
5. Record overlapping papers/datasets before computing study counts or pooled sample sizes.
6. Distinguish legal rules, provider claims, project targets, programme baselines and observed implementation.
7. A failed download or inaccessible full text remains a retrieval limitation; do not call it reviewed.

**Integrity statement:** This log captures known claim-level risks through 18 December 2026. It must be updated whenever new sources or raw datasets change the evidence status.


| 150 youth respondents / 30.4% explained variance | Al-Zomany et al. 2026 | All 150 valid responses are students at one Sana'a university; several subscales alpha <.70. | Use only as one-university sample association; not youth-population estimate. | Verified with scope |
| 362 manufacturing MSEs / 94.27% response | Bin-Obaidellah et al. 2023 | 384 questionnaires distributed; 362 valid; stratified random sampling claimed; manufacturing-only; 86.4% male and 92.5% bachelor's. | Keep sample, frame and sector explicit; self-reported performance. | Verified with scope |
| 330 SMEs / social-media performance | Saleh et al. 2021 | Non-probability sample in Sana'a and Aden; city/sector breakdown available. | Use as two-city sample only. | Verified with scope |
| 45% of internet users shop online / 85% cash transactions / 60% security hesitation | Munassar & Mohammed 2024 | Four-page article lacks transparent survey frame, response rate, detailed data tables or traceable sources for these figures. | Exclude all numeric claims unless independently verified. | High-risk unsupported claims |
| 2017 e-commerce statistics and Law 15/2004 claim | Al-Halili & Hongxin 2019 | Narrative article; historical statistics and legal claims not sufficiently traced; Law 40/2006 and Law 15/2004 descriptions conflict with verified primary legal map. | Background/citation lead only; do not cite as legal authority or current data. | High-risk source claims |
