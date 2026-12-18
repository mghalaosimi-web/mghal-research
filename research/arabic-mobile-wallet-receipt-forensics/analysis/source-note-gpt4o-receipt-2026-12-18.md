# REC-053 Primary-Source Audit — GPT4o-Receipt (18 December 2026)

**Citation:** Yan Zhang, Simiao Ren, Ankit Raj, En Wei, Dennis Ng, Alex Shen, Jiayue Xu, Yuxin Zhang, and Evelyn Marotta, “GPT4o-Receipt: A Dataset and human study for AI-Generated Document Forensics,” arXiv:2603.11442v1 (2026).

- **Primary full text:** https://arxiv.org/pdf/2603.11442v1
- **arXiv record:** https://arxiv.org/abs/2603.11442
- **DOI:** 10.48550/arXiv.2603.11442
- **Publication status:** arXiv preprint; do not label peer-reviewed without a verified version of record.

## Study design and dataset

The paper introduces a benchmark of 1,235 receipt images:
- 935 AI-generated receipts, produced using a two-stage pipeline: GPT-4o generates structured textual receipt content, then GPT-Image-1 renders photorealistic receipt images.
- 300 authentic receipts drawn from two public collections: ExpressExpense and Receipt-or-Invoice (Roboflow Universe).
- 159 merchant categories across seven retail/service domains.
- AI-generated examples include paired text files, enabling comparison of rendered text with the intended receipt content.
- The task is detection of fully AI-synthesized receipts, not detection/localization of edits applied to a genuine screenshot.

## Evaluation

- Five zero-shot multimodal LLM evaluators: Claude Sonnet 4, Gemini 2.5 Flash, Grok 4, GPT-5 Nano, and LLaMA 4 Scout.
- A crowdsourced human study with 30 annotators. Each annotated approximately 100 images; all 1,235 images were covered.
- The paper reports binary detection F1 values of 0.975 (Claude Sonnet 4), 0.890 (Gemini 2.5 Flash), 0.870 (Grok 4), 0.690 (GPT-5 Nano), and 0.200 (LLaMA 4 Scout).
- Human detection F1 is reported as 0.852 at a visual-realism threshold of 3. This is inferred by thresholding visual ratings, not a direct human binary authenticity judgment; results vary with the threshold.
- The authors describe a visual–arithmetic asymmetry: humans show the largest average visual-realism gap between AI and authentic receipts, while some LLMs perform better at binary classification by checking arithmetic/factual consistency.

## Critical appraisal and cautions

1. **Single generation pipeline:** all 935 AI-generated receipts use GPT-4o for text and GPT-Image-1 for rendering. Generalization to other image generators, editing models, or wallet UI renderers is untested.
2. **Domain/language limitation:** the paper describes the dataset as primarily English-language North American and UK receipts. It does not evaluate Arabic script, Arabic-Indic numerals, mobile-wallet interfaces, or Yemen-specific receipts.
3. **Not screenshot forensics:** the task is distinguishing fully generated receipts from authentic public receipt photographs. It does not localize post-capture edits, compositing, or modifications to a genuine wallet screenshot.
4. **Source-domain confounding:** the 300 authentic examples come from two public datasets, while the 935 generated examples are produced by one pipeline. Dataset/source differences may contribute to classification cues independently of forgery.
5. **Human-study limitations:** annotators were recruited through crowdsourcing; demographic information was not systematically collected. The paper does not report a balanced expert population.
6. **Arithmetic ground truth:** the paper identifies arithmetic incoherence as a major signal, but its own Table III explicitly labels arithmetic/factual failure rates as model assessments, not independently verified ground-truth errors. The text also says assessments align with genuine errors. This tension must remain visible; do not treat LLM arithmetic judgments as independently validated labels.
7. **Model drift:** model results were obtained through an API in February 2026 and may change with model versions.
8. **No transaction truth:** neither the image benchmark nor arithmetic checking proves that a payment occurred, settled, or reached the claimed recipient. Provider-side transaction records remain the authoritative verification source.

## Screening decision

**Include — Close evidence (AI-generated receipt detection).** The paper directly studies AI-generated receipts and human/MLLM forensic assessment, but it is not a mobile-wallet screenshot or Arabic OCR study. It should be synthesized separately from pixel-level tampering/localization studies and not counted as direct evidence for Arabic wallet screenshots.

## Relation to other project records

REC-053 is a distinct preprint and dataset from AIForge-Doc (REC-004/REC-031/REC-032), despite overlapping authors and the same research group. AIForge-Doc studies inpainting-based document tampering; GPT4o-Receipt studies fully synthesized receipts and arithmetic/factual inconsistencies. Do not merge them as duplicates or treat their datasets as a single benchmark.
