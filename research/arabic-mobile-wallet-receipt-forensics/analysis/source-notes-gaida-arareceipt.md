# Source note: GAIDA and AraReceipt (2026)

## Bibliographic identity
- Authors: Islam Mesabah, Ali Elhosary, Priyabanta Sandulu, Darko Obradovic, and Sebastian J. Vollmer.
- Title: “GAIDA: Generative AI for Human-in-the-Loop Document Annotation.”
- Record: arXiv:2610.26362, version 1 submitted 19 October 2026.
- DOI: https://doi.org/10.48550/arXiv.2610.26362
- Primary record: https://arxiv.org/abs/2610.26362
- Publication status in the inspected record: arXiv preprint; do not describe it as a peer-reviewed journal article.

## Reported contribution relevant to this review
The paper describes GAIDA as a modular annotation workflow combining OCR-generated regions/transcriptions, LLM-based semantic pre-annotations, and human review/correction. It reports the creation and release of AraReceipt, a manually annotated dataset of 100 Arabic retail-receipt images with 25 key-information classes.

## Applicability classification
- Domain: Arabic retail-receipt understanding and document annotation.
- Relation to Arabic OCR: Directly relevant to Arabic receipt field/region annotation.
- Relation to mobile-wallet screenshots: Adjacent only; retail receipts are not mobile-wallet transaction screenshots.
- Relation to image manipulation detection: No manipulation/authenticity labels are reported for AraReceipt in the inspected abstract.
- Relation to transaction verification: No authoritative wallet-provider transaction ground truth is established by this dataset.
- Potential methodological use: informs a human-in-the-loop annotation workflow and candidate field taxonomy for future receipt datasets.

## Limitations that must accompany any use
1. The Arabic AraReceipt collection contains 100 images and is described as manually annotated.
2. The paper reports that one annotator performed the Arabic annotation without independent review; no inter-annotator agreement can therefore be inferred.
3. The dataset is not a benchmark for forged-versus-authentic wallet receipts.
4. Annotation workflow efficiency results on FUNSD and WildReceipt should not be transferred as performance claims for Arabic wallet screenshot forensics.
5. The record is a preprint and must be labeled accordingly unless a later peer-reviewed version is verified.

## Screening status
Discovery-stage source note only. No formal title/abstract or full-text eligibility decision has been entered. Do not count this source as an included study or use it in PRISMA flow totals until the planned search and screening process is executed.

## Source verification
Metadata and abstract checked against the arXiv record on 18 December 2026. Related dataset description checked against the paper's reported AraReceipt details. This note records source interpretation, not independent replication of the paper's experiments.
