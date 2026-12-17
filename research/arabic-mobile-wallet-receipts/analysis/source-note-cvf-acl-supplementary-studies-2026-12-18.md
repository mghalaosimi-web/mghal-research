# Supplementary Primary-Source Audit: CVF and ACL Records — 18 December 2026

**Scope:** Full-text review of newly surfaced CVF Open Access and ACL Anthology papers, plus reconciliation of the previously pending ADCD-Net record. This note records source facts and transferability limits; it does not create final PRISMA totals.

## REC-042 — Gardella et al., scanned-document character insertion forensics

**Canonical source:** Marina Gardella, Julieta Umpierrez, Antoine Tadros, Seginus Mowlavi, Natalia Bottaioli, Diego Belzarena, Gabriele Facciolo, Roy Y. He, Jean-Michel Morel, and Rafael Grompone von Gioi, “Scanned documents forensics: detecting inserted characters through noise and chromatic artifacts,” ICCV 2025 Workshops, VisionDocs, pp. 7574–7584.

- **Primary full text:** https://openaccess.thecvf.com/content/ICCV2025W/VisionDocs/papers/Gardella_Scanned_documents_forensics_detecting_inserted_characters_through_noise_and_chromatic_ICCVW_2025_paper.pdf
- **Code:** https://github.com/julietaumpierrez/Scanned-documents-forensics
- **Design:** Word-level evaluation of two methods for detecting digitally inserted characters in scanned documents. One models local intensity/noise distributions; the other exploits chromatic artifacts associated with the scanner optics.
- **Dataset:** SUPATLANTIQUE retouching subset only; 34 scanned document images at 2481 × 3471 pixels, obtained using 11 flatbed scanners; 6,229 words. The parent collection also includes copy-move and splicing subsets, but this experiment used retouching because it contains inserted-character manipulations.
- **Reported results:** Noise method: F1 0.3485, precision 1.0000, accuracy 0.9544, recall 0.2988. Chromatic method: F1 0.6286, precision 0.9608, accuracy 0.9584, recall 0.5684. TruFor in the same table: F1 0.2828, precision 0.4850, accuracy 0.8921, recall 0.3676.
- **Interpretation:** The chromatic method had two false detections; the noise method reported none, but recall was lower. The high accuracy must be read alongside class imbalance and word-level evaluation.
- **Limitations:** Small document count; one scanned-document corpus and one forgery subset; scanner-specific acquisition traces; color-dependent chromatic assumptions; text-region extraction can merge adjacent words; not a native screenshot, messaging-app, Arabic, or wallet experiment.
- **Decision:** Include as component evidence for scanned-document text insertion, not direct wallet-screenshot evidence.

## REC-043 — Qu et al., DanceText and DS-Net

**Canonical source:** Chenfan Qu, Yiwu Zhong, Xuekang Zhu, Junchi Li, Changjiang Jiang, Jian Liu, and Lianwen Jin, “Detect Any AI-Counterfeited Text Image,” CVPR 2026.

- **Primary full text:** https://openaccess.thecvf.com/content/CVPR2026/papers/Qu_Detect_Any_AI-Counterfeited_Text_Image_CVPR_2026_paper.pdf
- **Supplementary material:** https://openaccess.thecvf.com/content/CVPR2026/supplemental/Qu_Detect_Any_AI-Counterfeited_CVPR_2026_supplemental.pdf
- **Code and dataset:** https://github.com/qcf-568/DanceText
- **Design:** Large-scale AI-counterfeited text-image dataset and DS-Net model for image-level classification plus region-level localization. The pipeline includes full-image generation, regional editing, and regional removal.
- **Dataset figures reported in the paper:** 144,657 authentic text images from 108 categories; 793,731 counterfeit images and 1,160,762 counterfeit text instances; eight test subsets. The table lists 65 forgery methods and six languages. Arabic is explicitly among the six languages shown in Figure 1. The paper also reports 12,000 manually created real-world counterfeits using four commercial applications (Meitu, CamScanner, WPS, and Quark).
- **Receipt relevance:** A photographed paper receipt is shown as an example in the generation pipeline. The inspected paper does not provide a separately quantified receipt-only or mobile-wallet subset, nor an Arabic-wallet result. Do not describe this as a wallet-receipt benchmark.
- **Generalization findings:** Performance decreases under cross-generator and cross-language evaluation, especially for localization; results are weakest on counterfeits made with real-world software/apps. These findings are important cautions against assuming that in-domain benchmark performance transfers to unseen generators, languages, or app post-processing.
- **Internal reporting inconsistency:** The paper states “48 distinct generators” in one passage, while Figure 1/Table 1 and the dataset highlights state 49. The construction section enumerates 45 text-image generators plus four commercial applications, which is consistent with 49 total sources if the four apps are counted. Preserve this discrepancy rather than silently choosing one number.
- **Language clarification:** DanceText is multilingual and includes Arabic; a statement in the paper's motivation section about prior datasets being English-only describes limitations of earlier resources, not the language coverage of DanceText itself. The paper does not report an Arabic-specific sample count in the inspected main text.
- **Decision:** Include as close evidence for modern AI-counterfeited text images and cross-language generalization; not direct evidence for Arabic mobile-wallet receipts.

## REC-044 — Guan et al., FR³ financial receipt restoration and reasoning

**Canonical source:** Bochen Guan et al., “NTIRE 2026 Challenge on End-to-End Financial Receipt Restoration and Reasoning from Degraded Images: Datasets, Methods and Results,” CVPR 2026 Workshops.

- **Primary full text:** https://openaccess.thecvf.com/content/CVPR2026W/NTIRE/papers/Guan_NTIRE_2026_Challenge_on_End-to-End_Financial_Receipt_Restoration_and_Reasoning_CVPRW_2026_paper.pdf
- **Dataset:** The paper reports 200 validation groups and 1,000 degraded test receipt images. Receipt content was manually designed, physically printed, and photographed with smartphones; controlled degradations such as blur, noise, fading, and reflections were then introduced. These are not records of real financial transactions.
- **Task:** Restore degraded receipt images and answer calculation-oriented financial questions. Evaluation includes restoration metrics (PSNR, SSIM, LPIPS) and financial-answer accuracy. The challenge reports more than 60 registrations and 15 teams entering final testing.
- **Relevance:** A valuable receipt-image restoration and financial reasoning resource, but it does not label forged receipts or evaluate manipulation detection. Its clean/degraded pairs can inform image-quality and OCR-preservation research, not authenticity decisions.
- **Decision:** Include as adjacent receipt-processing component evidence; exclude from the forgery-detector evidence subset.

## REC-024 — Wong et al., ADCD-Net

**Canonical source:** Kahim Wong, Jicheng Zhou, Haiwei Wu, Yain-Whar Si, and Jiantao Zhou, “ADCD-Net: Robust Document Image Forgery Localization via Adaptive DCT Feature and Hierarchical Content Disentanglement,” ICCV 2025, pp. 19280–19289.

- **Primary full text:** https://openaccess.thecvf.com/content/ICCV2025/papers/Wong_ADCD-Net_Robust_Document_Image_Forgery_Localization_via_Adaptive_DCT_Feature_ICCV_2025_paper.pdf
- **Supplementary material:** https://openaccess.thecvf.com/content/ICCV2025/supplemental/Wong_ADCD-Net_Robust_Document_ICCV_2025_supplemental.pdf
- **Code:** https://github.com/KAHIMWONG/ACDC-Net
- **Method:** Fuses RGB and DCT forensic traces with an adaptive DCT contribution score intended to mitigate block-alignment disruption; adds hierarchical content disentanglement (HCD) and a pristine prototype enhancement (PPE) module.
- **Evaluation:** Trained on DocTamper and evaluated on the Test, FCD, and SCD cross-domain sets. The paper evaluates five main degradation families and additional crop/shift/resize alignment disruptions; it also tests false alarms on 1,000 pristine documents from the 2023 Tianchi competition dataset.
- **Reported results:** The abstract reports a 20.79% average gain over the compared state-of-the-art methods across five distortion types. On the pristine-image test, the reported F1 is 0.808 and false-alarm rate is 0.012. The paper reports that adaptive DCT modulation limits performance declines under crop/shift/resize relative to DTD.
- **Limitations:** General document-forgery benchmark, not Arabic or wallet-specific; no messaging-app transfer test; cross-domain test sets are not mobile-wallet interfaces. The paper's headline average should be interpreted within its own datasets and protocols.
- **Decision:** Promote REC-024 to Include — Component evidence; full text and supplementary material inspected.

## REC-050 — Ketaba-OCR at AR-MS NakbaNLP 2026

**Canonical source:** Hassan Barmandah, Fatimah Emad Eldin, Khloud Al Jallad, and Omer Nacar, “Ketaba-OCR at AR-MS NakbaNLP 2026: Efficient Adaptation of Vision-Language Models for Handwritten Recognition,” Proceedings of the 2nd International Workshop on Nakba Narratives as Language Resources @ LREC 2026, pp. 160–170, DOI 10.63317/3inc2znes52o.

- **ACL record:** https://aclanthology.org/2026.nakbanlp-1.21/
- **Full PDF:** https://aclanthology.org/2026.nakbanlp-1.21.pdf
- **Full text inspected:** The work targets historical Palestinian memoir handwriting in Ruq’ah and Naskh, not receipts or financial documents. It applies LoRA/QLoRA to a pretrained Arabic-English handwritten-text-recognition model and reports CER 0.0819 / WER 0.2588 on a blind per-line test and CER 0.0938 / WER 0.2996 on the official corpus-wide leaderboard.
- **Decision:** Exclude from the core receipt/screenshot evidence set; retain only as out-of-scope Arabic handwriting OCR context. It must not be used to claim receipt OCR performance.

## REC-051 — Mubsir OCR at AR-MS NakbaNLP 2026

**ACL metadata:** “Not Gemma at AR-MS NakbaNLP 2026: Mubsir OCR: End-to-End Recognition of Arabic Handwritten Text,” Ali Adel Ali, Mona Khaled Ali, Mohamed Emad Sayed, and Ibrahim Naser Mostafa, Proceedings of the 2nd International Workshop on Nakba Narratives as Language Resources @ LREC 2026, pp. 273–278, DOI 10.63317/44f6f4a6cxma.

- **ACL record:** https://aclanthology.org/2026.nakbanlp-1.42/
- **Full PDF:** https://aclanthology.org/2026.nakbanlp-1.42.pdf
- **Full text inspected:** The paper evaluates historical Arabic handwriting on the NAKBA corpus: 15,962 training line crops, 2,095 annotated validation lines, and a separate 2,671-image blind competition set. It reports 8.59% CER / 25.87% WER on the annotated validation set and 11.00% CER / 31.26% WER on the blind set.
- **Metadata caution:** The ACL Anthology metadata and PDF author block differ in the rendering of the first and fourth author names. The ACL canonical metadata is preserved in the screening record; do not silently reconcile the variants.
- **Decision:** Exclude from the core receipt/screenshot evidence set; retain only as out-of-scope Arabic handwriting OCR context. It must not be used to claim receipt OCR performance.

## Cross-record interpretation

These full-text sources add three different evidence roles: scanned-document character insertion forensics (REC-042), broad AI-counterfeited text-image detection with multilingual coverage (REC-043), and financial-receipt restoration/reasoning (REC-044). REC-024 adds a full-text document-localization method with explicit crop/resize robustness. REC-050 and REC-051 are verified Arabic handwriting OCR papers but do not address receipts, financial documents, or screenshot manipulation and are therefore excluded from the core evidence set.

None of these papers validates whether an Arabic mobile-wallet transaction occurred. Image manipulation localization, text recognition, receipt restoration, and transaction truth remain separate claims. A screenshot must not be treated as standalone proof of payment; transaction status requires independent authoritative provider-side evidence.
