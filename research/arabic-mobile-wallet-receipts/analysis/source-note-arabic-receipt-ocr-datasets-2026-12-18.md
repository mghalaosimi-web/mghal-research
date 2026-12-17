# Full-Text Audit: Arabic Receipt OCR and KITAB-Bench — 18 December 2026

This note records full-text charting of REC-005 (ReceiptSense/CORU) and REC-011 (KITAB-Bench). Both are component evidence for Arabic OCR/document understanding; neither is a receipt-forgery or payment-authentication study.

## REC-005 — ReceiptSense / CORU

**Citation:** Abdelrahman Abdallah, Mohamed Mounis, Mahmoud Abdalla, Mahmoud SalahEldin Kasem, Mohamed Mahmoud, Ibrahim Abdelhalim, Mohamed Elkasaby, Yasser ElBendary, and Adam Jatowt, “ReceiptSense: Beyond Traditional OCR -- A Dataset for Receipt Understanding,” arXiv:2406.04493v2, revised 10 September 2025, DOI 10.48550/arXiv.2406.04493.

- **Primary full text:** https://arxiv.org/html/2406.04493v2
- **PDF:** https://arxiv.org/pdf/2406.04493
- **Dataset repository:** https://github.com/Update-For-Integrated-Business-AI/CORU
- **Hugging Face:** https://huggingface.co/datasets/abdoelsayed/CORU

### Dataset and provenance

The paper describes four task components:
- Key-information detection: 20,000 receipt records (12,600 train / 3,700 validation / 3,700 test).
- OCR: 30,000 annotated images (21,000 train / 4,500 validation / 4,500 test).
- Item information extraction: 10,000 item annotations (7,000 train / 1,500 validation / 1,500 test).
- Receipt QA: 1,265 receipt images with 40 manually authored question-answer pairs per image (50,600 pairs).

These component totals are task-specific and should not be added together as if they were unique receipt photographs. The paper reports a language distribution of 53.6% Arabic, 26.2% English, and 20.3% mixed language (rounding totals 100.1%). It states that more than 100,000 source receipts were collected through the DISCO application with explicit user consent, followed by a four-step PII redaction process. The public release contains selected annotated task subsets.

### Reported baseline results

- OCR: Tesseract 15.56% CER / 30.78% WER; attention-gated CNN-BiGRU 14.85% / 27.22%; the authors' specialized OCR model 7.83% / 27.24%; Azura OCR 6.39% / 25.97%.
- Receipt QA: GPT-4o 37.7% precision, 36.4% recall, 35.0% exact match, and 29.1% contains; Llama 3.2 (11B) is next in the reported table at 32.6%, 31.3%, 31.6%, and 25.9%.
- Object detection: YOLOv7 reports 76.0% precision, 85.6% recall, 79.2% mAP50, and 43.7% mAP50–95.

These are author-reported baselines on retail receipt tasks. They are not manipulation-detection metrics or payment verification results.

### Bibliographic and release caveats

The arXiv record identifies v2 as revised 10 September 2025 and provides the arXiv DOI. The PDF front matter still contains unfilled ACM conference/DOI/ISBN template placeholders. The project README states that the paper was accepted and published, but the reviewed materials do not identify a canonical publisher proceedings record or completed ACM DOI. Accordingly, cite the accessible arXiv v2 record and do not label the item a peer-reviewed ACM publication unless a canonical version of record is independently identified.

The arXiv page displays a CC BY 4.0 license for the paper, while the Hugging Face dataset page does not display a dataset license field. Do not infer that the dataset itself is licensed CC BY 4.0 solely from the paper license. The Hugging Face dataset viewer currently reports a split-format mismatch, although the repository lists direct split downloads.

### Limitations and decision

ReceiptSense is an Arabic-English retail receipt OCR/understanding resource, not a mobile-wallet screenshot dataset. It provides OCR, key-value extraction, item annotations, and receipt QA, but no manipulated-versus-authentic labels, no forgery masks, no messaging-app recompression protocol, and no authoritative transaction-side verification. Explicit user consent and PII redaction are described by the authors, but this does not turn receipt content into verified payment settlement evidence.

**Decision:** Include — Component evidence for Arabic receipt OCR and semantic extraction. Do not use it as evidence of forgery detection or transaction authenticity.

## REC-011 — KITAB-Bench

**Canonical citation:** Ahmed Heakl, Muhammad Abdullah Sohail, Mukul Ranjan, Rania Elbadry, Ghazi Shazan Ahmad, Mohamed El-Geish, Omar Maher, Zhiqiang Shen, Fahad Shahbaz Khan, and Salman Khan, “KITAB-Bench: A Comprehensive Multi-Domain Benchmark for Arabic OCR and Document Understanding,” *Findings of the Association for Computational Linguistics: ACL 2025*, pp. 22006–22024, DOI 10.18653/v1/2025.findings-acl.1135.

- **Official publisher page:** https://aclanthology.org/2025.findings-acl.1135/
- **Full PDF:** https://aclanthology.org/2025.findings-acl.1135.pdf
- **Project and data:** https://mbzuai-oryx.github.io/KITAB-Bench/
- **Dataset collection:** https://huggingface.co/collections/ahmedheakl/kitab-bench-677dd5d88d5db344d5595b78

### Dataset and task composition

KITAB-Bench contains 8,809 samples across nine domains and 36 subdomains, including 21 chart types. The paper's task-level distribution is:
- PDF-to-Markdown: 33
- Layout detection: 2,100
- Line detection: 378
- Line recognition: 378
- Table recognition: 456
- Image-to-text: 3,760
- Charts-to-DataFrame: 576
- Diagram-to-JSON: 226
- VQA: 902

The 3,760 image-to-text examples draw on historical, handwritten, and scene-text sources. The 2,100 layout samples include BCE-Arabic and DocLayNet; the authors describe 400 DocLayNet samples spanning financial, academic, legal, and patent documents. The chart, diagram, table, and VQA subsets include LLM-assisted synthetic content created through a five-phase pipeline with human validation and Arabic-speaker review. The benchmark therefore is not 8,809 receipt images and does not report a receipt-specific count.

### Methods and results

The paper compares closed- and open-source vision-language models with traditional OCR and document tools. It reports that modern VLMs reduce CER by an average of 60% relative to traditional OCR approaches, while the best PDF-to-Markdown model (Gemini-2.0-Flash) achieves 65% accuracy. The authors highlight errors involving complex fonts, Arabic numerals, elongation, and table structure.

### Author metadata discrepancy

The official ACL Anthology record lists the full author names used in the bibliography: Muhammad Abdullah Sohail, Rania Elbadry, Ghazi Shazan Ahmad, and Fahad Shahbaz Khan. The PDF title page prints shortened/different forms (“Abdullah Sohail,” “Rania Hossam,” “Ghazi Ahmad,” and “Fahad Khan”). The canonical publisher metadata is retained for the formal citation; the title-page variants are documented rather than silently treated as identical spellings.

### Limitations and decision

KITAB-Bench is an Arabic OCR and document-understanding benchmark. It does not provide forgery labels, wallet screenshots, messaging-app recompression tests, or transaction truth. Some subsets are synthetic and should be distinguished from collected document images.

**Decision:** Include — Component evidence for Arabic OCR/document understanding. No direct mobile-wallet forgery claim.
