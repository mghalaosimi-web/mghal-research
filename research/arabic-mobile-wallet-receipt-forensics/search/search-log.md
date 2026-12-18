# Search Log

## Instructions
Create one dated entry for every source searched. Preserve exact query syntax, search fields, filters, coverage, result count, export name, and access limitations. Do not fill counts from memory or estimates.

## Planned sources
| Source | Role | Execution status |
|---|---|---|
| Scopus | Multidisciplinary bibliographic search | Not yet recorded |
| Web of Science Core Collection | Multidisciplinary bibliographic search | Not yet recorded |
| IEEE Xplore | Engineering and computing literature | Not yet recorded |
| ACM Digital Library | Computing literature | Not yet recorded |
| ScienceDirect | Publisher platform | Not yet recorded |
| SpringerLink | Publisher platform | Not yet recorded |
| Google Scholar | Supplementary discovery and citation chasing | Not yet recorded |
| Crossref | Metadata discovery and verification | Not yet recorded |
| Semantic Scholar | Supplementary discovery and citation chasing | Not yet recorded |

## Search entry template
### Source:
- Platform/interface:
- Date and time (with timezone):
- Coverage period:
- Exact query as executed:
- Fields searched:
- Filters:
- Results returned:
- Export filename and format:
- Notes / limitations:
- Operator:
- Reproducibility notes:

## Candidate query concepts (not executed)
These are planning fragments only. Adapt them to each database and preserve the final executed query.

1. (screenshot OR receipt OR "payment receipt" OR "transaction receipt") AND (tampering OR forgery OR manipulation OR authentication)
2. ("Arabic OCR" OR "Arabic text recognition" OR "Arabic document analysis") AND (receipt OR document OR financial OR screenshot)
3. (recompression OR "JPEG compression" OR resizing OR resampling OR messaging OR "social media") AND (forensics OR OCR OR screenshot)
4. (receipt OR invoice OR "proof of payment") AND (verification OR "semantic consistency" OR fraud OR anomaly)

## Search completion gate
A search is complete only when the executed query, date, results count, and export or a documented explanation for the absence of an export are recorded. Do not populate a PRISMA flow diagram before deduplication and screening.

## Supplementary web-discovery activity (not a database search)

### Entry 1 — Arabic OCR and image-forensics literature
- Platform/interface: ChatGPT web search interface (general web discovery; not Google Scholar, Scopus, Web of Science, IEEE Xplore, or ACM DL).
- Date: 2026-12-18.
- Coverage period: No date restriction applied.
- Exact queries executed:
  - `Arabic OCR document image processing challenges survey Arabic text recognition peer reviewed 2020 2025`
  - `digital image forgery detection image manipulation localization survey review journal DOI`
- Fields searched: General indexed web content; provider-specific field syntax not exposed.
- Filters: None.
- Results returned: The interface did not expose a reproducible total-results count or downloadable result export. Candidate records were manually inspected and bibliographic metadata checked against publisher or proceedings pages where available.
- Export filename and format: No export; source links and metadata recorded in the manuscript/reference list.
- Notes / limitations: This is supplementary discovery only. It does not count as a completed search of the planned subscription databases. Records must still be assessed against the protocol eligibility criteria and logged individually during formal screening.
- Operator: Review author with AI-assisted discovery; all bibliographic details require author verification before submission.

### Entry 2 — Messaging transformations and recompression
- Platform/interface: ChatGPT web search interface (general web discovery).
- Date: 2026-12-18.
- Coverage period: No date restriction applied.
- Exact queries executed:
  - `WhatsApp image compression recompression image quality study messaging applications image processing research paper DOI`
  - `messaging applications image compression digital image forensics metadata stripping WhatsApp Telegram research`
  - `social media image recompression forensic traces JPEG recompression detection study DOI`
- Fields searched: General indexed web content; provider-specific field syntax not exposed.
- Filters: None.
- Results returned: The interface did not expose a reproducible total-results count or downloadable export. Candidate records included an empirical WhatsApp PNG-transfer study, JPEG recompression detection research, and an operation-chain study involving JPEG and resampling.
- Export filename and format: No export; selected source metadata recorded in the BibTeX file and manuscript.
- Notes / limitations: Platform-specific behavior varies by version, device, file type, settings, and transfer pathway. The located WhatsApp study must not be generalized to all platforms or current versions. Non-peer-reviewed and weakly indexed records are not automatically eligible.
- Operator: Review author with AI-assisted discovery; all records require eligibility screening and metadata verification.

### Records identified for preliminary bibliography
The following records were selected for preliminary methodological context, not yet declared as included studies:
- Faizullah et al. (2023), Arabic OCR survey, DOI 10.3390/app13074584.
- Heakl et al. (2025), KITAB-Bench, DOI 10.18653/v1/2025.findings-acl.1135.
- Zheng et al. (2019), image tampering survey, DOI 10.1016/j.jvcir.2018.12.022.
- Mareen et al. (2024), image forgery detection/localization, DOI 10.3390/jimaging10010004.
- Duszejko et al. (2025), passive and active image manipulation detection review, DOI 10.3390/app15020881.
- Anwar et al. (2021), WhatsApp PNG transfer quality study, DOI 10.35671/telematika.v14i1.1114.
- Chen and Hsu (2011), JPEG recompression detection, DOI 10.1109/TIFS.2011.2106121.
- Chen et al. (2017), JPEG-resampling-JPEG operation chain, DOI 10.1016/j.image.2017.04.008.

**Important status:** These are discovery-stage records. No formal title/abstract screening, full-text eligibility decisions, deduplication totals, or data-charting counts are represented by this entry. The planned database sources above remain unsearched/unrecorded.

### Entry 3 — Receipt understanding datasets and evidence preservation
- Platform/interface: General web search followed by direct inspection of arXiv and NIST publication records.
- Date: 2026-12-18.
- Exact discovery queries:
  - `Arabic financial document OCR invoice extraction Arabic receipts OCR`
  - `NIST digital evidence preservation mobile device screenshots authenticity hash chain of custody guide`
  - `CORU ReceiptSense receipt understanding dataset 2024 publication venue DOI authors`
- Records directly inspected:
  - CORU: Comprehensive Post-OCR Parsing and Receipt Understanding Dataset, arXiv:2406.04493; author list and abstract checked against the arXiv record.
  - Guttman, White, Williams, and Walraven (2022), NIST IR 8387; bibliographic details checked against the NIST publication page.
  - Arabic Documents OCR Dataset, Humans in the Loop; dataset description and stated license inspected as a dataset-hosting resource, not treated as a peer-reviewed article.
- Results returned: No reproducible total-results count or export was exposed by the discovery interface.
- Export filename and format: No export. The two bibliographic records were added to BibTeX and the manuscript; the dataset resource is noted for eligibility and license review.
- Notes / limitations: CORU is directly relevant to Arabic-English retail receipt understanding, but it is not a mobile-wallet screenshot manipulation benchmark. NIST IR 8387 is a technical report/guidance source, not an empirical detector evaluation. The hosted Arabic document dataset is a resource, not a journal article. These distinctions must be retained during synthesis.
- Status: Discovery-stage only; not a completed formal database search or full-text screening.

### Entry 4 — Recent image-forensics benchmarks and primary-source metadata checks
- Platform/interface: General web search followed by direct inspection of publisher, ACL Anthology, arXiv, and NIST records.
- Date: 2026-12-18.
- Exact discovery queries:
  - `image forgery detection social media image benchmark compression resizing FIDD-6000 2026 DOI`
  - `deep learning image forgery detection survey Pattern Recognition 2023 109778 DOI`
  - `PRISMA-ScR checklist official 20 essential 2 optional items`
  - `Arabic OCR receipt understanding dataset CORU 2406.04493`
  - `NIST IR 8387 Digital Evidence Preservation authors DOI`
  - `KITAB-Bench Arabic OCR ACL 2025 22006 22024 DOI`
  - Bibliographic verification searches for the DOI/title records already listed in references [4]–[9].
- Primary records inspected:
  - Rana et al. (2026), FIDD-6000, *Journal of Sensor and Actuator Networks*, 15(3), 40, DOI 10.3390/jsan15030040.
  - Mehrjardi et al. (2023), *Pattern Recognition*, 144, 109778, DOI 10.1016/j.patcog.2023.109778.
  - Official PRISMA-ScR statement/checklist page.
  - ACL Anthology record for KITAB-Bench.
  - arXiv record for CORU.
  - NIST publication record for IR 8387; author list includes Barbara Guttman, Douglas R. White, Shannan Williams, and Tracy Walraven.
  - Publisher or journal records for Zheng et al. (2019), Mareen et al. (2024), Duszejko et al. (2025), Anwar et al. (2021), Chen and Hsu (2011), and Chen et al. (2017).
- Results returned: Search interface did not provide reproducible total-results counts or export files. Individual bibliographic records and article pages were inspected.
- Export filename and format: No database export. Bibliographic metadata and narrative notes are preserved in `references/references.bib` and `manuscript/main.md`.
- Notes / limitations: This remains supplementary web discovery and source verification, not a reproducible search of Scopus, Web of Science, IEEE Xplore, ACM Digital Library, ScienceDirect, or SpringerLink. No deduplication or formal eligibility screening was completed. FIDD-6000 is a social-media image benchmark, not an Arabic wallet-receipt dataset.
- Status: Discovery and metadata verification only; not a completed scoping-review search and selection process.


### Entry 5 — Arabic receipt annotation and human-in-the-loop workflow
- Platform/interface: General web search followed by inspection of the arXiv record for the preprint.
- Date: 2026-12-18.
- Exact discovery query: `"GAIDA: Generative AI for Human-in-the-Loop Document Annotation" arXiv 2610.26362 authors publication details`.
- Primary record inspected: Mesabah, Elhosary, Sandulu, Obradovic, and Vollmer, “GAIDA: Generative AI for Human-in-the-Loop Document Annotation,” arXiv:2610.26362, submitted 19 October 2026; DOI 10.48550/arXiv.2610.26362.
- Relevant reported resource: AraReceipt, 100 Arabic receipt images with 25 key-information classes, described by the authors as manually annotated. The paper states that one annotator completed the Arabic annotation without independent review.
- Relevance: Adjacent evidence for Arabic retail-receipt OCR/field annotation and human-in-the-loop data preparation.
- Transferability limits: AraReceipt is not a mobile-wallet screenshot corpus and does not provide manipulation/authenticity labels or transaction-ground-truth verification. GAIDA is an arXiv preprint, not a peer-reviewed journal publication in the inspected record. The single-annotator procedure provides no inter-annotator agreement estimate.
- Results/export: No reproducible search total or export was exposed; no formal screening decision has been made.
- Status: Supplementary discovery and metadata check only; not a formal database search or an included-study decision.


### Entry 6 — Retail receipt forgery detection
- Platform/interface: General web search followed by inspection of the Springer Nature article page.
- Date: 2026-12-18.
- Exact discovery query: `receipt image forgery detection retail bill invoice CNN tampering paper 2025 DOI`.
- Primary record inspected: Debjani Chakraborty, “Bill Safe: Intelligent Forgery Detection with CNN and Upgrade Sand Cat Swarm Optimization,” *Discover Computing*, vol. 28, article 84 (2025), DOI 10.1007/s10791-025-09602-5.
- Relevance: A peer-reviewed, adjacent study explicitly addressing manipulation detection in retail bills/receipts and reporting region localization.
- Transferability limits: The described corpus is retail receipt/bill material, not Arabic mobile-wallet screenshots; no wallet-provider transaction ground truth is established.
- Critical reporting note: The abstract refers to a private dataset of 5,000 images, while the methods section reports an additional 1,041 images and class totals of 1,212 authentic plus 802 counterfeit images. These totals are not readily reconcilable from the inspected article page and require clarification before quantitative use. Do not repeat the reported 97.1% accuracy as transferable performance.
- Results/export: No reproducible search total or export was exposed. No formal eligibility decision or screening count has been made.
- Status: Supplementary discovery and critical source inspection only; not a formal database search or included-study decision.

 
### Entry 7 — Receipt-specific forgery dataset
- Platform/interface: General web search and direct inspection of the dataset provider's project page; bibliographic cross-check through DBLP and the ICDAR citation metadata.
- Date: 2026-12-18.
- Exact discovery query: `"Receipt Dataset for Document Forgery Detection" Martínez Tornés 2023 ICDAR`.
- Primary dataset page: Find it again! project page, https://l3i-share.univ-lr.fr/2023Finditagain/.
- Publication: B. Martínez Tornés et al., “Receipt Dataset for Document Forgery Detection,” ICDAR 2023, vol. 3, pp. 454–469, DOI 10.1007/978-3-031-41682-8_28.
- Reported corpus: 988 scanned SROIE-derived receipts and transcriptions; 163 contain realistic fraudulent modifications. The provider describes authenticity labels, bounding boxes, modified entity types, and separate annotations for benign modifications on otherwise authentic documents.
- Relevance: Direct receipt-image forgery resource; unusually close to the target problem at the receipt-document level.
- Transferability limits: Scanned retail receipts, not Arabic mobile-wallet screenshots. It does not establish wallet-provider transaction truth.
- Status: Discovery and source verification only; no formal screening decision or PRISMA inclusion count.

### Entry 8 — Forged text detection including receipt price strings
- Platform/interface: General web search followed by inspection of the Wiley publisher page and institutional bibliographic record.
- Date: 2026-12-18.
- Exact discovery query: `"Forged text detection in video, scene, and document images" receipt 602 Nandanwar DOI`.
- Primary record: L. Nandanwar et al., *IET Image Processing*, vol. 14, no. 17, pp. 4744–4755, 2020, DOI 10.1049/iet-ipr.2020.0590.
- Reported receipt subset: ICPR 2018 Fraud Document Contest data, 300 original and 302 altered samples. The paper describes character-level alteration in receipt text, including changed numerals/prices.
- Relevance: Supports the importance of localized text/amount alteration and short numeric strings as a distinct forensic challenge.
- Transferability limits: Segmented text-region task, not end-to-end wallet screenshot verification; no Arabic-specific wallet evaluation.
- Status: Discovery and metadata verification only; not a formal screening decision.

### Entry 9 — General Arabic document OCR dataset
- Platform/interface: General web search and direct inspection of the dataset provider's page.
- Date: 2026-12-18.
- Exact discovery query: `Arabic documents OCR dataset 10K receipts invoices CC0 Humans in the Loop`.
- Primary record: Humans in the Loop, “Arabic Documents OCR Dataset,” https://humansintheloop.org/resources/datasets/arabic-documents-ocr-dataset/.
- Reported resource: 10,000 images across 12 document categories, including receipts and invoices; page polygons, text-line bounding boxes, and Arabic transcriptions; provider states CC0 1.0.
- Relevance: General Arabic OCR/document-layout resource potentially useful for baseline development.
- Transferability limits: Receipt count is not separately specified on the public page; no mobile-wallet examples or manipulation labels are described. This is a dataset resource, not a peer-reviewed forgery-detection study.
- Status: Dataset discovery and metadata check only.

 
### Entry 10 — Multimodal financial document forgery
- Platform/interface: General web search followed by inspection of the IEEE Xplore record; author and proceedings details cross-checked against conference-related author disclosure and proceedings indexing.
- Date: 2026-12-18.
- Exact discovery query: `"A Multi-Modal Approach to Automated Financial Document Forgery Detection Using CNN and Semantic Validation" IEEE DOI`.
- Primary record: C. S. Gowtham, T. Gurusankeerth, G. L. Priya, and A. Samraj, ICDCA 2026, DOI 10.1109/ICDCA69396.2026.11620092.
- Reported framework: visual forensics, triple-engine OCR consensus, arithmetic semantic validation, and vendor registry/context fusion.
- Reported evaluation: 3,786 invoices; IEEE record reports 85.0% accuracy and AUC 0.926.
- Dataset construction caution: the record states that real-world forged corporate invoices were unavailable; 1,972 counterfeit samples were synthetically generated using copy-move, region splicing, and multi-stage JPEG recompression, alongside 1,814 authentic SROIE/CORD samples.
- Relevance: close adjacent evidence for multimodal financial-document forgery analysis and system fusion.
- Transferability limits: synthetic counterfeits; invoice-specific arithmetic/vendor checks; no Arabic wallet screenshot or messaging-app transfer validation; no provider-side transaction ground truth. Metrics are author-reported and not independently reproduced here.
- Status: Discovery and critical metadata/abstract inspection only; no formal eligibility decision or PRISMA inclusion count.


### Entry 11 — Cross-domain receipt-forgery and Arabic OCR follow-up discovery
- Platform/interface: General web search followed by direct inspection of the IEEE Xplore record, the Find it again! dataset project page, arXiv, and dataset-provider pages.
- Date: 2026-12-18.
- Exact discovery queries:
  - `Arabic receipt forgery detection OCR document image manipulation mobile payment screenshot research dataset`
  - `receipt document forgery detection image forensics OCR recompression WhatsApp JPEG academic papers`
- Records inspected or surfaced for source-level triage:
  - Find it again! receipt-forgery dataset, 988 scanned receipts with 163 modified examples; project page and ICDAR 2023 DOI metadata.
  - FORENSIQ, IEEE ICDCA 2026, DOI 10.1109/ICDCA69396.2026.11620092; abstract and dataset-construction disclosure.
  - CORU / ReceiptSense, arXiv:2406.04493; Arabic-English receipt understanding dataset.
  - GAIDA / AraReceipt, arXiv:2610.26362; 100-image Arabic receipt annotation resource described in the preprint.
  - Arabic Documents OCR Dataset, Humans in the Loop; provider description.
  - Nandanwar et al. (2020), forged text detection including receipt price strings, DOI 10.1049/iet-ipr.2020.0590.
  - Additional surfaced resources included an Arabic receipt OCR dataset hosted on a data marketplace and a GitHub payment-screenshot detector project. These were not treated as peer-reviewed evidence or included-study candidates without further provenance, validation, and methodological appraisal.
- Main synthesis update: added a cross-domain evidence synthesis section distinguishing OCR resources, receipt-forgery datasets, localized forged-text data, and multimodal invoice systems. Added explicit domain-shift, dataset leakage, messaging-transformation, and transaction-truth controls.
- Limitations: General web discovery is not a reproducible search of Scopus, Web of Science, IEEE Xplore, ACM DL, ScienceDirect, or SpringerLink. Search totals and exports were not exposed. No formal deduplication, title/abstract screening, full-text screening, or charting counts were produced.
- Status: Supplementary discovery and narrative synthesis only; no PRISMA identification or inclusion count may be inferred from this entry.


### Entry 12 — Payment-screenshot and WhatsApp-screenshot follow-up
- Platform/interface: General web search and inspection of publisher/journal pages, Technical Disclosure Commons, and the GAIDA arXiv full-text HTML.
- Date: 2026-12-18.
- Exact queries:
  - `Arabic mobile wallet receipt screenshot forgery detection manipulated payment proof image forensic research dataset`
  - `receipt document forgery detection dataset Arabic OCR image manipulation papers DOI`
  - `WhatsApp image recompression forensic detection screenshot JPEG PNG research study`
  - `"Payment Screenshot Verification for Fraud Prevention" Seetharaman Bulusu full text`
  - `"Digital Image Forensics for Authenticating WhatsApp Screenshots Using Metadata and Error-Level Analysis" journal peer reviewed`
- New records:
  1. Seetharaman and Bulusu, “Payment Screenshot Verification for Fraud Prevention,” Technical Disclosure Commons, 25 October 2024. The abstract directly describes inspecting key screenshot fields and comparing extracted details with payment-platform information. The accessible record does not provide reproducible implementation or evaluation details; linked full text could not be inspected in this pass. Classified as grey-literature context, not empirical included evidence.
  2. Simanjuntak, “Digital Image Forensics for Authenticating WhatsApp Screenshots Using Metadata and Error-Level Analysis,” Journal of Applied Science and Technology in Engineering, 1(1), 21–30, February 2026. The abstract proposes a layered screenshot triage workflow and explicitly cautions that ELA is not definitive. Full text and venue quality/peer-review status still require independent verification; candidate remains pending.
  3. ElNeMeR Receipt Forgery Detector ONNX model card. Excluded from scholarly evidence because the accessible record is a model/product card without independent peer-reviewed evaluation.
- Additional verification: GAIDA arXiv full-text HTML confirms AraReceipt contains 100 Arabic retail receipt images and 25 key-information classes; the authors describe a single-annotator feasibility study and leave controlled multi-annotator evaluation to future work.
- Deduplication decisions: ReceiptSense/CORU treated as one paper/resource family; GAIDA/AraReceipt as one paper plus dataset artifact; Find it again! paper and project page as one research resource; FORENSIQ metadata pages as one publication.
- Screening update: created a preliminary 19-record screening register, a deduplication log, and a data-charting worksheet. These are source-level triage artifacts, not final PRISMA counts. No database exports were available, so export-level deduplication and formal PRISMA identification totals remain unavailable.
- Status: supplementary discovery, source verification, and preliminary screening only.


### Entry 13 — Full-text/source-level checks for social-media and receipt-forgery benchmarks
- Platform/interface: Publisher full-text pages for MDPI *Journal of Sensor and Actuator Networks*, MDPI *Journal of Imaging*, Springer Nature *Discover Computing*, and Telematika.
- Date: 2026-12-18.
- Exact queries:
  - `"Harmonizing Image Forgery Detection and Localization" Mareen 2024 methods dataset evaluation`
  - `"Detection of Manipulations in Digital Images" Duszejko Walczyna Piotrowski 2025 abstract`
  - `"Image Quality Analysis of PNG Images on WhatsApp Messenger Sending" 2021 results`
  - `"Detecting Recompression of JPEG Images via Periodicity Analysis" Chen Hsu 2011 abstract`
  - `"Detection of Operation Chain JPEG-Resampling-JPEG" 2017 Chen Zhao Ni abstract`
  - `"A Benchmark for Image Forgery Detection and Localization on Social Media Images" 2026 FIDD-6000`
  - `"Bill Safe" Chakraborty 2025 dataset CNN forged invoice abstract`
- Verified additions to source chart:
  - FIDD-6000: 6,000 social-media images, 1,000 authentic and 5,000 manipulated; pixel-level masks; 15 classical localization algorithms; reported highest TPR 83.34% for ADQ1. The article's category descriptions require care because three categories are listed in the abstract/statistics while inpainting appears elsewhere. Class imbalance is 16%/84%; accuracy alone is inadequate.
  - Bill Safe: the publisher full text reports SROIE (1,000 images, 600/400 split) plus a private receipt set. The abstract says 5,000 private images, while the detailed section states 1,041 additional receipts and later gives 1,212 authentic + 802 counterfeit (2,014). This internal discrepancy and private-data access limit reproducibility; its headline metrics are retained as author-reported and treated cautiously.
  - WhatsApp PNG study: publisher abstract reports RMSE, SSIM, PSNR, and MD5 comparisons; gallery-image and document-attachment pathways behave differently, including transparency/background change in one path and unchanged hash/quality for document attachment.
  - Mareen et al.: full article reports complementary detector fusion using GAN architecture and notes limited generalization.
  - Chen et al. 2017: publisher record confirms JPEG–resampling–JPEG operation-chain detection using TBAG and DCTR features.
- Status: publisher-level/full-text source inspection for selected sources and updated partial charting; no complete extraction of all 19 records, no database export screening, and no final PRISMA count.


## Supplementary public discovery execution — 2026-12-18

A research-filtered public discovery search was executed for nine queries. The interface returned 56 ranked search-result items in total (overlapping and mixed-relevance results). This is not a database-record count and must not be used as a PRISMA identification count. Exact query strings, per-query displayed hit counts, limitations, and publisher/proceedings verification are recorded in `search/academic-discovery-execution-2026-12-18.md`.

**Important:** Scopus, Web of Science, ScienceDirect, and systematic query runs in IEEE Xplore/ACM DL were not executed. Publisher pages were used to verify selected records, not to claim database searches. No RIS/BibTeX/CSV export from a bibliographic database was available; export-level deduplication remains unperformed.
