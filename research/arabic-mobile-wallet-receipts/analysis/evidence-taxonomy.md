# Evidence Taxonomy and Synthesis Framework

Use these categories to chart the literature. A paper may map to more than one category; record the reason.

## A. Pixel-level and image-forensic evidence
Potential signals: local compression inconsistencies, resampling traces, copy-move patterns, splicing boundaries, noise inconsistencies, metadata anomalies, and editing artifacts. Record whether methods are applicable to screenshots and whether transformations may destroy or imitate the signals.

## B. Screenshot and interface context
Record screenshot acquisition, operating-system rendering, UI scaling, display capture, cropping, overlays, and app-specific layouts. Distinguish camera photographs of screens from native screenshots.

## C. Arabic OCR and document text recognition
Record script support, Arabic shaping, ligatures, diacritics handling, right-to-left reading order, mixed-script handling, Arabic-Indic and Western digits, currency symbols, and numeric normalization. Distinguish OCR character accuracy from field-level extraction accuracy.

## D. Messaging and image transformation
Record platform or transformation pipeline where known, image format, quality settings, resizing, recompression, metadata stripping, repeated forwarding, and whether original files were available. Do not generalize one platform's behavior to all messaging apps.

## E. Semantic and structural validation
Record validation of amounts, dates, currencies, transaction identifiers, field relationships, layout templates, and interface consistency. Distinguish rule-based validation from learned classification and document how legitimate variation is handled.

## F. Dataset and evaluation design
Record dataset provenance, licensing, sample construction, authentic/manipulated balance, manipulation realism, ground-truth reliability, split strategy, leakage controls, external validation, and evaluation metrics.

## G. Independent transaction verification
Record whether a study uses provider-side transaction records, APIs, signed receipts, or another authoritative source. A screenshot-only classifier cannot establish that funds were transferred or settled.

## Synthesis principles
- Separate demonstrated findings from author hypotheses.
- Do not equate high performance on a narrow dataset with real-world reliability.
- Identify domain shift between generic image-forensics datasets and Arabic wallet receipts.
- Discuss adversarial adaptation and false positives.
- Treat OCR confidence as an uncertainty signal, not an authenticity score.
- Report evidence gaps as gaps only after the search and screening process supports that conclusion.

## Preliminary dataset and benchmark inventory (discovery-stage; not screened)

| Resource | Primary task | Reported scale | Evidence role | Key transfer limitation |
|---|---|---:|---|---|
| CORU / ReceiptSense [10] | Arabic-English retail receipt OCR, detection, parsing, item extraction | 20,000 annotated receipts; 30,000 OCR images; 10,000 item annotations | Arabic receipt understanding | Retail receipts, not wallet screenshots; no forgery labels reported in the cited dataset description |
| AraReceipt / GAIDA [14] | Arabic receipt annotation and human-in-the-loop workflow | 100 Arabic retail receipts; 25 key-information classes | Small Arabic field-annotation resource | One annotator reported; not wallet screenshots; no authenticity/manipulation labels |
| Find it again! [16] | Receipt forgery detection and localization | 988 SROIE-derived receipts; 163 fraudulently modified | Closest identified receipt-forgery dataset | Scanned retail receipts, not Arabic wallet screenshots; no transaction-provider ground truth |
| ICPR 2018 Fraud Document Contest receipt subset [17] | Character-level forged text / price-string detection | 300 original + 302 altered text samples | Localized numeric/text manipulation | Segmented text regions; not whole-screen or wallet-specific |
| FORENSIQ [19] | Multimodal financial invoice forgery detection | 3,786 invoices; 1,972 synthetic counterfeits | Layered financial-document architecture | Invoice domain; synthetic forgeries; no Arabic wallet screenshots or provider transaction truth |
| Arabic Documents OCR Dataset [18] | Arabic document OCR and layout | 10,000 images across 12 categories | General Arabic OCR resource | Receipt subset count unspecified; no manipulation labels |
| FIDD-6000 [13] | Social-media image forgery detection/localization | 6,000 social-media images (per source) | Platform-transformation context | Not receipt-specific or Arabic-wallet-specific |

**Interpretation:** These resources cover different parts of the problem rather than one integrated benchmark. CORU/AraReceipt support Arabic receipt understanding; Find it again! and the ICPR receipt subset support receipt manipulation research; the Arabic Documents OCR Dataset supports broad Arabic OCR; FIDD-6000 supports social-media image-forensics context. None of the listed resources, as described in the inspected records, simultaneously supplies Arabic mobile-wallet screenshots, realistic messaging-app transformation histories, pixel/field manipulation ground truth, and authoritative transaction-state verification.

## Evidence-strength labels for charting
- **Direct target-domain evidence:** study data are Arabic mobile-wallet receipt screenshots and the evaluation addresses manipulation or verification in that domain.
- **Close adjacent evidence:** receipt images with manipulation labels, but different receipt type, language, or acquisition process.
- **Component evidence:** Arabic OCR, general image forensics, recompression, or document understanding without the complete target object.
- **Contextual evidence:** preservation standards, platform behavior, threat models, or workflow guidance.
- **Non-evidence for transaction truth:** image-only findings without authoritative provider-side transaction records.

Assign the label from the actual dataset and evaluation—not from the paper title or the authors' broad motivation.
