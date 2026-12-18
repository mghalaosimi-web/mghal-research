# Full-Text and Primary-Source Verification: Screenshot and Document Forgery Benchmarks

**Audit date:** 2026-12-18  
**Scope:** REC-006 (DocTamper / DTD), REC-008 (STFD / STFL-Net), REC-015 (TruFor), and cross-checks against the NeurIPS 2025 FSTS paper.

## 1. REC-006 — DocTamper / Document Tampering Detector

**Canonical source:** Chenfan Qu et al., “Towards Robust Tampered Text Detection in Document Image: New Dataset and New Solution,” CVPR 2023, DOI 10.1109/CVPR52729.2023.00575.  
**Primary full text:** https://openaccess.thecvf.com/content/CVPR2023/papers/Qu_Towards_Robust_Tampered_Text_Detection_in_Document_Image_New_Dataset_CVPR_2023_paper.pdf

### Verified from the full CVF paper
- The paper introduces DTD, combining visual-domain and frequency-domain features; its Frequency Perception Head uses DCT coefficients.
- It proposes Curriculum Learning for Tampering Detection (CLTD), gradually increasing JPEG compression difficulty during training.
- DocTamper is reported as 170,000 document images, with English (95,000) and Chinese (75,000).
- The dataset includes copy-move, splicing, and generation manipulations.
- The paper describes 50,562 source document images collected from public websites and datasets, then applies selective tampering synthesis.
- Its reported split includes 120,000 training images, 30,000 general test images, and two cross-domain test sets (2,000 and 18,000).
- Evaluation includes T-SROIE; the paper itself notes compression can conceal tampering clues and that repeated compression can affect forensic traces.

### Relevance and limitations
This is strong component evidence for document text-forgery localization, compression-aware training, and the need for cross-domain testing. The language coverage stated in the paper is English and Chinese, not Arabic. The source corpus includes document types such as invoices and receipts, but the paper does not establish a mobile-wallet screenshot subset. It must not be described as a wallet-payment benchmark.

## 2. REC-008 — STFD / STFL-Net smartphone screenshot text forgery

**Canonical paper:** Zeqin Yu, Bin Li, Yuzhen Lin, Jinhua Zeng, and Jishen Zeng, “Learning to Locate the Text Forgery in Smartphone Screenshots,” ICASSP 2023, pp. 1–5.  
**IEEE record:** https://ieeexplore.ieee.org/document/10095070/  
**Official author project and dataset documentation:** https://github.com/ZeqinYu/STFL-Net  
**Dataset card:** https://huggingface.co/datasets/Zegkim/STFD  
**Author publication page:** https://zeqinyu.github.io/aboutme/

### Verified facts
- The official author repository identifies STFL-Net as the implementation and STFD as the dataset associated with the ICASSP 2023 paper.
- The dataset contains real-device screenshots from Android, HarmonyOS, iOS, and Windows.
- Documented screenshot scenes include chat, social media, mobile payment, e-commerce, online banking, maps/transportation, web browsing, system interfaces, and documents.
- The official repository documents five manipulation categories: copy-move, splicing, removal, insertion, and replacement, with corresponding pixel-level masks.
- The NeurIPS 2025 FSTS paper independently reports STFD as 4,094 images and 30,269 cropped patches, and explicitly describes the dataset as including money-transfer receipts among its real-world screenshot scenarios.
- The dataset card says the dataset was publicly released in March 2026 and asks academic users to contact the authors for an extraction password. The current official GitHub README additionally publishes the archive extraction password directly. The Hugging Face card declares CC-BY-4.0 metadata, while the same card says academic-research use and asks users not to redistribute the images; the practical redistribution restriction and license metadata should be reconciled with the authors before any republication. This review does not redistribute dataset images.
- The ICASSP 2023 paper's IEEE publisher page is accessible as metadata/abstract, while the direct IEEE full-paper URL was not accessible in this audit. The official code/dataset documentation and the NeurIPS 2025 paper provide corroborating details, but do not substitute for complete charting of the original ICASSP paper.

### Relevance and limitations
STFD is the closest direct screenshot-forgery dataset found in this recovery pass because its documented screenshot scenarios explicitly include mobile payment and money-transfer receipts. It supports the existence of real-world smartphone screenshot text-forgery localization research. However, the inspected sources do not identify Arabic-script or Yemen-specific wallet coverage, nor do they report a controlled WhatsApp/Telegram recompression benchmark. Do not infer either from the presence of mobile-payment scenes.

## 3. REC-015 — TruFor

**Canonical paper:** Fabrizio Guillaro et al., “TruFor: Leveraging All-Round Clues for Trustworthy Image Forgery Detection and Localization,” CVPR 2023, pp. 20606–20615, DOI 10.1109/CVPR52729.2023.01974.  
**Open full-paper copy:** https://zenodo.org/records/8139135  
**IEEE record:** https://ieeexplore.ieee.org/document/10205460/  
**Official implementation:** https://github.com/grip-unina/TruFor

### Retrieval correction
The Gemini handoff classified REC-015 as paywalled/not retrieved. This was incorrect: Zenodo provides an openly downloadable 1.5 MB copy of the CVPR 2023 conference paper under CC BY 4.0. The full arXiv HTML paper, IEEE record, and Zenodo copy have since been charted, including the WhatsApp/Facebook robustness table and limitations.

### Methodological relevance and limitations
TruFor fuses high-level RGB features with a learned noise-sensitive fingerprint and produces a pixel-level localization map, whole-image integrity score, and reliability map. It is a general image-forgery baseline, not a specialized Arabic receipt or screenshot model. Its performance must be assessed on the target-domain datasets rather than assumed to transfer.

## 4. PRISMA and status implications

REC-015 is now full-text charted. REC-006 has an open CVF PDF and has been inspected at full-text level for its dataset, method, and compression sections. REC-008 remains an IEEE publisher record with full abstract and limited page content plus official repository/dataset documentation; the complete original ICASSP PDF has not been retrieved, so do not mark the original paper as fully charted.

The 25 records described in the Gemini report are not all demonstrably “reports sought.” The handoff's 13 title/abstract Includes are the candidates retained for full-text retrieval; the other 12 are still “Awaiting classification.” Therefore 25 must not be placed in the PRISMA “reports sought” box unless a report-level retrieval attempt is documented for every one of those 25. Maintain separate columns for screening decision, report sought, full-text retrieved, full-text assessed, and final eligibility.

## 5. Source links
- CVF full text for DocTamper/DTD: https://openaccess.thecvf.com/content/CVPR2023/papers/Qu_Towards_Robust_Tampered_Text_Detection_in_Document_Image_New_Dataset_CVPR_2023_paper.pdf
- NeurIPS 2025 FSTS proceedings record: https://proceedings.neurips.cc/paper_files/paper/2025/hash/df34ea73a7e2108b816194200f1442be-Abstract-Datasets_and_Benchmarks_Track.html
- NeurIPS 2025 FSTS paper PDF: https://proceedings.neurips.cc/paper_files/paper/2025/file/df34ea73a7e2108b816194200f1442be-Paper-Datasets_and_Benchmarks_Track.pdf
- STFD official project: https://github.com/ZeqinYu/STFL-Net
- STFD dataset card: https://huggingface.co/datasets/Zegkim/STFD
- TruFor open conference paper record: https://zenodo.org/records/8139135


## 6. REC-006 quantitative results charted from the CVF full text

The paper reports the following DTD results in its comparison table (Table 4):

| Evaluation set | Precision | Recall | F-score |
|---|---:|---:|---:|
| DocTamper general test | 0.814 | 0.771 | 0.792 |
| DocTamper-FCD cross-domain | 0.849 | 0.786 | 0.816 |
| DocTamper-SCD cross-domain | 0.745 | 0.762 | 0.754 |

These are author-reported results under the paper's own experimental protocol, not independent replications. The same paper evaluates compression settings using JPEG quality-factor conditions and reports DTD IoU of 0.83 (Q75) and 0.89 (Q90) on the general test set; 0.75 and 0.83 on FCD; and 0.69 and 0.78 on SCD (Table 7). The authors' setup uses random compression one to three times and quality factors in the 75–100 range during training/evaluation. This is controlled JPEG compression augmentation, not a direct simulation of WhatsApp or Telegram pipelines.

**Interpretation:** The results support compression-aware model training and cross-domain evaluation as methodological considerations. They do not support a claim that DTD is robust to messaging-app recompression, Arabic script, or mobile-wallet receipt formats. The FCD/SCD performance gap also illustrates that performance differs by domain; the general test result should not be treated as universal.

**Evidence location:** CVF paper PDF, Table 4 and Table 7; see https://openaccess.thecvf.com/content/CVPR2023/papers/Qu_Towards_Robust_Tampered_Text_Detection_in_Document_Image_New_Dataset_CVPR_2023_paper.pdf


## 7. REC-015 full-text charting — TruFor (CVPR 2023)

**Primary full text:** arXiv:2212.10957 (the same CVPR 2023 work); publisher DOI 10.1109/CVPR52729.2023.01974. The full HTML paper was inspected, including method, training/testing setup, main benchmark tables, social-network robustness analysis, and limitations.

### Study design and method
- **Task:** General image-forgery detection and pixel-level localization, not document- or receipt-specific detection.
- **Architecture:** RGB input is fused with Noiseprint++, a learned noise-sensitive fingerprint. The model outputs (1) an anomaly/localization map, (2) a per-pixel confidence/reliability map, and (3) a global integrity score.
- **Noiseprint++ training:** 24,757 pristine images from Flickr and DPReview, representing 1,475 camera models and 43 brands. Patch-level training uses 64×64 crops and contrastive learning.
- **Training/evaluation:** Localization and confidence/detection components are trained in separate phases using datasets associated with CAT-Net v2. The authors state that comparison methods were selected with available code/pretrained models and test sets disjoint from training datasets.
- **Main test collection:** CASIA v1, Coverage, Columbia, NIST16, DSO-1, VIPP, OpenForensics (2,000 sampled images), and CocoGlide (512 diffusion-edited images). The six conventional manipulation datasets together contain 1,530 fake and 1,412 real images.

### Social-network recompression / resizing results
The authors explicitly test images uploaded to Facebook and WhatsApp, using CASIAv1, DSO-1, and CocoGlide. Table 4 reports fixed-threshold pixel-level F1:

| Test dataset | Facebook | WhatsApp |
|---|---:|---:|
| CASIAv1 | 0.716 | 0.713 |
| DSO-1 | 0.685 | 0.465 |
| CocoGlide | 0.460 | 0.461 |

In the same table, TruFor outperforms the three compared methods (IF-OSN, CAT-Net v2, MVSS-Net) on these six dataset/platform combinations. The paper describes the degradation context as compression and resizing after social-network upload. These values are **author-reported fixed-threshold F1 scores**, not results from a wallet-receipt or Arabic-script benchmark.

For the broader image-level detection task, the authors report average AUC 0.857 and balanced accuracy 0.781 across their benchmark table. Threshold selection is a material concern: the paper notes that accuracy is sensitive to the chosen threshold and that a suitable calibration dataset is needed.

### Limitations and transferability
- The test images are general image-forgery datasets and a diffusion-generated image set, not mobile-wallet receipts.
- The WhatsApp/Facebook experiment demonstrates that social-network post-processing can be evaluated directly; it does not establish performance on screenshots, Arabic text, Yemeni wallet interfaces, or every sharing mode/version.
- The paper states that TruFor cannot detect fully generated images and that its anomaly/detection components are trained in separate phases requiring pixel-level supervision.
- A high benchmark score on these source datasets must not be presented as a predicted accuracy for the target review domain.

### Review-level interpretation
TruFor is now more than a generic baseline in the evidence map: it is a directly relevant methodological precedent for testing image-forgery localization after WhatsApp/Facebook transformations. However, it remains **adjacent evidence** for this review because the evaluated data are not Arabic mobile-wallet receipt screenshots. This narrows the gap statement: social-network laundering has been studied for general image forensics, while the reviewed evidence still does not establish the same controlled evaluation for Arabic wallet screenshots with independent transaction ground truth.

**Primary source locations:** https://arxiv.org/abs/2212.10957 ; https://doi.org/10.1109/CVPR52729.2023.01974 ; https://zenodo.org/records/8139135.


## 8. STFD dataset-access clarification — official repository cross-check

A later check of the official STFL-Net GitHub README found that it publicly lists the archive extraction password, whereas the Hugging Face dataset card still instructs academic users to request the password by email. Record both instructions rather than claiming that the password is unavailable. The repository also documents the exact five folder categories (copy-move, splicing, removal, insertion, replacement), each with tampered images and corresponding binary masks. The dataset card's CC-BY-4.0 metadata appears alongside a request not to redistribute the images; before reuse or redistribution, seek clarification from the dataset authors. The review itself does not copy or redistribute the dataset.

**Official access references:** https://github.com/ZeqinYu/STFL-Net ; https://huggingface.co/datasets/Zegkim/STFD


## 9. Cross-reference to the AIForge-Doc release audit

The official AIForge-Doc v1.0.2 and v2.0.2 dataset-card audit is maintained separately at `analysis/source-note-aiforgedoc-release-audit-and-new-forensics-2026-12-18.md`. It supersedes the original v1 source-count/baseline interpretation in the early handoff: current v1.0.2 contains 3,970 paired images; v1.0.0 had serious authentic-pair leakage; original paper baseline metrics are not directly comparable to corrected releases. REC-031's v2 zero-shot evaluation uses the full paired dataset, not only the 613-pair test split, and the self-judge metric is binary balanced accuracy.

The same audit note charts REC-033 EviForensics, REC-034 SC-RF, and REC-035 SEED. See the supplementary charting file for structured fields and the access log for retrieval status.


## 10. STFD author-site and dataset-release cross-check — 18 December 2026

The STFD author page and official STFL-Net repository were rechecked. The authors state that STFD was publicly released on **6 March 2026**. The repository publishes the archive extraction password, while the Hugging Face dataset card still asks academic users to request access details by email. The repository lists real-device screenshots across Android, HarmonyOS, iOS, and Windows, in PNG/JPEG formats, and scenes including chat, social media, mobile payment, e-commerce, online banking, maps/transport, web browsing, system interfaces, and documents. It lists five manipulations: copy-move, splicing, removal, insertion, and replacement, each with tampered images and binary masks.

The author page also states that parts of STFD were used in the 2022 Real-World Image Forgery Detection Challenge and that a portion was used in the ICDAR 2023 DTT image challenges, although those organizers did not publicly disclose the dataset source. Treat this as an **author-reported possible benchmark-overlap warning**, not independently verified leakage. It should be checked when interpreting results from those challenge datasets or any later benchmark that may reuse them.

The IEEE Xplore record provides the full abstract and metadata, but the complete original ICASSP paper PDF was not retrieved in this pass. The full-text access log must therefore keep REC-008 as **partial primary-source access**, not fully charted.

**Primary sources:** https://zeqinyu.github.io/aboutme/ ; https://github.com/ZeqinYu/STFL-Net ; https://ieeexplore.ieee.org/abstract/document/10095070/ ; https://huggingface.co/datasets/Zegkim/STFD
