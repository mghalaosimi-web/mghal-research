# Detecting Manipulated Arabic Mobile-Wallet Receipt Screenshots: A Preliminary Evidence Map of Image Forensics, Arabic OCR, and Messaging-App Recompression

**العنوان العربي:** كشف التلاعب في لقطات شاشة إيصالات المحافظ الإلكترونية العربية: خريطة أدلة أولية لتقنيات الأدلة الجنائية الرقمية والتعرف الضوئي على الحروف وضغط الصور عبر تطبيقات التراسل

**Author:** Mohammed Ghaleb Alaosimi  
**Affiliation:** Department of Information Technology, Al-Manar University College, Yemen  
**Email:** m.gh.alaosimi@gmail.com  
**ORCID:** https://orcid.org/0009-0000-6007-3170  
**ROR:** https://ror.org/00fnphk74

**Article classification:** Preliminary Evidence Map / Scoping Review Protocol (PRISMA-ScR); not a completed scoping review.  
**Journal:** The Journal on Cybercrime and Digital Investigations (CybIN), CECyF  
**Submission:** #59 — submitted 2026-12-24; awaiting editorial update of Contributors metadata and replacement of file #158 with anonymised file #171.  
**Reporting framework:** PRISMA-ScR  
**Citation style:** IEEE

## Abstract

### Background
Screenshots of mobile-wallet receipts are frequently treated as visual evidence of digital payments, yet an image of a receipt is not itself an authoritative transaction record. Editing, recompression, resizing, cropping, and text-rendering effects may complicate visual inspection. Arabic-language interfaces introduce additional text-recognition and layout challenges. Existing Arabic OCR surveys describe script-specific recognition issues, while a recent multi-domain benchmark provides a newer evaluation resource for Arabic document understanding [2], [3].

### Objective
This preliminary evidence map identifies and organizes research relevant to detecting manipulation in Arabic mobile-wallet receipt screenshots, focusing on digital image forensics, Arabic optical character recognition (OCR), transformations introduced by messaging applications, and semantic or structural validation.

### Methods
This preliminary evidence map was assembled through targeted discovery and source-level verification of accessible scholarly papers, official proceedings, dataset documentation, and selected technical disclosures. The currently charted records were characterized by task, data source, language, acquisition pathway, manipulation type, evaluation design, and relevance to Arabic mobile-wallet screenshots. This work is not yet a completed scoping review: comprehensive database searching, deduplication, independent screening, full-text eligibility assessment, and final data charting remain incomplete. No final PRISMA-ScR flow or included-study count is therefore reported.

### Results
The sources identified to date provide separate components for smartphone screenshot text-forgery localization, receipt and document manipulation, Arabic OCR and receipt understanding, AI-generated document detection, and messaging-related image transformations. The closest screenshot-forensics evidence includes STFD/FSTS, while receipt-specific resources such as Find it again! and Tampered-SROIE are based on scanned retail receipts. Arabic OCR resources support text recognition and field extraction but do not supply validated wallet-screenshot forgery labels. TruFor reports WhatsApp robustness results on general image-forgery datasets, not Arabic payment receipts. No verified source in the current evidence map establishes an end-to-end system validated on Arabic mobile-wallet screenshots after controlled messaging-app transfer and against authoritative transaction records. A final included-study count is not reported because the full search and screening workflow is not closed.

### Conclusions
The evidence supports a layered research design combining image-integrity analysis, Arabic OCR, structural checks, and independent provider-side transaction verification. The central gap is the lack of demonstrated validation at the intersection of Arabic wallet interfaces, realistic manipulation, and messaging-app transformations in the currently mapped sources. A screenshot alone cannot establish that a payment was completed.

**Keywords:** mobile wallets; receipt screenshots; image forensics; image manipulation; Arabic OCR; document analysis; messaging applications; recompression; scoping review; PRISMA-ScR.


## 1. Introduction

### 1.1 Background and problem context
Mobile-wallet services have made digital payment interactions increasingly visible through application interfaces and transaction notifications. In everyday communication, a screenshot of a payment receipt may be shared with another person as an indication that a transfer has been initiated or completed. The evidential status of such an image requires careful treatment: a screenshot records rendered visual content, not necessarily the underlying state of the payment system.

An image can be manipulated at different stages. Text or graphical elements may be altered before a screenshot is captured; an existing screenshot may be edited afterward; or an image may be cropped, resized, recompressed, or forwarded through a service that changes its pixel data and metadata. These operations can remove, weaken, or introduce artifacts relevant to forensic analysis. Consequently, a reliable assessment cannot depend on a single visual cue.

### 1.2 The Arabic-language dimension
Arabic receipt interfaces may combine right-to-left text with left-to-right numbers, Latin identifiers, currency symbols, and brand elements. Arabic character joining, contextual glyph shaping, optional diacritics, Arabic-Indic and Western digits, and mixed-direction strings can affect OCR and downstream field extraction. A system that recognizes isolated Arabic text accurately may still fail to extract structured transaction fields in the correct order or associate a value with the correct label.

### 1.3 The transformation problem
Messaging and social platforms may resize or recompress images, strip metadata, or generate derivative copies. The exact behavior depends on the application, settings, file type, upload pathway, and version. Therefore, forensic conclusions derived from an original image may not transfer directly to a forwarded copy. The review will chart studies that measure these transformations rather than assume uniform behavior across platforms.

### 1.4 Why a layered approach is needed
Image-forensic analysis, OCR, semantic validation, and independent transaction verification answer different questions. Image forensics examines whether visual data contains signs consistent with manipulation. OCR extracts text but does not establish that the text is genuine. Semantic checks assess whether fields are internally coherent but can be defeated by a carefully constructed forgery. Independent verification through an authorized wallet provider or transaction system addresses whether a transaction actually exists. These layers should be considered complementary, not interchangeable.

### 1.5 Review rationale
Relevant evidence may be dispersed across image forensics, document analysis, Arabic language technology, mobile interface research, and digital payment verification. A scoping review is appropriate for mapping the range of methods, datasets, evaluation conditions, and gaps before proposing any future empirical system. The review will not claim that a detector can conclusively prove payment from a screenshot alone.

### 1.6 Distinguishing authenticity, integrity, and transaction truth

The terms *authenticity*, *integrity*, and *transaction truth* are related but should not be used as synonyms. In this review, image integrity refers to whether the available file appears to have undergone alteration after a defined point in its lifecycle. Image authenticity concerns whether the visual content is plausibly attributable to the claimed capture or production process. Transaction truth concerns whether the represented payment event actually occurred and reached the state claimed by the receipt.

A forensic method may identify an inconsistency in an image without identifying who created it, why it was changed, or whether the underlying payment occurred. Conversely, an authentic screenshot may still represent a pending, failed, reversed, or otherwise non-final transaction state. The meaning of labels such as “sent,” “completed,” “successful,” or their Arabic equivalents depends on the wallet provider's transaction model and interface semantics. A receipt-like image therefore cannot independently establish settlement or finality.

The review will treat these as separate propositions. Studies that detect pixel-level manipulation will be mapped to image integrity; studies that establish provenance or capture history will be mapped to authenticity; and studies that connect a receipt to an authoritative transaction record will be mapped to transaction verification. This separation prevents a common inferential error: treating a successful image classifier as a payment-verification system.

### 1.7 Threat model for receipt-like screenshots

The object of analysis is not limited to a single edit operation. A receipt screenshot may pass through a sequence of capture, editing, export, resizing, forwarding, downloading, and re-capture operations. The review therefore uses a lifecycle-oriented threat model.

**Pre-capture interface manipulation** refers to changes made to the application environment or rendered interface before the screenshot is created. Examples at the conceptual level include modified display content, altered templates, or a simulated interface. A screenshot of such an interface may be internally consistent at the pixel level because the manipulation occurred before capture.

**Post-capture pixel editing** refers to changes made to an existing screenshot. These may affect a transaction amount, recipient label, date, reference identifier, status indicator, or other region. The relevant forensic question is whether the edited region or its boundary exhibits traces inconsistent with the surrounding image and its processing history.

**Compositing and substitution** refer to combining content from different sources or replacing a region while attempting to preserve the appearance of a single coherent screen. General image-tampering literature identifies operations such as copy-move and splicing as important classes of manipulation [4], [5]. Their relevance to wallet screenshots must nevertheless be evaluated empirically because flat interface regions, repeated icons, text rendering, and screenshot-specific processing differ from natural photographs.

**Transformation laundering** refers to subsequent processing that may weaken, obscure, or alter traces left by earlier operations. Recompression, resizing, resampling, cropping, format conversion, and messaging-app transfer may change the evidence available to a detector. Such transformations are not themselves proof of malicious activity: ordinary users routinely perform them when sharing images.

**Context substitution** refers to presenting a genuine screenshot as evidence for a different person, transaction, time, or purpose. Pixel-level analysis may not resolve this problem. Contextual attribution and transaction-level confirmation require additional evidence outside the image.

The threat model is intentionally descriptive. It does not provide instructions for creating fraudulent receipts or evading forensic systems. Its purpose is to define categories that studies can be screened and charted against.

### 1.8 Why receipt screenshots are a distinct forensic object

Receipt screenshots combine characteristics of natural images, rendered documents, user-interface captures, and financial records. Their visual content often contains large uniform regions, sharp text edges, repeated interface components, logos, icons, and compact numerical fields. These characteristics may make some conventional photo-forensics assumptions inappropriate.

For example, a natural photograph contains sensor noise, optical blur, scene illumination, and camera processing patterns. A screenshot may instead be generated from a digital framebuffer and contain rasterized text and interface graphics. If a screenshot is later photographed with another device, camera characteristics are introduced, producing a materially different evidence chain. A review that groups all these cases as “images” without recording acquisition type risks comparing unlike evidence.

A receipt also contains structured relations. A transaction amount is associated with a currency; a recipient label is associated with a value; a status label is associated with a transaction state; and a date or reference code may be expected to follow provider-specific formatting. Such relationships create opportunities for structured analysis, but they do not guarantee truth. A fabricated image can satisfy internal consistency rules, while a legitimate image can contain unusual formatting due to localization, software updates, or accessibility settings.

The review will therefore chart at least four properties for every included study where available: (i) source-image class (camera photograph, native screenshot, scan, rendered document, or unknown); (ii) content structure (free-form, semi-structured, or templated); (iii) processing history (known, controlled, partially known, or unknown); and (iv) verification target (pixel integrity, text correctness, document consistency, provenance, or transaction existence).

## 2. Conceptual and technical background

### 2.1 Passive and active image authentication

Image-authentication approaches are commonly distinguished by whether the capture or production process embeds information that can later be checked. Active approaches may use a watermark, signature, secure capture mechanism, or provenance record. Passive approaches inspect the image itself for traces or inconsistencies without requiring a pre-embedded authentication signal. Recent reviews discuss both passive and active families and the growing role of learning-based methods [6].

This distinction is important for wallet receipts. A third-party analyst usually receives an already-created image and may not control the wallet application or its signing infrastructure. In that situation, passive examination may be the only image-level option. However, a passive detector cannot reconstruct a trustworthy chain of custody merely from pixels. If a wallet provider offers a signed receipt, verifiable transaction identifier, or authorized API, that evidence is conceptually stronger for transaction truth than an image-only classifier.

The review will not assume that active methods are available in current wallet systems. Instead, it will record whether a study's proposed method depends on trusted capture, embedded credentials, a known original, or access to an external authority.

### 2.2 Image manipulation categories and forensic traces

The image-tampering literature describes multiple manipulation classes and detection families. A survey of real-world image tampering discusses categories of alteration, assumptions behind detection techniques, benchmark datasets, and the difficulty of generalizing across manipulation types [4]. A later review of deep-learning approaches focuses on commonly encountered copy-move and splicing manipulations [5], while a broader survey synthesizes deep-learning image-forgery detection methods and evaluation considerations [12]. A further review organizes passive and active methods and discusses deep-learning-based integrity assessment [6].

For this review, the important distinction is between a *manipulation operation* and a *detectable trace*. A manipulation operation describes what was changed; a forensic trace is an observable consequence that may remain after the change. Examples of trace families discussed across image-forensics research include inconsistencies in compression behavior, resampling patterns, local noise characteristics, boundaries, color or illumination relationships, and statistical dependencies. No single trace is universally present. Its visibility depends on the source image, editing operation, subsequent transformations, image dimensions, and detector assumptions.

A detector trained on natural photographs may learn correlations that are absent or misleading in screenshots. Conversely, repeated UI components and sharp text boundaries may provide useful structural context that does not occur in ordinary photographs. The evidence map must therefore record the domain and acquisition process of each dataset rather than report accuracy values without context.

### 2.3 Copy-move, splicing, and localized replacement

Copy-move manipulation involves reusing content from one region of an image in another region of the same image. Splicing combines content from different image sources. Localized replacement can also be performed by rendering new text or graphics over an existing region. These categories are relevant to receipt screenshots because the displayed content is spatially organized and often includes high-value fields such as amounts, names, and status indicators.

The forensic task may involve *detection* (deciding whether an image is manipulated), *localization* (identifying the affected region), or *attribution* (identifying the source or actor). These are distinct outputs. A binary classification result does not necessarily reveal which field was changed. A localization map may highlight an anomalous region but does not automatically explain the operation or prove malicious intent. Attribution generally requires evidence beyond image pixels.

The review will chart these outputs separately. Where a study reports only image-level classification, it will not be described as a field-level verification method. Where localization is evaluated, the charting form should capture the annotation granularity and metrics used.

### 2.4 Compression and recompression as both nuisance and evidence

JPEG compression divides images into blocks and quantizes transform coefficients. Repeated encoding can create statistical patterns that may be useful for detecting recompression. Chen and Hsu proposed a method based on periodicity analysis of compression artifacts, addressing both block-aligned and misaligned recompression scenarios [8]. Research on operation chains also examines the combined effects of JPEG compression and resampling, emphasizing that real images may undergo sequential processing rather than a single isolated transformation [9]. A 2026 survey organizes JPEG forensics around compression detection, quantization-step estimation, and the application of JPEG features, providing a useful synthesis of the field while also emphasizing persistent challenges [47].

Forensic interpretation must remain cautious. Recompression may result from an ordinary messaging workflow, a screenshot export, an image editor, or a platform's upload pipeline. The presence of compression artifacts therefore indicates a processing history or statistical pattern, not necessarily fraud. Similarly, the absence of a detectable double-compression pattern does not prove that an image is unaltered: traces can be weak, overwritten, or outside a detector's assumptions.

The review should distinguish at least three questions: whether a detector can identify recompression under controlled conditions; whether it can distinguish benign platform processing from suspicious editing; and whether it retains performance after multiple sequential operations. These questions require different experimental designs.

### 2.5 Messaging applications and transfer pathways

Messaging applications do not necessarily deliver the same bytes that a sender selected. Image transfer can depend on whether content is sent through a media-sharing pathway or as a file/document, and may depend on format, dimensions, application version, device, and user settings. An empirical study of PNG transfer through WhatsApp compared original and received files using image-quality measures and hash values; it reported differences between gallery-image and document-transfer pathways [7]. This is useful evidence that the transfer pathway itself must be recorded, but it should not be generalized to every image format, device, application version, or current platform configuration.

For forensic work, the original file and the received derivative should be preserved separately whenever possible. A cryptographic hash can establish whether two available files are byte-identical; it cannot establish whether either file depicts a genuine transaction. Image-quality measures such as PSNR and SSIM quantify certain forms of signal difference, but they are not authenticity scores. A visually similar derivative can still contain a semantically important changed amount, while a heavily recompressed genuine image can have a low similarity score.

A reproducible messaging-transformation experiment should record the source file's hash, dimensions, format, color mode, metadata, application name and version, operating system, transfer mode, device roles, and the received file's corresponding properties. Repeated trials are needed because application behavior may change. The experiment should use synthetic or consented test receipts, never real users' financial information without authorization.

### 2.6 Metadata and provenance

Metadata may include timestamps, device information, software identifiers, and other fields, depending on the file format and processing path. Metadata can support an account of how a file was created or transferred, but it is not inherently trustworthy. It may be absent from screenshots, stripped during sharing, altered by editing software, or regenerated during export. A missing metadata field is therefore not evidence of manipulation by itself.

The review will distinguish metadata preservation from provenance verification. Preservation asks whether fields remain present and unchanged after a transfer. Provenance asks whether the information can be trusted and linked to a reliable source. A hash comparison establishes byte-level identity between two files, not the truth of the content. A chain-of-custody record can document handling, but its value depends on completeness and procedural reliability.

### 2.7 Arabic OCR and structured field extraction

Arabic OCR is not a simple substitution of Arabic character models into an English OCR pipeline. Arabic script is cursive, characters change shape according to position, and dots and optional diacritics can distinguish characters or affect interpretation. Text may be mixed with Western digits, Arabic-Indic digits, Latin transaction identifiers, punctuation, and currency symbols. The Arabic OCR survey by Faizullah and colleagues reviews applications, processing stages, and language-specific challenges [2]. The KITAB-Bench work provides a more recent multi-domain benchmark for Arabic OCR and document understanding, covering varied document types and highlighting continuing recognition and structural interpretation limitations [3].

For wallet receipts, the required output is often not a free-form transcription. It is a structured record containing fields such as amount, currency, recipient or merchant, transaction identifier, date and time, status, and provider identity. Evaluation should therefore extend beyond character error rate (CER) and word error rate (WER). It should assess field detection, exact value recognition, numeral normalization, label-value association, reading order, and preservation of identifiers.

Normalization must be handled transparently. Converting Arabic-Indic digits to Western digits may be useful for comparison, but the original recognized string should be retained. Removing punctuation or normalizing decimal separators can change an amount. Directionality handling is particularly important when a right-to-left Arabic label appears beside a left-to-right identifier or number. A system may recognize all characters yet assign them to the wrong field.

### 2.8 OCR confidence is not authenticity confidence

OCR confidence estimates concern the recognizer's uncertainty about text extraction under its model and calibration. They do not estimate whether the text is true. A clearly rendered fabricated amount may receive high OCR confidence; a genuine amount blurred by compression may receive low confidence. Treating OCR confidence as a fraud score would conflate recognition quality with content authenticity.

A defensible pipeline should keep separate outputs for image-quality assessment, OCR transcription, field extraction, structural consistency, manipulation detection, and independent transaction confirmation. Each output should include its own uncertainty and provenance. If these signals are fused into a single score, the fusion method must be evaluated for calibration, robustness, and false-positive behavior under benign transformations.

### 2.9 Evaluation metrics and experimental validity

Image-level classification is commonly evaluated using measures such as accuracy, precision, recall, F1-score, and area under the receiver operating characteristic curve. These measures are sensitive to class balance and threshold selection. In fraud-related settings, false positives can have serious consequences: a legitimate receipt may be wrongly labelled fraudulent, potentially harming a user or merchant. Accordingly, studies should report confusion matrices, class prevalence, threshold-selection procedures, and uncertainty intervals where possible.

Localization tasks require region-level or pixel-level measures, such as intersection over union, precision-recall, or localization error, with clear definitions of the ground-truth mask. OCR tasks require character- and word-level measures as well as field-level exact-match performance. Semantic extraction requires explicit rules for field matching and normalization. Transaction verification should be evaluated against an authoritative transaction source, not against visual labels alone.

Data leakage is a central concern. If near-duplicate screenshots, templates, or derivatives of the same underlying receipt appear in both training and test partitions, performance may be inflated. Splits should be grouped by source transaction, template, wallet application, capture device, or other relevant dependency. External validation across unseen providers and versions is necessary before claiming generalization.

### 2.10 Arabic receipt datasets and the limits of transfer

Receipt-understanding datasets connect OCR with document structure and field extraction. CORU provides a multilingual Arabic-English resource for receipt detection, OCR, and post-OCR information extraction, with annotations for fields such as merchant names, dates, receipt numbers, items, and totals [10]. This makes it relevant to the document-understanding layer of the present topic.

Retail purchase receipts and mobile-wallet transaction confirmations are nevertheless different document classes. A retail receipt typically describes goods and totals, whereas a wallet receipt may describe a transfer, account movement, payment request, or transaction state. Their fields, interface layouts, semantics, and threat models differ. CORU should therefore be treated as an adjacent resource for OCR and field extraction, not as a direct benchmark for wallet screenshot manipulation.



**New adjacent evidence — GAIDA and AraReceipt.** Mesabah et al. (2026) describe GAIDA, a human-in-the-loop document-annotation workflow combining OCR proposals, LLM-based semantic pre-annotation, and human correction. The preprint also reports AraReceipt, a manually annotated collection of 100 Arabic retail-receipt images with 25 key-information classes [14]. This is a meaningful addition to the Arabic receipt-understanding landscape, but its scope must not be overstated: AraReceipt is a retail-receipt resource derived from ReceiptSense, not a dataset of mobile-wallet screenshots; its annotations concern document regions and key information, not authentic-versus-manipulated labels; and the authors report annotation by a single annotator without independent review. GAIDA therefore informs the design of a human-reviewed annotation pipeline and the feasibility of Arabic receipt field labeling, but it does not validate a wallet-receipt forgery detector, establish inter-annotator reliability, or prove transaction authenticity. These limitations make it a high-priority adjacent source for the evidence map rather than direct evidence that the review's target problem has been solved.



**Adjacent receipt-forgery study and reporting caution — Bill Safe.** Chakraborty (2025) presents a CNN-based approach for detecting altered retail bills and receipts and describes localization of suspicious regions [15]. This is more directly related to receipt-image manipulation than general natural-image forensics, but it remains an adjacent domain: the inspected article describes retail bills/receipts and SROIE-derived material, not Arabic mobile-wallet screenshots or provider-confirmed payment events. Its reported performance figures should not be imported into this review as transferable accuracy estimates. More importantly, the article's data descriptions are internally difficult to reconcile: the abstract refers to a private dataset of 5,000 images, while the methods section describes an additional 1,041 images and gives class totals of 1,212 authentic plus 802 counterfeit images. These differing totals require clarification from the authors or supplementary materials before any quantitative comparison. The paper should therefore be charted with an explicit dataset-provenance and reporting-consistency caution, rather than treated as definitive evidence of a validated receipt-forgery system.


**Receipt-specific forgery benchmark — Find it again!** Martínez Tornés et al. introduced a receipt-forgery dataset derived from SROIE, comprising 988 scanned receipt images and transcriptions, including 163 receipts with realistic fraudulent modifications. The release provides authenticity labels, bounding boxes for altered regions, modified-entity types, and annotations distinguishing benign handwritten/digital notes on otherwise authentic receipts from actual forgeries [16]. This distinction is methodologically important: not every visible alteration is fraud, and labels must encode semantic impact and context rather than simply the presence of edits. The dataset is among the closest available resources to the image-manipulation component of this review. However, it remains a scanned retail-receipt corpus, not an Arabic mobile-wallet screenshot dataset; the underlying SROIE domain and document acquisition process limit direct transfer to app-rendered payment confirmations.

**Text-level receipt forgery evidence.** Nandanwar et al. evaluate Fourier-spectrum features for forged text and include the ICPR 2018 Fraud Document Contest receipt subset, described as 300 original and 302 altered text samples [17]. The paper specifically notes that short price strings and numeral substitutions make receipt text challenging. This is relevant to localized amount alteration, but the reported task operates on segmented text regions and is not equivalent to whole-screen wallet screenshot authentication. Its reported performance must not be treated as a validated wallet-receipt detector.

**Arabic OCR resources beyond CORU.** The Arabic Documents OCR Dataset published by Humans in the Loop contains 10,000 images across 12 document categories, including receipts and invoices, with page polygons, text-line boxes, and Arabic transcriptions [18]. The resource is released under CC0 1.0 according to its provider. It can support general Arabic text detection and OCR development, but the public description does not specify the number of receipt examples separately, nor does it provide wallet-specific layouts or forgery labels. It should therefore be catalogued as a broad Arabic document OCR resource, not a receipt-forgery benchmark.



**Recent multimodal financial-document framework — FORENSIQ.** Gowtham et al. (2026) describe a four-stream invoice-forgery framework combining visual forensic signals, consensus OCR, arithmetic validation, and vendor-context checks [19]. The IEEE record reports 3,786 evaluated invoices, 85.0% accuracy, and an AUC of 0.926. The same record states that real-world forged corporate invoices were unavailable and that the counterfeit portion was generated synthetically: 1,972 manipulated samples were created using copy-move, splicing, and multi-stage JPEG recompression, alongside 1,814 authentic SROIE/CORD samples. This is relevant to the architecture of a layered assessment pipeline, but the synthetic attack construction limits external validity, and invoice arithmetic/vendor checks may not apply to person-to-person wallet transfers. The reported metrics are author-reported and have not been independently reproduced here. The study does not establish Arabic wallet-screenshot detection or authoritative transaction verification.

### 2.11 Preservation, hashing, and chain of custody

NIST guidance on digital evidence preservation emphasizes documenting the source of a file, preserving original copies, recording handling history, and using hashes to detect byte-level changes [11]. Such practices are relevant because image analysis can alter files if performed on the only available copy.

A cryptographic hash can support a finding that two files are byte-identical under the chosen algorithm. Different hashes establish that files are not byte-identical, but do not reveal whether the cause was benign conversion, compression, metadata rewriting, corruption, or deliberate editing. A hash cannot prove that the depicted transaction was truthful when the hash was calculated.

A reproducible examination should preserve the received artifact, calculate and record its hash, and conduct analysis on a working copy. Derivatives created for OCR, enhancement, or forensic examination should be identified as derivatives. The record should include the algorithm, tool and version, time of calculation, file identifiers, and transformations performed. Unknown stages before receipt must remain explicitly unknown.

### 2.12 Receipt understanding is not transaction authentication

Receipt-understanding systems extract and structure document content. Their success is measured by recognition, localization, and information-extraction performance. These outputs do not establish whether a represented transaction was authorized, completed, reversed, or settled.

A system may correctly extract an amount and transaction identifier from a fabricated screenshot. It may also parse a genuine screenshot whose transaction was later reversed. In both cases, document understanding may be successful while transaction truth remains unresolved. An authenticated wallet-provider record or another authorized source is required to establish the financial state.

Accordingly, studies of receipt OCR and receipt understanding should be mapped to text and structure layers, not automatically counted as fraud-detection or payment-verification studies.

### 2.13 Social-media benchmark evidence and its transfer limits

A recent benchmark study, FIDD-6000, specifically examines image-forgery detection and localization under social-media-related degradation. The authors report a dataset of 6,000 images, including authentic and manipulated examples with pixel-level masks, and evaluate 15 localization methods. They report that conventional forensic methods often perform poorly after platform-related compression and transformations; the best true-positive rate reported among the evaluated methods was 83.34% for one method under the study's benchmark conditions [13]. These findings reinforce the need to evaluate forensic methods after realistic post-processing rather than only on pristine images.

FIDD-6000 is not a benchmark of Arabic text, wallet receipts, or payment screenshots. Its images and threat model are broader social-media content. Its reported class balance is 1,000 authentic versus 5,000 manipulated images, so accuracy must be interpreted alongside class-sensitive measures such as precision, recall, F1, MCC, and localization IoU. The article's abstract/statistical summary describes three manipulation categories, while inpainting is also mentioned elsewhere; the exact released taxonomy should be verified before reuse. Its results therefore provide contextual evidence about transformation robustness, not direct evidence of performance on the target receipt class. The review should record this as methodological transfer rather than direct applicability.



### 2.14 Analytical framework for mapping the evidence

#### 2.14.1 Evidence layers

The review will map each included study to one or more of the following layers:

1. **Pixel and signal integrity:** manipulation traces, compression artifacts, resampling, noise inconsistencies, and localized editing.
2. **Capture and file provenance:** metadata, hashes, acquisition records, and chain-of-custody procedures.
3. **Text recognition:** Arabic and mixed-script OCR, numeral handling, reading order, and field extraction.
4. **Document and interface structure:** layout, template consistency, label-value relationships, and interface-specific patterns.
5. **Cross-field semantics:** internal consistency among amount, currency, date, status, recipient, and identifiers.
6. **External transaction confirmation:** validation against an authorized wallet provider or payment-system record.

A study may contribute to more than one layer. The map should not imply that evidence at a lower layer automatically establishes a higher-layer claim. For example, a stable OCR output does not establish pixel integrity; pixel integrity does not establish provenance; and provenance of a screenshot does not necessarily establish settlement.

#### 2.14.2 Transferability scale

To prevent overstatement, each study's applicability to the target problem should be charted using a descriptive transferability scale:

- **Direct:** evaluates Arabic mobile-wallet receipt screenshots under documented and relevant acquisition or sharing conditions.
- **Near:** evaluates Arabic financial documents, mobile payment interfaces, or closely related structured screenshots.
- **Methodological:** evaluates a relevant technique on other document or image classes, with a plausible but untested route to the target.
- **Contextual:** informs a background issue such as general Arabic OCR or messaging compression but does not test receipt manipulation.
- **Not transferable:** lacks a defensible connection to the review questions beyond superficial keyword overlap.

This is a review-specific mapping aid, not a validated quality score. The rationale for every assignment must be recorded, and two reviewers should resolve disagreements where feasible.

#### 2.14.3 Evidence-strength dimensions

The review should avoid ranking studies solely by publication venue or model complexity. Instead, it will chart dimensions that influence the strength and applicability of evidence: dataset transparency, ground-truth provenance, realism of manipulations, diversity of benign transformations, independent test data, external validation, reproducibility, calibration, and reporting completeness.

A technically sophisticated model trained on a narrow synthetic dataset may provide weaker evidence for real-world wallet screenshots than a simpler method tested under transparent, realistic, independently validated conditions. The synthesis should make this distinction explicit.

#### 2.14.4 Proposed end-to-end conceptual workflow

The conceptual workflow begins by preserving the received file and recording its source and handling history. The image is then characterized without destructive modification: file type, dimensions, color mode, metadata, and hash are recorded. A copy may be used for analysis while the original is preserved.

The next stage performs complementary examinations. Image-forensic methods assess possible manipulation traces and their spatial distribution. OCR extracts the visible text while retaining the original transcription and confidence values. A document-structure layer associates text with fields and checks layout relationships. A semantic layer evaluates whether fields are internally coherent, without treating coherence as proof. Finally, if the question is whether a payment occurred, an authorized independent transaction record is required.

The workflow should allow an “inconclusive” outcome. A robust evidence system must not force every image into genuine or fraudulent categories when the available file is too degraded, the processing history is unknown, or the methods disagree. The final report should state what was examined, which methods were applied, what they can support, and what remains unverified.

## 3. Review objectives and questions

The primary objective is to map and characterize research relevant to detecting manipulation in Arabic mobile-wallet receipt screenshots. The review is organized around three consolidated questions. Together, they retain the scope of the original question set while making the relationship between image integrity, Arabic document interpretation, and transformation-aware validation explicit.

### RQ1 — Image-forensic evidence
Which image-forensic techniques, manipulation traces, datasets, ground-truth practices, and evaluation designs have been studied for screenshots and document-like or receipt images, and how transferable are they to Arabic mobile-wallet receipts?

### RQ2 — Arabic text and document structure
Which Arabic OCR and document-understanding methods support extraction and interpretation of mixed-script financial or receipt content, and what semantic, layout, and cross-field consistency checks have been proposed for assessing receipt-like documents?

### RQ3 — Transformation and end-to-end validity
How do screenshot capture, cropping, resizing, recompression, and messaging-app forwarding affect forensic traces and OCR performance, and what evidence gaps prevent reliable end-to-end assessment against authoritative provider-side settlement records?

## 4. Methods

### 4.1 Review design and reporting
This manuscript is a preliminary evidence map intended to inform a scoping review; it is not a completed scoping review. The eventual review will use PRISMA-ScR for reporting, whose published checklist specifies 20 essential and 2 optional reporting items [1]. The current manuscript records the planned methods and verified discovery-stage evidence, while comprehensive searching, screening, charting, and final flow counts remain pending.

### 4.2 Eligibility criteria
Eligible sources include peer-reviewed articles, conference papers, theses, and technically substantive reports addressing image manipulation detection, screenshot or document forensics, Arabic OCR, transformations affecting images, receipt or financial-document analysis, or related verification methods. English- and Arabic-language sources may be included.

Sources will be excluded when they are promotional without substantive methods, unrelated to the review questions, duplicates, or bibliographically unidentifiable. Transferability to Arabic mobile-wallet receipts will be charted rather than used as an automatic exclusion criterion.

### 4.3 Information sources
Planned sources include Scopus, Web of Science Core Collection, IEEE Xplore, ACM Digital Library, ScienceDirect, SpringerLink, Google Scholar, Crossref, and Semantic Scholar. Actual access, platform, date, coverage, query, filters, result count, and export details will be recorded separately for each source.

### 4.4 Search strategy
Search concepts will combine terms relating to image manipulation and authentication; screenshots, receipts, invoices, and financial documents; Arabic OCR and multilingual document recognition; image recompression and messaging applications; and semantic or transaction verification. Search syntax will be adapted to each database. The exact query as executed will be preserved in the search log. Candidate query fragments in the protocol are not evidence of completed searches. A separate query pack (`search/search-strategies.md`) contains draft syntax for Scopus, Web of Science, IEEE Xplore, ACM Digital Library, ScienceDirect, SpringerLink, and supplementary discovery sources. These are proposed strings only; execution status must be logged independently for every source.

### 4.5 Selection of sources
Records will be exported and preserved, deduplicated using available identifiers and manual checks, and screened against the predefined criteria. Potentially eligible full texts will be retrieved and assessed. Full-text exclusions will be assigned explicit reasons. The number of records at each stage will be reported only after the record-level log is complete and internally reconciled.

### 4.6 Data charting
A predefined charting form will capture bibliographic identity, study design, context, language, image/document type, manipulation or threat model, forensic method, OCR method, Arabic and mixed-script support, transformation conditions, dataset provenance, ground truth, evaluation metrics, findings, limitations, and relevance to the review layers. The form may be refined after piloting, with changes documented.

### 4.7 Evidence synthesis
The review will use descriptive mapping and narrative synthesis. Evidence will be grouped by image forensics, screenshot/interface context, Arabic OCR, messaging-related transformations, semantic and structural validation, dataset and evaluation design, and independent transaction verification. Quantitative summaries will be reported only where extracted data supports them. Meta-analysis is not planned at this stage.

### 4.8 Methodological considerations
The review will chart dataset provenance, ground-truth reliability, manipulation realism, train/test separation, external validation, and metric suitability. Formal risk-of-bias appraisal will be considered only if a suitable tool and rationale are established before assessment.

### 4.9 Ethics and privacy
The review will prioritize published research and properly licensed datasets. Real wallet receipts may contain names, phone numbers, account identifiers, transaction references, balances, or QR codes. Such data must not be collected or published without lawful authorization and appropriate safeguards. Any illustrative synthetic material in future work must be labelled synthetic.

## 5. Results

### 5.1 Search and source-identification status
The evidence presented in this manuscript was assembled through targeted scholarly discovery and source-level verification documented in the repository. The current project contains an evolving set of candidate records, companion dataset releases, technical resources, and contextual publications. These categories are not interchangeable, and record identifiers must not be interpreted as counts of independent studies. The final search totals and database-specific hit counts are deliberately withheld until verified exports and a reconciled search log are available. No estimated or reconstructed hit counts are used.

### 5.2 Source selection and deduplication status
Known duplicate versions and mirrors have been linked to their canonical records, and companion dataset releases have been separated from their parent research papers. Cross-batch overlaps have also been reconciled where identified, including the payment-screenshot technical disclosure and the MLLM-Edit and WhatsApp-screenshot review records. However, the complete title/abstract and full-text selection process has not been closed across all records. Consequently, no final PRISMA flow totals or final included-study denominator are reported.

### 5.3 Characteristics of the mapped evidence
The verified sources span several evidence roles: (i) general image and document forgery detection; (ii) text-centric document and smartphone-screenshot manipulation; (iii) receipt-specific forgery detection and localization; (iv) Arabic OCR and receipt understanding; (v) AI-generated document and receipt benchmarks; (vi) image recompression and messaging transfer; and (vii) conceptual payment verification disclosures. Most sources provide component or adjacent-domain evidence rather than direct validation of Arabic mobile-wallet screenshots. Dataset cards, code repositories, technical blogs, and defensive disclosures are retained as supporting resources but are not counted as independent peer-reviewed studies.

### 5.4 Evidence mapped to the review questions
The current evidence map indicates that screenshot text-forgery localization, receipt text manipulation, Arabic receipt OCR, general image-forensics methods, and messaging-related image transformations have each been studied. Their intersection remains insufficiently validated in the sources verified to date. In particular, the mapped evidence does not establish a reproducible end-to-end evaluation that simultaneously uses Arabic mobile-wallet screenshots, realistic manipulation ground truth, controlled messaging-app transfer pathways, and authoritative provider-side transaction records.

### 5.5 Preliminary evidence-informed mapping of discovery-stage sources

This section is a preliminary narrative synthesis of sources verified during manuscript development. It is not the final scoping-review Results section and must not be interpreted as the output of completed database screening.

The Arabic OCR literature establishes that text recognition is affected by script structure, document quality, segmentation, and preprocessing. Faizullah et al. provide a broad survey of Arabic OCR methods and challenges [2]. KITAB-Bench extends the evaluation discussion with a multi-domain benchmark and documents limitations in Arabic document understanding [3]. Together, these works justify evaluating OCR on realistic receipt layouts and mixed-direction fields rather than relying only on isolated-character recognition. They do not, by themselves, establish the performance of OCR on mobile-wallet receipts.

General image-forensics surveys describe a wide range of manipulation types and detection approaches [4]–[6]. Their relevance is methodological: they provide a taxonomy of possible traces and highlight the limitations of generalizing across manipulation classes and datasets. However, the reviewed source records identified so far do not demonstrate that methods developed for natural photographs can be directly applied to Arabic wallet screenshots without domain-specific testing.

The recompression literature provides a second methodological foundation. Chen and Hsu study periodicity in JPEG compression artifacts as a signal for detecting recompression [8], while Chen et al. examine an operation chain involving JPEG compression and resampling [9]. These works show why the processing history matters to forensic interpretation. They do not establish that a particular messaging application always performs a fixed transformation, nor that recompression is evidence of malicious alteration.

The WhatsApp PNG transfer study by Anwar et al. offers a platform-specific example of comparing source and received images under different sending pathways [7]. Its contribution to this review is to motivate controlled, versioned transfer experiments and to show why “sent through a messaging application” is not a sufficiently precise description of image history. The findings should be interpreted within the study's particular file type, transfer modes, devices, and application context.



The receipt-forgery evidence is more concrete than general image-forensics surveys alone suggest. The Find it again! dataset provides 988 SROIE-derived scanned receipts, including 163 with realistic fraudulent modifications and region-level annotations [16]. Its documentation also distinguishes benign notes or markings on authentic receipts from fraud. This is an important design principle for future wallet-receipt research: the presence of a visible edit should not automatically be equated with fraud. However, the dataset remains a scanned retail-receipt corpus and does not directly represent Arabic wallet interfaces or payment-system truth.

Nandanwar et al. provide a complementary text-centric perspective through receipt-price text samples, including 300 original and 302 altered instances from the ICPR 2018 Fraud Document Contest [17]. Their discussion highlights the difficulty of detecting small character-level changes in short numeric strings. This supports treating amount, date, and reference-number regions as high-value fields for localized analysis, while recognizing that segmented text experiments do not establish whole-image screenshot authenticity.

For Arabic OCR, the 10,000-image Arabic Documents OCR Dataset offers broad document coverage and annotations for page regions, text lines, and Arabic transcriptions [18]. Its receipt subset size is not specified on the public page, and it contains no stated forgery labels. It is therefore a potential OCR resource, not a ready-made target-domain test set. The source map now contains three distinct dataset roles: Arabic receipt understanding (CORU and AraReceipt), receipt forgery localization (Find it again!), and general Arabic document OCR (Humans in the Loop), none of which alone covers the complete mobile-wallet screenshot problem.

The 2026 FORENSIQ paper adds a recent example of fusing visual forensics, OCR consensus, arithmetic checks, and contextual validation for financial documents [19]. Its evaluation, however, uses a synthetic counterfeit subset because real forged corporate invoices were unavailable. The reported 85.0% accuracy and 0.926 AUC are therefore best treated as study-specific results on the described invoice benchmark, not as estimates for Arabic wallet screenshots or proof of actual payment. This source strengthens the rationale for a layered architecture while also illustrating why dataset realism and target-domain validation must be charted explicitly.

Across these starting sources, the central unresolved question is not whether OCR, image forensics, or compression analysis exist as separate research areas. It is how well these methods work together on the specific compound object represented by an Arabic mobile-wallet receipt screenshot after realistic capture and sharing transformations. This question remains open pending the full search, screening, and extraction process.


### 5.6 Supplementary evidence on screenshot text forgery and semantic receipt analysis

A targeted supplementary discovery pass identified STFD/STFL-Net, a study that moves the evidence map beyond scanned receipts into smartphone screenshots. Yu et al. describe a dual-stream screenshot text-forgery localization method combining RGB and OCR information. The official project documentation identifies real-device screenshot contexts across Android, HarmonyOS, iOS, and Windows, including mobile payment, online banking, chat, and e-commerce, and documents copy-move, splicing, removal, insertion, and replacement categories with corresponding pixel-level masks [21]. The NeurIPS 2025 FSTS paper independently reports 4,094 STFD images and 30,269 cropped patches, and explicitly identifies money-transfer receipts among the screenshot scenarios [25]. This makes STFD the closest direct screenshot-forgery dataset identified in the sources charted to date. Nevertheless, the inspected sources do not establish Arabic-script or Yemen-specific wallet coverage, nor do they report controlled WhatsApp/Telegram recompression experiments. STFD should therefore be treated as a close screenshot-forensics resource, not as an Arabic mobile-wallet benchmark.

A separate ICDAR 2023 paper by Martínez Tornés et al. addresses forged receipts through domain-specific ontology-based entities and relations. Its abstract describes comparing raw textual content, extracted entities, and triple-based semantic representations [22]. This provides a complementary semantic route to receipt fraud detection. It is a distinct paper from the Find it again! receipt dataset paper [16], despite overlapping authors and conference proceedings. Its dataset relationship and evaluation design require full-chapter extraction before any quantitative comparison is made.

The supplementary search also identified a peer-reviewed Arabic OCR survey in ACM Computing Surveys [23]. Its online publication date is November 2025, while its assigned volume 58, issue 4 record is dated 2026; the reference therefore uses the issue year and pagination reported in bibliographic indexes. It broadens the Arabic OCR context beyond the earlier survey [2], but remains component evidence: a general Arabic OCR survey cannot establish field-level accuracy on wallet screenshots or authenticity of the image from which text is extracted.

Taken together, these additions sharpen the evidence gap. Screenshot text-forgery localization, receipt-level semantic fraud analysis, and Arabic OCR research each exist, but the inspected records do not yet demonstrate a validated integrated system tested on Arabic mobile-wallet screenshots after controlled messaging-app transformations and checked against authoritative transaction records.

### 5.7 Supplementary benchmark evidence recovered in December 2026

A supplementary source-discovery pass identified three additional benchmarks that materially inform the preliminary evidence map. DOCFORGE-BENCH evaluates 14 pretrained detectors across eight document datasets without domain adaptation and reports a calibration problem associated with the very small proportion of manipulated pixels in document images [24]. The authors report that TruFor reaches Pixel-F1 0.664 on T-SROIE, 0.689 on MixTamper, and 0.522 on FSTS-1.5k, but falls below 0.2 on the other five datasets; no method reaches their stated generalization criterion of Pixel-F1 at least 0.3 on six of eight datasets. ReceiptForgery's test split contains 35 forged and 183 authentic images, but pixel-level metrics are computed only on the 35 forged images using rasterized bounding-box annotations, and image-level AUROC is deferred. The calibration case study covers only 8 of 112 method-dataset pairs. These design details matter when interpreting its receipt-specific results: they support threshold-aware evaluation, not a claim of validated mobile-wallet screenshot detection.

The FSTS study is a peer-reviewed NeurIPS 2025 Datasets and Benchmarks Track paper [25]. It models human editing traces and evaluates text-forgery localization across real-world document and screenshot datasets, including STFD smartphone screenshots and receipt-related data. This strengthens the evidence that realistic manipulation synthesis and domain adaptation can improve screenshot-forgery localization. It does not, however, demonstrate Arabic-script coverage or quantify robustness after WhatsApp or Telegram recompression.

AIForge-Doc provides adjacent evidence on diffusion-model inpainting of numeric fields in financial documents and forms [26]. A critical release audit changes how its results must be interpreted. The original paper describes 4,061 forgery specifications, but the current official v1.0.2 release contains 3,970 paired forged/authentic images after v1.0.1 removed 91 records and corrected a serious train/test leakage in the original v1.0.0 authentic pool: 527 training forgeries had their untouched original in the test authentic folder. The dataset card explicitly warns that the paper's original TruFor AUC 0.751 and other baseline results were computed on v1.0.0 and are not directly comparable with the corrected release [30]. The current release also has a grayscale shortcut (57.5% balanced accuracy overall and 81.0% on SROIE), requiring grayscale and source-stratified ablations [30]. Its source corpora include Indonesian and English receipts and seven XFUND languages, but no Arabic wallet screenshots.

The follow-up AIForge-Doc v2 study evaluates GPT-Image-2-generated document forgeries and reports zero-shot AUC values of 0.599 for TruFor and 0.585 for DocTamper; the GPT-Image-2 self-judge's reported 0.532 is a binary balanced-accuracy statistic, not a continuous-score ROC-AUC [29]. Its 3,066 examples comprise 2,648 receipts and 418 forms from Indonesian, English, and seven other non-Arabic languages. The zero-shot evaluation uses the full paired dataset across the supplied training and testing partitions, rather than only the held-out 613-example testing split; the split is supplied for future fine-tuning [29], [30]. The current v2.0.2 card documents cross-generation source-page overlap, six within-v2 duplicate-page test rows, and a grayscale shortcut, and provides a source-aware cross-generation split. There is also an unresolved one-spec discrepancy: the v1 paper's source counts sum to 4,061, while the v2 paper/card describe a 4,062-spec catalogue. These limitations should accompany any use of its results [29], [30].

Three further 2026 studies extend the component evidence. EviForensics shows that a forensic VLM reasoner may follow a displayed score or misleading textual advice rather than inspect the image; its counterfactual tests therefore support evidence-grounding safeguards, but its benchmarks are not Arabic-wallet receipts [31]. The ACM MM 2026 SC-RF study reports zero-shot text-forgery localization across DocTamper, Tampered-IC13, and OSTF, with mean F1/IoU/AUC of 0.904/0.809/0.888; these are text/document benchmarks, not wallet-specific validation [32]. SEED, a third-place ACM MM 2026 challenge system, combines DINOv3/LoRA localization with structured forensic reporting and synthetic training examples; its authors also report overfitting and improved cross-domain behavior after reducing model capacity [33]. Neither paper establishes Arabic mobile-wallet or messaging-app robustness. MLLM-Edit, a NeurIPS 2026 benchmark, further broadens this component evidence: its text-image sources include photographed receipts and screenshots from multiple operating systems, and its 18 MLLM editors generate insertion, removal, and replacement edits. The project lists 44,286 evaluation-version images and 197,927 training-version images, but does not separately report Arabic, payment-receipt, or wallet-screenshot counts. Its results show traditional detectors degrade on MLLM-edited text images; the paper reports no error bars or significance tests [34]. The dataset is non-commercial and redistribution is prohibited.

Taken together, these sources support a more precise gap statement: relevant work now exists on smartphone screenshot text forgery, receipt forgery, Arabic-English receipt understanding, and AI-generated document tampering, but the supplied evidence does not establish a validated benchmark combining Arabic mobile-wallet screenshots, realistic wallet-specific edits, and post-sharing transformations through messaging applications. This is a gap in the intersection of these dimensions, not a claim that each component has never been studied.


A full-text check of the CVF Open Access paper introducing DocTamper confirms that its 170,000-image dataset comprises English and Chinese documents and includes copy-move, splicing, and generation manipulations. The paper combines visual and DCT-frequency features and proposes curriculum learning for compression robustness [27]. It is relevant to document text-forgery methods and compression-aware evaluation, but it does not provide Arabic mobile-wallet screenshot validation. Full-text charting of TruFor confirms that it explicitly evaluates robustness after Facebook and WhatsApp uploads on three general image-forgery datasets. Its fixed-threshold pixel F1 on WhatsApp is 0.713 for CASIAv1, 0.465 for DSO-1, and 0.461 for CocoGlide; these are not wallet-receipt or Arabic-script results. The model combines RGB and Noiseprint++ features and produces anomaly, confidence, and image-integrity outputs. The authors note that it cannot detect fully generated images and requires pixel-level supervision in separate training phases [28].


### 5.8 Full-text evidence from scanned-document forensics, multilingual AI counterfeits, and financial receipt restoration

Three newly retrieved CVF papers add distinct, non-interchangeable evidence roles. Gardella et al. evaluate inserted-character detection in scanned documents using scanner-noise and chromatic-artifact cues. Their SUPATLANTIQUE retouching experiment contains 34 scanned documents and 6,229 words from 11 flatbed scanners. The chromatic method reports word-level F1 0.6286, while the noise method reports 0.3485; both are evaluated on a small, imbalanced scanned-document subset, not on native screenshots or Arabic wallet interfaces [39]. This evidence supports the need for document-specific forensic methods, while its scanner-dependent traces should not be assumed to persist in digitally rendered screenshots.

Qu et al. introduce DanceText and DS-Net for AI-counterfeited text-image detection. The paper reports 144,657 authentic images, 793,731 counterfeit images, 1,160,762 counterfeit text instances, 108 image categories, six languages including Arabic, and eight test subsets. It also reports 12,000 manually created counterfeits produced using four commercial applications [40]. The paper shows performance degradation under cross-generator and cross-language testing, particularly for localization, and reports the greatest difficulty on examples created with real-world applications. A paper receipt appears as a generation example, but the inspected paper does not quantify a receipt-only or mobile-wallet subset, nor does it report Arabic-wallet performance. The paper also contains an internal count discrepancy: one passage says 48 generators, whereas its table/highlights report 49; the construction text enumerates 45 text-image generators plus four commercial applications [40]. DanceText is therefore close multilingual evidence, not direct validation for Arabic mobile-wallet receipts.

The NTIRE FR³ challenge paper studies restoration and financial reasoning on degraded receipts rather than forgery detection. Its dataset includes 200 validation groups and 1,000 degraded test receipt images; the receipt contents were manually designed, printed, photographed with smartphones, and then subjected to controlled degradations [41]. The task evaluates restoration quality and calculation-oriented question answering. It is useful for receipt-image quality and preservation of numerical information, but it supplies no manipulated-versus-authentic labels and does not establish transaction truth [41].

The full ICCV 2025 ADCD-Net paper and supplement were also inspected. ADCD-Net adaptively combines RGB and DCT forensic traces, uses hierarchical content disentanglement, and estimates pristine background features. It is trained on DocTamper and evaluated on cross-domain document test sets, with additional crop, shift, resize, compression, blur, and noise experiments. The authors report a 20.79% average gain over compared methods across five distortion types and a 1.2% false-alarm rate on a separate set of 1,000 pristine documents [42]. These are document-forgery localization results; no Arabic wallet or messaging-app evaluation is reported.

Two additional ACL Anthology papers, Ketaba-OCR and Mubsir OCR, were read in full. Both concern historical Arabic handwriting recognition on the NAKBA manuscript corpus, not receipts or financial documents. They are excluded from the core evidence set; their manuscript CER/WER figures are not treated as receipt-OCR performance. Their metadata and exclusion rationale are retained in the supplementary source audit.

### 5.9 Additional source-specific interpretive cautions

The full NeurIPS 2025 FSTS paper and appendix were also charted. FSTS models editing-operation distributions from 16,750 human-performed tampering instances collected from 67 participants. Under its synthetic-to-real protocol, TruFor trained on FSTS-T achieved mean pixel F1 0.477 and AUC 0.912 across five real-world test datasets, compared with 0.198 and 0.785 when trained on DocT-T; on STFD, the corresponding TruFor values were F1 0.190/AUC 0.865 versus 0.091/0.787. These are author-reported cross-domain results, not independent replications, and STFD is not shown to be an Arabic or Yemen-specific wallet dataset [25]. FSTS's authors also identify finite scenario coverage and the resource cost of collecting editing histories as limitations [25].


**Bibliographic verification note:** The DOCFORGE-BENCH v3 PDF title page and author-contact table were inspected directly. The author order used in reference [24] is Zengqi Zhao, Weidi Xia, En Wei, Yan Zhang, Jane Mo, Tiannan Zhang, Yuanqin Dai, Zexi Chen, Yiran Tao, and Simiao Ren. The arXiv metadata displays name variants for two authors; the manuscript and BibTeX preserve the spellings and order printed in the v3 PDF [24].


**AIForge dataset-version caution:** The v1.0.2 and v2.0.2 dataset cards are release artifacts, not independent studies. They document corrected splits, data leakage, colour confounds, source overlap, and licensing details that materially constrain the interpretation of the associated preprint results [30].

**MLLM-Edit transferability caution:** The NeurIPS 2026 MLLM-Edit benchmark includes receipts and screenshots among 20 text-image sources, but the inspected paper/repository do not enumerate Arabic, payment-receipt, or wallet-specific subsets. It should be treated as close/component evidence, not as direct validation for Arabic mobile-wallet screenshots [34].

A 2026 JASTE-hosted technical review proposes a layered WhatsApp screenshot workflow combining preservation, metadata, ELA, clone/noise analysis, OCR, interface consistency, and corroboration; it explicitly warns that ELA is sensitive to recompression. The full article PDF was inspected and contains no original dataset or measured performance. The journal self-reports double-blind peer review and is listed in Garuda, but the article PDF retains unfilled ISSN/editorial-date fields, so the individual article's review history cannot be independently confirmed [35]. A separate 2026 Arabic OCR benchmark reports results on UAE legal pages and real scans/photos, but explicitly excludes receipts, invoices, and forms; its common real-page comparison covers 44 pages rather than the full 96-page real subset [36]. Two additional Arabic OCR resources are synthetic: the Egyptian Receipts OCR viewer displays 8.5k rows while its narrative claims about 50k images, and the Alhazen-OCR card reports 52,726 training and 1,000 evaluation rows, largely synthetic documents/invoices and handwriting. Neither supplies forgery masks or wallet screenshots [37], [38]. A directly relevant 2024 defensive publication proposes a two-layer verification design: extract transaction ID, timestamp, payer/payee, and amount from a payment screenshot, then compare them with the authoritative payment-platform record (using UPI as an example). It also describes recipient-initiated, consent-based verification and integration with messaging/payment apps [20]. This is a conceptual disclosure rather than a validated detector: it reports no dataset, implementation, experiments, or measured performance, and it does not test Arabic wallets or messaging-app recompression.

### 5.10 Fully AI-generated receipt evidence

Zhang et al. introduce GPT4o-Receipt, a benchmark of 1,235 receipt images comprising 935 receipts generated through a GPT-4o text-generation and GPT-Image-1 rendering pipeline and 300 authentic receipts from two public collections. The generated subset spans 159 merchant categories. The study compares five zero-shot multimodal LLM evaluators and a 30-annotator human perceptual study [43]. Reported detection F1 ranges from 0.975 for Claude Sonnet 4 to 0.200 for LLaMA 4 Scout; the reported human F1 of 0.852 is derived by thresholding visual-realism ratings rather than from direct binary human authenticity judgments [43].

The study highlights a distinction between visual realism and arithmetic/factual consistency: some LLMs identify inconsistencies in totals, tax, and receipt fields that are difficult to judge visually. However, the paper's arithmetic/factual error table describes model assessments rather than independently verified ground-truth errors, and the generated examples all come from one GPT-4o/GPT-Image-1 pipeline. The authentic class is sourced from two public datasets, which may introduce source-domain differences. The authors describe the receipts as primarily English-language North American and UK examples; no Arabic, mobile-wallet interface, or messaging-app recompression evaluation is reported [43]. This is close evidence for fully AI-synthesized receipt detection, not evidence that an image proves a transaction or that a post-capture wallet screenshot was manipulated.

### 5.11 Arabic receipt OCR and document-understanding components

ReceiptSense/CORU provides the most directly relevant Arabic-English retail-receipt OCR resource in the reviewed set. Its task components comprise 20,000 key-information receipt records, 30,000 OCR-annotated images, 10,000 item-level annotations, and a QA subset of 1,265 receipt images with 40 questions per image. The authors report a language distribution of 53.6% Arabic, 26.2% English, and 20.3% mixed-language content, and describe collection with user consent and a PII-redaction workflow [10]. These are task-specific component counts, not additive counts of unique receipt photographs. The paper reports OCR baselines including Tesseract at 15.56% CER / 30.78% WER and Azura OCR at 6.39% / 25.97%; GPT-4o achieves 35.0% exact match on the receipt-QA subset [10]. ReceiptSense has no forgery labels, no wallet-interface subset, and no provider-side transaction verification. Its arXiv v2 PDF still contains placeholder ACM venue/DOI/ISBN fields, so this review cites the arXiv record rather than describing it as a verified ACM proceedings paper.

KITAB-Bench complements ReceiptSense with a broader Arabic OCR/document-understanding benchmark: 8,809 samples across nine domains and 36 subdomains, including image-to-text, layout, tables, charts, diagrams, and VQA [3]. Its image-to-text data combine historical, handwritten, and scene-text sources; its layout component includes financial and other document classes, but the paper does not report a receipt-specific sample count. Some chart, table, diagram, and VQA subsets are LLM-assisted synthetic content with human validation [3]. The authors report an average 60% CER improvement for VLMs over traditional OCR and 65% accuracy for the best PDF-to-Markdown model, Gemini-2.0-Flash [3]. KITAB-Bench is useful Arabic OCR component evidence, not a receipt-forgery benchmark.

### 5.12 Text-centric receipt forensics and paired generative-document evaluation

LogicLens provides a unified detection, grounding, and explanation model for text-centric image forgeries. Its RealText collection contains 5,397 annotated images, and the paper evaluates an external T-SROIE receipt benchmark of 986 images [44]. On T-SROIE, the reported detection F1 is 99.4%, but grounding mF1 is only 11.0 and mIoU 9.1 [44]. This gap is important: page-level classification does not establish accurate localization. RealText annotations are generated through an LLM multi-agent PR² pipeline, and the authors state that the dataset, model, and code will be released in future. No Arabic or mobile-wallet result is reported [44].

DocTwin introduces a paired benchmark in which each forgery is compared with a matched genuine twin. It contains 43,365 images, including 27,314 forgeries, with 32,015 training, 3,726 validation, and 7,624 test images. Its six source corpora include three receipt datasets (CORD, SROIE, WildReceipt), business documents, seven-language forms, and technical pages [45]. The design factorizes three attack scopes—whole-page regeneration, single-field splicing, and coupled-field splicing—across two image generators. The authors report that zero-shot vision detectors are near chance, while the best zero-shot MLLM has AUC 0.769 but a 0.326 false-alarm rate; a detector trained on DocTwin reaches AUC 0.873 and false-alarm rate 0.061 [45]. The paired-twin design is useful for reducing source and compression shortcuts, but the study has only two generators, no Arabic receipt corpus or wallet UI, no messaging-app transfer protocol, and line-rectangle rather than pixel-tight masks. These are arXiv preprints and are treated as close evidence, not direct validation of Arabic mobile-wallet screenshots.

### 5.13 General image-forensics robustness under WhatsApp laundering

TruFor combines RGB features with a learned noise-sensitive fingerprint (Noiseprint++) and produces a localization map, a global integrity score, and a confidence map [28]. The CVPR 2023 paper evaluates generic image-forgery benchmarks and explicitly tests three datasets after upload/download through Facebook and WhatsApp. With a fixed localization threshold, TruFor reports pixel-level F1 of 0.716/0.713 for CASIAv1+ on Facebook/WhatsApp, 0.685/0.465 for DSO-1, and 0.460/0.461 for CocoGlide [28]. The DSO-1 result shows that WhatsApp laundering can materially reduce localization performance in a dataset-dependent way; a single aggregate score would conceal this variation.

This is useful component evidence for messaging-platform recompression, but it is not a wallet-receipt study. TruFor's authors explicitly state that the method cannot detect fully generated images and that its localization/detection training requires pixel-level supervision [28]. No Arabic text, mobile-wallet interface, or transaction verification is evaluated. Accordingly, TruFor supports the need to test post-sharing transformations but cannot be treated as proof that a specific WhatsApp-forwarded payment screenshot is authentic or fraudulent.

### 5.14 Tampered-SROIE as a receipt-domain text-forgery benchmark

Wang et al. introduce Tampered-SROIE for tampered scene-text detection in retail receipts. The publisher abstract and author repository report 986 images, with 626 training and 360 test images. Their method combines RGB- and frequency-domain features through a global RGB-frequency relationship module, and the abstract reports F-measures of 95.97% for authentic text and 96.80% for tampered text [46]. This is closer to receipt text tampering than generic natural-image forensics, but it remains an SROIE retail-receipt benchmark rather than an Arabic mobile-wallet dataset. The figures are abstract-reported; the full journal article has not been charted, and no messaging-app or transaction-provider verification is reported [46]. LogicLens later evaluates on the same T-SROIE benchmark, but it is a separate study [44].


### 5.15 Cross-domain evidence summary

| Evidence domain | Representative sources | What the evidence supports | What it does not establish |
|---|---|---|---|
| Smartphone screenshot text forgery | STFD and FSTS [21], [25] | Localized text-manipulation research on real-device screenshots, including payment-related interface contexts | Arabic-wallet coverage, Yemen-specific data, or controlled messaging-app robustness |
| Receipt/document text manipulation | Find it again!, Tampered-SROIE, LogicLens [16], [44], [46] | Detection and localization methods evaluated on receipt-derived or document-text benchmarks | Generalization to native wallet screenshots, Arabic fields, or transaction truth |
| Arabic OCR and receipt understanding | ReceiptSense/CORU, KITAB-Bench, Arabic document OCR resources [3], [10], [14], [18] | Arabic/mixed-language recognition, layout understanding, and structured field extraction | Forgery labels or proof that extracted transaction details are genuine |
| Messaging-app transformation | WhatsApp PNG transfer study and TruFor [7], [28] | Transfer pathways can alter image data; forensic localization performance can vary after WhatsApp/Facebook processing | A universal transformation profile or wallet-specific detector accuracy |
| AI-generated document/receipt forgeries | AIForge-Doc, GPT4o-Receipt, DanceText, MLLM-Edit, DocTwin [26], [29], [30], [34], [40], [43], [45] | Benchmarks expose generator-specific, cross-domain, and dataset-construction challenges | Validated detection of post-capture edits in Arabic wallet screenshots |
| Payment-record corroboration | Seetharaman and Bulusu [20] | A conceptual workflow linking extracted screenshot fields to authoritative payment records | An empirically validated implementation or a screenshot-only proof of settlement |
| WhatsApp screenshot triage | Simanjuntak [35] | A technical discussion of metadata, ELA, OCR, and corroboration, including recompression caveats | Measured diagnostic performance; the article reports no empirical dataset or experiment |

The evidence roles above are intentionally qualitative. They do not represent counts of included studies, pooled performance estimates, or a completed PRISMA-ScR selection. The same publication may contribute to more than one technical theme, and companion dataset releases are not counted as independent studies.

## 6. Discussion

The discussion interprets the verified evidence map rather than a completed systematic selection corpus. It therefore distinguishes direct screenshot evidence from adjacent receipt/document evidence and component resources, and avoids estimating the prevalence of methods across the entire literature. Arabic OCR accuracy is distinguished from accurate extraction and interpretation of transaction fields, while image-integrity analysis is distinguished from transaction verification.

The mapped studies differ in the realism of screenshot acquisition and sharing conditions, the plausibility of their manipulation scenarios, the representativeness of their datasets, and the safeguards used to prevent data leakage. These differences limit direct comparison and make false-positive risk under legitimate variation in wallet interfaces, languages, currencies, and application versions a central consideration for future evaluation.

### 6.1 Cross-domain evidence synthesis and transferability

#### 6.1.1 The evidence is distributed across complementary datasets

The available resources should not be treated as interchangeable benchmarks. CORU/ReceiptSense provides a substantial Arabic-English retail-receipt understanding resource, with annotations designed for OCR, line-level recognition, and structured extraction [10]. Its contribution is linguistic and structural: it can support investigation of Arabic receipt text, field association, and post-OCR parsing. It does not, on the cited record, provide manipulated-versus-authentic labels for wallet screenshots. It therefore cannot establish forensic detection performance.

AraReceipt, described in the GAIDA preprint, is a smaller Arabic retail-receipt annotation resource with 100 images and 25 key-information classes [14]. Its value lies in manually annotated field data and the discussion of human-in-the-loop data preparation; the reported Arabic dataset was annotated by a single annotator without independent review. The reported single-annotator workflow is a limitation: without independent annotation or agreement statistics, label reliability cannot be quantified from the reported process. The dataset is also not a wallet screenshot forgery benchmark. It should be used as component evidence, not direct evidence for the target task.

Find it again! is closer to document forgery because it explicitly labels altered receipt images and annotates modified regions and entities. The project describes 988 SROIE-derived scanned receipts, including 163 with realistic fraudulent modifications [16]. This is valuable for receipt-level manipulation detection and localization, but its source material is scanned retail receipts. Its results cannot be assumed to transfer to native mobile screenshots, Arabic interfaces, or wallet-specific transaction semantics. The distinction between a scanned paper receipt and a digitally rendered application screen is not cosmetic: acquisition artifacts, text rasterization, compression history, layout regularity, and provenance differ.

The ICPR 2018 Fraud Document Contest receipt subset used in forged-text research provides another component: localized alterations to receipt text, including short numerical price strings [17]. It highlights the need to evaluate text-region manipulation rather than relying only on whole-image classification. Yet a character-level or cropped-region task does not automatically represent an entire wallet interface, and it does not test Arabic script or authoritative transaction status.

FORENSIQ describes a multimodal financial-document architecture combining visual signals, OCR consensus, arithmetic validation, and contextual vendor information [19]. This is a useful architectural precedent for evidence fusion. However, the reported evaluation includes synthetically generated counterfeit invoices because real forged corporate invoices were unavailable in the study's stated setting. Invoice arithmetic and vendor registries also differ from person-to-person wallet transfers, where recipient identity, transaction state, reference identifiers, reversals, and provider-side records may matter more than line-item totals. Its reported metrics must remain attributed to that benchmark and must not be presented as expected performance on wallet screenshots.

#### 6.1.2 Why cross-domain transfer is a central validity threat

A model trained on scanned receipts may learn paper texture, scanner noise, print characteristics, or layout conventions that are absent from a native screenshot. A model trained on social-media photographs may learn camera and scene statistics that do not exist in a digitally rendered interface. A model trained on synthetic invoice manipulations may learn the generator's editing signatures rather than the diversity of real-world edits. These are forms of domain shift and dataset-construction bias.

For this reason, any future empirical study should report results separately by acquisition pathway: native screenshot, screenshot exported or saved by the wallet application, image forwarded through a messaging application, screenshot photographed from another display, and scanned paper receipt. These categories should not be pooled without an explicit rationale. The same applies to manipulation type, image format, resolution, language/script, and platform transformation.

Dataset splits should be made at the source-document or transaction-template level where possible, not merely by randomly splitting near-duplicate images. Otherwise, the same interface template, merchant layout, or original image may leak across training and test partitions. A credible evaluation should include a held-out wallet/provider or interface family and a held-out transformation pathway. If such external validation is unavailable, the limitation should be explicit.

#### 6.1.3 A layered evaluation model

The evidence supports separating four evaluation targets:

1. **Visual integrity:** whether image-level or region-level evidence is consistent with manipulation. Appropriate outputs include image-level classification and pixel/region localization, each evaluated with its own metrics.
2. **Textual fidelity:** whether extracted Arabic and mixed-script fields are recognized correctly. OCR should be evaluated using character- or word-level error measures and field-level exact-match rates, with separate reporting for Arabic-Indic digits, Western digits, mixed-direction strings, and low-resolution text.
3. **Semantic and structural consistency:** whether labels and values form a plausible record under a documented provider-specific schema. This layer must account for legitimate variations, localization, pending/failed/reversed states, and software-version differences. A consistency score is not proof of authenticity.
4. **Transaction truth:** whether the claimed transfer exists and has the stated status in an authoritative provider record or authorized payment-system source. This cannot be inferred from pixels alone.

The layers should be evaluated independently before any fusion score is proposed. Otherwise, a system may conceal a weak OCR component behind a strong visual classifier, or appear to verify payment when it only checks internal consistency. A deployment interface should communicate uncertainty and the evidence layer actually assessed rather than output an unqualified “real payment” verdict.

#### 6.1.4 Messaging transformations require controlled, versioned experiments

A messaging application should be treated as a transformation pipeline whose behavior may vary with platform version, device, file type, image dimensions, upload method, and user settings. A study that observes a change in one PNG-transfer pathway cannot support a universal claim about all WhatsApp transfers, much less Telegram, Signal, or future versions [7]. Compression artifacts can be relevant to forensic analysis, but recompression is also a routine benign operation. It is neither necessary nor sufficient evidence of fraud [8], [9].

A reproducible experiment should preserve the original file, compute cryptographic hashes before and after each transfer, record the application and operating-system versions, record whether the image was sent as a photo or file/document, and retain the received derivative without additional editing. Each transformation should be repeated across devices and settings. The analysis should measure both image-quality change and detector performance, because a transformation may degrade human readability without affecting a detector, or preserve visual appearance while disrupting forensic traces.

#### 6.1.5 Minimum reporting requirements for a future wallet-specific benchmark

A benchmark intended to close the identified domain gap should document:

- lawful collection, consent, privacy controls, and removal of personal or financial identifiers;
- wallet/provider and interface version, with a policy for software updates;
- acquisition pathway and full transformation history;
- authentic, manipulated, and benignly edited examples, with clear operational definitions;
- manipulation-region and affected-field annotations, with independent review and agreement reporting;
- realistic class balance and a transparent account of any synthetic examples;
- source-level split controls and external validation;
- image-level, region-level, OCR, and field-level metrics, with confidence intervals where appropriate;
- robustness tests across compression, resizing, cropping, screenshot export, and messaging transfer;
- an explicit separation between image manipulation detection and provider-side transaction verification.

A dataset should not be described as representative of real fraud merely because its images look realistic. The provenance of authentic examples, the method used to construct manipulated examples, and the validation of ground-truth labels are all material to the strength of the resulting evidence.

#### 6.1.6 Implications for the present review

The verified evidence map demonstrates that relevant components exist across Arabic receipt understanding, receipt forgery detection, forged-text localization, general image forensics, and compression analysis. The closest evidence for screenshot-specific manipulation comes from STFD and FSTS [21], [25]. Receipt-domain manipulation evidence includes Find it again!, Tampered-SROIE, and later T-SROIE evaluations [16], [44], [46], but these sources concern scanned retail receipts rather than Arabic wallet interfaces. Arabic receipt resources primarily support OCR and structured understanding rather than forgery localization [10], [14], [18]. The most defensible interpretation is therefore a structured transferability gap at the intersection of language, interface, manipulation, and sharing pathway—not a claim that relevant research does not exist.

The evidence synthesis remains bounded by the incomplete database-search and screening workflow. The manuscript does not report a final PRISMA flow or included-study denominator, and the source-level evidence map should not be mistaken for a completed census of the literature.

The 2024 payment-screenshot disclosure proposes extracting transaction fields and comparing them with payment-platform information [20]. It is retained as conceptual grey-literature evidence because it reports no reproducible implementation, dataset, or measured performance. The JASTE article provides a technical discussion of WhatsApp screenshot triage and ELA sensitivity to recompression, but the inspected article reports no empirical dataset or performance evaluation [35]. These sources reinforce the distinction between a proposed workflow and a validated method.





### 6.2 Additional discussion themes for the completed evidence map

#### 6.2.1 The gap between component performance and system validity

A recurring risk in applied AI research is to infer end-to-end reliability from strong component-level metrics. High OCR accuracy does not establish that a receipt is genuine. High image-manipulation classification accuracy on a benchmark does not establish performance on wallet screenshots. Good image similarity after transfer does not establish preservation of all semantically important fields. The target problem requires evaluation at multiple levels and against distinct ground truths.

The completed review should therefore report component performance separately and identify whether any study evaluates a complete workflow. Where no direct study is found, the gap should be stated as an absence in the searched evidence base, with the search scope and limitations clearly described—not as proof that no such work exists anywhere.

#### 6.2.2 Benign transformations and fairness to legitimate users

Legitimate images may be resized, compressed, cropped for convenience, or forwarded multiple times. A detector that treats every such transformation as suspicious could produce unacceptable false positives. Evaluation datasets should include benign transformations alongside manipulations and should cover multiple devices, interface versions, image formats, and sharing pathways.

The operational threshold should reflect the cost of errors. A system used for triage may appropriately flag an image for manual review, whereas a system that labels a person dishonest or rejects a payment claim requires a much stronger evidentiary basis. The review should distinguish decision-support tools from automated adjudication.

#### 6.2.3 Interface diversity and temporal drift

Wallet applications change their visual design, field labels, typography, localization, and transaction-state wording. A model may learn a particular template rather than general indicators of manipulation. It may then fail when a provider updates its interface or introduces a new receipt format. Dataset documentation should include provider, application version, locale, operating system, capture method, and collection period where disclosure is safe and lawful.

Temporal evaluation is especially important. Training and test sets should not simply contain random images from the same small collection. Where possible, later interface versions or separately collected transactions should be held out to assess drift.

#### 6.2.4 Multilingual and mixed-direction content

Arabic receipts may contain Arabic labels, English brand names, Western digits, Arabic-Indic digits, Latin transaction identifiers, and currency symbols. Directionality errors can reorder visual strings or misassociate labels and values. Evaluation should include both recognition and field-level interpretation, with original strings preserved for audit. A normalization pipeline should be documented and reversible where possible.

#### 6.2.5 Evidence handling and reporting

An image analysis report should avoid categorical claims unsupported by the method. It should distinguish observations (“the file contains evidence consistent with recompression”) from interpretations (“the image may have undergone additional processing”) and conclusions (“the available evidence is insufficient to determine whether the transaction occurred”). It should record file hashes, analysis copies, software versions, processing steps, and limitations.

Where the original file is unavailable and only a screenshot forwarded through a messaging service remains, the report should state that limitation. The inability to recover metadata or identify a compression history should not be converted into a presumption of fraud.

#### 6.2.6 Implications for dataset construction

A future dataset should be designed around ethical and technical validity. Synthetic receipts can provide controlled variation without exposing real financial identifiers, but synthetic data may not reproduce all characteristics of real applications. Consented real-world examples may improve realism but require strict minimization, de-identification, access controls, and institutional review where applicable.

The dataset should preserve a record of the source artifact, each transformation, and the corresponding ground-truth labels. Each derivative should be linked to its parent artifact so that train/test leakage can be prevented. Manipulation labels should identify the affected field or region and the operation class, while benign transformation labels should capture ordinary sharing and editing operations.

#### 6.2.7 Implications for system design

A future system should be designed as an evidence-assessment aid rather than an autonomous fraud judge. It should produce separate findings for file properties, forensic indicators, OCR output, structural checks, and external verification status. Uncertainty and missing evidence should be visible. If the image is too degraded or the methods disagree, the system should abstain rather than force a binary answer.

The strongest verification path remains an authorized transaction lookup through the wallet provider or payment infrastructure. Image analysis can help identify inconsistencies or prioritize review, but it cannot substitute for the authoritative transaction record.


## 7. Implications for future research

The mapped evidence supports a focused research agenda rather than an immediate claim of a deployable detector:

1. **Build a target-domain dataset.** Develop a governed collection of consented or carefully simulated Arabic wallet-receipt interfaces, with clear provenance and separation of native screenshots, exported images, photographed screens, and scanned receipts.
2. **Establish defensible ground truth.** Record the source artifact and each derivative; annotate altered regions and fields; distinguish malicious manipulation from benign editing; and validate transaction state only through authorized provider-side records where consent and access permit.
3. **Evaluate the full transformation chain.** Test controlled resizing, cropping, format conversion, screenshot capture, and messaging-app pathways while recording application/device versions and cryptographic hashes.
4. **Measure Arabic field extraction.** Report OCR character/word error and field-level exact match separately for Arabic-Indic digits, Western digits, mixed-direction identifiers, labels, amounts, dates, and recipient names.
5. **Prevent data leakage and shortcut learning.** Split by source transaction/template and provider/interface family; audit duplicate originals, grayscale or metadata shortcuts, and synthetic-generator fingerprints; and report external validation.
6. **Separate model outputs.** Report image-level detection, region localization, OCR, semantic consistency, and provider verification as distinct outputs with uncertainty and abstention behavior.
7. **Evaluate human consequences.** Measure false-positive rates under benign sharing transformations and avoid automated accusations or payment adjudication based on image-only evidence.

These priorities follow from limitations observed across the mapped screenshot, receipt, OCR, and generative-document resources; they are recommendations for future empirical work, not claims that such a system has already been validated.


### 7.1 Research handoff: the stopping point and next steps

The present work stops at a verified, discovery-stage evidence map and a source-level synthesis. It does not claim to have exhausted the literature, completed all planned database searches, closed eligibility screening, or validated a detection system. The next research team should therefore treat the current repository as a documented starting point—not as a final inventory of all available evidence.

The handoff point is defined by the following unresolved tasks, in priority order:

1. **Complete the search before extending the conclusions.** Execute and archive the planned searches in Scopus, Web of Science, ScienceDirect, IEEE Xplore, and ACM Digital Library where institutional access permits. Record the exact platform, search date, full query, filters, result count, export format, and any access limitation. Search relevant Arabic-language scholarly sources and regional repositories using documented Arabic and English query variants. If a source cannot be accessed, record the attempt and reason; do not silently treat it as a negative result.
2. **Reconcile the candidate corpus.** Import the original exports, preserve raw records, deduplicate using transparent rules, link conference/preprint/journal versions and companion datasets to their parent study families, and retain a decision log. Then complete independent or appropriately checked title/abstract and full-text screening against the protocol, with reasons for full-text exclusion.
3. **Update and freeze the evidence chart.** Revisit the current source notes, retrieve newly eligible full texts, correct metadata against publisher records, chart all eligible sources using the same versioned form, and distinguish empirical papers from preprints, datasets, repositories, technical disclosures, and commentary. Record the date on which the search was last updated.
4. **Close the reporting record.** Generate PRISMA-ScR flow numbers only from the reconciled screening log; complete the checklist; document protocol deviations; and revise the abstract, results, discussion, and conclusion if the expanded corpus changes the evidence map.
5. **Move from evidence mapping to empirical validation.** If the literature still supports the identified gap, design a separately approved, privacy-preserving benchmark for Arabic wallet-like interfaces. Establish provenance and ground truth, include benign as well as malicious edits, document device and messaging-transfer pathways, split by source/template/provider to prevent leakage, and report external validation. Do not use real customer receipts or transaction identifiers without lawful authorization and appropriate ethics safeguards.
6. **Test the transaction-verification boundary.** Where feasible and authorized, compare displayed receipt fields with provider-side transaction states. Define pending, failed, reversed, refunded, and settled states explicitly. Keep image-forensic suspicion, OCR extraction, semantic consistency, and transaction settlement as separate outputs.
7. **Evaluate deployment and human impact.** Measure false positives under ordinary recompression and sharing, calibration and abstention, performance across devices/providers/language variants, and the consequences of incorrect accusations. A detector should support review, not independently adjudicate payment or accuse a person.

Researchers who cannot access one or more databases should report the precise coverage achieved and the resulting limitation, then continue with accessible sources and citation chaining. They should not infer that inaccessible databases contain no relevant studies. Likewise, a lack of Arabic-wallet-specific papers in the current mapped set is a gap in the verified evidence—not proof that no such work exists anywhere.

**What the next researcher can contribute:** the highest-value continuation is a reproducible, fully searched and screened update of this evidence map, followed—if justified—by a target-domain benchmark and controlled transfer experiments. A new algorithm is not the first required contribution; closing the evidence and ground-truth gaps is.

## 8. Limitations

This manuscript reports a verified evidence map, not a closed PRISMA-ScR review. Its principal limitations are therefore methodological and domain-related.

First, the search record is incomplete for a final scoping review. Targeted open-web and source-level verification has been documented, but the manuscript does not have verified institutional exports and complete search histories for every planned bibliographic database. In particular, the planned Scopus, Web of Science, ScienceDirect, IEEE Xplore, and ACM Digital Library search/export workflow has not been closed in the project record. No database hit counts or final selection totals can therefore be reported. The absence of such totals must not be interpreted as zero results, and the sources currently mapped cannot be assumed to represent all relevant global or Arabic-language research.

Second, the full-text assessment is uneven. Some primary studies and supplements were inspected in full, whereas other records are supported by publisher abstracts, repository documentation, dataset cards, or technical disclosures only. These evidence levels are explicitly distinguished in the source notes and charting records. Findings from abstracts or dataset cards should not be treated as equivalent to a complete methodological appraisal.

Third, the evidence is heterogeneous. Natural photographs, scanned paper receipts, rendered documents, native smartphone screenshots, and messaging-app derivatives have different acquisition and processing characteristics. Their datasets, labels, and metrics cannot be pooled as though they represent one common target domain. The same caution applies to binary image classification, pixel localization, OCR recognition, and transaction-state verification.

Fourth, the current mapped Arabic resources primarily support OCR and document understanding rather than forensic manipulation detection in wallet screenshots. Adjacent multilingual and general-document benchmarks may inform method selection but do not establish Arabic-wallet performance. The geographic, provider, dialect, currency, and interface coverage of the available resources is also limited or not consistently reported.

Fifth, messaging-platform behavior is version- and pathway-dependent. A result obtained for one image format, device, application version, or send mode cannot be generalized to all WhatsApp or Telegram transfers. Recompression may occur during benign sharing and is not, by itself, evidence of fraud.

Finally, a scoping evidence map does not establish operational diagnostic accuracy or a legally valid decision threshold. No screenshot-only method can establish that a payment settled. Transaction truth requires an authorized and authoritative provider-side record, interpreted according to the provider's transaction-state semantics.

## 9. Conclusion

The evidence mapped in this manuscript shows that the technical components relevant to Arabic mobile-wallet receipt screenshot assessment exist, but they have been evaluated in separate and materially different settings. Smartphone screenshot-forgery datasets provide the closest evidence for localized text manipulation in interface captures. Receipt-forgery datasets demonstrate methods for detecting altered text and document regions, but are largely based on scanned retail receipts. Arabic OCR and receipt-understanding resources support recognition and structured extraction, yet do not establish whether a wallet screenshot is genuine. General image-forensics studies show that recompression and messaging transfer can affect forensic performance, but the reported results are not specific to Arabic payment interfaces.

Accordingly, the principal research gap is not the absence of image forensics or Arabic OCR as individual fields. It is the lack, within the sources verified for this evidence map, of an integrated and reproducibly evaluated approach that combines Arabic wallet-interface data, realistic manipulation ground truth, controlled messaging-app transformations, and independent transaction-state verification. Future work should address this gap through a privacy-preserving benchmark and a layered evaluation protocol.

A screenshot should remain a visual artifact, not conclusive proof that a payment was completed. Image analysis can identify indicators consistent with alteration and support triage; OCR can extract displayed fields; structural checks can identify inconsistencies. None of these alone establishes transaction settlement. That requires confirmation against an authoritative payment-provider record or equivalent authorized system of record.

This conclusion is limited to the evidence mapped and verified in the current repository. It is not a claim that no relevant study exists outside the searched and retrieved sources, and it does not imply that the scoping-review search, screening, or PRISMA-ScR process is complete. The appropriate stopping point for this stage is therefore a transparent research handoff: complete the documented database searches and screening, refresh the evidence map, and only then decide whether the identified gap remains open or has been narrowed by newly retrieved studies. The next researcher should be able to reproduce the search, understand every access limitation, and continue from the unresolved tasks listed in Section 7.1.

## Declarations

### Ethics approval
Not applicable to this evidence map of published literature. No human-participant data were collected for this manuscript.

### Consent to participate
Not applicable.

### Consent for publication
Not applicable.

### Data availability
This manuscript is a preliminary evidence map based on targeted discovery and source-level verification. Exhaustive subscription-database exports, complete deduplication, dual independent human screening, full-text eligibility assessment, and final study-level charting remain pending. No numerical PRISMA-ScR flow counts or completed-review totals are claimed.

### Funding
No external funding was received. This work was a self-funded academic effort at the Department of Information Technology, Al-Manar University College, Yemen. This statement is redacted in the anonymised blind-review version.

### Conflicts of interest
The author declares no competing financial interests or personal relationships with any mobile-wallet provider or commercial entity.

### Author contributions
Mohammed Ghaleb Alaosimi is the sole author and is responsible for the conceptualization, methodology, investigation, source verification, data curation, analysis, visualization, and writing of this manuscript.

### Acknowledgements
The author gratefully acknowledges Prof. Dr. Abdul Razzaq Al Ahdal for academic supervision and guidance. The supervisor is acknowledged here only and is not an author.

### Use of AI-assisted tools
AI-assisted tools were used transparently for research organization, language editing, formatting, and preliminary consistency checks. The author reviewed the resulting material, verified the manuscript, and takes full responsibility for all content, interpretations, and claims, including the accuracy and integrity of the final submission.

## References


[1] A. C. Tricco et al., “PRISMA Extension for Scoping Reviews (PRISMA-ScR): Checklist and Explanation,” *Annals of Internal Medicine*, vol. 169, no. 7, pp. 467–473, 2018, doi: 10.7326/M18-0850.

[2] S. Faizullah, M. S. Ayub, S. Hussain, and M. A. Khan, “A Survey of OCR in Arabic Language: Applications, Techniques, and Challenges,” *Applied Sciences*, vol. 13, no. 7, Art. no. 4584, 2023, doi: 10.3390/app13074584.

[3] A. Heakl et al., “KITAB-Bench: A Comprehensive Multi-Domain Benchmark for Arabic OCR and Document Understanding,” in *Findings of the Association for Computational Linguistics: ACL 2025*, pp. 22006–22024, 2025, doi: 10.18653/v1/2025.findings-acl.1135.

[4] L. Zheng, Y. Zhang, and V. L. L. Thing, “A Survey on Image Tampering and Its Detection in Real-World Photos,” *Journal of Visual Communication and Image Representation*, vol. 58, pp. 380–399, 2019, doi: 10.1016/j.jvcir.2018.12.022.

[5] H. Mareen, L. De Neve, P. Lambert, and G. Van Wallendael, “Harmonizing Image Forgery Detection and Localization: Fusion of Complementary Approaches,” *Journal of Imaging*, vol. 10, no. 1, Art. no. 4, 2024, doi: 10.3390/jimaging10010004.

[6] P. Duszejko, T. Walczyna, and Z. Piotrowski, “Detection of Manipulations in Digital Images: A Review of Passive and Active Methods Utilizing Deep Learning,” *Applied Sciences*, vol. 15, no. 2, Art. no. 881, 2025, doi: 10.3390/app15020881.

[7] F. Anwar, A. Fadlil, and I. Riadi, “Image Quality Analysis of PNG Images on WhatsApp Messenger Sending,” *Telematika*, vol. 14, no. 1, pp. 1–12, 2021, doi: 10.35671/telematika.v14i1.1114.

[8] Y.-L. Chen and C.-T. Hsu, “Detecting Recompression of JPEG Images via Periodicity Analysis of Compression Artifacts for Tampering Detection,” *IEEE Transactions on Information Forensics and Security*, vol. 6, no. 2, pp. 396–406, 2011, doi: 10.1109/TIFS.2011.2106121.

[9] Z. Chen, Y. Zhao, and R. Ni, “Detection of Operation Chain: JPEG-Resampling-JPEG,” *Signal Processing: Image Communication*, vol. 57, pp. 8–20, 2017, doi: 10.1016/j.image.2017.04.008.

[10] A. Abdallah, M. Mounis, M. Abdalla, M. S. Kasem, M. Mahmoud, I. Abdelhalim, M. Elkasaby, Y. ElBendary, and A. Jatowt, “ReceiptSense: Beyond Traditional OCR—A Dataset for Receipt Understanding,” *arXiv preprint* arXiv:2406.04493, v2, 2025 (initial submission 2024), doi: 10.48550/arXiv.2406.04493.

[11] B. Guttman, D. R. White, S. Williams, and T. Walraven, *Digital Evidence Preservation: Considerations for Evidence Handlers*, NIST Interagency Report 8387, National Institute of Standards and Technology, 2022, doi: 10.6028/NIST.IR.8387.

[12] F. Z. Mehrjardi, A. M. Latif, M. S. Zarchi, and R. Sheikhpour, “A Survey on Deep Learning-Based Image Forgery Detection,” *Pattern Recognition*, vol. 144, Art. no. 109778, 2023, doi: 10.1016/j.patcog.2023.109778.

[13] M. M. R. Rana, M. A. Rahman, K. H. Talukder, S. M. Galib, and N. Siddique, “A Benchmark for Image Forgery Detection and Localization on Social Media Images,” *Journal of Sensor and Actuator Networks*, vol. 15, no. 3, Art. no. 40, 2026, doi: 10.3390/jsan15030040.

[14] I. Mesabah, A. Elhosary, P. Sandulu, D. Obradovic, and S. J. Vollmer, “GAIDA: Generative AI for Human-in-the-Loop Document Annotation,” *arXiv preprint* arXiv:2610.26362, 2026, doi: 10.48550/arXiv.2610.26362.

[15] D. Chakraborty, “Bill Safe: Intelligent Forgery Detection with CNN and Upgrade Sand Cat Swarm Optimization,” *Discover Computing*, vol. 28, Art. no. 84, 2025, doi: 10.1007/s10791-025-09602-5.

[16] B. Martínez Tornés, T. Taburet, E. Boros, K. Rouis, P. Gomez-Krämer, N. Sidere, A. Doucet, and V. Poulain d'Andecy, “Receipt Dataset for Document Forgery Detection,” in *Proceedings of the 17th International Conference on Document Analysis and Recognition (ICDAR 2023)*, vol. 3, pp. 454–469, 2023, doi: 10.1007/978-3-031-41682-8_28.

[17] L. Nandanwar, P. Shivakumara, P. Mondal, K. S. Raghunandan, U. Pal, T. Lu, and D. Lopresti, “Forged text detection in video, scene, and document images,” *IET Image Processing*, vol. 14, no. 17, pp. 4744–4755, 2020, doi: 10.1049/iet-ipr.2020.0590.

[18] Humans in the Loop, “Arabic Documents OCR Dataset,” open-access dataset, 10,000 images, CC0 1.0. [Online]. Available: https://humansintheloop.org/resources/datasets/arabic-documents-ocr-dataset/. Accessed: Dec. 18, 2026.

[19] C. S. Gowtham, T. Gurusankeerth, G. L. Priya, and A. Samraj, “A Multi-Modal Approach to Automated Financial Document Forgery Detection Using CNN and Semantic Validation,” in *2026 International Conference on Data Science for Cyber-Physical Systems Resilience using Advanced Applications (ICDCA)*, 2026, doi: 10.1109/ICDCA69396.2026.11620092.

[20] U. Seetharaman and S. Bulusu, “Payment Screenshot Verification for Fraud Prevention,” *Technical Disclosure Commons, Defensive Publications Series*, Oct. 25, 2024. [Online]. Available: https://www.tdcommons.org/dpubs_series/7477.

[21] Z. Yu, B. Li, Y. Lin, J. Zeng, and J. Zeng, “Learning to Locate the Text Forgery in Smartphone Screenshots,” in *ICASSP 2023—2023 IEEE International Conference on Acoustics, Speech and Signal Processing*, pp. 1–5, 2023, doi: 10.1109/ICASSP49357.2023.10095070.

[22] B. Martínez Tornés, E. Boros, A. Doucet, P. Gomez-Krämer, and J.-M. Ogier, “Detecting Forged Receipts with Domain-Specific Ontology-Based Entities & Relations,” in *Document Analysis and Recognition—ICDAR 2023*, pp. 184–199, 2023, doi: 10.1007/978-3-031-41682-8_12.

[23] M. S. Kasem, M. Mahmoud, and H.-S. Kang, “Advancements and Challenges in Arabic Optical Character Recognition: A Comprehensive Survey,” *ACM Computing Surveys*, vol. 58, no. 4, pp. 109:1–109:37, 2026, doi: 10.1145/3768150.

[24] Z. Zhao, W. Xia, E. Wei, Y. Zhang, J. Mo, T. Zhang, Y. Dai, Z. Chen, Y. Tao, and S. Ren, “DOCFORGE-BENCH: A Comprehensive 0-shot Benchmark for Document Forgery Detection and Analysis,” *arXiv preprint* arXiv:2603.01433, version 3, revised Oct. 24, 2026, doi: 10.48550/arXiv.2603.01433. [Online]. Available: https://arxiv.org/abs/2603.01433.

[25] Z. Yu, H. Xie, J. Zhang, J. Ni, W. Su, and J. Huang, “Toward Real-world Text Image Forgery Localization: Structured and Interpretable Data Synthesis,” in *Advances in Neural Information Processing Systems 38, Datasets and Benchmarks Track*, 2025, doi: 10.52202/085713-5085.

[26] J. Wu, Y. Zhou, M. Xu, Z. Liang, J. Xue, M. Yang, S. Chen, J. Huan, and S. Ren, “AIForge-Doc: A Benchmark for Detecting AI-Forged Tampering in Financial and Form Documents,” *arXiv preprint* arXiv:2602.20569, 2026, doi: 10.48550/arXiv.2602.20569.


[27] C. Qu, C. Liu, Y. Liu, X. Chen, D. Peng, F. Guo, and L. Jin, “Towards Robust Tampered Text Detection in Document Image: New Dataset and New Solution,” in *Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)*, 2023, pp. 5937–5946, doi: 10.1109/CVPR52729.2023.00575.

[28] F. Guillaro, D. Cozzolino, A. Sud, N. Dufour, and L. Verdoliva, “TruFor: Leveraging All-Round Clues for Trustworthy Image Forgery Detection and Localization,” in *Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)*, 2023, pp. 20606–20615, doi: 10.1109/CVPR52729.2023.01974.

[29] J. Wu, Y. Zhou, D. T. Ng, X. Shen, K. Zewde, A. Raj, T. Duong, and S. Ren, “When the Forger Is the Judge: GPT-Image-2 Cannot Recognize Its Own Faked Documents,” *arXiv preprint* arXiv:2604.25213, 2026. [Online]. Available: https://arxiv.org/abs/2604.25213.

[30] Scam.AI, “AIForge-Doc v1.0.2: AI-Forged Document Images” and “AIForge-Doc v2.0.2: A Paired Benchmark of GPT-Image-2 Document Forgeries,” dataset cards, Dec. 3, 2026. [Online]. Available: https://huggingface.co/datasets/Scam-AI/AIForge-Doc-v1 and https://huggingface.co/datasets/Scam-AI/AIForge-Doc-v2.

[31] A. K. Pandey and M.-C. Chang, “EviForensics: Do Forensic Reasoners Check the Image? Evidence-Grounded Detection, Localization, and Explanation,” *arXiv preprint* arXiv:2612.26038, 2026. [Online]. Available: https://arxiv.org/abs/2612.26038.

[32] J. Zhang, S. Gao, Z. Chen, Y. Liu, and Y. Zhou, “Open-Set Visual Text Forensics via Sparse-Constraint Rectified Flow,” in *Proceedings of the 34th ACM International Conference on Multimedia (MM ’26)*, 2026, doi: 10.1145/3767308.3836003.

[33] K. Wong, K. Li, Y. Chen, H. Wu, and J. Zhou, “SEED: Simple ViT and Evolving Harness for Explainable Text Forgery Detection,” in *Proceedings of the 34th ACM International Conference on Multimedia (MM ’26)*, 2026, doi: 10.1145/3767308.3837701.

[34] Z. Yu, Y. Tian, J. Zhang, J. Ni, L. Zhu, A. Kot, and X. Jiang, “MLLM-Edit: Benchmarking Image Forgery Detection and Localization under MLLM-based Editing,” in *Advances in Neural Information Processing Systems (NeurIPS 2026), Evaluations and Datasets Track*, 2026. [Online]. Available: https://openreview.net/pdf?id=KwlZaWL5xN.

[35] M. Simanjuntak, “Digital Image Forensics for Authenticating WhatsApp Screenshots Using Metadata and Error-Level Analysis,” *Journal of Applied Science and Technology in Engineering*, vol. 1, no. 1, pp. 21–30, Feb. 2026. [Online]. Available: https://jurnal.aretelitera.com/jaste/article/view/44. Technical review; journal self-reports double-blind peer review; Garuda lists E-ISSN 31645739 and the article (no DOI). The PDF's article-level review dates and ISSN remain placeholders. Journal review policy: https://jurnal.aretelitera.com/jaste/peer-review-process.

[36] A. Ribeaud, “Arabic OCR in the UAE: 14 Engines, Gemini First on Scans,” technical benchmark report, updated Nov. 30, 2026. [Online]. Available: https://arelion.dev/arabic-ocr/ ; code and results: https://github.com/Antonhansel/arabic-ocr-bench.

[37] masterofaudio2077, “Egyptian Receipts OCR Dataset,” Hugging Face dataset card, 2026. [Online]. Available: https://huggingface.co/datasets/masterofaudio2077/egyptian-receipts-ocr. Synthetic resource; visible viewer count and narrative count differ; licence not confirmed.

[38] context212, “Alhazen-OCR Data,” Hugging Face dataset card, 2026. [Online]. Available: https://huggingface.co/datasets/context212/context212-alhazen-ocr. Arabic OCR resource; primarily synthetic documents/invoices and handwriting, without forgery labels.

[39] M. Gardella, J. Umpierrez, A. Tadros, S. Mowlavi, N. Bottaioli, D. Belzarena, G. Facciolo, R. Y. He, J.-M. Morel, and R. Grompone von Gioi, “Scanned documents forensics: detecting inserted characters through noise and chromatic artifacts,” in *Proceedings of the IEEE/CVF International Conference on Computer Vision Workshops (ICCVW), VisionDocs*, pp. 7574–7584, 2025. [Online]. Available: https://openaccess.thecvf.com/content/ICCV2025W/VisionDocs/papers/Gardella_Scanned_documents_forensics_detecting_inserted_characters_through_noise_and_chromatic_ICCVW_2025_paper.pdf.

[40] C. Qu, Y. Zhong, X. Zhu, J. Li, C. Jiang, J. Liu, and L. Jin, “Detect Any AI-Counterfeited Text Image,” in *Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)*, 2026. [Online]. Available: https://openaccess.thecvf.com/content/CVPR2026/papers/Qu_Detect_Any_AI-Counterfeited_Text_Image_CVPR_2026_paper.pdf.

[41] B. Guan et al., “NTIRE 2026 Challenge on End-to-End Financial Receipt Restoration and Reasoning from Degraded Images: Datasets, Methods and Results,” in *Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition Workshops (CVPRW)*, 2026. [Online]. Available: https://openaccess.thecvf.com/content/CVPR2026W/NTIRE/papers/Guan_NTIRE_2026_Challenge_on_End-to-End_Financial_Receipt_Restoration_and_Reasoning_CVPRW_2026_paper.pdf.

[42] K. Wong, J. Zhou, H. Wu, Y.-W. Si, and J. Zhou, “ADCD-Net: Robust Document Image Forgery Localization via Adaptive DCT Feature and Hierarchical Content Disentanglement,” in *Proceedings of the IEEE/CVF International Conference on Computer Vision (ICCV)*, pp. 19280–19289, 2025. [Online]. Available: https://openaccess.thecvf.com/content/ICCV2025/papers/Wong_ADCD-Net_Robust_Document_Image_Forgery_Localization_via_Adaptive_DCT_Feature_ICCV_2025_paper.pdf.

[43] Y. Zhang, S. Ren, A. Raj, E. Wei, D. Ng, A. Shen, J. Xu, Y. Zhang, and E. Marotta, “GPT4o-Receipt: A Dataset and human study for AI-Generated Document Forensics,” *arXiv preprint* arXiv:2603.11442v1, 2026, doi: 10.48550/arXiv.2603.11442. [Online]. Available: https://arxiv.org/abs/2603.11442.

[44] F. Zeng, C. Miao, J. Huang, Z. Tan, S. Gong, X. Yu, Y. Wang, H. Tan, W. Yao, and J. Li, “LogicLens: Visual-Logical Co-Reasoning for Text-Centric Forgery Analysis,” *arXiv preprint* arXiv:2512.21482v1, 2025, doi: 10.48550/arXiv.2512.21482. [Online]. Available: https://arxiv.org/abs/2512.21482.

[45] Q. Yan, R. Y. Chen, C. Zhang, D. Cociorva, and X. E. Wang, “DocTwin: A Paired, Factorized Dataset for Generative Document Forgery Detection,” *arXiv preprint* arXiv:2612.17277v1, 2026, doi: 10.48550/arXiv.2612.17277. [Online]. Available: https://arxiv.org/abs/2612.17277.

[46] Y. Wang, B. Zhang, H. Xie, and Y. Zhang, “Tampered text detection via RGB and frequency relationship modeling,” *Chinese Journal of Network and Information Security*, vol. 8, no. 3, pp. 29–40, 2022, doi: 10.11959/j.issn.2096-109x.2022035. [Online]. Available: https://github.com/wangyuxin87/Tampered_sroie.

[47] H. Wang, X. Cheng, J. Zhang, H. Wu, X. Xie, X. Luo, B. Ma, and J. Wang, “A Survey on JPEG Image Forensics: Exploring Key Advances and Persistent Challenges in Compression and Quantization Analysis,” *Computers & Security*, vol. 165, Art. no. 104864, 2026, doi: 10.1016/j.cose.2026.104864.

**Reference verification note:** Bibliographic metadata for references [1]–[19] was checked against publisher, proceedings, preprint, or official standards-body records during manuscript development. Reference [20] is a grey-literature technical disclosure and is not a peer-reviewed empirical study. References [21] and [22] are peer-reviewed conference papers; reference [23] is an ACM Computing Surveys article, assigned to the 2026 volume/issue record despite its 2025 online-first date. References [24], [26], [29], and [31] are arXiv preprints; reference [25] is a peer-reviewed NeurIPS 2025 paper; references [27] and [28] are peer-reviewed CVPR 2023 papers; references [32] and [33] are peer-reviewed ACM MM 2026 papers; reference [30] comprises official dataset-release cards, not independent studies; reference [35] is a contextual technical review with venue/peer-review verification pending; reference [36] is a non-peer-reviewed technical OCR benchmark; references [37] and [38] are dataset cards, not independent studies. The publisher's version-of-record page and abstract for reference [22] have been verified, including the author order and page range, but the chapter full text remains inaccessible in the retrieved source. The full text of reference [23] has been inspected from an accessible copy; its 2026 volume/issue assignment is corroborated by bibliographic indexing, while its 2025 copyright/production imprint should be retained as online-first history rather than used to change the issue year. The original full text of reference [21] remains incompletely retrieved; its official project repository and dataset documentation have been inspected, but these do not substitute for the paper itself. References [39]–[42] have been inspected at full-text level and are classified as scanned-document, multilingual AI-text, receipt-restoration, and general document-localization evidence, respectively. Reference [43] has also been inspected in full and is classified as close evidence for fully AI-generated receipt detection. References [44] and [45] are full-text-reviewed arXiv preprints: LogicLens provides T-SROIE receipt evaluation, and DocTwin provides paired generative-document evaluation. Reference [46] is verified from the publisher abstract and author repository; its full article is not described as full-text reviewed. References [3] and [10] have been read in full; [3] is the ACL 2025 version of KITAB-Bench, while [10] is cited as the arXiv v2 ReceiptSense preprint because its PDF still contains publication-template placeholders. Reference [47] is a peer-reviewed 2026 survey of JPEG image forensics; it is component evidence for compression forensics, not a study of messaging-app-specific processing or mobile-wallet screenshots. Full screening, database exports, and final eligibility reconciliation remain pending. The references support background and methods across adjacent domains. They do not establish a validated detector for Arabic mobile-wallet screenshots.
