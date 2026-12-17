# Data Charting Worksheet

**Version:** 0.1 — fields defined; not yet populated as a completed extraction dataset.

| Field | Required extraction |
|---|---|
| Record ID | Stable internal ID and canonical citation |
| Bibliographic identity | Authors, year, title, venue, DOI/URL |
| Source type | Journal article, conference paper, preprint, technical report, dataset card, standard |
| Peer-review status | Verified / not peer reviewed / unknown |
| Review role | Direct / close adjacent / component / contextual / excluded |
| Research objective | Exact task addressed |
| Document domain | Wallet receipt / retail receipt / invoice / general document / screenshot / natural image |
| Acquisition pathway | Native screenshot / exported image / forwarded image / camera recapture / scan / unknown |
| Language and script | Arabic, English, mixed; digit systems; RTL handling |
| Dataset name and provenance | Origin, collector, source dataset, licensing, access date |
| Dataset size | Total samples and per-class counts; do not infer missing subsets |
| Authenticity labels | Definitions of authentic, forged, benignly edited, uncertain |
| Manipulation types | Copy-move, splicing, text replacement, resampling, recompression, generative edit, other |
| Annotation granularity | Image-level, region-level, field-level, character-level |
| Ground-truth provenance | Provider record, original source, expert annotator, crowd annotator, synthetic generation, unknown |
| Methods | Forensic features, model architecture, OCR, semantic rules, fusion |
| Preprocessing | Resize, crop, compression, normalization, OCR normalization |
| Messaging transformations | Platform, version, OS, file type, send mode, transfer history |
| Evaluation split | Random, source-level, template-level, provider-level, external |
| Metrics | Precision, recall, F1, AUC, accuracy, CER/WER, localization IoU, calibration |
| Reported results | Exact author-reported values with task/dataset context |
| Uncertainty | Confidence intervals, variance, repeated runs, calibration |
| Baselines | Compared methods and fairness of comparison |
| Limitations | Author-stated and reviewer-identified |
| Transaction verification | Provider-side record/API/signature present? What state is verified? |
| Evidence strength | Direct / close adjacent / component / contextual |
| Transferability judgment | What can and cannot be transferred to Arabic wallet screenshots |
| Charting notes | Full-text page/section supporting each extracted item |

## Pilot procedure

Pilot the worksheet on at least three contrasting sources: one Arabic OCR resource, one receipt-forgery dataset, and one image-forensics paper. Revise field definitions only after documenting the reason. A pilot is not equivalent to charting the full included set.

## Quality controls

- Every numerical value must be traceable to a source location.
- Distinguish author-reported metrics from independently reproduced metrics.
- Record missing information as “not reported” rather than estimating it.
- Preserve disagreements and adjudication notes.
- Never infer transaction truth from image-only labels.
