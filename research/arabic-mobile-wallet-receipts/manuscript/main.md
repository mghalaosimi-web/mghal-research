# Detecting Manipulated Arabic Mobile-Wallet Receipt Screenshots: A Scoping Review of Image Forensics, Arabic OCR, and Messaging-App Recompression

**Arabic title:** كشف التلاعب في لقطات شاشة إيصالات المحافظ الإلكترونية العربية: مراجعة استكشافية لتقنيات الأدلة الجنائية الرقمية والتعرف الضوئي على الحروف وضغط الصور عبر تطبيقات التراسل

**Article type:** Scoping review  
**Reporting framework:** PRISMA-ScR  
**Citation style:** IEEE (provisional; confirm target journal requirements)

## Abstract

### Background
Screenshots of mobile-wallet receipts are frequently treated as visual evidence of digital payments, yet an image of a receipt is not itself an authoritative transaction record. Editing, recompression, resizing, cropping, and text-rendering effects may complicate visual inspection. Arabic-language interfaces introduce additional text-recognition and layout challenges. Existing Arabic OCR surveys describe script-specific recognition issues, while a recent multi-domain benchmark provides a newer evaluation resource for Arabic document understanding [2], [3].

### Objective
This scoping review aims to map research relevant to detecting manipulation in Arabic mobile-wallet receipt screenshots, focusing on digital image forensics, Arabic optical character recognition (OCR), transformations introduced by messaging applications, and semantic or structural validation.

### Methods
The review protocol defines eligibility criteria, information sources, search concepts, screening procedures, and a data-charting framework informed by PRISMA-ScR. Searches, screening, and extraction must be executed and documented before quantitative flow counts or evidence-synthesis findings can be reported.

### Results
To be completed only after database searches, deduplication, screening, and data charting have been performed. No study counts or synthesized findings are asserted in this draft.

### Conclusions
The review will clarify which technical approaches have been evaluated, under what conditions, and how directly the evidence applies to Arabic mobile-wallet receipt screenshots. The final conclusions will be based on the completed evidence map and its limitations.

**Keywords:** mobile wallets; receipt screenshots; image forensics; image manipulation; Arabic OCR; document analysis; messaging applications; recompression; scoping review; PRISMA-ScR.

## الملخص العربي

### الخلفية
قد تُستخدم لقطات شاشة إيصالات المحافظ الإلكترونية بوصفها دليلاً بصرياً على تنفيذ المدفوعات، إلا أن صورة الإيصال ليست سجلاً موثوقاً بذاتها لإثبات وقوع المعاملة. فقد تتعرض الصورة للتحرير أو القص أو تغيير الحجم أو إعادة الضغط، كما تفرض الواجهات العربية تحديات إضافية على استخراج النصوص وترتيبها وفهمها.

### الهدف
تهدف هذه المراجعة الاستكشافية إلى رسم خريطة للأبحاث المتعلقة بكشف التلاعب في لقطات شاشة إيصالات المحافظ الإلكترونية العربية، مع التركيز على الأدلة الجنائية للصور، والتعرف الضوئي على الحروف العربية، والتحويلات التي تجريها تطبيقات التراسل، والتحقق الدلالي والبنيوي.

### المنهجية
يحدد بروتوكول المراجعة معايير الأهلية ومصادر المعلومات ومفاهيم البحث وإجراءات الفرز ونموذج استخراج البيانات، بالاسترشاد بإرشادات PRISMA-ScR. ويجب تنفيذ عمليات البحث والفرز واستخراج البيانات وتوثيقها قبل الإبلاغ عن أعداد الدراسات أو نتائج تركيب الأدلة.

### النتائج
يُستكمل هذا القسم بعد تنفيذ البحث في قواعد البيانات وإزالة التكرار وفرز الدراسات واستخراج بياناتها. ولا تتضمن هذه المسودة أعداداً أو نتائج مراجعة غير منفذة.

### الخلاصة
ستوضح المراجعة الأساليب التقنية التي تناولتها الأدبيات وظروف تقييمها ومدى انطباقها على إيصالات المحافظ الإلكترونية العربية، على أن تستند الخلاصة النهائية إلى خريطة الأدلة المكتملة وحدودها.

**الكلمات المفتاحية:** المحافظ الإلكترونية؛ لقطات شاشة الإيصالات؛ الأدلة الجنائية للصور؛ كشف التلاعب؛ التعرف الضوئي على الحروف العربية؛ تحليل المستندات؛ تطبيقات التراسل؛ إعادة ضغط الصور؛ المراجعة الاستكشافية.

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

## 2. Review objectives and questions

The primary objective is to map and characterize research relevant to detecting manipulation in Arabic mobile-wallet receipt screenshots.

The review questions are:
1. Which image-forensic techniques have been studied for screenshots or document-like images?
2. Which methods and datasets support Arabic OCR in document, financial, or mobile-interface contexts?
3. How do recompression, resizing, cropping, screenshot capture, and messaging-app forwarding affect forensic traces and OCR?
4. Which semantic, layout, and cross-field consistency checks have been proposed for receipt-like documents?
5. What evidence exists for combining image forensics, OCR, and semantic validation?
6. Which datasets, ground-truth methods, and evaluation metrics are used?
7. What gaps limit reliable application to Arabic mobile-wallet receipts?

## 3. Methods

### 3.1 Review design and reporting
This work is designed as a scoping review. Reporting will be guided by PRISMA-ScR, whose published checklist specifies 20 essential and 2 optional reporting items [1]. The protocol and the completed review must be distinguished: this manuscript draft records the intended approach, while final flow counts and findings will be added only after the corresponding procedures are executed and documented.

### 3.2 Eligibility criteria
Eligible sources include peer-reviewed articles, conference papers, theses, and technically substantive reports addressing image manipulation detection, screenshot or document forensics, Arabic OCR, transformations affecting images, receipt or financial-document analysis, or related verification methods. English- and Arabic-language sources may be included.

Sources will be excluded when they are promotional without substantive methods, unrelated to the review questions, duplicates, or bibliographically unidentifiable. Transferability to Arabic mobile-wallet receipts will be charted rather than used as an automatic exclusion criterion.

### 3.3 Information sources
Planned sources include Scopus, Web of Science Core Collection, IEEE Xplore, ACM Digital Library, ScienceDirect, SpringerLink, Google Scholar, Crossref, and Semantic Scholar. Actual access, platform, date, coverage, query, filters, result count, and export details will be recorded separately for each source.

### 3.4 Search strategy
Search concepts will combine terms relating to image manipulation and authentication; screenshots, receipts, invoices, and financial documents; Arabic OCR and multilingual document recognition; image recompression and messaging applications; and semantic or transaction verification. Search syntax will be adapted to each database. The exact query as executed will be preserved in the search log. Candidate query fragments in the protocol are not evidence of completed searches.

### 3.5 Selection of sources
Records will be exported and preserved, deduplicated using available identifiers and manual checks, and screened against the predefined criteria. Potentially eligible full texts will be retrieved and assessed. Full-text exclusions will be assigned explicit reasons. The number of records at each stage will be reported only after the record-level log is complete and internally reconciled.

### 3.6 Data charting
A predefined charting form will capture bibliographic identity, study design, context, language, image/document type, manipulation or threat model, forensic method, OCR method, Arabic and mixed-script support, transformation conditions, dataset provenance, ground truth, evaluation metrics, findings, limitations, and relevance to the review layers. The form may be refined after piloting, with changes documented.

### 3.7 Evidence synthesis
The review will use descriptive mapping and narrative synthesis. Evidence will be grouped by image forensics, screenshot/interface context, Arabic OCR, messaging-related transformations, semantic and structural validation, dataset and evaluation design, and independent transaction verification. Quantitative summaries will be reported only where extracted data supports them. Meta-analysis is not planned at this stage.

### 3.8 Methodological considerations
The review will chart dataset provenance, ground-truth reliability, manipulation realism, train/test separation, external validation, and metric suitability. Formal risk-of-bias appraisal will be considered only if a suitable tool and rationale are established before assessment.

### 3.9 Ethics and privacy
The review will prioritize published research and properly licensed datasets. Real wallet receipts may contain names, phone numbers, account identifiers, transaction references, balances, or QR codes. Such data must not be collected or published without lawful authorization and appropriate safeguards. Any illustrative synthetic material in future work must be labelled synthetic.

## 4. Results

This section is intentionally pending. It must be populated from the completed search exports, deduplication records, screening log, and charted evidence. Do not insert estimated PRISMA counts, invented included studies, or assumed trends.

### 4.1 Search results
Pending execution and documentation of database searches.

### 4.2 Selection of sources
Pending deduplication and title/abstract and full-text screening.

### 4.3 Characteristics of included sources
Pending data charting.

### 4.4 Evidence mapped to review questions
Pending evidence synthesis.

## 5. Discussion

The discussion must be written after the results are established. It should interpret the evidence map without exceeding what the included sources support. In particular, it should distinguish generic image-forensics performance from evidence obtained on wallet-receipt screenshots, and distinguish Arabic OCR accuracy from accurate extraction and interpretation of transaction fields.

The discussion should examine whether studies use realistic screenshot acquisition and forwarding conditions, whether manipulation examples reflect plausible threats, whether datasets are representative, and whether evaluation designs prevent leakage. It should also consider how legitimate variation in wallet interfaces, languages, currencies, and application versions affects false-positive risk.

## 6. Implications for future research

Potential future research directions to assess against the completed evidence map include:
- A carefully governed dataset of consented or synthetic Arabic receipt-like interfaces with documented provenance.
- Evaluation under controlled screenshot, crop, resize, and forwarding transformations.
- Field-level Arabic OCR evaluation, including mixed-direction strings and multiple numeral systems.
- Transparent comparison of image-forensic signals before and after recompression.
- Fusion methods that preserve uncertainty and avoid treating OCR confidence as authenticity.
- Independent verification workflows that rely on authorized transaction records rather than visual appearance alone.

These are candidate directions, not findings of the review.

## 7. Limitations

The final limitations section must reflect the actual search coverage, language restrictions, database access, publication types, indexing delays, and screening process. It should also acknowledge that methods developed for general images or documents may not transfer to wallet screenshots, and that a scoping review maps evidence but does not by itself establish the operational accuracy of a proposed detector.

## 8. Conclusion

A screenshot of a mobile-wallet receipt should be treated as a visual artifact rather than conclusive proof of a completed payment. A meaningful assessment may require complementary image-forensic, OCR, structural, and independent verification evidence. The final conclusions of this scoping review will be written only after the documented evidence map has been completed.

## Declarations

### Ethics approval
Not applicable to the review of published literature unless required by the institution or target journal. Confirm the applicable institutional and journal requirements before submission.

### Consent to participate
Not applicable to a review of published literature. Reassess if primary human-participant data are introduced.

### Consent for publication
Not applicable at protocol-drafting stage. Confirm permissions for any third-party figures or materials.

### Data availability
Search exports, screening decisions, and charting data will be described here after the review is conducted, subject to database licensing and applicable restrictions.

### Funding
To be completed accurately by the author.

### Conflicts of interest
To be completed accurately by the author.

### Author contributions
To be completed according to the actual contributions and the target journal's policy.

### Acknowledgements
To be completed if applicable.

### Use of AI-assisted tools
The author must disclose tool assistance in accordance with the target journal's current policy and remain responsible for verification, originality, interpretation, and final content.

## References

[1] A. C. Tricco et al., “PRISMA Extension for Scoping Reviews (PRISMA-ScR): Checklist and Explanation,” *Annals of Internal Medicine*, vol. 169, no. 7, pp. 467–473, 2018, doi: 10.7326/M18-0850.

[2] S. Faizullah, M. S. Ayub, S. Hussain, and M. A. Khan, “A Survey of OCR in Arabic Language: Applications, Techniques, and Challenges,” *Applied Sciences*, vol. 13, no. 7, Art. no. 4584, 2023, doi: 10.3390/app13074584.

[3] A. Heakl et al., “KITAB-Bench: A Comprehensive Multi-Domain Benchmark for Arabic OCR and Document Understanding,” in *Findings of the Association for Computational Linguistics: ACL 2025*, pp. 22006–22024, 2025, doi: 10.18653/v1/2025.findings-acl.1135.

**Reference verification note:** These three records were checked against PubMed/PRISMA, the publisher's Applied Sciences article page, and ACL Anthology metadata. They are starting references, not the complete evidence base. Additional topic-specific sources must be discovered, screened, and verified before submission.
