# WAYNAH — Bibliographic Discovery and Evidence Retrieval Round 36
**Research ID:** MGHAL-RESEARCH-002  
**Date:** 2026-12-23 UTC  
**Branch:** `research/bibliographic-evidence-round-36-2026-12-23`  
**Governing protocol:** `research/waynah/protocol/comprehensive-research-plan-v2.1.md` (unchanged)  
**Search strategy:** `free-ecosystem/open-access-search-queries.json` v1.0 (14 domains; Arabic and English).

## 1. What was executed

A focused bilingual public-web discovery pass was performed against the existing A–N search concepts, followed by repository DOI/title checks for candidate records. Publisher and institutional pages were prioritized over secondary summaries. Candidate-level overlap checks were made against the current repository index.

**API access boundary:** Direct OpenAlex Works API and Crossref REST API URLs were attempted but could not be retrieved through the available retrieval interface. Therefore this round does not claim OpenAlex or Crossref API execution, result counts, cursor pagination, or raw JSON exports. Semantic Scholar and DOAJ exports were not obtained in this pass. Public-web discovery is not represented as equivalent to formal database searching. Existing script limitations remain documented in `search/openalex-crossref-script-audit-v1.0.md`.

## 2. New discovery candidates

All records below are discovery candidates, not final inclusions. Unless noted otherwise, only publisher/index metadata and abstract were inspected in this round; full text, duplicate-family status, methodological quality and eligibility remain to be verified.

| ID | Record and primary page | Domain(s) | What the source reports | Critical appraisal question / limit |
|---|---|---|---|---|
| R36-001 | *Model of Secure E-Wallet Readiness* (2024), IEEE, DOI 10.1109/ICETI63946.2024.10777208 — https://ieeexplore.ieee.org/abstract/document/10777208 | D, L, N | Abstract reports assessment of 11 e-wallets in Sana'a using a questionnaire based on international standards. | Provider-readiness, not national user adoption or actual transaction success. Obtain proceedings full text and rubric. |
| R36-002 | Bodhgire (2025), *Examining the influence of socio-demographic factors on financial services awareness and usage: A study of community groups in Yemen*, DOI 10.52711/2321-5828.2025.00011 — https://indianjournals.com/article/rjhss-16-2-002 | D, M, K | Publisher/index abstract covers financial-service awareness/use among students, self-employed people and labourers in rural/urban contexts. | Verify sample frame, subgroup sizes, sex/age disaggregation, actual-use definition and instrument. |
| R36-003 | Al-Maleh (2026), *The role of electronic payment means in enhancing financial inclusion in Yemen* — https://tuaesj.org/index.php/aesj/en/article/view/29 | D, C, L | Journal abstract reports quarterly panel data from banks/payment and microfinance institutions, 2018 Q2–2019 Q4, with a positive significant relationship. | Historical institutional panel; verify units, number of institutions, variables, diagnostics and DOI. Do not infer present-day adoption. |
| R36-004 | *The Role of Cybersecurity as a Protection Mechanism for E-Government Pillars: An Applied Study on Yemeni Government Organizations* (2026), DOI 10.59628/jhs.v5i7.2660 — https://www.journals.su.edu.ye/index.php/jhs/en/article/view/2660 | H, L, N | Publisher abstract: 43-item questionnaire, 320 employees in targeted Yemeni government organizations. | Employee perceptions, not an independent technical audit, citizen task outcomes or national incident rates. |
| R36-005 | Al-Hakimi, R. A. & Al-Shaibany, N. A. (2026), *Cybersecurity Governance in the Ministry of Communications and Information Technology in Yemen: Empirical Evidence and a Context-Sensitive Framework*, DOI 10.59628/jast.v4i7.2763 — https://journals.su.edu.ye/index.php/jast/en/article/view/2763 | L, N | Ministry case study guided by ISO/IEC 27014; 30 cybersecurity decision-makers across six governance dimensions. | Bounded single-ministry case; verify authors, DOI, selection, instrument and results. |
| R36-006 | Al-Amdi (2026), *The Substantive Provisions of Cybercrimes*, DOI 10.59628/jhs.v5i10.3046 — https://journals.su.edu.ye/index.php/jhs/en/article/view/3046 | L, N | Legal analysis of cybercrime categories, personal data and digital currencies; inductive-analytical/comparative method. | Doctrinal conclusions must be checked against primary enacted law and amendments. |
| R36-007 | Al-Walidi (2026), *Criminal Liability for the Violation of Privacy of Correspondence and Communications through ICT in Yemeni and Comparative Law*, DOI 10.59628/jhs.v5i4.2540 — https://journals.su.edu.ye/index.php/jhs/en/article/view/2540 | L, N | Legal study of privacy of correspondence and communications in Yemeni/comparative law. | Secondary legal interpretation; verify every legal proposition against current primary texts. |
| R36-008 | Al-Mhbashi (2025), *Constraints on the Criminal Judge's Authority in Evaluating Electronic Evidence*, DOI 10.59628/jhs.v4i8.1724 — https://journals.su.edu.ye/index.php/jhs/en/article/view/1724 | L, N | Legal study of admissibility, authenticity and judicial evaluation of electronic evidence. | Relevant to legal trust/evidence, not operational security or platform performance. Full legal citations required. |
| R36-009 | Al-Ghushami (2020), *Legal Protection of Electronic Commerce Data in Yemeni Law*, Elmofakir Review 15(1), 74–86, DOI 10.37136/0516-015-001-004 — https://asjp.cerist.dz/en/article/108621 | B, L, N | ASJP bibliographic page and abstract confirm title, author, issue and descriptive-analytical legal approach. | Check legal texts, effective dates and amendments; abstract does not establish current legal status. |
| R36-010 | Alammar (2026), *The impact of customs valuation determinants in achieving fair customs value in the Republic of Yemen*, DOI 10.59628/jhs.v5i7.2348 — https://journals.su.edu.ye/index.php/jhs/en/article/view/2348 | C, L | Publisher abstract: 230 questionnaires distributed to customs employees in Sana'a, 185 returned, five outliers removed, final n=180. | Distinguish returned from analyzed cases; employee survey is not customs transaction or clearance-time data. |
| R36-011 | UN Global Survey, *Trade Facilitation and Paperless Trade in Yemen* (2025 profile) — https://www.untfsurvey.org/economy?id=YEM | C, E, I, L | Profile reports 2025 score 43.01%, paperless trade 48.15%, cross-border paperless trade 5.56%; historic rounds are shown. | Institutional indicator, not peer-reviewed study; verify methodology, measure definitions and round comparability. |
| R36-012 | IMF (2026), *Republic of Yemen: Customs Reform and Emergency Revenue Mobilization* — https://www.elibrary.imf.org/view/journals/029/2026/001/article-A001-en.xml | C, I, L | IMF diagnostic discusses fragmented operations, outdated legal framework and underuse of ASYCUDA++ modules. | Institutional mission findings; distinguish diagnostic scope from nationwide measured outcomes. |
| R36-013 | Crabtree & Obadi (2024), *Addressing the gender digital gap in displaced communities in Yemen*, Forced Migration Review 73, p.28 — https://openurl.ebsco.com/contentitem/gcd:178224738 | M | Indexed record describes barriers to devices/internet for displaced women and girls and a digital-literacy intervention context. | Practice/context source, not a representative survey or controlled causal evaluation; retrieve original FMR item and underlying programme evidence. |

## 3. Known overlaps — not added as new records

Repository DOI/title checks identified these as already represented; they must not be double-counted:
- Erokhin (2026), *Road-Closure Stress Testing of Essential-Service Accessibility in Yemen*, DOI 10.1007/s12061-026-10012-3 — existing reference audit and search rounds.
- Al-Azazi & Al-Rafeeq (2024), women's mobile-money use, DOI 10.59628/jhs.v3i2.946 — existing inventory/extraction.
- Qatran & Al-Omari (2026), Yemen Wallet/Dhamar, DOI 10.56807/buj.v8i2.950 — existing WYN-FT-011.
- Alhariry (2025), youth e-commerce/freelancing, DOI 10.55074/hesj.vi49.1564 — existing source-discovery Round 6.
- Al-Azam et al. (2023), e-learning, DOI 10.55092/pcs2023020012 — existing retrieval Round 14 and extraction Round 12.
- Alrajawy et al. (2017), mobile-learning intention, DOI 10.36478/ajit.2017.287.297 — possible title/year variant of Aleryani-33; adjudicate as one publication family unless contrary evidence emerges.
- Isaac et al. (2019), online learning usage, DOI 10.1016/j.compedu.2019.02.012 — existing reference audit.
- Al-Kumaim (2025), cybercrime and Yemeni law, DOI 10.59628/jhs.v4i10.1967 — already surfaced in prior legal discovery.

## 4. Preliminary scientific sorting

- **Empirical quantitative candidates:** R36-001, R36-002, R36-003, R36-004, R36-005 and R36-010. Appraisal must check sampling frame, measurement validity, missingness, model diagnostics, temporal scope and generalizability.
- **Legal/doctrinal candidates:** R36-006 to R36-009. Appraise primary legal authorities, jurisdiction, temporal validity, amendment chain, method and distinction between law in force and reform proposals.
- **Institutional/contextual sources:** R36-011 and R36-012. Keep separate from peer-reviewed empirical studies and preserve source, date, scope, denominator and method.
- **Gender/context source:** R36-013. Use only for the population/context it describes; do not convert it into a national gender-gap statistic.
- No candidate is assigned final Include/Exclude status. No PRISMA counts are generated. The existing 64 + 20 + 41 inventories are not re-labelled as screened studies.

## 5. Research-stage output and gate impact

This round adds **13 candidate records** and explicitly records **8 known overlaps**. It does not complete API/database searches, full-text retrieval, formal deduplication, screening or quality appraisal.

| Gate | Current status | Round 36 evidence / reason status does not advance |
|---|---|---|
| G1 | Pass | Protocol v2.1 unchanged. |
| G2 | Blocked | No approved-design formal OpenAlex/Crossref/Scopus/WoS/IEEE/ACM export; MR-01 pending. |
| G3 | Partial | 13 new discovery candidates and overlap checks; no raw API exports, query-level result totals or complete coverage. |
| G4 | Partial | DOI/title overlap checks only; corpus-wide pairwise reconciliation incomplete. |
| G5 | Partial | Candidates queued for screening; no final decisions/reasons across all records. |
| G6 | Partial | Most new items are metadata/abstract only; full-text status unresolved. |
| G7 | Partial | Design-aware preliminary sorting only; no formal appraisal of these candidates. |
| G8 | Partial | Legal scholarship and IMF/UN leads added; primary-law currentness and claim mapping remain. |
| G9 | Partial | No COD-AB inputs or validator changes; existing result remains unchanged. |
| G10 | Partial | Evidence leads affect C, D, E, H, I, K, L, M and N; no A–N closure. |
| G11 | Partial | No synthesis upgrade before full-text review and appraisal. |
| G12 | Blocked | No defensible identification/deduplication/screening counts. |
| G13 | Blocked | Researcher/ethics decision pending; no participant activity. |
| G14 | Partial | Bibliographic leads expanded; final manuscript/reference/reproduction audit incomplete. |

## 6. Next executable research tasks

1. Retrieve accessible full texts for R36-001 to R36-010 and R36-013; record unavailable records and reasons without contacting authors or participants.
2. Verify journal identity, issue metadata, DOI and DOAJ status independently; do not infer DOAJ inclusion from journal platform presence.
3. Resolve Crossref and OpenAlex metadata for DOI-bearing candidates when API access is available; preserve raw JSON, query/URL, timestamp, response totals, pagination and hashes.
4. Check R36-003 and R36-010 for possible dataset/publication overlap with existing financial-inclusion and customs records.
5. Add canonical records to the unified register only after metadata and duplicate-family adjudication; retain R36 IDs as provenance.
6. Continue Arabic institutional repository searches across Yemeni universities and journals, recording exact queries and results.

**Round 36 conclusion:** concrete new evidence candidates and duplicate controls have been saved. No gate is declared complete, and the research remains open and not ready for submission.


## 7. Full-text retrieval update — Round 37 (2026-12-23)

The following Round 36 candidates have since had publisher/official full-text PDFs retrieved and inspected: R36-003 (45 pp.), R36-005 (12 pp.), R36-006 (41 pp.), R36-007 (21 pp.), R36-008 (26 pp.), R36-009 (13 pp.) and R36-010 (28 pp.). The detailed extraction, design, sample, limits and preliminary appraisal are preserved in `research/waynah/extraction/evidence-extraction-round-37-2026-12-23.md`.

Key extraction corrections:
- R36-003 has 28 valid observations in a balanced panel (4 cross-sectional units × 7 quarters, 2018 Q2–2019 Q4), not an unspecified "group" of institutions. TEC is positively associated with INC in pooled/fixed/random models, but the small two-variable panel does not establish causality or current national adoption.
- R36-005 population is 70 MCIT cybersecurity decision-makers; n=30, response rate 42.8%, post-hoc power 0.42, self-report and one ministry only. Interpret as exploratory case evidence.
- R36-010 population is 320; 230 distributed, 185 returned, five excluded, final n=180. The reported 74% response rate uses 180/230; returned-questionnaire rate is 185/230 = 80.4%. The paper's sample is Sana'a-centred and self-reported.
- R36-006 to R36-009 are doctrinal legal analyses, not empirical evidence. R36-009's statement that a cybercrime bill was still under consideration is a 2020 historical snapshot, not a verified 2026 legal status.

Remaining candidates R36-001, R36-002, R36-004 and R36-013 remain abstract/metadata only; R36-011 and R36-012 remain institutional profile/landing-page sources. No final inclusion decisions or PRISMA counts were assigned.

## 8. Journal identity and indexing status

- R36-005 bibliographic identity is now normalized from its PDF: Riam Abdulbaset Al-Hakimi and Nagi Ali Al-Shaibany; DOI 10.59628/jast.v4i7.2763; JAST 4(7), pp.2306–2317; published 2026-07-28; CC BY 4.0.
- ISSN Portal confirms JHS online ISSN 2958-8677 and lists Crossref and OpenAlex as journal-level discovery/indexing services. This is not an item-level API export and does not establish article citation counts.
- ISSN Portal confirms JAST online ISSN 2958-9568 and journal identity; no DOAJ inclusion claim is made.
- Direct DOAJ records for both ISSNs and direct Semantic Scholar pages were not accessible in this session. A third-party OpenJR record says JHS is not listed in DOAJ, but that is not treated as authoritative. DOAJ status remains unverified.
- Several JHS article pages show zero Crossref/OpenAlex citations at capture time. This is a citation count, not proof of DOI non-registration or article invalidity.
- Detailed provenance and boundaries are in `extraction/evidence-extraction-round-37-2026-12-23.md`.
