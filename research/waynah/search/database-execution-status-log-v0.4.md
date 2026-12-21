# WAYNAH — Academic Database Search Execution Status Log v0.4

**Research ID:** MGHAL-RESEARCH-002  
**Assessment date:** 2026-12-21  
**Governing plan:** comprehensive-research-plan-v2.1.md  
**Governing search protocol:** search-protocol-v1.0.md  
**Purpose:** Distinguish public-web discovery and targeted source retrieval from formal database searching and bibliographic exports.

## 1. Status definitions

- **Executed and exported:** exact query, date/time, filters, result count and original export file are available.
- **Executed, no export:** a search was performed and documented, but no complete export is retained.
- **Targeted record retrieval:** individual papers or records were found/opened; this is not a database-wide search.
- **Not documented as executed:** no verifiable search-run record and no export exist.
- **Blocked / access issue:** attempted access was blocked or required credentials; do not count as completed.

## 2. Formal database status

| Database/source | Intended scope | Status in this work | Evidence required to mark complete |
|---|---|---|---|
| Scopus | Multidisciplinary peer-reviewed research | Not documented as executed | Saved search history, exact TITLE-ABS-KEY query, filters, date/time, result count and CSV/RIS export |
| Web of Science Core Collection | Multidisciplinary citation-indexed research | Not documented as executed | Saved search, exact TS query, selected indexes, filters, result count and full export |
| IEEE Xplore | GIS, geospatial, ICT, platform architecture, security and HCI | Not documented as executed | Exact metadata query, content-type/date filters, result count and export |
| ACM Digital Library | HCI, information retrieval, platforms, software and digital inclusion | Not documented as executed | Exact title/abstract/keyword query, result count and export |
| ScienceDirect | Publisher full text and indexed records | Targeted publisher pages/full texts retrieved; no database-wide export | Exact platform search, result count and export |
| SpringerLink | GIS, spatial analysis, digital services and policy | Targeted article retrieval only; no database-wide export | Exact platform search, result count and export |
| Google Scholar | Broad discovery and citation chasing | Public-web discovery and individual record retrieval only; no auditable Scholar export | Dated query history, exact query strings, captured result window and export/citation records |
| Crossref | DOI metadata verification and targeted lookup | Targeted DOI verification; no bulk search export | Exact API/query, filters, date, total result count and JSON/CSV export |
| OpenAlex | Open scholarly metadata and citation discovery | No complete bulk search/export documented | Exact API query, date, filters, cursor/page count and raw JSON/CSV |
| Semantic Scholar | Targeted paper retrieval and citation discovery | Individual paper/PDF retrieval; no bulk search export | Exact search, date, result count and export |
| DOAJ | Open-access journal discovery | Not documented as executed | Exact query, filters, result count and export |
| Institutional repositories | Yemen theses, reports and primary datasets | Targeted individual retrieval only | Repository-by-repository query log and record exports |

**Critical status:** No Scopus, Web of Science, IEEE Xplore or ACM DL export is recorded in this repository as of this assessment. Do not describe these databases as searched or screened.

## 3. Public-web discovery already performed

The following are exploratory web-search clusters and individual source retrievals, not formal database exports:
- Yemen-specific e-commerce, online-shopping intention, consumer risk and SME adoption studies (2022–2026).
- Mobile-money/e-wallet use and financial inclusion studies.
- Yemen higher-education e-learning use, adoption intention and faculty perception.
- Geospatial accessibility, road resilience, COD-AB and GIS data-quality sources.
- Women's economic participation and digital-abuse context.
- Hotel/tourism resilience and CSO arrivals/departures.
- Postal service specifications, e-commerce delivery provider claims and commercial last-mile gaps.
- Consumer electronics, counterfeit goods, warranties and ITU technical guidance.
- Consumer, payment, privacy, information-access and cybercrime legal sources.
- Internet-use indicator provenance and DataReportal/ITU vintage.

Individual query/source logs are indexed in search rounds 2–17. These records do not contain complete platform-level result counts or original bibliographic exports.

## 4. Minimum execution record for each formal search run

Each run must record:
1. search_run_id
2. database/platform and selected index/collection
3. date, time and timezone
4. exact query as submitted, unedited
5. fields searched (e.g., TITLE-ABS-KEY, TS, All Metadata)
6. date range, language, document-type and subject filters
7. result count displayed by the database
8. number of records exported
9. export filename and file format
10. any truncation/export cap or access restriction
11. operator and reviewer
12. query revision rationale, if changed

## 5. Export naming and preservation

Recommended pattern:
DB_YYYY-MM-DD_DOMAIN-RANGE_QUERY-ID_RAW.ext

Examples:
- SCOPUS_2026-12-19_A-N_Q01_RAW.csv
- WOS_2026-12-19_A-N_Q01_RAW.txt
- IEEE_2026-12-19_A-M_Q02_RAW.csv
- ACM_2026-12-19_A-N_Q03_RAW.bib

Preserve raw exports unchanged. Convert and merge only into working copies. Record file hashes after export. Do not invent empty exports or result counts.

## 6. Next executable step

Use the database-specific query adaptation guide, execute the searches in the authenticated database interfaces available to the research team, export the original records, then run deduplication and formal title/abstract screening. If a database is inaccessible, record the exact access issue and continue with available sources without claiming equivalent coverage.


## 7. Status update — 2026-12-19 (Round 22)

The public-web discovery and targeted-retrieval inventory has been extended through Source Retrieval Round 22 and Evidence Extraction Round 20. New records include:
- Al-Hattami et al. (2023), online purchase interaction intention (273 retained; university-linked online sample).
- Al-Azazi & Al-Rafeeq (2024), mobile financial technology among women (n=646; Sana'a/Al Amanah case context; full article still pending, abstract-level extraction only).
- Murshed (2023), online consumer behavior (n=395; online social-media users; potential overlap with a related Murshed & Ugurlu paper).
- Al-Harazi et al. (2023), e-commerce ecosystem expert prioritization (Grey AHP/TOPSIS; panel size/composition not sufficiently reported in inspected text).
- COD-AB official catalogue metadata and direct archive resource URLs; direct raw-file retrieval failed in this environment.

**Formal database status is unchanged:** Scopus, Web of Science Core Collection, IEEE Xplore and ACM Digital Library remain **not documented as executed**. No authenticated institutional database sessions, exact platform query histories or original database exports were available in this work session. The new public-web records must not be substituted for these exports.

**Next action:** run the database searches through authenticated institutional access, save raw exports and hashes, then perform deduplication and screening. For COD-AB, retry via the documented HDX CKAN package_show then resource download_url workflow; preserve the raw archive and checksum before GIS inspection. The HDX cookbook documents this metadata/resource workflow: https://data.humdata.org/dataset/2048a947-5714-4220-905b-e662cbcd14c8/resource/3b675846-d01c-4fc9-b577-b7d426d2a598/download/hdx-ckan-api-cookbook.pdf.


## 8. Status update — 2026-12-21 (Rounds 31–33)

### 8.1 Formal database status remains unchanged
No verifiable institutional exports were added for Scopus, Web of Science Core Collection, IEEE Xplore or ACM Digital Library. No search-history files, full export files, result counts, or reproducible database query logs for those services exist in the repository. These databases remain **not documented as executed**.

### 8.2 Open metadata services and publisher platforms
- **OpenAlex:** A direct public API URL was attempted through the available retrieval interface; the interface returned an inaccessible-URL error and no JSON response. No OpenAlex result set, pagination record or export was obtained.
- **Crossref:** DOI metadata has been checked individually for selected sources. No complete Crossref query/export with result count and raw JSON/CSV was produced.
- **Semantic Scholar:** Individual records/full texts were retrieved in prior rounds; no database-wide search/export.
- **Google Scholar and public web search:** Used for targeted discovery and individual record retrieval in rounds 31–33; no complete auditable result-window export or stable result count was preserved.
- **Publisher/journal platforms:** Full-text records were opened individually, including Bawazir & Ateş (2023), Al-Gori (2024), Al-Ahnomi (2022), and other priority studies. These are targeted retrievals, not systematic platform searches.
- **AMCIS proceedings / Jurnal Teknologi:** Bazarah (2020) and Al-Aghbari et al. (2015) remain abstract/metadata-only because full-text download was inaccessible in this run.

### 8.3 New source clusters discovered (not formal database exports)
- Education and official statistical releases: UNICEF 2025/2026 reports and CSO statistical publication leads.
- Foreign-trade statistics and customs data lineage: CSO foreign-trade page and IMF e-GDDS/DQAF metadata.
- Government digital maturity: ESCWA GEMS-2024 and UN DESA EGDI 2026 country page.
- Yemen e-government and e-commerce studies: Bawazir & Ateş (2023), Al-Gori (2024), Al-Ahnomi (2022), Al-Hawri (2026), plus abstract-only Bazarah (2020) and Al-Aghbari et al. (2015).

### 8.4 Reproducibility boundary
The source retrieval rounds preserve individual query clusters, URLs, publication dates, source classes, extraction notes and limitations. They do **not** provide a complete bibliographic corpus, platform-level result counts, raw exports, or a fully reproducible search history for each formal database. Do not compute PRISMA identification totals from the number of source-retrieval rounds or candidate-register rows.

### 8.5 Current decision
G2 remains **blocked/not passed**. The open-web evidence base has materially expanded, but it is not equivalent to a formal multi-database systematic search. To close G2, the research team must execute and preserve the database-specific searches and exports listed in section 2, or formally amend the review design to an explicitly bounded scoping/narrative review with transparent open-source search coverage and no claim of database exhaustiveness.

## 8.6 Direct network test — 2026-12-21
A standard Python URL client in the research container attempted the OpenAlex works API and both official HDX/CKAN COD-AB URLs. All requests failed before HTTP with `urllib.error.URLError: <urlopen error [Errno -3] Temporary failure in name resolution>`. No JSON, HTTP response, or raw file was received. This documents a network-egress/DNS limitation of the current container, not publisher-side unavailability. G2's OpenAlex export and G9's COD-AB archive remain blocked.


## 8.7 Backward citation mapping — Round 34
Aleryani (2020) was inspected as a prior Yemen-specific narrative review of English-language online e-government works from 2007–2020. Its two search stages report 17 + 24 = 41 works and provide a 41-title backward-citation inventory. This inventory is preserved in `screening/yemen-egov-2020-review-41-records-crosswalk-v0.1.md`.

These 41 records are **not** formal database exports, not newly identified current-study records, and not included-study counts. They are historical citation-chasing leads. Each requires independent publisher metadata, full-text retrieval, sample-dependence checks and screening. The review itself lacks raw database exports, per-database result counts, full deduplication and record-level exclusion reasons.

## 8.8 Current decision
G2 remains **blocked/not passed**. Round 34 improves backward citation coverage but does not supply original Scopus/WoS/IEEE/ACM exports or a complete reproducible OpenAlex/Crossref corpus. The 41 historical leads do not change the current PRISMA status.
