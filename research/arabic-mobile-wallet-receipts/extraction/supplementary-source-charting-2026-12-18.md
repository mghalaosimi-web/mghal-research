# Supplementary Source Charting — 2026-12-18

**Scope:** Additional candidate sources found during the executed public academic discovery pass. This file is a source-level chart from accessible publisher/proceedings/project metadata and abstracts. It is not a substitute for complete full-text extraction.

## 1. Yu et al. (2023) — Screenshot Text Forgery Dataset (STFD)

- **Citation:** Zeqin Yu, Bin Li, Yuzhen Lin, Jinhua Zeng, and Jishen Zeng, “Learning to Locate the Text Forgery in Smartphone Screenshots,” *ICASSP 2023*, pp. 1–5, DOI: 10.1109/ICASSP49357.2023.10095070.
- **Source type:** Peer-reviewed IEEE conference paper; associated official code/dataset repository.
- **Research task:** Localization of manipulated text regions in smartphone screenshots.
- **Screenshot contexts:** Official project documentation lists chat, social media, mobile payment, e-commerce, online banking, maps/transportation, web browsing, system interfaces, and documents.
- **Acquisition:** Screenshots collected from real devices; supported systems include Android, HarmonyOS, iOS, Windows; image formats include PNG/JPEG.
- **Manipulation taxonomy:** Copy-move, splicing, removal, insertion, and replacement.
- **Model approach:** STFL-Net combines an RGB stream with an OCR stream and uses a dual-stream Y-net architecture; the paper description reports multi-teacher knowledge distillation.
- **Annotations:** Tampered images have corresponding binary masks for manipulated regions.
- **Dataset access/licensing caution:** The Hugging Face dataset card displays CC-BY-4.0 metadata but says academic-research use and asks users not to redistribute images. It asks academic users to request an extraction password by email; the current official GitHub README also publishes the archive extraction password. These differing access instructions and the apparent tension between license metadata and the no-redistribution request should be clarified with the authors before redistribution. This review does not redistribute dataset images.
- **Relevance:** This is the closest discovered bridge between screenshot text-forgery localization and mobile-payment/online-banking UI contexts. It materially strengthens the review's screenshot-forensics evidence base.
- **Limitations for this review:** The inspected source does not establish that STFD contains Arabic-language wallet receipts, does not report a dedicated Yemeni wallet subset, and does not establish robustness after every messaging-app transfer pathway. Full paper charting is still required for dataset counts, language distribution, split design, and metrics.
- **Source locations:** https://github.com/ZeqinYu/STFL-Net ; https://huggingface.co/datasets/Zegkim/STFD ; https://doi.org/10.1109/ICASSP49357.2023.10095070
- **Charting status:** Abstract/project/dataset-card level; not complete full-text charting.

## 2. Martínez Tornés et al. (2023) — Ontology-based receipt fraud detection

- **Citation:** Beatriz Martínez Tornés, Emanuela Boros, Petra Gomez-Krämer, Antoine Doucet, and Jean-Marc Ogier, “Detecting Forged Receipts with Domain-Specific Ontology-Based Entities & Relations,” in *Document Analysis and Recognition — ICDAR 2023*, pp. 184–199, DOI: 10.1007/978-3-031-41682-8_12.
- **Source type:** Peer-reviewed ICDAR conference chapter.
- **Research task:** Receipt/document fraud detection using textual representations and domain-specific semantic structure.
- **Method described in abstract:** Regression-based approach using a pretrained language model; compares raw text, extracted entities, and triple-based reformulations enriched with ontology-based entities and relations.
- **Relevance:** Provides evidence that semantic consistency and relationships among receipt fields can be treated as a fraud-detection signal, complementing visual forensic methods.
- **Limitations:** The abstract-level record does not establish wallet screenshot acquisition, Arabic language support, messaging transformations, or transaction-provider verification. It must not be conflated with the separate “Receipt Dataset for Document Forgery Detection” paper (DOI 10.1007/978-3-031-41682-8_28), despite overlapping authors and conference volume.
- **Source locations:** https://link.springer.com/book/10.1007/978-3-031-41682-8 ; https://doi.org/10.1007/978-3-031-41682-8_12
- **Charting status:** Bibliographic metadata and abstract-level method; full chapter extraction pending.

## 3. Kasem, Mahmoud, and Kang — Arabic OCR survey

- **Citation:** Mahmoud Salaheldin Kasem, Mohamed Mahmoud, and Hyun-Soo Kang, “Advancements and Challenges in Arabic Optical Character Recognition: A Comprehensive Survey,” *ACM Computing Surveys*, DOI: 10.1145/3768150. Final volume/issue/year should be frozen from ACM's version-of-record metadata.
- **Source type:** Peer-reviewed journal survey.
- **Scope:** Arabic OCR methods and challenges across preprocessing, segmentation, recognition, and postprocessing.
- **Relevance:** Supports a deeper and more current account of Arabic script-specific OCR challenges, complementing Faizullah et al. (2023).
- **Limitations:** It is not receipt- or wallet-specific and does not provide a screenshot manipulation detector.
- **Source location:** https://dl.acm.org/doi/10.1145/3768150
- **Charting status:** Abstract and bibliographic metadata inspected; full-text charting pending.

## 4. Al-Wesabi et al. — Arabic text zero-watermarking

- **Record:** “A zero watermarking approach for content authentication and tampering detection of Arabic text based on fourth level order and word mechanism of Markov model,” DOI reported as 10.1016/j.jksuci.2019.11.005.
- **Source type:** Peer-reviewed journal article candidate.
- **Research role:** Arabic text-content integrity/authentication, not pixel-level image-forgery localization.
- **Relevance:** Contextual evidence for Arabic-language content authentication and the distinction between textual integrity and screenshot-image integrity.
- **Limitations:** Zero-watermarking generally relies on reference/content features and should not be presented as proof that an arbitrary screenshot image is authentic. Exact metadata and full-text method must be verified before final citation.
- **Source location:** https://www.sciencedirect.com/science/article/abs/pii/S2214212619304685
- **Charting status:** Abstract-level candidate; full-text and metadata verification pending.

## Cross-source synthesis update

The evidence map now contains a more direct screenshot-forgery component than the prior receipt-scan-only evidence: STFD explicitly includes mobile-payment and online-banking screenshot contexts and region masks. Receipt-focused semantic methods also exist through ontology-based entity/relation representations. Arabic OCR surveys and receipt datasets provide language/document components. However, the sources inspected still do not establish a validated end-to-end detector for Arabic mobile-wallet receipt screenshots after controlled messaging-app transformations. The domain-specific gap is therefore narrower and more precise than “no screenshot-forgery research exists”: the missing evidence concerns Arabic wallet/provider-specific data, transfer-path robustness, independent transaction ground truth, and integrated evaluation across visual, OCR, semantic, and provider-verification layers.

## Mandatory remaining extraction

For STFD and the ontology-based receipt paper, retrieve full text and extract: dataset counts; language distribution; wallet/provider coverage; authentic/forged construction; train/validation/test split; leakage controls; metrics and confidence intervals; baselines; external validation; and all author-stated limitations. Until then, report these as abstract/project-level charting only.


## 5. Full-text verification update: DocTamper, STFD, and TruFor

A separate primary-source note now records the full verification details and limitations: [source-note-supplementary-screenshot-and-document-benchmarks-2026-12-18.md](../analysis/source-note-supplementary-screenshot-and-document-benchmarks-2026-12-18.md).

- **DocTamper / DTD:** CVF Open Access full paper located and inspected for dataset construction, method, compression, and evaluation setup. Dataset: 170,000 English/Chinese document images; no Arabic wallet-specific subset established.
- **STFD / STFL-Net:** Official author repository and dataset card inspected. It documents mobile-payment screenshots and five manipulation types with pixel masks. The NeurIPS 2025 FSTS paper independently reports 4,094 images and 30,269 patches and identifies money-transfer receipts among its screenshot scenarios. The original ICASSP paper is not yet fully charted.
- **TruFor:** Gemini's paywalled/not-retrieved label was corrected. Zenodo hosts an open 1.5 MB conference-paper copy. Detailed methods/results extraction remains pending.

Do not treat the availability of a PDF or dataset card as a completed data-charting record.


## 6. REC-015 — TruFor (full-text charting completed 2026-12-18)

- **Citation:** F. Guillaro, D. Cozzolino, A. Sud, N. Dufour, and L. Verdoliva, “TruFor: Leveraging All-Round Clues for Trustworthy Image Forgery Detection and Localization,” CVPR 2023, pp. 20606–20615, DOI 10.1109/CVPR52729.2023.01974; arXiv:2212.10957.
- **Study type/task:** General image-forgery detection and localization; adjacent evidence, not a wallet-receipt model.
- **Method:** RGB + Noiseprint++ noise-sensitive fingerprint fusion; anomaly map, confidence map, and global integrity score.
- **Training corpus:** 24,757 pristine images from Flickr/DPReview, spanning 1,475 camera models and 43 brands for Noiseprint++ training. Localization/confidence components trained on datasets associated with CAT-Net v2.
- **Evaluation corpus:** CASIA v1, Coverage, Columbia, NIST16, DSO-1, VIPP, 2,000 sampled OpenForensics images, and 512 CocoGlide diffusion-edited images. The six conventional datasets comprise 1,530 fake and 1,412 real images.
- **Metrics:** Pixel-level F1 (best and fixed 0.5 thresholds); image-level AUC and balanced accuracy. Reported mean image-level AUC 0.857 and balanced accuracy 0.781.
- **Social-network robustness:** Authors explicitly evaluate Facebook/WhatsApp uploaded versions of CASIAv1, DSO-1, and CocoGlide. TruFor fixed-threshold F1 (Facebook/WhatsApp): CASIAv1 0.716/0.713; DSO-1 0.685/0.465; CocoGlide 0.460/0.461. These are author-reported results on general image-forgery datasets, not Arabic wallet receipts.
- **Limitations:** Cannot detect fully generated images; separate training phases for anomaly map and detection score require pixel-level supervision. Threshold calibration is important; authors warn accuracy is threshold-sensitive.
- **Review relevance:** Strong methodological precedent for evaluating forensic robustness after social-network compression/resizing. It does not establish WhatsApp robustness for Arabic screenshot receipts, wallet-specific UIs, or transaction verification.
- **Charting status:** Full arXiv HTML paper inspected, including method, dataset, benchmark tables, WhatsApp/Facebook robustness table, and limitations. The open Zenodo conference-paper copy is also verified.
- **Primary sources:** https://arxiv.org/abs/2212.10957 ; https://zenodo.org/records/8139135 ; https://doi.org/10.1109/CVPR52729.2023.01974

## 7. REC-003 — FSTS (NeurIPS 2025) full proceedings-paper charting

- **Citation:** Z. Yu, H. Xie, J. Zhang, J. Ni, W. Su, and J. Huang, “Toward Real-world Text Image Forgery Localization: Structured and Interpretable Data Synthesis,” NeurIPS 2025 Datasets and Benchmarks Track, DOI 10.52202/085713-5085.
- **Study type/task:** Peer-reviewed benchmark/data-synthesis study for text-image forgery localization (T-IFL).
- **Data collection:** 67 experts/volunteers produced 16,750 real-world tampering instances across five manipulation types; editing histories were recorded through video, PSD, and editing logs.
- **Synthesis method:** Hierarchical modeling of individual- and population-level operation/parameter distributions, then sampling those parameters to synthesize forged text images. The five types are copy-move, splicing, removal, insertion, and replacement; post-processing includes operations such as blur, filtering, color adjustment, and JPEG recompression.
- **Evaluation:** Four protocols: synthetic-to-synthetic; synthetic-to-real; real-to-real; and synthetic pretraining plus real fine-tuning. Models include general image-forgery methods (including TruFor) and text-image methods (DTD and STFL-Net).
- **Real-world test sets:** FSTS-1.5k (1,488 held-out real images), AFAC, CertificatePS, STFD, and FindIt. The paper reports STFD as 4,094 smartphone screenshot images and 30,269 cropped patches; its screenshot scenarios include money-transfer receipts, chat records, and news pages.
- **Key result for TruFor under Protocol 2:** When trained on FSTS-T rather than DocT-T, average pixel F1 increases from 0.198 to 0.477 and AUC from 0.785 to 0.912 across the paper's five real-world test sets. On STFD specifically, TruFor F1 rises from 0.091 to 0.190 and AUC from 0.787 to 0.865. These are author-reported results in Table 2.
- **Interpretation:** FSTS-trained data improved cross-domain performance in this protocol, but STFD remains a heterogeneous screenshot dataset rather than a confirmed Arabic/Yemeni wallet-only benchmark. FSTS does not test messaging-app transfer as a dedicated experimental factor in this paper.
- **Limitations:** Authors state that the modeled tampering behaviors cover a finite set of scenarios and that collecting/editing-trace histories is resource-intensive; underrepresented manipulation variations may remain.
- **Charting status:** NeurIPS proceedings full PDF and appendix inspected, including dataset details, protocols, Tables 2–3, extended Tables 5–7, and limitations. Note: the proceedings text has minor author-name spelling variation in some discovery indexes; the publisher/proceedings title and author list should govern the bibliography.
- **Primary source:** https://proceedings.neurips.cc/paper_files/paper/2025/file/df34ea73a7e2108b816194200f1442be-Paper-Datasets_and_Benchmarks_Track.pdf

**Synthesis caution:** FSTS and TruFor are related through FSTS's comparative evaluation of TruFor, but they are separate publications/studies. Dataset artifacts (e.g., STFD) should not be counted as independent studies merely because multiple papers evaluate or release them.


## 8. REC-001 — DOCFORGE-BENCH v3 (full-text retrieval and preliminary charting)

- **Citation:** Z. Zhao et al., “DOCFORGE-BENCH: A Comprehensive 0-shot Benchmark for Document Forgery Detection and Analysis,” arXiv:2603.01433, version 3 (2026).
- **Publication status:** arXiv preprint; do not describe as peer-reviewed without a verified version-of-record.
- **Research question:** How do frozen, pretrained image-forgery methods transfer to document forgeries without domain fine-tuning?
- **Design:** Evaluates 14 methods across eight document-forgery datasets using published pretrained weights and zero-shot evaluation (no domain adaptation).
- **Central finding:** The paper reports high Pixel-AUC (at least 0.76 for the highlighted methods) alongside near-zero fixed-threshold Pixel-F1. It attributes this gap to calibration/threshold mismatch under severe pixel imbalance, with tampered regions occupying approximately 0.27–4.17% of document pixels versus 10–30% in natural-image benchmarks.
- **Threshold analysis:** The authors compare fixed-threshold F1 with Oracle-F1 and report Oracle-F1 to be 2–10 times higher. In a controlled calibration experiment, adapting one threshold using 10 domain images recovers 39–55% of the Oracle-F1 gap in representative high-AUC cases. This is an author-reported calibration experiment, not a recommendation to use only ten images for deployment.
- **Dataset scope:** The benchmark includes receipt forgery and document/text manipulation alongside identity-document manipulation. The paper states that all eight datasets predate generative-AI document editing, leaving AI-inpainted document forgeries as a separate gap.
- **Review relevance:** Supports the need to report threshold-independent ranking metrics and calibrated operating-point metrics together, especially when manipulated pixels occupy a very small fraction of a receipt screenshot. It also warns against assuming that a high Pixel-AUC implies useful fixed-threshold localization.
- **Limitations/transferability:** This is a preprint benchmark, not a wallet-specific or Arabic-language benchmark. Its reported zero-shot findings cannot be generalized to any particular mobile-wallet screenshot without target-domain testing. Detailed per-dataset and per-method table extraction remains pending.
- **Additional result details:** The paper reports TruFor Pixel-F1 of 0.664 on T-SROIE, 0.689 on MixTamper, and 0.522 on FSTS-1.5k, but below 0.2 on the other five datasets. ASCFormer leads on T-SROIE (0.779), RTM (0.265), and ReceiptForgery (0.260); CAFTB-Net leads on FSTS-1.5k (0.671). No method meets the authors' criterion of Pixel-F1 >=0.3 on at least six of eight datasets. ReceiptForgery has 35 forged and 183 authentic images in the 218-image test split; its pixel metrics use rasterized bounding-box annotations and only the 35 forged images. The paper explicitly defers image-level AUROC evaluation, despite three datasets containing authentic and forged examples.
- **Calibration experiment scope:** The detailed paper states that its threshold-calibration case study covers 8 of 112 method-dataset pairs, with systematic calibration across all pairs deferred. The abstract's 39–55% recovery statement should therefore not be treated as a comprehensive calibration evaluation.
- **Internal reporting caveat:** The paper describes eight datasets overall, while Table 3 labels its per-method mean as calculated across seven datasets; other figures describe averages across eight. Preserve the table-specific denominator rather than silently treating these summaries as identical.
- **Metadata caveat:** The arXiv metadata author field lists “Peter Wei” and “Yiyi Zhang,” whereas the PDF author block and its own author-contact table list “En Wei” and “Yiran Tao.” The PDF contact table identifies En Wei and Yiran Tao, but the discrepancy should be reconciled against the authors' current canonical record before final bibliography freeze. The current manuscript bibliography should remain flagged for this check.
- **Charting status:** Full arXiv PDF and HTML retrieved; benchmark design, main results, receipt-specific test-set characteristics, calibration case-study scope, metrics, validation notes, and dataset limitations charted. Exhaustive quality appraisal and independent rerun remain outstanding.
- **Primary source:** https://arxiv.org/abs/2603.01433 ; https://arxiv.org/pdf/2603.01433 ; official evaluation repository: https://github.com/BensonRen/document_forgery_benchmark

## 9. REC-004 — AIForge-Doc (full-text retrieval and preliminary charting)

- **Citation:** J. Wu et al., “AIForge-Doc: A Benchmark for Detecting AI-Forged Tampering in Financial and Form Documents,” arXiv:2602.20569 (2026).
- **Publication status:** arXiv preprint; treat all metrics as author-reported preprint results unless a peer-reviewed version is verified.
- **Research task:** Detection/localization of diffusion-model inpainting that changes numeric fields in receipts and structured forms.
- **Paper construction counts:** The v1 paper's listed source counts sum to 4,061 specifications in its original construction (CORD 1,000, WildReceipt 1,696, SROIE 946, XFUND 419). **Current released data are different:** the official v1.0.2 dataset card reports 3,970 forged images (train 3,189/test 781), each paired with an authentic image. v1.0.1 removed 91 entries and fixed severe paired-authentic train/test leakage in v1.0.0. Do not treat the paper's original 4,061 count as the current release count.
- **Manipulation construction:** Selects a high-priority numeric field (financial amount, date, ID, quantity, then other numeric fields), generates a plausible replacement value, and uses context-window AI inpainting. Only the selected field region is pasted back into the source image; the ground-truth mask marks that target region.
- **Generation tools:** Gemini 2.5 Flash Image and Ideogram v2 Edit were used for mass generation after a wider tool/prompt evaluation. The paper describes human visual inspection as part of quality review.
- **Baseline results reported in the v1 paper:** TruFor AUC 0.751, DocTamper AUC 0.563/IoU 0.020, and GPT-4o AUC 0.509. **Critical caveat:** these were computed on the original v1.0.0 split with unpaired authentic pages and known train/test leakage; the official dataset card explicitly says these numbers are not directly comparable to v1.0.1 or later. Do not cite them as current-release performance. The v1.0.2 release also has a grayscale shortcut (57.5% balanced accuracy overall; 81.0% on SROIE), so future evaluation requires grayscale and source-stratified checks.
- **Review relevance:** Directly relevant to AI-assisted alteration of numeric values in financial receipts and forms. It strengthens the argument that traditional edit traces may not be sufficient when local changes are synthesized by generative inpainting.
- **Limitations/transferability:** The receipt datasets identified here are Indonesian and English; XFUND contributes seven other languages, but the inspected source description does not identify Arabic. The work is not a mobile-wallet screenshot dataset, does not test WhatsApp/Telegram transfer as a controlled factor, and does not establish transaction truth. The source images and forged versions are benchmark artifacts, not proof of real-world fraud prevalence.
- **Charting status:** Full arXiv PDF retrieved; source dataset composition, numeric-field selection, inpainting pipeline, split, and headline baseline results preliminarily charted. Full table-by-table extraction, quality appraisal, and independent verification of reported baselines remain pending.
- **Primary source:** https://arxiv.org/abs/2602.20569 ; https://arxiv.org/pdf/2602.20569

**Cross-source implication:** DOCFORGE-BENCH highlights calibration failure under sparse manipulated-pixel prevalence; AIForge-Doc shows that generative inpainting can create targeted numeric edits in receipts/forms that challenge existing detectors. Together with TruFor's social-network robustness experiments and FSTS/STFD screenshot evidence, these studies justify a layered evaluation design—but none alone validates an Arabic mobile-wallet receipt detector.


**STFD access clarification (18 Dec 2026):** The official GitHub README publishes the archive extraction password, while the Hugging Face dataset card still asks academic users to request it by email. The card's CC-BY-4.0 metadata coexists with a no-redistribution request. We record this conflict transparently and do not redistribute the data. The official repo's current README should be checked immediately before any future dataset acquisition.


## 10. REC-031 — “When the Forger Is the Judge” / AIForge-Doc v2 (full-text charted)

- **Citation:** J. Wu, Y. Zhou, D. T. Ng, X. Shen, K. Zewde, A. Raj, T. Duong, and S. Ren, “When the Forger Is the Judge: GPT-Image-2 Cannot Recognize Its Own Faked Documents,” arXiv:2604.25213, 2026.
- **Study type:** Measurement study and paired dataset release; arXiv preprint. Full arXiv HTML, appendices, current dataset card v2.0.2, and the dataset's known-properties/change notes inspected.
- **Dataset:** 3,066 GPT-Image-2 forgeries paired with authentic originals and masks; 2,648 receipts + 418 forms. Sources/languages: WildReceipt 1,336 EN; CORD 983 ID; SROIE 329 EN; XFUND 418 across DE/IT/ES/FR/PT/ZH/JA. No Arabic or wallet-app screenshot subset.
- **Split/evaluation distinction:** The dataset card gives 2,453 training and 613 testing forged images. The published zero-shot baseline is evaluated over the **full paired dataset** (3,066 forged + 3,066 authentic across both splits), not only the held-out 613-image test split. The split is supplied for future fine-tuning. State this explicitly.
- **Headline author-reported results:** Human 2AFC 0.501 (95% CI 0.450–0.553; 120 visitors, 365 pair-votes); TruFor AUC 0.599 (0.592–0.606); DocTamper AUC 0.585 (0.571–0.600); GPT-Image-2 self-judge reported 0.532 (0.525–0.537). Appendix D explains the self-judge's binary-output “AUC” is mathematically balanced accuracy, not directly comparable with continuous-score ROC-AUC.
- **Per-source AUC:** TruFor CORD .498/WildReceipt .791/SROIE .513/XFUND .500; DocTamper .524/.654/.710/.500; self-judge .562/.510/.512/.538.
- **Calibration:** TruFor .962 on 50 same-domain cross-camera splicing pairs; DocTamper .852 on 100 same-domain cross-document OCR-token/JPEG pairs. These are small author-constructed calibration sets.
- **Prompt ablation:** 50 forged + 50 authentic subset per prompt; no prompt AUC exceeded .59; chain-of-thought .453 and forensic role-play .586 with 20.8% false positives on authentic samples.
- **Release audit:** v2.0.2 corrects metadata/box/license notes. 479/613 v2 test forgeries use pages from v1 training split; use `cross_generation_split.csv` (2,411 train/602 test/53 excluded) for cross-generation evaluation. Six v2 test rows duplicate a page in v2 training. Grayscale shortcut: 52.4% overall and 65.3% on SROIE. Current licence CC BY-NC-SA 4.0.
- **Critical interpretation:** AIForge v2 is not a mobile-wallet/Arabic dataset. Human participants are website-recruited non-experts; no representative population sampling is described. The paper's results are generator- and pipeline-specific.

## 11. REC-033 — EviForensics (arXiv:2612.26038; full-text charted)

- **Citation:** A. K. Pandey and M.-C. Chang, “EviForensics: Do Forensic Reasoners Check the Image? Evidence-Grounded Detection, Localization, and Explanation,” arXiv:2612.26038, 2026.
- **Study design:** Detector-plus-VLM reasoner with counterfactual interventions; 845 base images and 7,367 variants.
- **Main finding:** Contradicting only the displayed score reduced a reasoner's accuracy from 89.3% to 12.7%; graying out the image reduced accuracy by only 0.1 point in that baseline condition. Conflict supervision raised full-evidence-swap accuracy from 10.7% to 82.2% (held-out CASIA v1: 20.5% to 75.6%).
- **Detector:** 31.7M trained parameters; 0.14 s/image; author-reported mean image AUC .861 and pixel F1 .512 across evaluated datasets. A companion scene-text model reports OSTF image AUC .966 vs .709.
- **Transferability caveat:** The authors' source audit says all text sets except FindIt and TextSleuth are in their training data; only these two are fair transfer comparisons. CAT-Net v2 matches/beats the localizer on those sets; RealTextManipulation remains poorly localized by all methods.
- **Relevance:** Component evidence about forensic VLM evidence dependence and text localization; not an Arabic receipt or mobile-wallet study. Preprint, not independent replication.

## 12. REC-034 — Open-Set Visual Text Forensics via Sparse-Constraint Rectified Flow (ACM MM 2026)

- **Citation:** J. Zhang, S. Gao, Z. Chen, Y. Liu, and Y. Zhou, “Open-Set Visual Text Forensics via Sparse-Constraint Rectified Flow,” *Proceedings of the 34th ACM International Conference on Multimedia (MM ’26)*, 2026, DOI 10.1145/3767308.3836003; arXiv:2608.02258.
- **Method:** Sparse-Constraint Rectified Flow and pixel-space Forensic-DiT; RGB, SRM residual, and DCT features; self-supervised artifact injection; anomaly localization via local restoration-cost estimation.
- **Training data:** Authentic scene-text corpora LSVT, ReCTS, ICDAR 2013/2015/2017, TextOCR, ArT, plus RVL-CDIP document images.
- **Evaluation:** DocTamper, Tampered-IC13, and OSTF. Zero-shot means self-supervised training on authentic corpora without benchmark-specific supervised fine-tuning.
- **Author-reported average results:** zero-shot F1/IoU/AUC .904/.809/.888; full-shot .925/.869/.933 across the three benchmarks. An auxiliary local-harmonization stress test degrades existing detectors; it is not a messaging-app experiment.
- **Relevance:** Strong text/document-forensics component; no Arabic mobile-wallet validation.

## 13. REC-035 — SEED (ACM MM 2026 challenge solution)

- **Citation:** K. Wong, K. Li, Y. Chen, H. Wu, and J. Zhou, “SEED: Simple ViT and Evolving Harness for Explainable Text Forgery Detection,” *Proceedings of the 34th ACM International Conference on Multimedia (MM ’26)*, 2026, DOI 10.1145/3767308.3837701; arXiv:2606.21138v2.
- **Study type:** Third-place GenText-Forensics Challenge system paper.
- **Training composition:** RealText-V2: 6,000 authentic + 7,500 forged; additional 25,028 synthetic forgeries across copy-move (5,009), coverage (5,002), inpainting (5,004), insertion (5,004), and splicing (5,009).
- **Method:** DINOv3 ViT-L/16 with LoRA and an EoMT localization head; joint image-level detection and pixel-level localization; MLLM Meta-Harness generates structured forensic reports.
- **Limitations:** Authors report overfitting to training-set patterns and improved cross-domain behavior after reducing model capacity/training steps/batch size. Challenge-specific; no Arabic-wallet or messaging-app evaluation.
- **Relevance:** Component evidence for explainable text-centric document forensics, not direct target-domain evidence.

**Synthesis update:** The 2026 evidence strengthens the case for open-set text localization, sparse-pixel calibration, and skepticism about ungrounded VLM explanations. It also shows that benchmark release versioning and data leakage can materially alter reported results. It does not close the Arabic mobile-wallet × messaging-app × transaction-ground-truth intersection.


### STFD follow-up source audit (REC-008; 18 Dec 2026)

The official author page confirms the dataset release date as 6 March 2026 and links the IEEE paper and STFL-Net repository. The repository documents real-device screenshots across Android, HarmonyOS, iOS, and Windows, with PNG/JPEG images and nine usage-scene categories including mobile payment and online banking. It documents five manipulation types with masks. The authors also state that parts of STFD appeared in the 2022 Real-World Image Forgery Detection Challenge and that a portion was used in the ICDAR 2023 DTT challenges without public source disclosure. This is a possible benchmark-overlap warning attributed to the authors, not a verified leakage finding. The complete ICASSP paper PDF remains unavailable in the retrieved primary materials; the full abstract and official dataset documentation are charted, but REC-008 remains partial at the original-paper level.


**AIForge specification-count discrepancy:** The v1 paper's source-count table sums to 4,061 specifications (XFUND 419), while the v2 paper and current v2 dataset card state a 4,062-spec catalogue (XFUND 420). The discrepancy is unresolved. Preserve the version-specific source counts and do not harmonize them without an author correction or canonical manifest.


## 14. REC-036 — MLLM-Edit (NeurIPS 2026; full-text charted)

- **Citation:** Z. Yu, Y. Tian, J. Zhang, J. Ni, L. Zhu, A. Kot, and X. Jiang, “MLLM-Edit: Benchmarking Image Forgery Detection and Localization under MLLM-based Editing,” *Proceedings of the 40th Conference on Neural Information Processing Systems (NeurIPS 2026), Evaluations and Datasets Track*. Official paper: https://openreview.net/pdf?id=KwlZaWL5xN.
- **Dataset:** Text images from 20 sources include photographed receipts, IDs, scene text, documents, posters; screenshot images span Android, iOS, HarmonyOS, Linux, macOS, Windows; scanned documents/forms also included. The exact number of receipts, payment receipts, or wallet screenshots is not separately reported in the inspected sources; Arabic coverage is not established.
- **Scale/editors:** 18 MLLM-based editors (8 open-source, 10 closed-source); insertion, removal, replacement. Repository lists v1 20,026 open-source + 24,260 closed-source images (44,286) and v2 197,927 images from five open-source editors, 242,213 tampered images across versions.
- **Design:** v1 is mainly for evaluation; v2 for training. Four protocols test traditional, mask-guided, fully synthetic, and MLLM-based editing. Fully synthetic protocol uses image-level detection only.
- **Masks:** SIFT/RANSAC geometric alignment, difference estimation, 21 non-uniform thresholds, morphological refinement, human verification.
- **Results:** Under Protocol 1, TruFor detection F1/AUC is .302/.597 on MLLM-Edit-v1 natural images and .192/.487 on text images; localization F1/AUC is .165/.653 on natural and .065/.713 on text. These are author-reported results on this benchmark, not Arabic wallet data.
- **Quality limitations:** Authors report no error bars/significance tests due to multi-seed compute cost. Ten annotators were compensated; the checklist reports no formal IRB approval, while describing consent and internal ethical review.
- **License:** Official repo allows non-commercial academic research; commercial use and competition entries require permission; redistribution/re-hosting is prohibited.
- **Transferability:** Strong close/component evidence because it contains text images and screenshots and studies MLLM-based semantic edits; not a mobile-wallet or Arabic benchmark, no identified payment-specific screenshot subset, no WhatsApp/Telegram recompression test.
- **Screening:** Retain as close/component evidence; paper and dataset belong to one family. Do not count the dataset card as a separate study.


## 15. REC-037 to REC-040 — WhatsApp workflow article and Arabic OCR resources

### REC-037 — WhatsApp screenshot forensic workflow article
- **Citation:** M. Simanjuntak, “Digital Image Forensics for Authenticating WhatsApp Screenshots Using Metadata and Error-Level Analysis,” *Journal of Applied Science and Technology in Engineering*, vol. 1, no. 1, pp. 21–30, Feb. 2026. Full PDF: https://jurnal.aretelitera.com/jaste/article/view/44/10.
- **Source type:** Journal-hosted technical review. The journal self-reports double-blind peer review and is listed in Garuda; Garuda records E-ISSN 31645739, no print ISSN, and no DOI. The PDF's ISSN and editorial-date placeholders mean the article's individual review history cannot be independently confirmed.
- **Content:** Proposes preservation, hashing, metadata, ELA, clone/noise/compression analysis, OCR, interface consistency, and corroboration with native WhatsApp artifacts.
- **Key caution:** States ELA is recompression-sensitive and not definitive. No dataset, experiment, sample size, measured performance, or validated detector is reported.
- **Production-metadata concerns:** PDF shows P-ISSN/E-ISSN placeholders “XXXX-XXXX” and received/revised/accepted/published date placeholders “DD Month 2026”; article PDF journal title differs slightly from issue landing page; no DOI identified.
- **Decision:** Contextual technical-review evidence with low empirical weight; not proof of WhatsApp robustness or payment-receipt detection.

### REC-038 — Arabic OCR in the UAE: 14 engines on UAE laws and real scans
- **Source:** A. Ribeaud, technical report updated 30 Nov 2026; https://arelion.dev/arabic-ocr/ and https://github.com/Antonhansel/arabic-ocr-bench.
- **Data:** 152 page images: 32 rendered UAE law pages, 24 synthetic typeset/degraded pages, 96 real scans/photos. Main common comparison uses 44 pages all six engines completed, including all 10 photos.
- **Results on 44-page common set:** Surya CER 3.9%; Apple Live Text 5.0%; Apple Vision 8.1%; EasyOCR 18.7%; Tesseract 19.7%; PaddleOCR 33.5%. Paid model scores use a separate 10-page subset and are not directly comparable.
- **Scope limitation:** Author explicitly says it does not measure receipts, invoices, forms, handwriting, ID cards, tables, or key-value extraction. Not peer-reviewed.
- **Decision:** Contextual technical benchmark/resource, not a peer-reviewed study and not receipt OCR validation.

### REC-039 — Egyptian Receipts OCR Dataset
- **Source:** https://huggingface.co/datasets/masterofaudio2077/egyptian-receipts-ocr.
- **Type:** Synthetic Arabic receipt OCR dataset artifact; Hugging Face viewer shows 8.5k train rows, while descriptive text claims “about 50,000” synthetic images. This count conflict remains unresolved.
- **Annotations:** Arabic/English text, line/word polygons, fields, items, and style metadata. Visible metadata includes annotation_source=synthetic_exact and verified=false; do not call it real or human-verified receipt data.
- **Limitations:** Synthetic retail receipts/invoices; no wallet screenshots or transaction ground truth. The inspected page did not expose a clear licence field; obtain confirmation before reuse.
- **Decision:** Dataset artifact only; do not count as an independent study.

### REC-040 — Alhazen-OCR dataset
- **Source:** https://huggingface.co/datasets/context212/context212-alhazen-ocr.
- **Type:** Arabic-first OCR dataset artifact; card reports 52,726 train and 1,000 eval rows.
- **Sources:** 45,000 synthetic Arabic document scans, 4,014 Arabic/English/French synthetic invoices, 4,672 handwritten Arabic samples, 40 historical handwritten pages.
- **Limitations:** Not a receipt-forgery dataset; no manipulation labels or wallet screenshots. Source-level licences are listed; do not assume a blanket licence for the combined corpus.
- **Decision:** Contextual OCR resource only, not an independent study.

**Resource distinction:** REC-038 to REC-040 should be mapped as contextual OCR resources and not mixed into empirical image-forgery study counts. REC-037 is a technical review with unverified venue status and no empirical validation.


## 16. REC-041 — Payment Screenshot Verification for Fraud Prevention (defensive technical disclosure)

- **Citation:** U. Seetharaman and S. Bulusu, “Payment Screenshot Verification for Fraud Prevention,” *Technical Disclosure Commons, Defensive Publications Series*, 25 Oct. 2024. Full disclosure: https://www.tdcommons.org/dpubs_series/7477 ; PDF: https://www.tdcommons.org/cgi/viewcontent.cgi?article=8659&context=dpubs_series.
- **Type/status:** Defensive technical disclosure under CC BY 4.0; not a peer-reviewed research paper and not a patent grant.
- **Target:** Explicitly discusses manipulated/synthetic payment confirmation screenshots sent by payers to merchants/payees through messaging applications.
- **Proposed pipeline:** Extract transaction ID, timestamp, payer/payee, amount, and other fields using image analysis (a vision-capable LLM is given as an example); retrieve the corresponding payment record from the payment platform (UPI is the example); compare the authoritative record with extracted screenshot fields.
- **Access/control model:** Recipient-initiated verification, user permission for payment-record access, selective per-screenshot checks, optional on-device model, integration in payment/messaging apps, reporting/flagging, and monitoring.
- **Evidence limits:** No dataset, detector architecture, implementation, experiment, sample, measured precision/recall, or error rates. No Arabic/Yemeni wallet evaluation. Messaging apps are generic; no WhatsApp/Telegram recompression experiment.
- **Screening:** Retain as **direct conceptual/technical evidence** with low empirical weight. It supports the distinction between image-level consistency and transaction-level truth; do not count it as an empirical detector study.


## 9. REC-042 — Gardella et al., scanned-document character insertion forensics (full text)

- **Citation:** M. Gardella, J. Umpierrez, A. Tadros, S. Mowlavi, N. Bottaioli, D. Belzarena, G. Facciolo, R. Y. He, J.-M. Morel, and R. Grompone von Gioi, “Scanned documents forensics: detecting inserted characters through noise and chromatic artifacts,” ICCV 2025 Workshops, VisionDocs, pp. 7574–7584.
- **Source:** https://openaccess.thecvf.com/content/ICCV2025W/VisionDocs/papers/Gardella_Scanned_documents_forensics_detecting_inserted_characters_through_noise_and_chromatic_ICCVW_2025_paper.pdf
- **Design / method:** Full-text benchmark and two word-level detectors for inserted characters. The noise method tests local intensity/noise distribution; the chromatic method tests scanner optical color artifacts.
- **Data:** SUPATLANTIQUE retouching subset only; 34 scanned documents, 6,229 words, 11 flatbed scanners; image dimensions 2481 × 3471. The paper states that the parent resource also contains copy-move and splicing subsets, but only retouching contains the target inserted-character operation.
- **Results:** Noise method F1 0.3485, precision 1.0000, accuracy 0.9544, recall 0.2988. Chromatic method F1 0.6286, precision 0.9608, accuracy 0.9584, recall 0.5684. TruFor F1 0.2828 in the same table. Word is positive if any character in that word is forged.
- **Limitations:** Small image count, imbalanced word labels, scanner-specific traces, color-dependent assumptions, and word-extraction errors. This is not native screenshot or mobile-wallet evidence.
- **Status:** Full PDF inspected; retain as component evidence.

## 10. REC-043 — Qu et al., DanceText / DS-Net (full paper and supplement)

- **Citation:** C. Qu, Y. Zhong, X. Zhu, J. Li, C. Jiang, J. Liu, and L. Jin, “Detect Any AI-Counterfeited Text Image,” CVPR 2026.
- **Sources:** https://openaccess.thecvf.com/content/CVPR2026/papers/Qu_Detect_Any_AI-Counterfeited_Text_Image_CVPR_2026_paper.pdf ; https://openaccess.thecvf.com/content/CVPR2026/supplemental/Qu_Detect_Any_AI-Counterfeited_CVPR_2026_supplemental.pdf
- **Code/dataset:** https://github.com/qcf-568/DanceText
- **Design:** DanceText dataset and DS-Net for image-level classification and region-level localization across full-image generation, regional editing, and regional removal.
- **Dataset:** 144,657 authentic images across 108 categories; 793,731 counterfeit images and 1,160,762 counterfeit text instances; 65 forgery methods; six languages listed in Figure 1, including Arabic; eight test subsets. The paper also reports 12,000 manually created real-world counterfeits using Meitu, CamScanner, WPS, and Quark.
- **Receipt scope:** A paper receipt appears as an example in the generation pipeline. No separately quantified receipt-only or mobile-wallet subset, nor Arabic-wallet results, is reported in the inspected main text.
- **Evaluation:** Cross-generator and cross-language results degrade, particularly localization F1; real-world app-generated counterfeits are especially difficult. DS-Net is reported to mitigate some of these drops, but its results remain benchmark-specific.
- **Internal consistency:** One passage says 48 generators; the table/highlights say 49. Construction enumerates 45 text-image generators plus four commercial apps. Retain the inconsistency as a source caveat.
- **Language interpretation:** DanceText itself lists Arabic among six languages. A statement about English-only language scope appears in the motivation discussion of prior datasets, not as a description of DanceText. The inspected paper does not provide an Arabic-specific sample count.
- **Limitations / transferability:** No separately identified Arabic mobile-wallet receipt subset; no controlled WhatsApp/Telegram transfer experiment; cross-language and unseen-generator performance drops.
- **Status:** Full PDF and supplementary PDF inspected; retain as close evidence, not direct target-domain validation.

## 11. REC-044 — Guan et al., NTIRE FR³ receipt restoration and reasoning

- **Citation:** B. Guan et al., “NTIRE 2026 Challenge on End-to-End Financial Receipt Restoration and Reasoning from Degraded Images: Datasets, Methods and Results,” CVPR 2026 Workshops.
- **Full text:** https://openaccess.thecvf.com/content/CVPR2026W/NTIRE/papers/Guan_NTIRE_2026_Challenge_on_End-to-End_Financial_Receipt_Restoration_and_Reasoning_CVPRW_2026_paper.pdf
- **Data construction:** 200 validation groups and 1,000 degraded test receipt images. Receipt contents are manually designed, physically printed, photographed with smartphones, and then subjected to controlled degradation such as blur, noise, fading, and reflections.
- **Task and metrics:** Restore degraded receipts and answer financial calculation questions; image restoration is evaluated with PSNR/SSIM/LPIPS and financial reasoning with answer accuracy. The challenge reports over 60 registrations and 15 teams in final testing.
- **Limitations:** No manipulated-versus-authentic labels or forgery-localization task; manually designed receipts are not actual transaction records. The paper informs receipt restoration and OCR-preservation research, not payment authenticity.
- **Status:** Full PDF inspected; retain as adjacent receipt-processing component evidence.

## 12. REC-024 — ADCD-Net (full paper and supplement)

- **Citation:** K. Wong, J. Zhou, H. Wu, Y.-W. Si, and J. Zhou, “ADCD-Net: Robust Document Image Forgery Localization via Adaptive DCT Feature and Hierarchical Content Disentanglement,” ICCV 2025, pp. 19280–19289.
- **Sources:** https://openaccess.thecvf.com/content/ICCV2025/papers/Wong_ADCD-Net_Robust_Document_Image_Forgery_Localization_via_Adaptive_DCT_Feature_ICCV_2025_paper.pdf ; supplementary: https://openaccess.thecvf.com/content/ICCV2025/supplemental/Wong_ADCD-Net_Robust_Document_ICCV_2025_supplemental.pdf
- **Code:** https://github.com/KAHIMWONG/ACDC-Net
- **Method:** Adaptive fusion of RGB and DCT features using a predicted alignment score; hierarchical content disentanglement reduces text/background feature bias; a pristine prototype enhancement module models untampered background traces.
- **Evaluation:** Trained on DocTamper; evaluated on Test, FCD, and SCD cross-domain document test sets. The paper reports five principal distortion families and further crop/shift/resize tests. A separate pristine-image false-alarm test uses 1,000 images from the 2023 Tianchi competition dataset.
- **Results:** The abstract reports an average 20.79% gain over compared methods across five distortions. On the pristine-image set, reported F1 is 0.808 and false-alarm rate 0.012.
- **Limitations:** No Arabic, wallet, native screenshot, or messaging-app evaluation. Performance is specific to the document benchmark and test protocols.
- **Status:** Full paper and supplement inspected; REC-024 promoted to Include — Component evidence.

## 13. REC-050 and REC-051 — Arabic handwriting OCR workshop papers (full text; excluded)

- **REC-050 Ketaba-OCR:** Barmandah et al., NakbaNLP 2026, pp. 160–170, DOI 10.63317/3inc2znes52o. Full paper targets historical Palestinian memoir handwriting in Ruq’ah/Naskh; reports CER 0.0819/WER 0.2588 on blind per-line test and 0.0938/0.2996 on corpus-wide leaderboard. This is not receipt OCR.
- **REC-051 Mubsir OCR:** ACL metadata: Ali Adel Ali, Mona Khaled Ali, Mohamed Emad Sayed, Ibrahim Naser Mostafa; NakbaNLP 2026, pp. 273–278, DOI 10.63317/44f6f4a6cxma. Full paper evaluates historical Arabic handwriting on the NAKBA corpus, with 15,962 training crops, 2,095 annotated validation lines, and 2,671 blind competition images. Reported CER/WER: 8.59%/25.87% validation and 11.00%/31.26% blind test. ACL metadata and PDF author rendering differ for the first and fourth author names.
- **Counting decision:** Both are distinct workshop papers, but excluded from the core receipt/financial-document evidence set. Their handwriting OCR metrics must not be presented as receipt OCR performance.


## 15. REC-053 — GPT4o-Receipt (full-text charting)

- **Citation:** Y. Zhang, S. Ren, A. Raj, E. Wei, D. Ng, A. Shen, J. Xu, Y. Zhang, and E. Marotta, “GPT4o-Receipt: A Dataset and human study for AI-Generated Document Forensics,” arXiv:2603.11442v1, 2026, doi: 10.48550/arXiv.2603.11442.
- **Dataset:** 935 AI-generated receipt images from a GPT-4o structured-text plus GPT-Image-1 rendering pipeline; 300 authentic receipts from ExpressExpense and Receipt-or-Invoice public collections; 159 merchant categories; total 1,235 images.
- **Evaluation:** Five zero-shot MLLM detectors and 30 human annotators; each annotator reviewed approximately 100 images and all images were covered.
- **Reported results:** Claude Sonnet 4 F1 0.975; Gemini 2.5 Flash 0.890; Grok 4 0.870; GPT-5 Nano 0.690; LLaMA 4 Scout 0.200. Human F1 0.852 is inferred from a visual-realism score threshold of 3, not a direct binary authenticity response.
- **Interpretation:** The paper describes a visual–arithmetic asymmetry: human raters distinguish visual realism, while some MLLMs identify arithmetic/factual inconsistencies in receipt content.
- **Critical appraisal:** One generation pipeline; 300 real receipts from two external public datasets; primarily English North American/UK receipts; no Arabic, wallet UI, or messaging-app transfer test. Arithmetic/factual error rates in Table III are explicitly model assessments, not independently verified ground-truth labels. Human demographics were not systematically collected; model API results may drift.
- **Status:** Full PDF inspected; Include — Close evidence. It studies fully generated receipts, not post-capture pixel manipulation of authentic wallet screenshots.


## 16. REC-005 — ReceiptSense / CORU (full-text charting)

- **Citation:** A. Abdallah, M. Mounis, M. Abdalla, M. S. Kasem, M. Mahmoud, I. Abdelhalim, M. Elkasaby, Y. ElBendary, and A. Jatowt, “ReceiptSense: Beyond Traditional OCR -- A Dataset for Receipt Understanding,” arXiv:2406.04493v2, revised 10 Sep 2025, doi: 10.48550/arXiv.2406.04493.
- **Sources:** https://arxiv.org/html/2406.04493v2 ; https://github.com/Update-For-Integrated-Business-AI/CORU ; https://huggingface.co/datasets/abdoelsayed/CORU
- **Data:** 20,000 key-information receipts (12,600/3,700/3,700 train/validation/test); 30,000 OCR-annotated images (21,000/4,500/4,500); 10,000 item annotations (7,000/1,500/1,500); 1,265 receipt QA images with 40 questions each (50,600 QA pairs). These are separate task components and must not be summed as unique receipt photographs.
- **Language:** 53.6% Arabic, 26.2% English, 20.3% mixed language (rounded values total 100.1%).
- **Provenance/privacy:** Authors state that more than 100,000 source receipts were collected through DISCO with explicit user consent, then a four-step PII redaction process was applied. This is author-reported provenance, not a transaction-provider verification process.
- **Results:** Tesseract OCR 15.56% CER / 30.78% WER; attention-gated CNN-BiGRU 14.85% / 27.22%; specialized OCR model 7.83% / 27.24%; Azura OCR 6.39% / 25.97%. GPT-4o Receipt QA 37.7% precision, 36.4% recall, 35.0% exact match, and 29.1% contains.
- **Publication caveat:** arXiv v2 is dated 10 Sep 2025. The PDF front matter still contains placeholder ACM conference title, DOI, and ISBN fields. The project README claims acceptance/publication but no canonical proceedings record was verified in the reviewed sources. Use the arXiv citation only and do not label this a peer-reviewed ACM article.
- **License caveat:** arXiv displays CC BY 4.0 for the paper; the Hugging Face dataset card does not populate a dataset license field. Do not assume the dataset inherits the paper license.
- **Limitations:** Retail receipt OCR/understanding, not wallet screenshots; no forgery masks/labels, no messaging-app recompression, and no transaction settlement evidence. The Hugging Face viewer reports a split-format mismatch, while direct project downloads are documented.
- **Status:** Full paper and dataset documentation inspected; Include — Component evidence.

## 17. REC-011 — KITAB-Bench (full-text charting)

- **Citation:** A. Heakl, M. A. Sohail, M. Ranjan, R. Elbadry, G. S. Ahmad, M. El-Geish, O. Maher, Z. Shen, F. S. Khan, and S. Khan, “KITAB-Bench: A Comprehensive Multi-Domain Benchmark for Arabic OCR and Document Understanding,” *Findings of ACL 2025*, pp. 22006–22024, doi: 10.18653/v1/2025.findings-acl.1135.
- **Sources:** https://aclanthology.org/2025.findings-acl.1135/ ; https://aclanthology.org/2025.findings-acl.1135.pdf
- **Dataset:** 8,809 samples across nine domains and 36 subdomains, including 21 chart types. Domain counts: PDF-to-Markdown 33; layout 2,100; line detection 378; line recognition 378; table recognition 456; image-to-text 3,760; charts-to-DataFrame 576; diagram-to-JSON 226; VQA 902.
- **Data provenance:** Image-to-text combines historical, handwritten, and scene-text sources. Layout includes BCE-Arabic and DocLayNet, including financial/academic/legal/patent document layouts. Chart, diagram, table, and VQA subsets include LLM-assisted synthetic content with human/native-Arabic-speaker validation. The benchmark does not report a receipt-only subset count.
- **Results:** Authors report an average 60% CER improvement for VLMs compared with traditional OCR systems. Gemini-2.0-Flash achieves 65% accuracy on PDF-to-Markdown. Errors include Arabic numeral recognition, complex fonts, elongation, and table structure.
- **Author metadata:** ACL Anthology metadata is the canonical citation and lists the full ten author names; the PDF title page prints abbreviated/different forms for some authors (e.g., Abdullah Sohail, Rania Hossam, Ghazi Ahmad, Fahad Khan). Preserve this discrepancy in the source note.
- **Limitations:** Arabic OCR/document understanding only; no manipulation labels, wallet UI, messaging-app recompression, or transaction verification.
- **Status:** Full 19-page ACL paper inspected; Include — Component evidence.


## 18. REC-020 — LogicLens (full-text charting)

- **Citation:** F. Zeng, C. Miao, J. Huang, Z. Tan, S. Gong, X. Yu, Y. Wang, H. Tan, W. Yao, and J. Li, “LogicLens: Visual-Logical Co-Reasoning for Text-Centric Forgery Analysis,” arXiv:2512.21482v1, submitted 25 Dec 2025, doi: 10.48550/arXiv.2512.21482.
- **Primary source:** https://arxiv.org/pdf/2512.21482v1
- **Method:** 7B MLLM jointly performs detection, pixel-level grounding, and explanation using visual cues plus logical/semantic consistency checks. RealText annotations are generated through PR² (Perceiver, Reasoner, Reviewer), using public-source filtering and LLM agents.
- **Dataset:** RealText 5,397 images, including 905 dense-text images; 986-image T-SROIE receipt benchmark; T-IC13 462 images; OSFT 2,938 images; DocTamper 170,000 samples used for localization context.
- **Results:** On T-SROIE, LogicLens reports detection accuracy 98.8% and F1 99.4%, but grounding mIoU is 9.1 and grounding mF1 11.0; explanation CSS 84.9, BERTScore F1 77.0, combined macro score 62.5. This demonstrates why detection and localization must not be conflated.
- **Generalization:** T-IC13 zero-shot results report a 79.8 combined macro score; the authors claim relative gains over a specialized framework and GPT-4o.
- **Critical caveats:** RealText annotation generation is LLM-driven; dataset/model/code are announced for future public release, not included as a completed release in the reviewed source. T-SROIE is not an Arabic wallet interface; no messaging-app recompression or Arabic-script result is reported.
- **Status:** Full 11-page PDF inspected; Include — Close evidence.

## 19. REC-054 — DocTwin (full paper, supplement and release audit)

- **Citation:** Q. Yan, R. Y. Chen, C. Zhang, D. Cociorva, and X. E. Wang, “DocTwin: A Paired, Factorized Dataset for Generative Document Forgery Detection,” arXiv:2612.17277v1, submitted 10 Dec 2026, doi: 10.48550/arXiv.2612.17277.
- **Primary source:** https://arxiv.org/pdf/2612.17277
- **Project/code/data:** https://jackie-2000.github.io/doctwin.github.io/ ; https://github.com/UCSB-AI/DocTwin ; https://huggingface.co/datasets/rippleripple/DocTwin
- **Dataset:** 43,365 images, including 27,314 forgeries with genuine twins; 32,015 train, 3,726 validation, 7,624 test. Six source corpora: CORD, SROIE, WildReceipt (receipts); DocILE (business documents); XFUND (forms in seven languages); Ghega (patents/datasheets).
- **Receipt/language scope:** The three receipt corpora are CORD, SROIE, and WildReceipt. The paper does not identify an Arabic receipt corpus or mobile-wallet interface. XFUND forms are a separate seven-language source family.
- **Attack construction:** Two generators (FLUX.2-klein and Qwen-Image-Edit); F1 whole-page regeneration, F2 one-field splice, F3 semantically coupled multi-field splice. The twin protocol matches each forgery to a genuine page, reducing source/size/compression shortcuts.
- **Results:** Twelve zero-shot models and two trained models. Claude Opus 5 has average AUC 0.769 but FAR 0.326; DocTwin-Det reaches AUC 0.873 and FAR 0.061. Qwen3-VL-8B fine-tuning raises AUC 0.520→0.661 and localization accuracy 41.4%→75.3%. On the held-out generator, DocTwin-Det drops to AUC 0.65 on one-field splices and 0.68 on coupled edits. Cross-dataset AUC is 0.67 when DocTwin training transfers to a clean AIForge-Doc subset, versus 0.55 in the reverse direction.
- **Critical limitations:** Line-rectangle masks are not pixel-tight; no same-value regeneration control means the task can include synthetic pixels as well as changed values; only two generators; train uses one generator; corpus-level overlap exists across splits except SROIE and Ghega; whole-page regeneration excludes small pages and has few receipts; clean AIForge-Doc outside test has only 309 pairs and is mostly SROIE; some large images are excluded for memory limits.
- **Release note:** Project/code and dataset pages are live. DocILE source pixels are not redistributed due to source terms; the repository documents an authorized regeneration path. The Hugging Face card does not populate a dataset license field, so do not infer the dataset license from the paper's arXiv license.
- **Status:** Full paper, supplement, project page, repository and dataset card inspected; Include — Close evidence.


## 20. REC-015 — TruFor (full-text charting)

- **Citation:** F. Guillaro, D. Cozzolino, A. Sud, N. Dufour, and L. Verdoliva, “TruFor: Leveraging All-Round Clues for Trustworthy Image Forgery Detection and Localization,” CVPR 2023, pp. 20606–20615, DOI 10.1109/CVPR52729.2023.01974.
- **Full paper:** https://zenodo.org/records/8139135/files/Guillaro_TruFor_Leveraging_All-Round_Clues_for_Trustworthy_Image_Forgery_Detection_and_CVPR_2023_paper.pdf
- **Method:** RGB semantic features + Noiseprint++ noise-sensitive fingerprint; outputs localization map, global integrity score, and confidence map. Noiseprint++ self-supervised training uses pristine images and 512 editing-history pipelines; anomaly/localization and detection are separately trained.
- **Evaluation sources:** CASIAv1+, Coverage, Columbia, NIST16, DSO-1, VIPP, 2,000 sampled OpenForensics images, and 512 GLIDE-generated CocoGlide images. Classic manipulation sets collectively include 1,530 fake and 1,412 real images.
- **Reported average:** Localization F1 0.785 (best threshold) / 0.696 (fixed 0.5); image-level detection AUC 0.857 and balanced accuracy 0.781.
- **WhatsApp/Facebook robustness:** Three datasets (CASIAv1+, DSO-1, CocoGlide) were uploaded/downloaded via Facebook and WhatsApp. Fixed-threshold pixel F1: CASIAv1+ 0.716 Fb / 0.713 Wa; DSO-1 0.685 Fb / 0.465 Wa; CocoGlide 0.460 Fb / 0.461 Wa. The result is dataset-dependent and demonstrates that platform recompression can materially affect localization.
- **Limitations:** The paper explicitly says TruFor cannot detect fully generated images. It requires pixel-level supervision for the localization/anomaly map; no Arabic, wallet, receipt, or Telegram evaluation.
- **Status:** Full paper inspected; Include — Component evidence for generic image forensics and WhatsApp robustness.


## 21. REC-023 — Tampered-SROIE (publisher abstract and repository charting)

- **Citation:** Y. Wang, B. Zhang, H. Xie, and Y. Zhang, “Tampered text detection via RGB and frequency relationship modeling,” *Chinese Journal of Network and Information Security*, vol. 8, no. 3, pp. 29–40, 2022, DOI 10.11959/j.issn.2096-109x.2022035.
- **Sources:** https://github.com/wangyuxin87/Tampered_sroie ; http://www.infocomm-journal.com/cjnis/CN/abstract/article_172502.shtml
- **Dataset:** Tampered-SROIE, 986 receipt images (626 train, 360 test).
- **Method:** Separate RGB- and frequency-domain feature extractors plus a Global RGB-Frequency Relationship Module (GRM) to model authenticity relations between text instances in one image.
- **Reported result:** F-measure 95.97% for real-world text and 96.80% for tampered text; authors report a 1.13% reduction in the detection-accuracy imbalance between the classes.
- **Verification level:** Publisher abstract and official author repository inspected; full journal article not inspected. Do not claim full-text appraisal.
- **Limitations:** SROIE retail receipts, not Arabic/mobile-wallet interfaces; no verified WhatsApp/Telegram test or transaction-provider validation; reuse license is not clear from the repository README.
- **Relationship:** LogicLens REC-020 later uses T-SROIE (986 images); it is a separate study, not a duplicate.
- **Status:** Include — Close/component evidence at abstract/repository verification level.
