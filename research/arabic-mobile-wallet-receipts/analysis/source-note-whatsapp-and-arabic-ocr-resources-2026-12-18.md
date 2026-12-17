# WhatsApp Screenshot Forensics and Arabic OCR Resource Notes — 18 December 2026

This note records a supplementary pass for recent WhatsApp screenshot-forensics literature and Arabic OCR resources. Dataset cards and personal technical benchmarks are resources, not independent peer-reviewed studies.

## REC-037 — Digital Image Forensics for Authenticating WhatsApp Screenshots Using Metadata and Error-Level Analysis

**Citation as listed:** Margareth Simanjuntak, “Digital Image Forensics for Authenticating WhatsApp Screenshots Using Metadata and Error-Level Analysis,” *Journal of Applied Science and Technology in Engineering*, vol. 1, no. 1, pp. 21–30, February 2026. Article page: https://jurnal.aretelitera.com/jaste/article/view/44 ; PDF: https://jurnal.aretelitera.com/jaste/article/view/44/10.

### Full-text inspection
- The full PDF was retrieved and inspected. It describes itself as a **technical review** and proposes a layered workflow: preserve acquisition context and original file, hash, metadata analysis, ELA, clone/noise analysis, compression analysis, OCR, interface consistency, and comparison with native WhatsApp artifacts where lawful and available.
- It explicitly cautions that metadata may be absent after screenshot capture or platform transfer, and that ELA is sensitive to recompression and must not be treated as definitive proof.
- It proposes confidence-based reporting separating observations, analytical indications, and conclusions.
- It recommends future validation using controlled genuine/manipulated screenshot datasets, sensitivity/specificity by manipulation type, and robustness across devices, OSes, themes, resolutions, and compression levels.

### Evidence quality / publication metadata concerns
- No original dataset, experiment, sample size, measured sensitivity/specificity, benchmark, or empirical performance results are presented in the inspected paper.
- The paper proposes a workflow and validation plan; it does not demonstrate a validated WhatsApp screenshot detector.
- The PDF contains unfilled production metadata: P-ISSN/E-ISSN shown as “XXXX-XXXX”; received/revised/accepted/published dates shown as “DD Month 2026”.
- The article PDF header names the journal “Journal of Applied Science and Technology in Engineering”, while the issue landing page describes “Journal of Applied Science and Technology (JASTE)”. No DOI was identified in the article page/PDF.
- The page identifies Vol. 1, No. 1, February 2026, but independent indexing/peer-review status was not established in this retrieval pass. Do not label it definitively peer-reviewed until verified.

**Screening:** Retain as **contextual technical-review evidence**, with low empirical weight and bibliographic/venue verification pending. It is relevant to WhatsApp screenshot workflows but does not test payment receipts, Arabic, or actual message-forwarding pathways.

## REC-038 — Arabic OCR in the UAE: 14 engines on UAE laws and real scans (technical benchmark)

**Author/source:** Antonin Ribeaud, “Arabic OCR in the UAE: 14 engines, Gemini first on scans,” technical report updated 30 November 2026; repository https://github.com/Antonhansel/arabic-ocr-bench ; report https://arelion.dev/arabic-ocr/.

### Dataset and evaluation
- 152 page images overall: 32 rendered UAE law pages (two laws at two resolutions), 24 synthetic typeset/degraded pages, and 96 real scans/photos.
- The real subset includes 49 NOD scans and 47 selected Misraj-DocOCR pages (37 scans, 10 photos); the main six-engine comparison uses 44 pages that all engines completed, including all 10 photos.
- Results on the 44-page common set: Surya CER 3.9%, Apple Live Text 5.0%, Apple Vision 8.1%, EasyOCR 18.7%, Tesseract 19.7%, PaddleOCR 33.5%. Paid AI models were tested on a separate 10-page real subset, so their scores must not be directly compared with the 44-page common set.
- The report separately evaluates Arabic reading order, number recall, normalization choices, failures, and speed. It reports a single Apple M5 Pro hardware setup.
- The repository provides code, page manifests, and summary scores, but not the page images, PDFs, transcriptions, raw OCR outputs, or engine logs; data are downloaded from upstream publishers.

### Limitations and transferability
- The author explicitly states the benchmark does **not** measure invoices, forms, handwriting, ID cards, tables, or key-value extraction.
- No receipts or payment screenshots are included in the described test corpus.
- It is a reproducibility-oriented technical benchmark, not a peer-reviewed journal/conference paper.
- It is useful for Arabic OCR evaluation design (CER/WER, reading order, number recall, normalization), but not evidence of OCR accuracy on Arabic receipts or mobile-wallet interfaces.

**Screening:** Retain as **contextual technical benchmark/resource**, not an independent peer-reviewed study.

## REC-039 — Egyptian Receipts OCR Dataset (synthetic Hugging Face resource)

**Resource:** https://huggingface.co/datasets/masterofaudio2077/egyptian-receipts-ocr

### Card observations
- Hugging Face viewer currently displays **8.5k rows** in a single train split. The descriptive text says “about 50,000 synthetic Egyptian receipt images”; this discrepancy is unresolved and the 50,000 figure must not be treated as the currently visible row count.
- The card explicitly labels the data synthetic. The visible records show rendered Egyptian Arabic/English receipts with exact text, line/word polygons, field structures, line items, receipt fields, and style metadata. Example metadata includes JPEG quality, scale, angle, and layout mode.
- Viewer fields include annotation_source=synthetic_exact and a verified field whose visible class is false; this should not be described as human-verified real-world data.
- The dataset covers synthetic retail receipt/invoice-like categories and governorates; its description includes bank slips and Fawry-style payment examples, but these are generated/fictitious, not real wallet app screenshots or actual transaction records.
- The card's license field was not populated in the inspected page; obtain explicit licence confirmation before reuse or redistribution.

**Screening:** Dataset artifact only, not an independent study. Retain as a possible Arabic receipt OCR resource with synthetic-only, count, and licence caveats.

## REC-040 — Alhazen-OCR dataset (Arabic-first OCR resource)

**Resource:** https://huggingface.co/datasets/context212/context212-alhazen-ocr ; project code: https://github.com/context212/atlas-ocr.

- Dataset card reports 52,726 training rows and 1,000 evaluation rows.
- Sources: 45,000 synthetic Arabic document scans (CC BY 4.0), 4,014 Arabic/English/French synthetic invoices (CC BY 4.0), 4,672 handwritten Arabic samples (MIT), and 40 historical handwritten pages (Apache-2.0).
- It is a mixed Arabic OCR resource, not a receipt-forgery dataset. Invoice samples are synthetic; no wallet screenshot or manipulation labels are identified.
- The dataset card lists source-level licences; do not infer that all source assets have a single blanket licence beyond what the dataset maintainer explicitly states.

**Screening:** Dataset artifact only, not an independent study. Retain as component/contextual Arabic OCR resource.

## Unverified vendor listing — do not include as a study

A Centific marketplace listing titled “Arabic Receipt OCR Image Dataset” advertises smartphone/digital-camera receipt images, but the inspected public listing did not disclose sample count, licence, annotation details, or a reproducible benchmark. Treat as an unverified commercial resource lead only; do not cite as an available dataset or include in study counts until access terms and provenance are confirmed.

## Cross-resource synthesis

- Arabic OCR resources exist, including real receipt collections (AraReceipt/ReceiptSense) and synthetic receipt data (Egyptian Receipts OCR), but they do not provide forensic manipulation masks or mobile-wallet screenshot ground truth.
- Arabic OCR benchmark scores on laws and printed-page scans cannot be generalized to receipts, payment screenshots, mixed RTL/LTR interfaces, or wallet-specific numerals without target-domain testing.
- WhatsApp screenshot workflow literature recommends layered preservation and corroboration but, in REC-037, offers no experimental validation.
- No resource inspected in this pass establishes transaction authenticity; provider-side records remain the independent transaction evidence layer.
