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
- **Dataset access/licensing caution:** The official repository and Hugging Face dataset card describe the STFD release. The dataset card metadata displays CC-BY-4.0, while accompanying text says academic research use and requests that images not be redistributed. These terms must be reconciled from the actual dataset license and repository before reuse or redistribution.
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
