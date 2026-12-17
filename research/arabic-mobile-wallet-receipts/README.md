# Arabic Mobile-Wallet Receipt Screenshot Forensics

**Working title:** Detecting Manipulated Arabic Mobile-Wallet Receipt Screenshots: A Scoping Review of Image Forensics, Arabic OCR, and Messaging-App Recompression

**العنوان العربي:** كشف التلاعب في لقطات شاشة إيصالات المحافظ الإلكترونية العربية: مراجعة استكشافية لتقنيات الأدلة الجنائية الرقمية والتعرف الضوئي على الحروف وضغط الصور عبر تطبيقات التراسل.

**Review type:** Scoping review  
**Reporting guidance:** PRISMA-ScR  
**Citation style:** IEEE (provisional; confirm against target journal)  
**Status:** Protocol and manuscript development. Database searches, screening, extraction, and synthesis are not yet documented as completed.

## Research objective
Map and characterize the available evidence on methods that may help identify manipulation of screenshots of Arabic-language mobile-wallet receipts, with attention to image-forensic signals, Arabic OCR, semantic and structural consistency, and transformations introduced by messaging applications.

## Project map
- `manuscript/main.md`: consolidated manuscript source.
- `protocol/review-protocol.md`: review question, eligibility criteria, and planned methods.
- `protocol/prisma-scr-completion-matrix.md`: item-by-item reporting completion tracker.
- `search/search-log.md`: database-specific search plan and execution log.
- `search/search-strategies.md`: database-specific candidate queries and execution requirements (not yet executed).
- `screening/screening-log-template.csv`: record-level screening log template.
- `extraction/data-charting-form.csv`: data-charting fields.
- `analysis/evidence-taxonomy.md`: evidence classification, dataset inventory, and synthesis framework.
- `analysis/methodological-risk-register.md`: review-process and evidence-interpretation risks, controls, and release gate.
- `analysis/source-notes-*.md`: critical source appraisals and transferability limitations.
- `references/references.bib`: nineteen verified starting references; expand after systematic searching.
- `output/`: generated documents; generated files are not committed automatically.

## Current status
Nineteen foundational references have been verified and added. The manuscript now includes an expanded technical background, threat model, evidence-layer framework, cross-domain dataset comparison, domain-shift analysis, messaging-transformation requirements, and a layered benchmark/evaluation proposal. Preliminary source triage, identity reconciliation, and a detailed charting worksheet are maintained under `screening/` and `extraction/`. Partial record-level extraction for six key resources and source notes for newly discovered payment/WhatsApp screenshot records are also documented. A peer-reviewed 2025 retail-receipt forgery study has also been added as adjacent evidence, with a documented inconsistency in its reported dataset totals. A 2026 arXiv preprint describing GAIDA and the 100-image AraReceipt Arabic retail-receipt resource has been added as adjacent evidence, with its single-annotator and non-wallet/non-forgery-label limitations stated. Four additional sources have been added: the Find it again! receipt-forgery dataset paper, a forged-text study using receipt price strings, a general Arabic OCR dataset, and the 2026 FORENSIQ multimodal financial-document framework. Their direct-versus-adjacent relevance and dataset limitations are described in the manuscript and search log. Supplementary web discovery and source verification have been logged, but the formal database search, deduplication, screening, and extraction are still pending. This manuscript is not yet a submission-ready completed scoping review. No database search counts, deduplication counts, screening totals, included-study counts, or synthesized findings are asserted in this repository yet. Populate those only from preserved search exports and completed screening records.

## Research integrity
This review must not claim that screenshot-only forensic analysis proves a payment occurred. Independent transaction confirmation through the wallet provider or an authorized payment system is a separate verification layer. Avoid using real receipts or identifiable financial data without authorization and appropriate safeguards.
