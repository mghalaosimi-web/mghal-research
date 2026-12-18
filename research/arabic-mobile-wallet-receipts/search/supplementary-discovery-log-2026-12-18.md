# Supplementary Discovery Search Log — 2026-12-18

**Project:** Detecting Manipulated Arabic Mobile-Wallet Receipt Screenshots  
**Purpose:** Record supplementary public-web discovery performed during continuation of the preliminary evidence map.  
**Status:** Discovery only. This log does NOT represent completed searches in Scopus, Web of Science, IEEE Xplore, ACM Digital Library, ScienceDirect, or SpringerLink. It is not a deduplicated database export and must not be used to calculate PRISMA flow counts.

## Execution record

Date: 2026-12-18  
Search channel: public-web indexed search (Firecrawl instant lane and web search)  
Language: English queries; retrieved records predominantly English  
Filters: no publication-year or document-type filter; relevance-ranked results  
Export: search-result URLs and metadata recorded below; no bulk database export was available from this search channel  
Deduplication: not performed; duplicate URLs and alternate records may occur  
Screening: no record is classified as included. All candidates require independent title/abstract assessment and full-text retrieval where relevant.

### Exact Firecrawl search queries

Each query returned up to 8 ranked web results. These are search-engine result slots, not database record counts and not unique scholarly records.

1. `site:crossref.org OR site:api.crossref.org Arabic OCR receipts forgery payment screenshot`
2. `site:semanticscholar.org Arabic OCR receipt image manipulation forensic screenshot`
3. `site:ieeexplore.ieee.org receipt screenshot forgery image manipulation WhatsApp recompression`
4. `Arabic payment screenshot fraud receipt manipulation forensic image dataset`
5. `Arabic OCR receipt datasets CORU ReceiptSense KITAB-Bench`

### Additional exact public-web queries

6. `WhatsApp image recompression JPEG compression digital image forensics study messaging applications`
7. `social media image recompression effect image forgery detection localization post recompression study`
8. `image splicing detection JPEG recompression forensic traces double compression survey research paper`
9. `mobile payment screenshot fraud detection payment receipt screenshot authenticity research`
10. `"10.1145/3768150" ACM Computing Surveys publication year volume issue`
11. `"A survey on JPEG image forensics" 10.1016/j.cose.2026.104864 authors`

The additional queries were used to identify candidate records and verify metadata. Search-engine result counts were not treated as bibliographic database totals.

## Candidate records identified or re-confirmed

| Candidate | Source type | Relevance to this review | Current status |
|---|---|---|---|
| CORU / ReceiptSense, arXiv:2406.04493 | Research preprint + dataset | Arabic-English receipt OCR, parsing, key-information extraction; retail receipts, not wallet receipts | Existing reference [10]; full text reviewed; retain as adjacent evidence |
| KITAB-Bench, ACL 2025, DOI 10.18653/v1/2025.findings-acl.1135 | Peer-reviewed conference paper + benchmark | Arabic OCR and document understanding across multiple domains | Existing reference [3]; full text reviewed; retain as component evidence |
| Arabic Documents OCR Dataset, Humans in the Loop | Open dataset, CC0 1.0 | Includes Arabic receipts and invoices; dataset provenance and annotation documentation require assessment | Existing reference [18]; dataset resource, not an independent empirical paper |
| FIDD-6000, DOI 10.3390/jsan15030040 | Peer-reviewed journal benchmark | Image forgery localization under social-media compression, resizing, and filtering | Existing reference [13]; full text available; retain as transformation/forensics evidence |
| Payment Screenshot Verification for Fraud Prevention (2024) | Technical disclosure / grey literature | Directly addresses manipulated payment screenshots and cross-checking extracted details against platform records | Existing reference [20]; grey literature, not peer-reviewed empirical validation |
| A Survey on JPEG Image Forensics, DOI 10.1016/j.cose.2026.104864 | Peer-reviewed journal survey | JPEG compression detection, quantization estimation, and JPEG forensic features | Added as reference [47]; component evidence only |
| CAT-Net, WACV 2021 | Peer-reviewed conference paper | Compression-artifact tracing for image-splicing localization | Candidate for reference-list reconciliation; check for an existing equivalent citation before adding |
| Dual JPEG Compatibility, arXiv:2408.17106 | Preprint | JPEG pipeline compatibility and detection/localization after recompression under stated assumptions | Candidate for reference-list reconciliation; not yet full-text screened for eligibility |
| Detection of operation chain: JPEG-Resampling-JPEG, DOI 10.1016/j.image.2017.04.008 | Peer-reviewed journal article | Sequential JPEG compression and resampling | Existing reference [9]; metadata re-confirmed |
| Revealing the traces of nonaligned double JPEG compression, DOI 10.1016/j.ijleo.2020.164196 | Peer-reviewed journal short note | Nonaligned double-JPEG traces relevant to recompression forensics | Candidate for reference-list reconciliation; not yet screened |

## Metadata correction and caution

The ACM Arabic OCR survey DOI 10.1145/3768150 has a 2025 online-first date but is assigned to *ACM Computing Surveys*, volume 58, issue 4, in the 2026 bibliographic record. The manuscript now cites the issue year (2026) and pages 109:1–109:37. The source should still be checked against the publisher version of record before submission.

The arXiv version history confirms a title and author-list change for the same work: v1 (6 June 2024) is titled “CORU: Comprehensive Post-OCR Parsing and Receipt Understanding Dataset” and lists eight authors; v2 (10 September 2025) is titled “ReceiptSense: Beyond Traditional OCR — A Dataset for Receipt Understanding” and adds Mohamed Mounis as an author. The manuscript currently cites v2, so its ReceiptSense title, nine-author list, and v2 date are appropriate. Treat v1 and v2, the CORU repository, and the ReceiptSense dataset branding as one research work/resource family, not separate studies.

## Limitations of this discovery round

- No authenticated institutional access to Scopus or Web of Science was used.
- IEEE Xplore and ACM Digital Library were not searched through their advanced-search interfaces.
- Crossref and Semantic Scholar results were discovered through indexed public-web pages, not complete API exports.
- The searches were not exhaustive, deduplicated, or independently screened.
- No title/abstract or full-text exclusion decisions were finalized in this log.
- No PRISMA counts can be calculated from these result slots.
- Candidate records must be reconciled against the existing 46-reference bibliography and the planned database searches before inclusion.

## Required next actions

1. Run the database-specific queries in the search strategy pack in each accessible database.
2. Save raw RIS/BibTeX/CSV exports and record the exact search timestamp, interface, filters, and displayed/exported counts.
3. Import all records into one deduplication workflow; preserve original IDs and deduplication decisions.
4. Pilot independent title/abstract screening by at least two reviewers and record conflicts/resolutions.
5. Retrieve full texts for potentially eligible records and log full-text exclusion reasons.
6. Only after these steps, produce reconciled PRISMA-ScR flow counts and update the manuscript's Results section.

## Source-level verification follow-up — 2026-12-18

- **Reference [21], STFL-Net/STFD:** The official project repository and author project page were inspected. The repository documents screenshots from real devices and multiple interface contexts, including mobile payment, with copy-move, splicing, removal, insertion, and replacement manipulations. It also documents the paired tamper masks and dataset release. This supports describing STFD as smartphone-screenshot text-forgery localization evidence, but it does not establish Arabic-language coverage or wallet-provider coverage. The original ICASSP paper full text remains unretrieved; repository documentation is not a substitute for full-text appraisal.
- **Reference [22], ICDAR 2023 receipt-forgery paper:** Springer Nature's chapter page was inspected as the publisher version of record. It confirms the five-author order as Beatriz Martínez Tornés, Emanuela Boros, Antoine Doucet, Petra Gomez-Krämer, and Jean-Marc Ogier; pages 184–199; first online 19 August 2023; DOI 10.1007/978-3-031-41682-8_12. The publisher abstract confirms an ontology/entity/relation approach evaluated on a freely available forged-receipt dataset. The chapter full text remains behind institutional access/paywall in the retrieved page; do not describe it as full-text reviewed.
- **Reference [23], Arabic OCR survey:** An accessible full-text PDF was inspected. It covers Arabic OCR stages, script-specific challenges, and datasets. The PDF carries a 2025 copyright/production imprint, while the DOI and bibliographic record assign the article to *ACM Computing Surveys*, volume 58, issue 4 (2026), pages 109:1–109:37. Retain 2026 as the issue citation year and document the earlier online-first/production imprint. Its claims and dataset table still warrant critical appraisal; full-text access alone does not establish methodological quality.

These checks verify source metadata and accessible content only. They do not close systematic screening, eligibility decisions, or the review's database search.
