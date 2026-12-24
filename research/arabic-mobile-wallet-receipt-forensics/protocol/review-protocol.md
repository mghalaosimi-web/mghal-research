# Review Protocol

**العنوان العربي:** كشف التلاعب في لقطات شاشة إيصالات المحافظ الإلكترونية العربية: خريطة أدلة أولية لتقنيات الأدلة الجنائية الرقمية والتعرف الضوئي على الحروف وضغط الصور عبر تطبيقات التراسل

**Official English title:** *Detecting Manipulated Arabic Mobile-Wallet Receipt Screenshots: A Preliminary Evidence Map of Image Forensics, Arabic OCR, and Messaging-App Recompression.*

**Study classification:** Preliminary Evidence Map / Scoping Review Protocol (PRISMA-ScR); not a completed scoping review. **CybIN Submission:** #59.

**Current classification:** Preliminary Evidence Map / Scoping Review Protocol (PRISMA-ScR), submitted to CybIN as Submission #59. This is not a completed scoping review. Exhaustive subscription-database exports and dual independent human screening remain pending; no final PRISMA counts are asserted.


## 1. Working title
Detecting Manipulated Arabic Mobile-Wallet Receipt Screenshots: A Preliminary Evidence Map of Image Forensics, Arabic OCR, and Messaging-App Recompression.

## 2. Background and rationale
Screenshots of digital payment receipts can be circulated as evidence that a transaction occurred. A screenshot, however, is an image representation of a user interface rather than an authoritative transaction record. It may be altered before capture, edited after capture, recompressed, resized, cropped, or forwarded through messaging platforms. Arabic-language receipts introduce additional challenges for text extraction and interpretation, including connected letterforms, shaping, right-to-left layout, mixed Arabic and Latin strings, numerals, currency notation, and interface-specific terminology.

Research relevant to this problem is likely distributed across digital image forensics, document and scene text recognition, Arabic OCR, mobile interface analysis, and image-transformation robustness. This review will map the evidence and identify what has and has not been studied specifically for Arabic mobile-wallet receipt screenshots.

## 3. Review aim
To map the extent, range, and nature of research on techniques relevant to detecting manipulation in Arabic mobile-wallet receipt screenshots, and to identify evidence gaps and methodological limitations.

## 4. Review questions

The review is structured around three consolidated research questions. These combine the original seven topical questions without removing their substantive coverage.

1. **RQ1 — Image-forensic evidence:** Which image-forensic techniques, manipulation traces, datasets, ground-truth practices, and evaluation designs have been studied for screenshots and document-like or receipt images, and how transferable are they to Arabic mobile-wallet receipts?
2. **RQ2 — Arabic text and document structure:** Which Arabic OCR and document-understanding methods support extraction and interpretation of mixed-script financial or receipt content, and what semantic, layout, and cross-field consistency checks have been proposed for assessing receipt-like documents?
3. **RQ3 — Transformation and end-to-end validity:** How do screenshot capture, cropping, resizing, recompression, and messaging-app forwarding affect forensic traces and OCR performance, and what evidence gaps prevent reliable end-to-end assessment against authoritative provider-side settlement records?

## 5. Conceptual scope
The review treats the task as a layered evidence problem:
- **Image integrity:** traces of editing, compositing, resampling, inconsistent compression, or local image manipulation.
- **Text extraction:** OCR of Arabic and mixed-script receipt content, including reading order and numerical fields.
- **Semantic and structural consistency:** relationships among amount, currency, date, time, transaction identifier, sender/receiver labels, and interface layout.
- **Independent transaction verification:** confirmation through an authorized provider or transaction system. This is not inferable from image appearance alone.

These layers are complementary but not interchangeable. A suspicious image signal is not proof of fraud; OCR output is not proof that extracted text is authentic; and a visually plausible receipt is not proof of payment.

## 6. Eligibility criteria

### Include
- Peer-reviewed articles, conference papers, theses, and technically substantive reports with sufficient methods.
- Studies on image manipulation detection, image authentication, screenshot forensics, document image forensics, or relevant multimedia forensics.
- Arabic OCR or Arabic document-text recognition research, including mixed Arabic/Latin and numeric content.
- Studies measuring the effects of image compression, resizing, screenshot capture, social/messaging platform processing, or repeated image transformations.
- Receipt, invoice, proof-of-payment, financial-document, or mobile-interface studies where methods can reasonably inform the review question.
- Publications in English or Arabic.
- Sources with enough bibliographic information to identify and retrieve them.

### Exclude
- Purely promotional material without reproducible technical detail.
- General payment-system descriptions that contain no relevant image, OCR, or verification method.
- Studies unrelated to the review questions with no transferable methods.
- Duplicate records (retain one canonical record and record the deduplication decision).
- Sources whose claims cannot be checked or whose bibliographic identity cannot be established.

Do not exclude a study solely because it is not specific to Yemen or Arabic wallets; record contextual transferability as an evidence characteristic.

## 7. Information sources
Potential sources to search include:
- Scopus
- Web of Science Core Collection
- IEEE Xplore
- ACM Digital Library
- ScienceDirect
- SpringerLink
- Google Scholar (supplementary discovery, not a substitute for reproducible database searches)
- Crossref (metadata discovery and verification)
- Semantic Scholar (supplementary discovery and citation chasing)

Actual access, coverage, search dates, and query syntax must be recorded per source. Do not imply that any source has already been searched.

## 8. Search concept blocks
Build database-specific queries by combining:
- Manipulation: image forgery, image manipulation, tampering, splicing, copy-move, screenshot forgery, image authentication.
- Image context: screenshot, receipt, payment receipt, transaction receipt, invoice, financial document, mobile interface.
- Arabic language: Arabic OCR, Arabic text recognition, right-to-left, multilingual OCR, Arabic document analysis.
- Transformation: JPEG compression, recompression, resizing, resampling, social media, messaging application, image forwarding.
- Verification: document verification, semantic consistency, transaction verification, anomaly detection.

Do not assume one long query will work identically across databases. Adapt syntax and fields, then preserve the exact executed string.

## 8.1 Database-specific query appendix

Candidate database-specific Boolean queries, supplementary Arabic-language variants, and execution-log requirements are maintained in `search/search-strategies.md`. These strings are prepared for execution only; they must not be described as executed searches until each database run has been performed and its results exported.

## 9. Study selection
1. Export all retrieved records with available metadata.
2. Preserve original exports unchanged.
3. Deduplicate using DOI, title, author/year, and manual review as needed.
4. Screen titles and abstracts against predefined criteria.
5. Retrieve potentially eligible full texts.
6. Record full-text exclusion reasons.
7. Resolve screening disagreements using a documented process. If there is only one reviewer, state that limitation transparently.
8. Report counts only after reconciling the record-level log and PRISMA-ScR flow.

## 10. Data charting
Use the project data-charting form. Pilot it on a small subset, revise transparently, and retain the form version. Extract study identity, context, language, image source, manipulation type, OCR method, transformation conditions, dataset, ground truth, metrics, findings, limitations, and relevance to the review questions.

## 11. Synthesis
Use descriptive numerical summaries where supported by the extracted data and a structured narrative map of methods, contexts, datasets, evaluation practices, and gaps. Do not conduct a meta-analysis unless the evidence is sufficiently comparable and a justified protocol amendment is recorded.

## 12. Critical appraisal
Scoping reviews do not always require formal risk-of-bias appraisal. This review will chart methodological quality indicators relevant to interpretation (dataset provenance, ground truth, test design, external validity, transformation realism, and metric suitability). Any formal appraisal tool must be selected and justified before applying it.

## 13. Ethics and data protection
Use public research materials and properly licensed datasets. Do not collect or publish real individuals' wallet receipts, account identifiers, phone numbers, transaction IDs, balances, QR codes, or personal information without lawful authorization and appropriate ethics safeguards. Synthetic examples, if ever used in a later empirical study, must be clearly labelled synthetic and must not be represented as real transactions.

## 14. Reporting
Use PRISMA-ScR as the reporting framework. Complete the checklist and flow diagram from the actual review records. Any protocol amendments, deviations, search updates, and limitations must be reported.

## 15. Continuation and stopping-point record

The current manuscript is an evidence-map draft based on targeted discovery and verified source-level retrieval. It is not a completed execution of the protocol. The next team must preserve the protocol's eligibility criteria unless a reasoned amendment is recorded before applying the changed criteria.

The next execution stage is: (a) run and archive database searches, including Scopus, Web of Science, ScienceDirect, IEEE Xplore, and ACM Digital Library where access is available; (b) search Arabic-language scholarly indexes and regional repositories with recorded query translations; (c) import raw exports and deduplicate; (d) complete screening with exclusion reasons; (e) update full-text retrieval and data charting; and (f) calculate PRISMA-ScR flow values from the final audit trail. Inaccessible databases must be reported as access limitations, not as searched databases or zero-result sources.

After this review is closed, a separate empirical protocol may be developed for a privacy-preserving Arabic mobile-wallet screenshot benchmark. That empirical study would require its own research questions, ethics/privacy assessment, data provenance, consent/licensing, ground-truth procedure, manipulation taxonomy, messaging-transfer protocol, leakage-resistant split, and evaluation plan. It must not be represented as part of this scoping review unless the review protocol is formally amended and the scope remains appropriate.

## 16. Protocol status
This is a working protocol. It describes planned methods; it is not evidence that searches, screening, or synthesis have been completed. Record the date and rationale for each substantive amendment in the project change log.
