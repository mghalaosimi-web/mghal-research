# WAYNAH — Reference and Claim Audit v0.7
**Date:** 2026-12-21 | **Research ID:** MGHAL-RESEARCH-002
**Purpose:** Provisional reference register for manuscript draft v0.7; not a final bibliography. Updated through Round 34; metadata and current legal status remain subject to final reconciliation.

## A. Scholarly sources previously inspected
1. Garber et al. (2025). “Geospatial analysis and scale-up modelling of the impact of mobile programming on access to essential childhood vaccinations in Yemen.” *Communications Medicine*. DOI: https://doi.org/10.1038/s43856-025-00762-5. Full text: https://pmc.ncbi.nlm.nih.gov/articles/PMC12008410/. Scope is vaccination access, not commercial delivery.
2. Erokhin (2026). “Road-Closure Stress Testing of Essential-Service Accessibility in Yemen.” DOI: https://doi.org/10.1007/s12061-026-10012-3. Scenario modelling, not causal conflict impact or measured commercial travel time.
3. Al-Hattami et al. (2023). “Determinants of interaction intention to purchase online in less developed countries: The moderating role of technology infrastructure.” *Cogent Social Sciences*, 9(1), 2213918. DOI: https://doi.org/10.1080/23311886.2023.2213918. University-linked online sample; intention is not completed purchasing.
4. Al-Azazi, M. & Al-Rafeeq, M. (2024). “Yemeni Women's Use of Mobile Money Technology and Its Relation with Economic Empowerment to Achieve Sustainable Development (Case Study of Yemeni Women in Al Amanah Sana'a).” *Sana'a University Journal of Human Sciences*, 3(2), 30–72. DOI: https://doi.org/10.59628/jhs.v3i2.946. Localized study, not nationally representative.
5. Murshed (2023). “How Demographic Variables Impact Online Consumer Behavior Towards Online Shopping: The Case of Yemen.” *Journal of Academic Social Sciences*, 11(147), 241–256. DOI: https://doi.org/10.29228/ASOS.73198. Online social-media sample; likely shared dataset family with Murshed & Ugurlu (2023).
6. Al-Harazi et al. (2023). “Unlocking the Potential of E-Commerce in Yemen: Identifying Key Impacting Factors and Exploring Strategic Solutions.” *Sustainability*, 15(18), 13712. DOI: https://doi.org/10.3390/su151813712. Expert ranking/interviews, not consumer prevalence.
7. Isaac et al. (2019). “Online learning usage within Yemeni higher education.” *Computers & Education*. DOI: https://doi.org/10.1016/j.compedu.2019.02.012. Historical university sample.
8. Alhariry (2025). “E-commerce Orientation as a Freelancing Mechanism and Youth Unemployment Solution in the Digital Age.” DOI: https://doi.org/10.55074/hesj.vi49.1564. Small project sample, not a national market estimate.

## B. Official, institutional and legal sources
9. UNICEF. *Yemen MICS-EAGLE Factsheet* (October 2024). https://www.unicef.org/yemen/media/10491/file/Yemen_MICS_EAGLE_Factsheet_Oct_2024.pdf.pdf. Use household-level definitions and disaggregation, not individual-use rates.
10. UNICEF/CSO. *Yemen MICS 2022–2023 Statistical Snapshot*. https://www.unicef.org/yemen/media/9116/file/Yemen%20MICS%202022-2023_Statistical%20Snapshot_ENGLISH.pdf. Preserve survey weights, denominators and inaccessible-cluster caveat.
11. World Bank. *Yemen Economic Monitor, Fall 2026*. https://documents1.worldbank.org/curated/en/099845012092620806/pdf/IDU-bf846931-9252-4108-9bba-9aebed05941f.pdf. Institutional macro/trade/logistics context; distinguish consultation from measured performance.
12. Central Statistical Organization (Yemen), Geographic Information Systems Center. https://cso-ye.org/en/geographic-information-systems-center/. Institutional role description; actual files/standards still need retrieval.
13. UN OCHA/CSO, Yemen Subnational Administrative Boundaries (COD-AB). https://data.humdata.org/dataset/cod-ab-yem. Metadata describes ADM1=22 and ADM2=335; raw geometry not validated.
14. Yemen Customs Authority. *Customs Law No. 14 of 1990 and amendments by Law No. 12 of 2010*. https://www.yemen-customs.net/wp-content/uploads/2023/07/Ar-YE-Customs-Law_2010-Amendments.doc.pdf. Article 53 addresses postal parcels; later amendments/current implementation require verification.
15. Yemen Customs Authority. “Passengers — Dutiable Personal Imports.” https://www.yemen-customs.net/services-2/passengers/. Personal-import workflow only; not a universal parcel process.
16. Yemen Post. “Personal Postal Parcel Service.” https://www.post.ye/web/index.php/postal-services/personal/postal-parcel-service. Indexed provider description; no delivery KPIs retrieved.
17. Open Admin Data. *Yemen Administrative Divisions*. https://github.com/open-admin-data/yemen-administrative-divisions. CC BY 4.0 declared; third-party secondary dataset with structural checks but no polygon validation or complete record provenance.

## C. Additional contextual sources
18. Junga (2025). *Fostering Opportunities for E-Commerce Growth in Yemen*. Sana'a Center. https://sanaacenter.org/publications/policy-research/25516. Policy report; trace factual claims to primary sources.
19. Yemen Consumer Protection Association. “Electronics and Electrical Appliances.” https://yemenconsumer.org/electronics/. Consumer guidance, not prevalence measurement.
20. Internet Society Pulse. Yemen country report. https://pulse.internetsociety.org/en/reports/YE/. Indicator vintages and definitions vary.
21. Yemen Customs Authority personal-import service page, cited above; no service fee does not mean zero customs duties/taxes.

## D. Round 28 audit
- Yemen Post page: direct open unavailable; indexed content only. Treat windows and terms as provider claims.
- Customs Authority personal-import page: directly opened; scope limited to personal imports.
- Customs Law PDF: directly opened and Article 53 located; online copy identifies 1990 law and 2010 amendment. Do not claim it is the latest consolidated legal position without checking later amendments.
- Open Admin Data: README, license, schema and aggregate JSON retrieved; structural checks reproduced. Not official COD-AB.
- ACD Yemen: portal claim only; no primary legal corroboration. Do not use as established legal obligation.

## E. Claim guardrails
| Claim | Source | Permitted wording | Do not infer |
|---|---|---|---|
| Urban/rural internet availability differs | MICS-EAGLE 2024 | Household-level availability indicators | Individual use or network quality |
| Spatial access matters | Garber 2025; Erokhin 2026 | Health access model / road-closure scenarios | Commercial delivery performance |
| Online purchase intention factors | Al-Hattami 2023 | Associations in university-linked online sample | Nationwide purchase behaviour |
| Mobile money uses in surveyed women | Al-Azazi & Al-Rafeeq 2024 | Localized sample results | National female adoption or causal effect |
| Postal tracking/insurance/windows | Yemen Post page | Provider-published service description | On-time rate or current coverage |
| Postal parcels covered by Art. 53 | Customs Law text | Legal text refers to postal agreements and domestic law | Specific fee/time or consumer outcome |
| Electronic customs procedures/payments | Arts. 55/55 bis/56/82 bis | Provisions permit specified methods subject to instructions | Live nationwide consumer e-customs service |
| Secondary data structural coherence | Open Admin Data JSON | 22/335; internal ID/parent/count checks passed | Official boundary accuracy or polygon validity |

## F. Remaining bibliographic audit
Verify full author lists, pages, issue metadata and publisher records for every scholarly DOI before submission. Verify later legal amendments and implementing decisions. Retrieve full texts or document failed attempts for all candidates. Resolve the likely shared Murshed dataset family before counting independent studies. Do not cite search snippets as full-text findings.


---

## G. تحديث Round 28 وتدقيق الاستشهادات في المسودة v0.2

### مصادر جديدة أو موسعة
22. Yemen Customs Authority. *Customs Law No. 14 of 1990, amended by Law No. 12 of 2010* (authority-hosted PDF). https://www.yemen-customs.net/wp-content/uploads/2023/07/Ar-YE-Customs-Law_2010-Amendments.doc.pdf. Article 53 concerns postal correspondence/parcels; Arts. 55/55 bis/56 and 82 bis contain electronic procedure/payment provisions subject to instructions. Verify subsequent amendments before stating current law.
23. Yemen Customs Authority. “Passengers — Dutiable Personal Imports.” https://www.yemen-customs.net/services-2/passengers/. Directly inspected page; personal-use workflow only, not all postal/commercial imports.
24. Yemen Post. “Personal Postal Parcel Service.” https://www.post.ye/web/index.php/postal-services/personal/postal-parcel-service. Direct retrieval failed; indexed provider description only. Treat tracking, insurance, customs handling and time windows as unverified provider claims, not KPIs.
25. Open Admin Data. “Yemen Administrative Divisions.” https://github.com/open-admin-data/yemen-administrative-divisions. Third-party CC BY 4.0 dataset. JSON structure checked; no polygons, full record provenance or authoritative reconciliation. Git blob identifiers are not downloaded-archive SHA-256 checksums.
26. ACD Yemen. https://acdyemen.com/. Portal/operator claim only; primary legal basis and authority relationship unverified. Exclude from legal conclusions.

### Bibliographic and citation integrity flags
- The scholarly bibliography remains provisional. Before submission, verify complete author lists, article titles, journal/volume/issue/pages or article numbers, publication dates, corrections/retractions, and DOI resolution against publisher or Crossref records.
- Verify the precise bibliographic metadata of Erokhin (2026) and all articles whose full text was not available; a DOI alone is not a complete reference audit.
- Murshed (2023) and Murshed & Ugurlu (2023) appear to report the same n=395 dataset and overlapping collection period. Treat as a single probable dataset family unless primary methods evidence establishes independent respondents.
- Do not cite Yemen Post advertised time windows as measured delivery outcomes. Round 28 indexed personal-parcel page and Round 27 business-shipping page are distinct service descriptions; neither supplies operational shipment data.
- The customs-law PDF is an authority-hosted copy identifying a 2010 amendment, not proof that no later amendments or implementing instructions exist.
- The third-party administrative dataset's 22/335 counts and internal consistency are not independent confirmation of official boundary accuracy.

### Claim-to-source map for manuscript v0.3
| Manuscript claim | Preferred source | Citation class | Limitation to retain |
|---|---|---|---|
| Household-level urban/rural digital-access gap | UNICEF MICS-EAGLE (2024) | Institutional survey | Household availability, not individual use |
| Phone/computer ownership context | UNICEF/CSO MICS 2022–2023 | Institutional survey | Do not merge with EAGLE definitions |
| Spatial accessibility methods in Yemen | Garber et al. (2025) | Peer-reviewed full text | Vaccination/health access, not commerce |
| Road-closure accessibility scenarios | Erokhin (2026) | Scholarly modelling | Scenario/network impedance, not observed delivery |
| Online purchase intention | Al-Hattami et al. (2023) | Peer-reviewed empirical study | University-linked online sample |
| Online consumer behaviour | Murshed (2023) | Scholarly empirical study | Social-media users, geographically concentrated |
| Mobile-money use in surveyed women | Al-Azazi & Al-Rafeeq (2024) | Peer-reviewed/local journal study | Al Amanah Sana'a sample and recruitment caveats |
| Expert-ranked e-commerce barriers | Al-Harazi et al. (2023) | Peer-reviewed expert study | Not prevalence among consumers |
| Postal parcel legal treatment | Customs Law, Art. 53 | Primary legal text copy | Later amendments/implementation unverified |
| Personal-import procedure | Yemen Customs Authority service page | Official process description | Limited to page's personal-import scope |
| Postal service terms | Yemen Post parcel page | Provider description | Indexed content only; no measured KPIs |
| Administrative hierarchy consistency | Open Admin Data repository | Secondary open data | Not official boundary validation |

### Release control
The bibliography is suitable for internal drafting only. No claim should be upgraded to nationally representative, causal, operationally verified or legally current solely because it appears in this audit. Each in-text citation must be reconciled with a complete bibliographic entry before submission.


## H. Round 29 additions

27. Central Bank of Yemen, General Department of Payment Systems. *First Half Payment Report 2025*. Official page: https://www.cby-ye.com/pages/11. PDF: https://www.cby-ye.com/files/693a7845e7f26.pdf. Administrative system counts and currency-specific values; definitions of active users, unique accounts, territorial coverage and failures are not provided in the inspected graphic.
28. Ministry of Industry, Trade and Investment (Yemen). *Executive Regulation of the Consumer Protection Law* (Ministry-hosted Arabic PDF): https://www.moit.gov.ye/sites/default/files/2023-08/%D8%A7%D9%84%D9%84%D8%A7%D8%A6%D8%AD%D8%A9%20%D8%A7%D9%84%D8%AA%D9%86%D9%81%D9%8A%D8%B0%D9%8A%D8%A9%20%D9%84%D9%82%D8%A7%D9%86%D9%88%D9%86%20%D8%AD%D9%85%D8%A7%D9%8A%D8%A9%20%D8%A7%D9%84%D9%85%D8%B3%D8%AA%D9%87%D9%84%D9%83.pdf. Articles 4, 11–16 and 21–24 inspected; reconcile OCR/header date-number and current amendments before formal legal citation.
29. Yemen Gulf of Aden Ports Corporation. *Advance Cargo Declaration Circular*, 24 September 2024: https://act-aden.com/wp-content/uploads/2024/09/YGAPC-Circular.pdf. Bounded to container traffic destined for ports under the issuing corporation; not all ports or postal/air parcels.
30. ACD Yemen. “ACD Fees”: https://acdyemen.com/acd-fees/. Operator-published fee page; not independently established as a statutory tariff.
31. Yemen Consumer Protection Association. “Electronics and Electrical Appliances”: https://yemenconsumer.org/electronics/. Advocacy guidance and issue signal only.
32. Al-Haidary Trading Corp. “Service and Warranty”: https://www.atcoyemen.com/en/service-and-warranty. Single-company self-description; market-scan lead only.

## I. Claim-to-source updates
- CBY payment-system counts: cite the first-half 2025 report with its stated period, units and geographic uncertainty; never translate subscribers into active monthly users.
- Warranty and after-sales obligations: cite the Ministry-hosted executive regulation as a legal text and disclose current-consolidation uncertainty.
- ACD: cite the dated Gulf of Aden Ports Corporation circular for its stated port/container scope; do not rely on the portal alone for universal legal scope or tariff.
- Device-market issues: use consumer-advocacy pages as issue signals, not defect prevalence.
- Company warranty page: provider self-description only, not independent service-quality evidence.

## J. Release status
This audit remains provisional. Each manuscript citation must be checked for exact author/title/year/venue/pages/DOI and the source's inspected version. No unsupported current-law, national prevalence, active-use, enforcement or performance claim is approved.


## K. Round 31 additions

33. UNICEF Yemen. *Building Futures: Investing in Education for Yemen’s Children, Economy and Development*. September 2025. https://www.unicef.org/yemen/reports/building-futures. Full PDF: https://www.unicef.org/yemen/media/11536/file/UNI934917.pdf.pdf. Institutional synthesis; headline education figures trace to MICS-EAGLE, MICS, HNRP and cited government sources; preserve indicator-specific vintages and denominators.
34. UNICEF Yemen. “Building Educators’ Communication Skills.” 10 February 2026. https://www.unicef.org/yemen/stories/building-educators-communication-skills. The 3.2m out-of-school statement is attributed by footnote to the 2025 HNRP; the article does not state a matching age denominator. Programme communication, not an independent survey.
35. UNICEF. *Yemen Humanitarian Situation Report No. 2 (End of Year), 31 December 2025*. https://www.unicef.org/media/179861/file/Yemen-Humanitarian-Situation-Report-No.2%28End%20of%20Year%29%2C31-December-2025.pdf.pdf. Search-indexed report text includes education programme/partner outputs; full-PDF inspection and indicator overlap/unique-beneficiary definitions remain required.
36. Central Statistical Organization (Yemen). “Central Statistical Organization Launches the 2023 Annual Statistical Book.” 3 September 2026. https://cso-ye.org/en/central-statistical-organization-launches-the-2023-annual-statistical-book/. Official announcement and linked PDF identified; PDF inaccessible in this retrieval run, so no statistics extracted.
37. Central Statistical Organization (Yemen). “Arrivals and Departures.” https://cso-ye.org/en/arrivals-and-departures/. Official page describes collection from land/sea/air ports and intended tourism indicators; statistical tables and metadata remain marked “Coming soon.”

## L. Claim-to-source additions
- Education-system disruption and 2024 out-of-school figures: cite UNICEF *Building Futures* with reported age range, reference year and underlying source lineage.
- 3.2m out-of-school figure: cite the UNICEF 10 February 2026 article as a separate 2025-HNRP-attributed statement; do not calculate a trend against the 2024 3.7m figure.
- Education programme outputs: cite the end-year 2025 humanitarian report as programme/partner outputs, not prevalence or unique beneficiaries.
- CSO yearbook: do not cite any figure until the linked PDF and specific table have been retrieved and inspected.
- Tourism data availability: cite the CSO arrivals/departures page only for its stated data-collection framework and missing published tables/metadata.

## M. Release status after Round 31
Reference audit v0.4 remains provisional. New institutional sources strengthen domain F context but do not create a new peer-reviewed empirical inclusion or close digital-learning access gaps. The CSO yearbook remains a retrieval lead only.


## N. Publisher-level metadata verification for manuscript v0.4

The following records were checked against publicly accessible publisher or bibliographic records during this revision. Canonical DOI links are retained.

1. **Garber et al. (2025).** Garber, K., Kanth, P., Hassen, K., Varkey, S., & Sumaili, K. “Geospatial analysis and scale-up modelling of the impact of mobile programming on access to essential childhood vaccinations in Yemen.” *Communications Medicine*, 5(1), Article 126. Published 18 April 2025. https://doi.org/10.1038/s43856-025-00762-5. PubMed record: https://pubmed.ncbi.nlm.nih.gov/40251338/. Nature's article record confirms title, author list, volume, article number and publication date. This is a vaccination-access study, not commercial logistics.
2. **Erokhin (2026).** Erokhin, D. “Road-Closure Stress Testing of Essential-Service Accessibility in Yemen.” *Applied Spatial Analysis and Policy*, 19, Article 239 (2026). https://doi.org/10.1007/s12061-026-10012-3. Springer-hosted article PDF identifies the author, title, journal, volume/article identifier and year. The work is a model-based network stress test; it is not observed parcel-delivery performance.
3. **Isaac et al. (2019).** Isaac, O., Aldholay, A., Abdullah, Z., & Ramayah, T. “Online learning usage within Yemeni higher education: The role of compatibility and task-technology fit as mediating variables in the IS success model.” *Computers & Education*, 136, 113–129 (2019). https://doi.org/10.1016/j.compedu.2019.02.012. The accessible article/bibliographic records corroborate DOI, title, authors, volume and pages. Scope is higher education.

### Entries still provisional

Al-Hattami et al. (2023), Al-Azazi & Al-Rafeeq (2024), Murshed (2023), Al-Harazi et al. (2023), and Alhariry (2025) remain provisional. The DOI strings were present in the earlier register, but complete author lists and all venue/issue/page/article-number fields have not been independently reconciled against authoritative publisher metadata in this revision. Do not silently fill missing data.

## O. Citation-to-reference reconciliation rules

- Every author–year citation in the manuscript must resolve to one scholarly bibliography record or be explicitly flagged provisional.
- Government, institutional, legal, advocacy and provider sources are catalogued separately from peer-reviewed studies.
- Where two papers may share a respondent dataset (notably Murshed 2023 and Murshed & Ugurlu 2023), do not count them as independent empirical samples until respondent-level or methods evidence resolves the relationship.
- An indexed service page is not equivalent to a directly inspected operational service.
- The manuscript's in-text use of Garber et al. is limited to vaccination/health access; Erokhin to scenario-based essential-service accessibility; Isaac et al. to Yemeni higher-education usage.
- Metadata verification does not validate the methods or findings of a cited study; methodological appraisal remains in the separate appraisal record.

## P. Bibliographic and editorial release status

Internal working draft only. Three scholarly references have complete metadata confirmed for this revision; five remain provisional. Institutional/legal/provider entries require their own date, jurisdiction, version and scope checks. No full reference-list reconciliation, independent second-reviewer check, systematic-review completion, current consolidated legal opinion, or empirical platform evaluation is claimed.


## Q. Round 32 additions

38. Central Statistical Organization (Yemen). “Foreign Trade.” https://cso-ye.org/en/foreign-trade-2/. Official page describing Customs Authority data lineage, monthly form fields, HS classification, processing and bulletin periodicity. Public bulletins visible on the page extend through 2017–2021; current statistical tables are not exposed there.
39. International Monetary Fund. *Yemen: e-GDDS/DQAF Metadata — Foreign Trade Statistics*. https://dsbb.imf.org/e-gdds/dqaf-base/country/YEM/category/MET00. Metadata describes coverage differences between Customs and CSO series, including oil-related coverage and origin/destination methodology. Recheck metadata vintage before current use.
40. Ministry of Economy, Industry and Investment (Yemen). “Individual Certified Public Accountant Licensing Service.” https://moit.gov.ye/licenses-individual-certified-public-accountants. Official service page describes eligibility/documents and lists Mobile Money as a payment method; processing duration and fee fields are blank; no transaction was tested.
41. United Nations Security Council, Panel of Experts on Yemen. *Final Report of the Panel of Experts on Yemen Established Pursuant to Security Council Resolution 2140 (2014)*, S/2025/650, 17 October 2025, 228 pp. Official record: https://digitallibrary.un.org/record/4091746. English PDF: https://digitallibrary.un.org/nanna/record/4091746/files/S_2025_650-EN.pdf?registerDownload=1&version=1&withMetadata=0&withWatermark=0. Paragraph 94, p. 20 reports Aden port vessel/cargo figures; retain one-port/time-period scope and report context.

## R. Round 32 claim-to-source controls
- CSO foreign-trade data lineage and fields: use only as the CSO-described administrative pipeline; do not imply current microdata access or complete coverage.
- IMF metadata: use to explain known compilation differences; do not infer fraud or misreporting from series differences.
- MOIT CPA licensing: use as a published service description, not evidence of completed online applications, successful Mobile Money transactions or a complete practitioner register.
- UN S/2025/650: use paragraph 94 for Aden port activity only; do not generalize to all ports, parcel volumes or courier performance.

## S. Release status
Reference audit v0.5 remains provisional. Round 32 adds official context for foreign-trade data provenance, one professional licensing workflow and bounded Aden port activity. It does not close transaction-outcome, nationwide professional-directory or commercial last-mile evidence gaps.


## T. Round 33 additions

42. United Nations Economic and Social Commission for Western Asia (ESCWA). *Government Electronic and Mobile Services Maturity Index (GEMS-2024)*, Arabic report, document E/ESCWA/CL4.SIT/2025/TP.5, 2025. https://www.unescwa.org/sites/default/files/pubs/pdf/government-electronic-mobile-services-gems-maturity-index-2024-arabic.pdf. Yemen section, printed pp. 94–97: score 0.04, four services and seven institutions. GEMS covers government services only; not private-sector service adoption.
43. United Nations Department of Economic and Social Affairs (UN DESA). *E-Government Knowledgebase and Analytics Platform — Yemen Country Data*. https://ekap.desa.un.org/DataCenter/Country/YEM?year=2024. Page accessed 21 December 2026; latest displayed 2026 EGDI score 0.2473/rank 185 of 194 and 2024 score 0.2317. Composite index; distinct from GEMS.
44. Bawazir, A. A. A. Al-monseb, & Ateş, V. (2023). “Obstacles to E-Government Development and Solutions: Yemen E-Government Project.” *Organizasyon ve Yönetim Bilimleri Dergisi*, 15(1), 65–77. Published 31 July 2023. Full PDF: https://dergipark.org.tr/tr/download/article-file/3040492. Qualitative snowball sample of 12 government employees in four ministries; ethics approval reported; all participants male.
45. Al-Gori, M. A. (2024). “Challenges and Requirements of Implementing E-Government in the Republic of Yemen.” *Journal of Legal and Social Studies*, 9(3), 31–53, published 1 September 2024. Full PDF: https://asjp.cerist.dz/en/downArticle/434/9/3/252614. Documentary/qualitative review, not original participant fieldwork.
46. Al-Ahnomi, W. (2022). *E-Commerce Challenges Facing Yemeni Entrepreneurs*. Resonate! Yemen, 18-page policy paper. https://resonateyemen.org/publications/e-commerce-challenges-facing-yemeni-entrepreneurs/. Full PDF: https://resonateyemen.org/wp-content/uploads/2026/10/46-en-E-Commerce-Challenges-Facing-Yemeni-Entrepreneurs.pdf. Nine targeted interviews plus ministry visits and desk review; not a representative market survey.
47. Bazarah, A. M. (2020). “Spatial Decision Support System for Student Data: A Case Study of Yemen.” AMCIS 2020 Proceedings, Data Science and Analytics for Decision Support (SIGDSA), paper 2, 10 August 2020. https://aisel.aisnet.org/amcis2020/data_science_analytics_for_decision_support/data_science_analytics_for_decision_support/2/. Abstract only; full text inaccessible in this retrieval run.
48. Al-Aghbari, A., Abu-ulbeh, W., Ibrahim, O., & Saeed, F. (2015). “The Readiness and Limitations of E-Government in Yemen.” *Jurnal Teknologi (Sciences & Engineering)*, 73(2). https://doi.org/10.11113/jt.v73.4201. Abstract/metadata inspected; full text inaccessible; readiness data described through 2014.
49. Al-Hawri, A. A. (2026). “Government Digital Transformation in Yemen: Complexities of Reality and Possibilities of Transformation in Light of Leading International Experiences.” CSR Yemen / Osus research page, 10 April 2026. https://www.csr-yemen.com/journals/osus/articles/GovernmentDigitalTransformationInYemen. Secondary descriptive-comparative analysis; use primary ESCWA/UN sources for index values.

## U. Round 33 citation and interpretation controls
- Cite ESCWA for GEMS 0.04 and disclose 4 services/7 institutions; never call it EGDI.
- Cite UN DESA for EGDI 0.2473 (2026) and 0.2317 (2024); never treat it as a service-use percentage.
- Cite Bawazir & Ateş for its specific 12-person sample and methodology, not national prevalence.
- Cite Al-Ahnomi as targeted qualitative policy evidence; the 100-registration statement is Sana'a/through-2021 only.
- Bazarah and Al-Aghbari remain abstract-only until full text is retrieved.
- Al-Gori and Al-Hawri are secondary documentary/comparative analyses; do not count their index figures as independent observations.

## V. Release status
Reference audit v0.6 remains provisional. Round 33 strengthens public-sector digital-maturity evidence and institutional qualitative evidence but does not provide representative citizen task-completion, private-sector adoption, transaction or service-performance data.


## W. Round 34 addition

50. Aleryani, A. (2020). “Yemen E-government Research Landscape: An in-depth study on the trends of published research.” *International Journal of Scientific and Research Publications*, 10(10), 412–427. https://doi.org/10.29322/IJSRP.10.10.2020.p10657. Full text: https://www.researchgate.net/publication/344750636_Yemen_E_government_Research_Landscape_An_in_depth_study_on_the_trends_of_published_research. Narrative thematic review of English-language online Yemen e-government works, 2007–2020; reports 41 records, including at least three PhD theses and two master's dissertations. No raw database exports or full record-level deduplication/exclusion log located.

## X. Claim and novelty controls
- Cite Aleryani (2020) as a prior Yemen-specific e-government research landscape review.
- Do not claim WAYNAH is the first Yemen e-government review.
- Do not call the 41 records 41 peer-reviewed independent studies or current-study inclusions.
- The distinct contribution claim, if retained, must be limited to the broader fourteen-domain cross-sectoral scope and the explicit geographic/service-access/trust/data-quality framework, subject to completion of current screening and search.

## Y. Release status
Reference audit v0.7 remains provisional. The 41 backward-citation leads are not yet individually screened or fully retrieved; they do not change PRISMA counts.
