# Arabic Mobile-Wallet Receipt Screenshot Forensics

**Working title:** Detecting Manipulated Arabic Mobile-Wallet Receipt Screenshots: A Scoping Review of Image Forensics, Arabic OCR, and Messaging-App Recompression

**العنوان العربي:** كشف التلاعب في لقطات شاشة إيصالات المحافظ الإلكترونية العربية: مراجعة استكشافية لتقنيات الأدلة الجنائية الرقمية والتعرف الضوئي على الحروف وضغط الصور عبر تطبيقات التراسل.

**Review type:** Scoping review  
**Reporting guidance:** PRISMA-ScR  
**Citation style:** IEEE (provisional; confirm against target journal)  
**Status:** Protocol/manuscript development with preliminary source-level triage and partial charting. Supplementary public discovery and selected-source verification have been executed; formal database searches, export-level deduplication, complete title/abstract screening, full-text selection, complete charting, and final synthesis remain incomplete.

## Research objective
Map and characterize the available evidence on methods that may help identify manipulation of screenshots of Arabic-language mobile-wallet receipts, with attention to image-forensic signals, Arabic OCR, semantic and structural consistency, and transformations introduced by messaging applications.

## Project map
- `manuscript/main.md`: consolidated manuscript source.
- `protocol/review-protocol.md`: review question, eligibility criteria, and planned methods.
- `protocol/prisma-scr-completion-matrix.md`: item-by-item reporting completion tracker.
- `search/search-log.md`: search plan and execution log, including the supplementary public discovery pass.\n- `search/academic-discovery-execution-2026-12-18.md`: exact executed public-discovery queries, returned interface-hit counts, access limitations, and database execution status.
- `search/search-strategies.md`: database-specific candidate queries and execution requirements (not yet executed).
- `screening/screening-log-template.csv`: record-level screening log template.
- `screening/preliminary-screening-register.md`: preliminary source-level triage of existing and newly identified records.\n- `screening/supplementary-title-abstract-decisions.csv`: explicit decisions for new screenshot-forgery, receipt-semantic, and Arabic OCR candidates.
- `screening/deduplication-log.md`: source identity and duplicate-family decisions; not a database-export duplicate count.
- `extraction/data-charting-form.csv`: data-charting fields.
- `extraction/data-charting-worksheet.md`: expanded extraction schema.
- `extraction/preliminary-source-charting.md`: partial source-level extraction for the initial key resources.\n- `extraction/supplementary-source-charting-2026-12-18.md`: supplementary charting of STFD, ontology-based receipt fraud, Arabic OCR survey, and Arabic text-integrity sources.\n- `analysis/evidence-map-and-prisma-status-2026-12-18.md`: updated evidence map and transparent PRISMA-flow readiness assessment.
- `analysis/evidence-taxonomy.md`: evidence classification, dataset inventory, and synthesis framework.
- `analysis/methodological-risk-register.md`: review-process and evidence-interpretation risks, controls, and release gate.
- `analysis/source-notes-*.md`: critical source appraisals and transferability limitations, including FIDD-6000, Bill Safe, GAIDA/AraReceipt, Find it again!, FORENSIQ, and payment/WhatsApp screenshot records.
- `references/references.bib`: nineteen verified starting references; expand after systematic searching.
- `output/`: generated documents; generated files are not committed automatically.

## Current status
Twenty references are now listed (19 foundational scholarly/standards/dataset records plus one explicitly labelled grey-literature technical disclosure). The manuscript now includes an expanded technical background, threat model, evidence-layer framework, cross-domain dataset comparison, domain-shift analysis, messaging-transformation requirements, and a layered benchmark/evaluation proposal. Preliminary source triage, identity reconciliation, and a detailed charting worksheet are maintained under `screening/` and `extraction/`. Partial record-level extraction for eight key resources and source notes for newly discovered payment/WhatsApp screenshot records are also documented. A peer-reviewed 2025 retail-receipt forgery study has also been added as adjacent evidence, with a documented inconsistency in its reported dataset totals. A 2026 arXiv preprint describing GAIDA and the 100-image AraReceipt Arabic retail-receipt resource has been added as adjacent evidence, with its single-annotator and non-wallet/non-forgery-label limitations stated. Four additional sources have been added: the Find it again! receipt-forgery dataset paper, a forged-text study using receipt price strings, a general Arabic OCR dataset, and the 2026 FORENSIQ multimodal financial-document framework. Their direct-versus-adjacent relevance and dataset limitations are described in the manuscript and search log. Supplementary web discovery and selected publisher-level full-text checks have been logged. Preliminary source triage covers 19 bibliography records plus three newly discovered records; identity reconciliation is documented for known paper/dataset families; partial extraction is available for six key resources. However, formal database searches and exports, export-level deduplication, complete title/abstract and full-text screening, complete source charting, and final evidence synthesis remain pending. This manuscript is not yet a submission-ready completed scoping review. No PRISMA identification, duplicate-removal, screening, or included-study totals are asserted; populate those only from preserved exports and completed record-level decisions.

## Research integrity
This review must not claim that screenshot-only forensic analysis proves a payment occurred. Independent transaction confirmation through the wallet provider or an authorized payment system is a separate verification layer. Avoid using real receipts or identifiable financial data without authorization and appropriate safeguards.
