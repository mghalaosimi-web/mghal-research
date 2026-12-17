# Evidence Map and PRISMA Status — 2026-12-18

## Evidence map

| Evidence domain | Sources identified | What the evidence supports | What it does not establish |
|---|---|---|---|
| Screenshot text forgery | Yu et al. (2023), STFD/STFL-Net | Screenshot text localization; five manipulation families; real-device screenshots include mobile payment and online banking contexts | Arabic wallet-specific performance; messaging-transfer robustness; provider-confirmed transaction truth |
| Receipt image forgery | Martínez Tornés et al. (2023), Find it again! | Labeled receipt-forgery benchmark with modified-region annotations | Wallet UI screenshots; Arabic language coverage; messaging-app transfer effects |
| Receipt semantic fraud | Martínez Tornés et al. (2023), ontology-based receipt paper | Semantic representation using raw text, entities, and ontology relations for receipt fraud detection | Arabic wallet screenshots; direct provider-side verification |
| Arabic receipt OCR | CORU/ReceiptSense; GAIDA/AraReceipt; Arabic Documents OCR; KITAB-Bench | Arabic or Arabic-English document/receipt OCR and information extraction resources | Manipulation labels or proof of screenshot authenticity |
| Arabic OCR methods | Faizullah et al. (2023); Kasem et al. (ACM CSUR, DOI 10.1145/3768150) | Script-specific OCR challenges and methods | Receipt/wallet forgery detection as an evaluated task |
| Messaging transformation | Anwar et al. (2021); FIDD-6000 (2026) | Transfer-path-dependent image quality changes and social-media image-forensics concerns | Universal behavior across all apps, versions, devices, and file modes |
| General image forensics | Chen & Hsu (2011); Chen et al. (2017); Mareen et al. (2024); other reviews | Recompression, processing-chain, localization, and fusion methods | Guaranteed transfer to wallet screenshots without domain testing |
| Payment screenshot verification | Seetharaman & Bulusu (2024) disclosure | Proposed comparison of extracted screenshot fields against payment-platform information | Reproducible, peer-reviewed detector performance in the accessible record |

## Results narrative (evidence-map level)

The public discovery and source-verification work identifies a connected set of methods rather than a single validated end-to-end solution. The most direct screenshot-forgery evidence is STFD/STFL-Net, which studies text manipulation localization in real-device screenshots and explicitly lists mobile-payment and online-banking contexts. Its taxonomy includes copy-move, splicing, removal, insertion, and replacement. The separate receipt-forgery literature provides both image/region-labeled receipt data (Find it again!) and semantic receipt analysis through ontology-based entities and relations.

Arabic OCR resources provide a complementary layer: CORU/ReceiptSense, GAIDA/AraReceipt, Arabic Documents OCR, KITAB-Bench, and Arabic OCR surveys. These resources help characterize Arabic and mixed-script recognition, document layout, and key-field extraction. They do not, based on the inspected records, supply wallet-specific manipulation ground truth. Messaging research shows that image behavior depends on the transfer pathway: WhatsApp PNG gallery sending and document sending can differ, while social-media image benchmarks raise concerns about forensic robustness. Such findings cannot be generalized across all messaging applications or versions without controlled testing.

The defensible research gap is therefore not that screenshot forgery detection is absent. It is the lack of demonstrated integrated validation for Arabic mobile-wallet receipt screenshots across (1) screenshot text/image manipulation, (2) Arabic OCR and numeric-field normalization, (3) app/version-specific forwarding and recompression, (4) provider-specific semantic rules, and (5) independent transaction-state verification. A screenshot-only classifier cannot establish that a transfer actually occurred; authoritative provider-side records remain necessary for transaction truth.

## PRISMA-ScR flow status

A numerical PRISMA flow diagram is **not reportable yet**. The 66 items returned by nine public research-filtered discovery searches are ranked search-result items, not exported bibliographic records. They contain overlaps and irrelevant results, and no complete record-level export was supplied by the search interface. The count must not be inserted into the PRISMA identification box.

| PRISMA stage | Verified status | Count |
|---|---|---:|
| Records identified from Scopus | Not searched | Not reportable |
| Records identified from Web of Science | Not searched | Not reportable |
| Records identified from IEEE Xplore systematic query | Not searched; publisher record checks only | Not reportable |
| Records identified from ACM DL systematic query | Not searched; publisher record checks only | Not reportable |
| Records identified from other databases | Not searched systematically | Not reportable |
| Supplementary public discovery results | 66 ranked result items across nine queries; not bibliographic records | 66 interface hits only |
| Unique records after deduplication | No complete export to deduplicate | Not reportable |
| Title/abstract exclusions | Existing source-level triage only; no complete export screening | Not reportable |
| Full-text reports sought / not retrieved | Not fully tracked | Not reportable |
| Full-text exclusions with reasons | Not completed | Not reportable |
| Sources included in final scoping review | Not finalized | Not reportable |

## Readiness decision

**Research development status: substantive evidence map and partial charting.**

**Not ready to be described as a completed PRISMA-ScR review or submitted as a final scoping review.** The critical missing items are formal database searches and exports, export-level deduplication, complete title/abstract screening, full-text retrieval and eligibility decisions, complete data charting, and a numerical PRISMA flow reconciled against the record-level log.

The next gate is mechanical and auditable: obtain RIS/BibTeX/CSV exports from the accessible academic databases, preserve each original export, deduplicate by DOI/title/author-year with manual review, and complete one decision per record. Do not convert search-engine hit totals into PRISMA counts.
