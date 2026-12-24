# Detecting Manipulated Arabic Mobile-Wallet Receipt Screenshots

**Official English title**

*Detecting Manipulated Arabic Mobile-Wallet Receipt Screenshots: A Preliminary Evidence Map of Image Forensics, Arabic OCR, and Messaging-App Recompression*

**العنوان العربي الرسمي**

*كشف التلاعب في لقطات شاشة إيصالات المحافظ الإلكترونية العربية: خريطة أدلة أولية لتقنيات الأدلة الجنائية الرقمية والتعرف الضوئي على الحروف وضغط الصور عبر تطبيقات التراسل*

[![Journal: CybIN](https://img.shields.io/badge/Journal-CybIN-17365D?style=flat-square)](https://cecyf.eu/)
[![Submission: #59](https://img.shields.io/badge/Submission-%2359-17365D?style=flat-square)](SUBMISSION_STATUS_CYBIN_59.md)
[![Stage: Initial editorial check](https://img.shields.io/badge/Stage-Initial%20Editorial%20Check-9A6B20?style=flat-square)](SUBMISSION_STATUS_CYBIN_59.md)
[![Type: Preliminary evidence map](https://img.shields.io/badge/Type-Preliminary%20Evidence%20Map-526579?style=flat-square)](SUBMISSION_LOG.md)
[![Protocol: PRISMA-ScR](https://img.shields.io/badge/Protocol-PRISMA--ScR-526579?style=flat-square)](protocol/review-protocol.md)
[![Template: Official CybIN](https://img.shields.io/badge/Template-Official%20CybIN%20Two--Column-526579?style=flat-square)](SUBMISSION_LOG.md)
[![References: 47 IEEE](https://img.shields.io/badge/References-47%20IEEE-526579?style=flat-square)](#manuscript-and-submission)
[![Abstract: 188 words](https://img.shields.io/badge/Abstract-188%20words-526579?style=flat-square)](#manuscript-and-submission)
[![Length: 26 pages](https://img.shields.io/badge/Length-26%20pages-526579?style=flat-square)](#manuscript-and-submission)

> **Submission state.** CybIN Submission #59 was initially uploaded on 2026-12-21. Corrected sole-author metadata and the anonymised manuscript prepared with the official CybIN two-column LaTeX template were sent on 2026-12-24. The anonymised PDF was uploaded in the OJS Pre-Review Discussion as file **#171**, requesting replacement of legacy file **#158**, and was also sent to the journal by email. The editorial update of Contributors metadata and replacement of file #158 remain pending. This records the initial editorial-check / blind-review file-update stage; it does not assert that external peer review has started or finished.

## Executive summary

A mobile-wallet receipt screenshot is a visual capture of an application interface. It records rendered pixels at a particular moment; it is not, by itself, an authoritative settlement record, a provider-side ledger entry, or proof that funds were finally transferred. A screenshot may be altered before capture, edited afterward, cropped, resized, re-encoded, or forwarded through a messaging service that changes image pixels, dimensions, compression characteristics, and metadata. These processes complicate authenticity assessment and preservation of evidential provenance.

Arabic-language receipts add interacting challenges. Right-to-left (RTL) layout may coexist with left-to-right identifiers, Latin text, currency symbols, Arabic-Indic and Western digits, and mixed-direction strings. Contextual character shaping, joining behaviour, optional diacritics, line segmentation, and field order can impair OCR and structured extraction even when the underlying text is visually legible. Messaging-app recompression can further weaken or alter the traces on which image-forensic methods and OCR pipelines depend.

The research therefore treats receipt assessment as a layered evidence problem rather than a single-classifier task. Image forensics can identify suspicious pixel-level inconsistencies; OCR can transcribe visible content; structural rules can test field relationships and interface plausibility; but only an authorised provider-side transaction record can independently establish settlement. These layers answer different questions and must not be conflated.

This repository presents a **preliminary evidence map and scoping-review protocol**, not a completed scoping review and not an empirical detector evaluation. Targeted discovery and source-level verification inform the current synthesis. Exhaustive subscription-database exports, dual independent human screening, complete eligibility reconciliation, and final charting remain pending.

## Research questions

The review is organized around three consolidated questions that preserve the scope of the original question set:

> **RQ1 — Image-forensic evidence.** Which image-forensic methods, manipulation traces, datasets, ground-truth practices, and evaluation designs have been studied for screenshots and document-like or receipt images, and how transferable are they to Arabic mobile-wallet receipts?
>
> **RQ2 — Arabic text and document structure.** Which Arabic OCR and document-understanding methods support extraction and interpretation of mixed-script financial or receipt content, and what semantic, layout, and cross-field checks have been proposed for assessing receipt-like documents?
>
> **RQ3 — Transformation and end-to-end validity.** How do screenshot capture, cropping, resizing, recompression, and messaging-app forwarding affect forensic traces and OCR performance, and what evidence gaps prevent reliable end-to-end assessment against authoritative provider-side settlement records?

## Key findings and evidence gaps

### Honest preliminary synthesis

The mapped sources contribute methods and datasets across adjacent tasks. They should not be interpreted as a unified benchmark or as evidence that the complete wallet-screenshot problem has already been solved.

| Evidence family | What the literature/resource addresses | Boundary relevant to this study |
|---|---|---|
| **STFD / FSTS** [21] | Text-forgery localization in smartphone screenshots; relevant to screenshot-native visual content and localized text manipulation. | Does not establish validation for Arabic wallet receipts after messaging-app transfer or against provider settlement records. |
| **Find it again!** [16], [22] | Receipt-domain document evidence, including scanned retail receipts and forged-entity/relationship analysis. | Scanned retail-receipt conditions differ from mobile-app screenshots; wallet-specific settlement truth and messaging transfer are not established. |
| **Tampered-SROIE** [46] | Tampered text detection in receipt/document imagery using RGB and frequency relationships. | Relevant receipt-domain text manipulation, but not a validated Arabic mobile-wallet screenshot benchmark with provider-side ground truth. |
| **KITAB-Bench** [3] | Multi-domain Arabic OCR and document understanding, including language- and document-level recognition challenges. | Arabic OCR/document understanding does not itself provide authentic-versus-manipulated wallet screenshot labels or settlement verification. |
| **AraReceipt** [14] | Arabic retail-receipt key-information annotation and document-understanding support. | Retail receipts are not mobile-wallet transaction screenshots; annotations do not establish screenshot manipulation labels or actual payment settlement. |
| **TruFor** [28] | General image-forgery detection/localization, including reported robustness analysis involving WhatsApp-transmitted images. | General image-forensics robustness is not equivalent to testing Arabic payment screenshots under controlled transfer conditions or verifying transactions with providers. |

**Unaddressed intersection in the current evidence map:** end-to-end detection and assessment of manipulated **Arabic mobile-wallet receipt screenshots after messaging-app transfer**, evaluated against authorised provider-side settlement records. This is a synthesis of the currently mapped sources, not a claim that no such work could exist outside the searches and screening completed to date.

The key distinction is between *visual authenticity*, *textual/structural consistency*, and *transaction truth*. A screenshot can appear internally coherent while failing to represent a settled transaction. Conversely, recompression or benign interface variation can create suspicious-looking artifacts without proving manipulation.

## Four-layer assessment framework

The framework organizes complementary evidence streams. It is a conceptual assessment architecture, not a claim that an integrated detector has been implemented or experimentally validated.

```mermaid
flowchart TD
    A["Received receipt screenshot<br/>Preserve original and provenance"] --> B["Layer 1 — Image Forensics<br/>Pixel, compression, resampling,<br/>splicing and local-edit traces"]
    B --> C["Layer 2 — Arabic OCR & Layout<br/>RTL reading order, mixed scripts,<br/>digits, diacritics and field extraction"]
    C --> D["Layer 3 — Structural Rule Checks<br/>Field relationships, layout plausibility,<br/>cross-field and semantic consistency"]
    D --> E["Layer 4 — Provider-Side Verification<br/>Authorised independent settlement<br/>record or transaction-system confirmation"]
    E --> F["Evidence-led assessment<br/>Keep image suspicion, OCR confidence,<br/>structural consistency and settlement distinct"]
```

**Interpretation.** Layers 1–3 analyse the received image and its visible content. They can identify anomalies or inconsistencies but cannot independently prove that money moved. Layer 4 requires an authorised provider or transaction-system record. A screenshot alone cannot establish payment completion.

## Repository map

The project materials are separated by function and provenance. Historical files are retained separately from the active research source.

```text
mghal-research/
├── README.md                         # Repository catalogue and featured-study entry
├── production/
│   └── README.md                     # Status of legacy production artifacts
└── research/
    ├── arabic-mobile-wallet-receipt-forensics/
    │   ├── README.md                 # This research landing page
    │   ├── CITATION.cff               # Sole-author citation metadata
    │   ├── submission-metadata.json  # Structured CybIN #59 record
    │   ├── SUBMISSION_STATUS_CYBIN_59.md
    │   ├── SUBMISSION_LOG.md
    │   ├── manuscript/
    │   │   └── main.md               # Author-attributed manuscript source
    │   ├── protocol/
    │   │   ├── review-protocol.md    # Review design, RQs and planned methods
    │   │   ├── prisma-scr-completion-matrix.md
    │   │   └── prisma-scr-reconciliation-final.csv
    │   ├── search/                   # Strategies and recorded discovery activity
    │   ├── screening/                # Preliminary records and screening artifacts
    │   ├── extraction/               # Charting forms and preliminary charting
    │   ├── analysis/                 # Evidence maps, appraisals and source notes
    │   ├── references/               # Bibliography and reference deltas
    │   ├── assets/                   # Research-supporting assets
    │   ├── handoff/                  # Execution handoff notes
    │   └── submission-package/       # Earlier working submission documents
    └── arabic-mobile-wallet-receipts/
        └── archive/                  # Historical archive; not edited in this update
```

| Location | Purpose |
|---|---|
| `manuscript/` | Author-attributed manuscript source. The final anonymised PDF submitted to OJS is recorded in the submission log; the repository does not imply that its PDF binary is stored here. |
| `protocol/` | Review design, consolidated research questions, eligibility criteria, planned search/selection/charting methods, and PRISMA-ScR reporting trackers. |
| `production/` | Root-level production notes describing legacy generated artifacts and the manuscript generator's current source alignment. It is not the authoritative blind-review package. |
| `archive/` | Historical materials under `research/arabic-mobile-wallet-receipts/archive/`. They are retained for provenance and were not modified as part of this documentation update. |

## CybIN Submission #59 timeline

| Date | Event | Recorded state |
|---|---|---|
| **2026-12-21** | Initial submission uploaded to OJS. | Submission **#59**; legacy manuscript file **#158**. |
| **2026-12-23** | Editorial feedback received. | Requested real full names and affiliations in Contributors metadata, without pseudonyms, and fully anonymised documents for blind peer review. |
| **2026-12-24** | Corrected sole-author metadata and anonymised manuscript sent through OJS. | Replied in the OJS Pre-Review Discussion to Eric Freyssinet; uploaded `Manuscript_CybIN_Official_Anonymised.pdf` as file **#171**, requesting replacement of file **#158**. |
| **2026-12-24** | Email reply sent to the journal. | The same anonymised PDF was attached to the reply to `ojs@cecyf.eu`, subject: “Re: A message regarding The Journal on Cybercrime and Digital Investigations”. |

### Final submitted package — author-confirmed specifications

| Item | Submitted specification |
|---|---|
| Template | Official CybIN standard two-column journal LaTeX template, `cybin_latex-OTH.zip`; not Botconf2023 |
| Blind-review PDF | `Manuscript_CybIN_Official_Anonymised.pdf` |
| OJS file | **#171**, submitted to request replacement of legacy file **#158** |
| Length | **26 pages** |
| Abstract | **188 words**, within the stated 150–200 word guideline |
| References | **47 sequential IEEE references**, [1]–[47] |
| Table | Table 1 — cross-domain evidence summary |
| Figures | Fig. 1 threat and transformation lifecycle; Fig. 2 PRISMA-ScR honest status diagram; Fig. 3 qualitative cross-domain evidence-gap matrix with updated IEEE [1]–[47] citation IDs; Fig. 4 four-layer assessment framework |
| Anonymisation | Reported as 0 identity leaks across body text, LaTeX source, filenames, and PDF metadata; Author, Title, Subject, Keywords, Creator, and Producer metadata fields were scrubbed empty |

These are the author-confirmed specifications of the submitted PDF, not a new validation or a claim that the PDF binary is committed in this repository.

## Honest limitations and scientific scope

This work is a **Preliminary Evidence Map / Scoping Review Protocol (PRISMA-ScR)**. It is not a completed scoping review, systematic review, or empirical detector study.

**Completed at the current evidence-map stage**
- Targeted open-web and scholarly discovery, with source-level verification of accessible papers, proceedings, dataset documentation, and selected technical disclosures.
- Preliminary characterization of accessible sources by task, data source, language, acquisition pathway, manipulation type, evaluation design, and relevance to Arabic mobile-wallet screenshots.
- A qualitative synthesis of evidence distributed across screenshot forensics, receipt/document manipulation, Arabic OCR, and image-forensics robustness.

**Still pending**
- Exhaustive subscription-database searches and preservation of complete database exports.
- Complete deduplication and reconciliation of all retrieved records.
- Dual independent human title/abstract screening and documented disagreement resolution.
- Full-text eligibility assessment with exclusion reasons.
- Final data charting and reconciliation of the PRISMA-ScR flow from the underlying record-level audit trail.

Accordingly, this repository does not report final PRISMA flow counts, final included-study totals, fabricated database exports, or experimental performance metrics. Targeted discovery records are not substitutes for exhaustive database searches. The evidence gap is provisional relative to the sources mapped so far and may be refined as the protocol is completed.

## Manuscript and submission

- **Journal:** The Journal on Cybercrime and Digital Investigations (CybIN), CECyF.
- **Submission:** #59.
- **Current editorial state:** Initial editorial check; corrected Contributors metadata and replacement of file #158 with anonymised file #171 remain pending. The repository does not claim that external peer review has concluded.
- **Manuscript source:** [`manuscript/main.md`](manuscript/main.md).
- **Review protocol:** [`protocol/review-protocol.md`](protocol/review-protocol.md).
- **Submission status:** [`SUBMISSION_STATUS_CYBIN_59.md`](SUBMISSION_STATUS_CYBIN_59.md).
- **Submission log:** [`SUBMISSION_LOG.md`](SUBMISSION_LOG.md).
- **Citation metadata:** [`CITATION.cff`](CITATION.cff).

### Sole-author metadata

**Mohammed Ghaleb Alaosimi**  
Department of Information Technology, Al-Manar University College, Yemen  
Email: [m.gh.alaosimi@gmail.com](mailto:m.gh.alaosimi@gmail.com)  
ORCID: [0009-0000-6007-3170](https://orcid.org/0009-0000-6007-3170)  
ROR: [00fnphk74](https://ror.org/00fnphk74)

### Declarations

- **Funding:** No external funding or grant was received. This was a self-funded academic effort at the Department of Information Technology, Al-Manar University College, Yemen. The funding statement is redacted in the blind-review version.
- **Conflict of interest:** The author declares no competing financial interests or personal relationships with any mobile-wallet provider or commercial entity.
- **AI-assisted tools:** AI-assisted tools were used transparently for research organization, language editing, formatting, and preliminary consistency checks. The author reviewed the resulting material and takes full responsibility for all content, interpretations, and claims.
- **Acknowledgements:** Prof. Dr. Abdul Razzaq Al Ahdal is acknowledged separately for academic supervision and guidance. The supervisor is **not an author**.

## How to cite

The manuscript is submitted and not yet published. Please do not cite it as a published journal article or assign it a publication year/volume/page range.

### BibTeX

```bibtex
@unpublished{alaosimi2026arabicwalletforensics,
  author       = {Alaosimi, Mohammed Ghaleb},
  title        = {Detecting Manipulated Arabic Mobile-Wallet Receipt Screenshots:
                  A Preliminary Evidence Map of Image Forensics, Arabic OCR,
                  and Messaging-App Recompression},
  note         = {Submitted to The Journal on Cybercrime and Digital
                  Investigations (CybIN), Submission #59; pre-publication},
  institution  = {Department of Information Technology,
                  Al-Manar University College, Yemen},
  year         = {2026},
  orcid        = {https://orcid.org/0009-0000-6007-3170},
  url          = {https://orcid.org/0009-0000-6007-3170}
}
```

### Plain-text IEEE-style citation

Mohammed Ghaleb Alaosimi, “Detecting Manipulated Arabic Mobile-Wallet Receipt Screenshots: A Preliminary Evidence Map of Image Forensics, Arabic OCR, and Messaging-App Recompression,” submitted to *The Journal on Cybercrime and Digital Investigations (CybIN)*, Submission #59, pre-publication, 2026. Department of Information Technology, Al-Manar University College, Yemen. ORCID: https://orcid.org/0009-0000-6007-3170; ROR: https://ror.org/00fnphk74.

### Plain-text APA-style citation

Alaosimi, M. G. (2026). *Detecting manipulated Arabic mobile-wallet receipt screenshots: A preliminary evidence map of image forensics, Arabic OCR, and messaging-app recompression* [Manuscript submitted for publication]. The Journal on Cybercrime and Digital Investigations (CybIN), Submission #59. Department of Information Technology, Al-Manar University College, Yemen. Pre-publication.

## Blind-review privacy notice

This repository's active manuscript source and documentation contain the author's identity, affiliation, contact details, ORCID, ROR, acknowledgements, and submission history. It is **not an anonymised blind-review package**. Do not share, mirror, or provide this repository to reviewers as the anonymous manuscript. The anonymised file submitted for blind review is separately identified in the submission record. Keep this repository private or restrict access until the journal's double-blind review process has concluded and disclosure is appropriate.

---

*Research integrity note: all status statements are time- and stage-specific. No repository presentation badge, diagram, or summary should be interpreted as evidence of completed screening, empirical validation, or editorial acceptance.*
