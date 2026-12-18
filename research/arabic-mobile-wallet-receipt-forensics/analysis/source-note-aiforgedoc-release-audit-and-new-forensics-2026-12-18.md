# Critical Dataset-Release Audit and New Text-Forensics Evidence — 2026-12-18

**Purpose:** Correct earlier charting of AIForge-Doc using the current official dataset cards and record newly recovered 2026 text-forgery papers. This note distinguishes papers from dataset artifacts and author-reported metrics from independent results.

## 1. REC-004 — AIForge-Doc v1: the current released dataset is not the original paper's v1.0.0 split

### Primary sources and version identity
- Paper: Jiaqi Wu et al., “AIForge-Doc: A Benchmark for Detecting AI-Forged Tampering in Financial and Form Documents,” arXiv:2602.20569, v2 (2026).
- Current dataset release inspected: **AIForge-Doc v1.0.2**, Hugging Face `Scam-AI/AIForge-Doc-v1`, release notes dated 3 Dec 2026.
- Official dataset card: https://huggingface.co/datasets/Scam-AI/AIForge-Doc-v1
- Paper: https://arxiv.org/abs/2602.20569

### Corrected dataset composition
The paper describes 4,061 source/forgery specifications in its original construction. The current corrected v1.0.2 distribution contains **3,970 forged images** with one authentic counterpart per forgery:
- Training: 3,189 forged + 3,189 authentic.
- Testing: 781 forged + 781 authentic.
- Sources: WildReceipt 1,688; CORD v2 996; SROIE 870; XFUND 416.
- Languages span English, Indonesian, and seven XFUND languages (German, Italian, Spanish, French, Portuguese, Chinese, Japanese); **Arabic is not represented**.
- Manipulation: one annotated field per document is modified using Gemini 2.5 Flash Image (3,567) or Ideogram v2 Edit (403), with a rectangular pixel mask.
- Current licence: CC BY-NC-SA 4.0; non-commercial use only, with source-dataset licences applying independently.

### Critical v1.0.0 leakage correction
The v1.0.1 release removed 91 records and corrected the pairing/split design. The original v1.0.0 `authentic/` folder was an unpaired source-image pool that crossed train/test splits; **527 training forgeries had their untouched original in TestingSet/authentic/**, enabling a near-identical opposite-label leakage shortcut. The test pool also lacked SROIE pages, allowing a source-dataset shortcut. v1.0.1 pairs each forgery with its own authentic original in the same split. The current v1.0.2 retains that corrected data, fixes the inclusive bounding-box convention and two boxes, adds source hashes/grayscale metadata, and corrects the licence.
- **Consequence:** The original paper's baseline numbers (e.g., TruFor AUC 0.751) were computed on v1.0.0's unpaired authentic pool and are **not directly comparable** to evaluations on v1.0.1/v1.0.2. Do not present those values as validated results on the current corrected release.
- 76 of the 91 removed entries were SROIE; report source-stratified results.
- 598/3,970 authentic pages are pure grayscale and none of their forged counterparts are. A trivial grayscale/non-grayscale rule scores 57.5% balanced accuracy overall and 81.0% on SROIE. This is a substantial colour confound. Any new detector evaluation should include grayscale-converted and source-stratified ablations.
- 21 groups (44 files) contain identical authentic pages within splits; no group crosses the corrected train/test split. The card also lists 2,607 perceptually similar pairs as unreviewed candidates, not confirmed duplicates.
- Masks cover the pasted rectangle, not only changed pixels; median 94.4% of mask pixels differ from the original. A changed-pixel mask and an edit-region mask are different targets.

### Review classification
REC-004 is **close/adjacent financial-document evidence**, not direct Arabic-wallet evidence. The paper is an arXiv preprint. Its original-paper baseline results must be reported with the v1.0.0 leakage caveat. The current v1.0.2 dataset card is a separate versioned dataset artifact, not an independent study.

## 2. REC-031 — AIForge-Doc v2 / GPT-Image-2 follow-up

### Citation and design
Jiaqi Wu, Yuchen Zhou, Dennis Tsang Ng, Xingyu Shen, Kidus Zewde, Ankit Raj, Tommy Duong, and Simiao Ren, “When the Forger Is the Judge: GPT-Image-2 Cannot Recognize Its Own Faked Documents,” arXiv:2604.25213 (2026). Full arXiv HTML and current Hugging Face dataset card v2.0.2 inspected.
- Paper: https://arxiv.org/abs/2604.25213
- Dataset card: https://huggingface.co/datasets/Scam-AI/AIForge-Doc-v2

### Dataset composition and language coverage
- 3,066 GPT-Image-2 forgeries, each paired with its authentic counterpart and pixel mask; 2,648 receipts and 418 forms.
- Sources: WildReceipt 1,336 English receipts; CORD v2 983 Indonesian receipts; SROIE 329 English receipts; XFUND 418 forms in German, Italian, Spanish, French, Portuguese, Chinese, and Japanese.
- No Arabic or mobile-wallet screenshot source is identified.
- The v2 card states a 4,062-spec catalogue; this differs by one from the v1 paper's source-count sum of 4,061 (see above). Of the 4,062 v2 catalogue entries, 3,066 passed endpoint geometric constraints (75.5%). Acceptance varied markedly by source: CORD 98.3%, WildReceipt 78.8%, SROIE 34.8%, XFUND 99.5%. This creates a shape/source-selection concern, especially for long receipts.
- Dataset card v2.0.2 states 2,453 training and 613 testing forged images. The accompanying paper/card baseline evaluation is **zero-shot over the full paired set** (3,066 forged + 3,066 authentic across TrainingSet + TestingSet), not a detector trained on the 2,453/613 split. The split is provided for future fine-tuning. Do not describe the full-set zero-shot baseline as a held-out 613-image test-only evaluation.
- Current dataset licence is CC BY-NC-SA 4.0. v2.0.2 corrects an earlier conflicting `dataset_info.json` licence field and metadata/box issues; older zip metadata must not override the current card.

### Reported results and interpretation
- Human pairwise comparison: 120 non-expert website visitors contributed 365 pair-votes; accuracy/AUC 0.501, 95% CI [0.450, 0.553].
- TruFor: image-level AUC 0.599, 95% CI [0.592, 0.606]; TPR 0.594 and TNR 0.593 at threshold 0.5.
- DocTamper: AUC 0.585, 95% CI [0.571, 0.600].
- GPT-Image-2 self-judge: reported “AUC” 0.532, 95% CI [0.525, 0.537]. **This is a binary-output balanced-accuracy statistic, not a continuous-score ROC-AUC directly comparable with TruFor/DocTamper.** The paper explains this in Appendix D.
- Per-source AUC: TruFor—CORD 0.498, WildReceipt 0.791, SROIE 0.513, XFUND 0.500; DocTamper—0.524, 0.654, 0.710, 0.500; self-judge—0.562, 0.510, 0.512, 0.538.
- Same-domain traditional-tampering calibration: TruFor 0.962 on 50 cross-camera splicing pairs; DocTamper 0.852 on 100 cross-document OCR-token splicing pairs with two-pass JPEG. These are small, author-constructed calibration sets.
- The paper's self-judge prompt-sensitivity subset has 50 forged/50 authentic pairs per prompt; no prompt AUC exceeds 0.59. Chain-of-thought prompt AUC is 0.453; forensic role-play 0.586 with a 20.8% false-positive rate on authentic inputs.

### Dataset-card audit findings
- **Cross-generation overlap:** 479 of the 613 v2 test forgeries use a source page from the v1 training split. A naive v1-train/v2-test experiment would not measure unseen-document generalization. The card provides `cross_generation_split.csv`: 2,411 training, 602 testing, 53 excluded; use this for cross-generator evaluation.
- Six v2 test rows share a source page with the v2 training split; the card marks them with `duplicate_of_training_page` and advises excluding them when training/testing within v2.
- A grayscale shortcut remains: 150 source pages are pure grayscale and none of their forged versions are; the trivial grayscale rule scores 52.4% overall and 65.3% on SROIE. Report grayscale-converted results.
- Masks mark the edited rectangle, not necessarily every changed pixel.
- The 120 human inspectors were recruited through a public website; the study is a non-expert convenience sample, not a representative population sample. Human result should be interpreted as a limited pairwise perceptual study.
- The paper's empirical claim is specific to GPT-Image-2 outputs and its tested API/pipeline; it does not establish performance for all generators, Arabic receipts, or wallet screenshots.

### Eligibility / synthesis
REC-031 is **close/adjacent evidence** for AI-inpainted financial receipt/form manipulation. It is a measurement study and dataset contribution, not a new detector. Count it as a distinct paper from REC-004, but link both to the same AIForge-Doc research family and do not count the dataset card as another study.

## 3. REC-033 — EviForensics (arXiv:2612.26038)

Abhineet Kumar Pandey and Ming-Ching Chang, “EviForensics: Do Forensic Reasoners Check the Image? Evidence-Grounded Detection, Localization, and Explanation,” arXiv:2612.26038 (first indexed 16 Dec 2026).
- Full text: https://arxiv.org/html/2612.26038
- Study design: detector-plus-VLM reasoner and paired counterfactual protocol using 845 base images and 7,367 variants; interventions change scores, spatial evidence, or textual advice while holding image/label fixed.
- Main methodological result: contradicting only the printed score reduced one reasoner's accuracy from 89.3% to 12.7%; graying out the image reduced it by only 0.1 point in that baseline condition. Conflict supervision raised accuracy under fully swapped evidence from 10.7% to 82.2% (held-out CASIA v1: 20.5% to 75.6%).
- Localizer: 31.7M trained parameters; 0.14 s/image; authors report mean image AUC 0.861 vs at most 0.750 for five released detectors and pixel F1 0.512 vs at most 0.484 across their evaluated sets.
- A companion scene-text model reports OSTF image AUC 0.966 vs 0.709 for its comparator.
- **Important source-audit limitation:** the paper states that all text sets except FindIt and TextSleuth are in its training data and not in the baselines' training data; only those two are fair transfer comparisons. CAT-Net v2 matches or beats the localizer on FindIt and TextSleuth; RealTextManipulation remains poorly localized by every method. The authors report their own source-overlap audit.
- Relevance: component evidence for evidence-grounded forensic reasoning and text-localization; not an Arabic-wallet or messaging-app study. arXiv preprint; independent replication not identified.

## 4. REC-034 — Open-Set Visual Text Forensics via Sparse-Constraint Rectified Flow

Jiangling Zhang, Shuxuan Gao, Zeyu Chen, Yichao Liu, and Yu Zhou, “Open-Set Visual Text Forensics via Sparse-Constraint Rectified Flow,” in *Proceedings of the 34th ACM International Conference on Multimedia (MM ’26)*, 2026, DOI 10.1145/3767308.3836003; arXiv:2608.02258.
- Full text: https://arxiv.org/html/2608.02258
- Training uses authentic scene-text corpora (LSVT, ReCTS, ICDAR 2013/2015/2017, TextOCR, ArT) and RVL-CDIP document images.
- Evaluation benchmarks: DocTamper, Tampered-IC13, and OSTF; no wallet-specific, Arabic, or messaging-app benchmark is reported.
- Method: Sparse-Constraint Rectified Flow and pixel-space Forensic-DiT; RGB, SRM residual, and DCT-frequency features; self-supervised artifact injection; local restoration-cost map.
- Zero-shot (self-supervised on authentic corpora, no benchmark-specific supervised fine-tuning) mean F1/IoU/AUC: 0.904/0.809/0.888 across three benchmarks. Full-shot mean: 0.925/0.869/0.933. The zero-shot scores are benchmark results, not target-domain validation.
- Stress test: local harmonization produced by the model degrades existing detectors; it is an auxiliary vulnerability experiment, not a messaging-app transformation study.
- Relevance: strong component evidence for open-set text/document manipulation localization. Report as ACM MM 2026 peer-reviewed conference paper; no Arabic wallet validation.

## 5. REC-035 — SEED: Simple ViT and Evolving Harness for Explainable Text Forgery Detection

Kahim Wong, Kemou Li, Yiming Chen, Haiwei Wu, and Jiantao Zhou, “SEED: Simple ViT and Evolving Harness for Explainable Text Forgery Detection,” in *Proceedings of the 34th ACM International Conference on Multimedia (MM ’26)*, 2026, DOI 10.1145/3767308.3837701; arXiv:2606.21138v2.
- Full text: https://arxiv.org/html/2606.21138
- Challenge/system paper; ranked third in the GenText-Forensics Challenge, not a standalone wallet detector study.
- Training: RealText-V2 contributes 6,000 authentic and 7,500 forged samples; an additional 25,028 synthetic forgeries span copy-move (5,009), coverage (5,002), inpainting (5,004), insertion (5,004), and splicing (5,009).
- Detector: DINOv3 ViT-L/16 with LoRA, jointly outputs image-level classification and pixel-level localization; MLLM Meta-Harness generates structured forensic reports.
- The authors explicitly report that detector over-capacity can overfit training patterns and that lower LoRA rank, fewer steps, and smaller batches improved cross-domain generalization.
- Relevance: component evidence for text-centric document forgery and explainable reporting. The challenge data and source domains are not established as Arabic mobile-wallet screenshots; no messaging-app robustness experiment is reported.

## 6. Cross-study implications and evidence boundaries

1. The strongest gap is not “no receipt forgery research” or “no screenshot-forgery research.” Those areas have relevant work. The gap is the **intersection**: Arabic mobile-wallet receipt screenshots, wallet-specific and AI-generated edits, controlled messaging-app pathways, and independent transaction ground truth.
2. The AIForge v1.0.0 published baseline metrics must not be treated as performance on the corrected v1.0.2 release. The original v1 data split leaked paired authentic pages; corrected release data require fresh evaluation.
3. AIForge v2's headline detector numbers are zero-shot over the full paired dataset (training + testing partitions), not a conventional held-out test-only evaluation. Cross-generation transfer requires the provided source-aware split and grayscale/source-stratified checks.
4. AUC, pixel F1, IoU, and balanced accuracy answer different questions. Do not compare the self-judge's binary balanced-accuracy statistic with continuous-score ROC-AUC as if they were identical.
5. No reviewed source establishes that an image or OCR output proves a payment transaction. Provider-side transaction records remain a separate evidentiary layer.


## 7. REC-036 — MLLM-Edit: Benchmarking Image Forgery Detection and Localization under MLLM-based Editing

**Citation:** Zeqin Yu, Ye Tian, Jian Zhang, Jiangqun Ni, Lanyun Zhu, Alex Kot, and Xudong Jiang, “MLLM-Edit: Benchmarking Image Forgery Detection and Localization under MLLM-based Editing,” *Proceedings of the 40th Conference on Neural Information Processing Systems (NeurIPS 2026), Evaluations and Datasets Track*. Official OpenReview paper: https://openreview.net/pdf?id=KwlZaWL5xN. Author project: https://github.com/ZeqinYu/MLLM-Edit. Dataset card: https://huggingface.co/datasets/Zegkim/MLLM-Edit.

### Scope and dataset
- Benchmark addresses prompt-driven MLLM image editing, where editors may re-render both target and non-target regions, weakening the relation between semantic edits and local forensic pixel traces.
- Text images come from 20 sources and include photographed receipts, identity documents, scene text, documents, and posters; screenshot images cover Android, iOS, HarmonyOS, Linux, macOS, and Windows; scanned images include documents, tables, forms, certificates, and reports.
- The paper does not publish a separately identified count for receipts, mobile-payment receipts, or wallet screenshots in the inspected sections. It does not establish Arabic coverage.
- 18 MLLM editors: 8 open-source and 10 closed-source; 3 manipulation types: insertion, removal, replacement.
- Project repository lists MLLM-Edit-v1 with 20,026 images from open-source editors and 24,260 from closed-source editors (44,286 total), and MLLM-Edit-v2 with 197,927 images from five open-source editors. Thus the repository lists 242,213 tampered images across both versions; the paper describes the benchmark as over 240k.
- v1 is primarily used for evaluation; v2 provides larger subsets for training. The benchmark uses paired originals, prompts, editor identity, image type, tampering type, and pixel masks for retained localization samples.

### Annotation and evaluation
- Mask annotation uses SIFT/RANSAC geometric alignment, image differencing, 21 non-uniform thresholds, morphology/connected-component refinement, and human verification.
- Ten annotators (professional researchers and trained volunteers) performed mask verification and were compensated. The paper's checklist states that no formal IRB approval was obtained; it reports informed consent and internal ethical review.
- Four evaluation protocols cover traditional editing, mask-guided editing, fully synthetic generation, and MLLM-based editing. Fully synthetic evaluation is image-level only.
- Under Protocol 1, existing traditional-editing-trained methods degrade on MLLM-Edit-v1. For TruFor, detection F1/AUC is 0.302/0.597 on natural images and 0.192/0.487 on text images; localization F1/AUC is 0.165/0.653 on natural and 0.065/0.713 on text. These are author-reported benchmark results, not Arabic-wallet measurements.
- The paper explicitly reports no error bars or statistical significance tests because multi-seed retraining across all settings was computationally expensive.

### Licensing and limitations
- The official project README states non-commercial academic research use; commercial use and competition/challenge submissions require prior permission; redistribution or re-hosting of the dataset/annotations is prohibited.
- No separate Arabic, mobile-wallet, or mobile-payment receipt subset is identified in the inspected paper/card.
- It does not test WhatsApp/Telegram forwarding or controlled messaging-app recompression.
- The exact number of receipt images and screenshot images is not separately enumerated in the inspected sources; do not invent these counts.
- The benchmark is a strong component/close evidence source for MLLM-based editing of text images and screenshots, but not direct evidence for Arabic mobile-wallet receipts.

**Screening classification:** Retain as **close/component evidence** (NeurIPS 2026 peer-reviewed benchmark paper). Link the paper and dataset as one research family; do not count the dataset card as an independent study.
