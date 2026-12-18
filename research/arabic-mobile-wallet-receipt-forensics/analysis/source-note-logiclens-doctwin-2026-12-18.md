# Full-Text Audit: LogicLens and DocTwin — 18 December 2026

This note records two open-access preprints relevant to text-centric and generative document forgery. Both are close evidence; neither validates Arabic mobile-wallet screenshots or payment settlement.

## REC-020 — LogicLens: Visual-Logical Co-Reasoning for Text-Centric Forgery Analysis

**Citation:** Fanwei Zeng, Changtao Miao, Jing Huang, Zhiya Tan, Shutao Gong, Xiaoming Yu, Yang Wang, Huazhe Tan, Weibin Yao, and Jianshu Li, “LogicLens: Visual-Logical Co-Reasoning for Text-Centric Forgery Analysis,” arXiv:2512.21482v1, submitted 25 December 2025, DOI 10.48550/arXiv.2512.21482.

- **Primary full text:** https://arxiv.org/pdf/2512.21482v1
- **arXiv record:** https://arxiv.org/abs/2512.21482

### Method and datasets

LogicLens is a 7B multimodal model trained to jointly detect, ground, and explain text-centric forgeries. It combines visual artifact cues with semantic/logical consistency checks using a Cross-Cues-aware Chain-of-Thought (CCT) process. The authors introduce the PR² multi-agent annotation pipeline (Perceiver, Reasoner, Reviewer), which iteratively generates structured annotations.

- **RealText:** 5,397 images with authenticity labels, pixel-level segmentation, OCR/text-line information, and explanation annotations; 905 images form a dense-text subset.
- **External receipt benchmark:** T-SROIE, 986 images, used as a dense-text receipt benchmark. The paper does not identify Arabic or mobile-wallet receipt coverage.
- **Other external benchmark:** T-IC13, 462 images, for out-of-domain scene-text evaluation.
- **Source construction:** RealText aggregates public benchmark samples, filters with GPT-4o and DINOv2, and generates/refines annotations with Gemini-2.5-Pro, Qwen3-Max, and an LLM reviewer. The paper says the dataset, model, and code will be made publicly available; the reviewed arXiv source does not provide a completed public dataset release.

### Reported results

On the T-SROIE evaluation table, LogicLens reports 98.8% detection accuracy and 99.4% detection F1, but grounding is much weaker: mIoU 9.1 and grounding mF1 11.0. Explanation CSS is 84.9 and BERTScore F1 77.0; the combined macro score is 62.5. This detection/localization gap is material: a high page-level classification score must not be presented as accurate localization.

On T-IC13, the paper reports a 79.8 macro score for LogicLens and claims improvements over a specialized framework and GPT-4o. The paper's abstract reports 41.4% and 23.4% relative gains, respectively.

### Critical appraisal

1. **Receipt relevance is external benchmark coverage:** T-SROIE has 986 images, but it is not Arabic and is not a wallet-interface dataset.
2. **Annotation dependence:** RealText annotations are generated and iteratively reviewed by an LLM multi-agent pipeline; the paper does not establish independent expert ground truth for every generated explanation/mask.
3. **Reproducibility:** The authors state that RealText, model, and code will be released; the reviewed source does not provide a completed public release.
4. **Metric divergence:** Very high T-SROIE detection F1 coexists with low grounding mF1 and mIoU, so detection and localization must be reported separately.
5. **No messaging transfer:** No controlled WhatsApp/Telegram recompression or Arabic-script evaluation is reported.
6. **No transaction truth:** The task concerns visual/text-centric forgery labels, not confirmation of payment settlement.

**Decision:** Include — Close evidence for text-centric forgery analysis with an external dense-text receipt benchmark. Not direct Arabic wallet evidence.

## REC-054 — DocTwin: A Paired, Factorized Dataset for Generative Document Forgery Detection

**Citation:** Qianqi Yan, Richard Y. Chen, Chi Zhang, Daniel Cociorva, and Xin Eric Wang, “DocTwin: A Paired, Factorized Dataset for Generative Document Forgery Detection,” arXiv:2612.17277v1, submitted 10 December 2026, DOI 10.48550/arXiv.2612.17277.

- **Primary full text:** https://arxiv.org/pdf/2612.17277
- **arXiv record:** https://arxiv.org/abs/2612.17277
- **Project page:** https://jackie-2000.github.io/doctwin.github.io/
- **Code:** https://github.com/UCSB-AI/DocTwin
- **Dataset:** https://huggingface.co/datasets/rippleripple/DocTwin

### Dataset construction

DocTwin contains 43,365 images, including 27,314 forgeries paired with genuine twins. The split counts are 32,015 training images, 3,726 validation images, and 7,624 test images. It uses six public corpora across four document families:
- Receipts: CORD, SROIE, and WildReceipt.
- Business documents: DocILE.
- Filled-in forms in seven languages: XFUND.
- Patent and datasheet pages: Ghega.

The paper does not identify an Arabic receipt corpus or a mobile-wallet subset. The three named receipt sources are CORD, SROIE, and WildReceipt; the multilingual forms are a separate document family.

Two image-editing generators (FLUX.2-klein and Qwen-Image-Edit) create three attack scopes:
- F1: regenerate the whole page.
- F2: splice one OCR field.
- F3: splice multiple semantically coupled fields, such as subtotal, tax, and total.

The paired-twin design scores each forgery against a matched genuine page, reducing shortcuts from source, size, or compression differences. The public project and dataset pages are available. DocILE source pixels are not redistributed because of their source terms; the repository provides plans/masks/labels and a regeneration route for authorized users.

### Evaluation and results

Twelve zero-shot models and two models trained on DocTwin are evaluated under a shared detection/localization protocol.
- Best zero-shot MLLM: Claude Opus 5, average detection AUC 0.769, with false-alarm rate 0.326 on genuine pages.
- Zero-shot vision detectors are near chance at page-level detection; the best listed vision detector, DAF, averages AUC 0.576.
- DocTwin-Det trained on the dataset reaches average AUC 0.873 and false-alarm rate 0.061.
- Fine-tuning Qwen3-VL-8B raises detection AUC from 0.520 to 0.661 and localization accuracy from 41.4% to 75.3%.
- Generator transfer remains difficult: DocTwin-Det drops to AUC 0.65 on held-out-generator one-field splices and 0.68 on coupled edits, despite strong regenerated-page results.
- Cross-dataset transfer: a DocTwin-trained detector reaches 0.67 AUC on a clean AIForge-Doc outside subset; an equally sized AIForge-Doc-trained detector is near chance (0.55 AUC) on DocTwin-Bench.

### Critical limitations

1. The masks are line rectangles, not pixel-tight character outlines.
2. The authors state that there is no control in which a field is regenerated with its original value; therefore the task can detect “tampered or synthetic pixels,” not tampering alone in every case.
3. Only two generators are used; training uses one generator, and the trained model families/architectures are limited.
4. Training and test corpora overlap at the corpus level (different pages), except SROIE and Ghega.
5. Whole-page regeneration excludes small pages and therefore contains relatively few receipts.
6. The clean AIForge-Doc outside test contains only 309 paired forgeries, mostly SROIE receipts and mostly one generator.
7. Some large images are excluded where TruFor/ADCD-Net run out of memory.
8. No Arabic mobile-wallet UI or messaging-app recompression protocol is evaluated.

**Decision:** Include — Close evidence for modern generative document forgery and matched-pair evaluation. It is especially important for the review's methodological discussion of source shortcuts, paired negatives, and cross-generator transfer, but is not direct Arabic-wallet evidence.
