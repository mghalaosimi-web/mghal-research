# Executed Public Academic Discovery — 2026-12-18

## Scope and access statement

This execution log records supplementary searches actually run on 18 December 2026 through a research-filtered public web discovery index, followed by targeted publisher, proceedings, repository, and dataset-page verification. These are **not** direct searches of Scopus, Web of Science Core Collection, IEEE Xplore's full bibliographic search interface, ACM Digital Library's search interface, ScienceDirect, SpringerLink, Crossref API, or Semantic Scholar API. The public discovery index is a discovery aid and does not expose a stable bibliographic export or reproducible database-level total.

No institutional credentials or authenticated database sessions were available in this execution. Direct Crossref/OpenAlex API endpoints were also not retrievable through the available browsing interface in this run. Accordingly, no claim is made that the subscription databases have been searched.

## Executed query log

All nine queries below were executed using the research-filtered public discovery search. The returned count is the number of ranked search-result items shown by that interface for that query, not a count of bibliographic records retrieved from an academic database.

| Run | Exact query | Result items returned | Notes |
|---:|---|---:|---|
| 1 | Arabic mobile wallet payment screenshot receipt forgery tampering authentication OCR | 10 | Identified ReceiptSense/CORU, STFD, Find it again!, Arabic text authentication and screenshot-related candidates |
| 2 | receipt document forgery detection dataset altered receipt image localization | 10 | Mixed relevance; included receipt forgery and unrelated material |
| 3 | Arabic receipt OCR dataset receipt understanding benchmark | 10 | Identified Arabic OCR and receipt-resource candidates |
| 4 | WhatsApp Telegram image recompression screenshot digital image forensics | 10 | Mixed results; WhatsApp PNG study surfaced |
| 5 | "Detecting forged receipts with domain-specific ontology-based entities & relations" DOI | 0 | Exact-phrase query did not return a result in this index |
| 6 | "Content authentication and tampering detection of Arabic text" DOI | 8 | Identified Arabic text-authentication/watermarking candidates |
| 7 | "Robust Text Image Tampering Localization via Forgery Traces" DOI | 0 | Exact-phrase query did not return a result in this index |
| 8 | "Toward Real-world Text Image Forgery Localization" NeurIPS 2025 dataset | 0 | Exact-phrase query did not return a result in this index |
| 9 | "Advancements and Challenges in Arabic Optical Character Recognition" DOI | 8 | Identified ACM Computing Surveys article and preprint metadata |

**Total displayed search-result items across these nine runs: 66.** This is a raw interface-hit total (with overlap and irrelevant hits), not a unique-record count, not a database-result count, and not a PRISMA identification count. Search-result pages did not provide complete RIS/BibTeX/CSV exports.

## Targeted record verification performed

The following records were checked against publisher, conference/proceedings, official project, or dataset-provider pages:

1. Yu et al. (2023), *Learning to Locate the Text Forgery in Smartphone Screenshots*, ICASSP 2023, DOI 10.1109/ICASSP49357.2023.10095070. The official project describes STFD screenshots from real devices and multiple contexts including mobile payment and online banking, with copy-move, splicing, removal, insertion, and replacement annotations.
2. Martínez Tornés et al. (2023), *Detecting Forged Receipts with Domain-Specific Ontology-Based Entities & Relations*, ICDAR 2023, DOI 10.1007/978-3-031-41682-8_12. The abstract describes an NLP/ontology-based receipt-fraud approach using raw text, extracted entities, and triple-based document representations.
3. Kasem, Mahmoud, and Kang, *Advancements and Challenges in Arabic Optical Character Recognition: A Comprehensive Survey*, ACM Computing Surveys, DOI 10.1145/3768150. Online publication and final issue-year metadata differ across secondary indexes; final citation year/volume must be checked against the ACM record at manuscript freeze.
4. Anwar et al. (2021), WhatsApp PNG image-quality study, DOI 10.35671/telematika.v14i1.1114, checked against the journal PDF and repository metadata.
5. CORU/ReceiptSense, Find it again!, Arabic Documents OCR Dataset, and the previously charted sources were cross-checked against their publisher/preprint/project/dataset records.

## Database execution status

| Database/platform | Status | What is required to close |
|---|---|---|
| Scopus | Not executed | Institutional access, exact query execution, export in RIS/CSV/BibTeX |
| Web of Science Core Collection | Not executed | Institutional access, exact query execution, full export |
| IEEE Xplore | Publisher record verification only; systematic database query not executed | Search-interface query, filters, total, export |
| ACM Digital Library | Publisher record verification only; systematic database query not executed | Search-interface query, filters, total, export |
| ScienceDirect | Not executed | Search-interface query, filters, total, export |
| SpringerLink | Publisher record verification only; systematic database query not executed | Search-interface query, filters, total, export |
| Google Scholar | Not executed as a reproducible systematic search | Search date, exact queries, screening of result pages, export/snapshot |
| Crossref | DOI metadata checked via publisher/secondary records; Crossref API query not executed | API or web query logs and complete returned metadata |
| Semantic Scholar | Not executed as a reproducible database query | Exact query, filters, result total, export/API response |

## Reproducibility and PRISMA safeguards

- No search-result item count above is substituted for database records identified.
- No total unique-record count is reported because the search interface did not provide a complete export and cross-query record-level deduplication cannot be completed reliably from ranked snippets alone.
- No PRISMA duplicate-removal, title/abstract exclusion, full-text exclusion, or included-study count is inferred from these public search hits.
- The next required input to complete the formal search phase is the actual database export files (RIS, BibTeX, or CSV) from the databases listed above, especially Scopus, Web of Science, IEEE Xplore, and ACM DL.
