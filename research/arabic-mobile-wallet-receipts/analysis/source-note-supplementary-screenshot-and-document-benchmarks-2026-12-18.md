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
- The dataset card says the dataset was publicly released in March 2026 and asks academic users to contact the authors for an extraction password. Its card declares CC-BY-4.0; the access procedure should still be respected.
- The ICASSP 2023 paper's IEEE publisher page is accessible as metadata/abstract, while the direct IEEE full-paper URL was not accessible in this audit. The official code/dataset documentation and the NeurIPS 2025 paper provide corroborating details, but do not substitute for complete charting of the original ICASSP paper.

### Relevance and limitations
STFD is the closest direct screenshot-forgery dataset found in this recovery pass because its documented screenshot scenarios explicitly include mobile payment and money-transfer receipts. It supports the existence of real-world smartphone screenshot text-forgery localization research. However, the inspected sources do not identify Arabic-script or Yemen-specific wallet coverage, nor do they report a controlled WhatsApp/Telegram recompression benchmark. Do not infer either from the presence of mobile-payment scenes.

## 3. REC-015 — TruFor

**Canonical paper:** Fabrizio Guillaro et al., “TruFor: Leveraging All-Round Clues for Trustworthy Image Forgery Detection and Localization,” CVPR 2023, pp. 20606–20615, DOI 10.1109/CVPR52729.2023.01974.  
**Open full-paper copy:** https://zenodo.org/records/8139135  
**IEEE record:** https://ieeexplore.ieee.org/document/10205460/  
**Official implementation:** https://github.com/grip-unina/TruFor

### Retrieval correction
The Gemini handoff classified REC-015 as paywalled/not retrieved. This is incorrect as a general availability statement: Zenodo provides an openly downloadable 1.5 MB copy of the CVPR 2023 conference paper under CC BY 4.0. The record is therefore **retrievable**. The existence of an open copy does not mean its full methodological and result tables have already been charted in this review.

### Methodological relevance and limitations
TruFor fuses high-level RGB features with a learned noise-sensitive fingerprint and produces a pixel-level localization map, whole-image integrity score, and reliability map. It is a general image-forgery baseline, not a specialized Arabic receipt or screenshot model. Its performance must be assessed on the target-domain datasets rather than assumed to transfer.

## 4. PRISMA and status implications

The retrieval correction changes the access classification of REC-015 from “not retrieved/paywalled” to “full-text copy available; detailed extraction pending.” REC-006 has an open CVF PDF and has been inspected at full-text level for its dataset, method, and compression sections. REC-008 remains a publisher-metadata/abstract plus official repository/dataset-documentation review; do not mark its original conference paper as fully charted.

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
