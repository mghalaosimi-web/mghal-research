# Source note: forged text and Arabic OCR resources

## A. Forged text detection in video, scene, and document images

### Bibliographic identity
- Authors: Lokesh Nandanwar, Palaiahnakote Shivakumara, Prabir Mondal, Karpuravalli Srinivas Raghunandan, Umapada Pal, Tong Lu, and Daniel Lopresti.
- Title: “Forged text detection in video, scene, and document images.”
- Venue: *IET Image Processing*, volume 14, issue 17, pages 4744–4755 (2020).
- DOI: https://doi.org/10.1049/iet-ipr.2020.0590
- Publisher record: https://ietresearch.onlinelibrary.wiley.com/doi/10.1049/iet-ipr.2020.0590

### Reported receipt evidence
The paper uses the ICPR 2018 Fraud Document Contest data for receipt-text experiments. It describes 300 original and 302 altered samples. The text forgery task includes character-level changes, including altered numerals in receipt price strings. The method uses Fourier-spectrum-derived features to distinguish forged text patterns.

### Applicability and limitations
This source is relevant to localized textual tampering and short numeric strings, but the receipt samples are segmented text regions rather than complete wallet screenshots. The paper does not establish Arabic OCR robustness, messaging-app recompression resilience, or transaction authenticity. Its metrics should not be transferred to the target domain.

## B. Arabic Documents OCR Dataset

### Dataset identity
- Provider: Humans in the Loop.
- Resource: “Arabic Documents OCR Dataset.”
- Provider page: https://humansintheloop.org/resources/datasets/arabic-documents-ocr-dataset/
- Reported size: 10,000 images across 12 categories, including receipts and invoices.
- Annotation: page-outline polygons, text-line bounding boxes, and Arabic title transcriptions.
- License: CC0 1.0, as stated by the provider.

### Applicability and limitations
This is a general Arabic document OCR resource, not a receipt-forgery benchmark. The provider page does not separately report the number of receipt images. It does not describe wallet screenshots, manipulation labels, or transaction-ground-truth records. Before dataset reuse, inspect the actual download package, verify the license metadata and image provenance, and record the exact receipt subset size rather than assuming all 10,000 images are receipts.

## Screening status
Both records are discovery-stage resources. No formal eligibility decision or PRISMA inclusion count has been recorded.
