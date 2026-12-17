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
