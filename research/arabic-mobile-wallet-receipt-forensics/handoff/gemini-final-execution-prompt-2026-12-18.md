# Gemini — Final Research Execution Handoff (18 December 2026)

You are taking over the remaining execution of a real academic scoping review. Do not provide a generic plan. Execute every task that your currently available tools and authorized database access genuinely permit, create the files, validate them, and return a factual completion report.

## 1. Repository and study identity

**GitHub repository:** https://github.com/mghalaosimi-web/mghal-research

**Study directory:** `research/arabic-mobile-wallet-receipts/`

**Working title:**
*Detecting Manipulated Arabic Mobile-Wallet Receipt Screenshots: A Scoping Review of Image Forensics, Arabic OCR, and Messaging-App Recompression*

**Review method:** PRISMA-ScR scoping review. Read and follow the canonical protocol at:
`protocol/review-protocol.md`

The scope is the intersection of:
1. image integrity / digital image forensics,
2. Arabic and mixed-script OCR,
3. semantic and structural consistency of receipts,
4. screenshot capture and messaging-app transformations (compression, resizing, recompression, cropping, forwarding),
5. independent transaction verification as a distinct evidence layer.

Do not narrow the review to Yemen-only. Arabic wallet interfaces and Yemen-relevant evidence may be described as a target context, but all eligible transferable studies remain in scope.

## 2. Non-negotiable research-integrity rules

- Work from primary sources wherever possible: publisher proceedings, DOI records, official repositories, official dataset cards, arXiv full text, and institutional repositories.
- Never fabricate search execution, database counts, screening decisions, full-text retrieval, data extraction, PRISMA counts, metrics, citations, or tests.
- A prepared search string is not an executed search. A search result is not a full-text assessment. A dataset card is not an independent study.
- Never call a study “included” unless it passes the protocol's eligibility criteria and the decision is recorded with a reason.
- Keep arXiv preprints, peer-reviewed papers, technical reports, challenge-system papers, datasets, and technical disclosures clearly distinguished.
- Keep original source files and database exports unchanged. Save normalized/cleaned derivatives separately.
- Do not bypass paywalls, access controls, dataset gates, or licensing restrictions. Do not scrape behind authentication unless you have authorized access.
- Do not upload copyrighted full-text PDFs to GitHub unless their license explicitly permits redistribution. Store citations, lawful links, extraction notes, and checksums instead.
- Do not collect or publish real private wallet receipts, phone numbers, transaction IDs, QR codes, balances, account details, or other personal financial information.
- A screenshot is not proof of a completed transaction. OCR or image forensics cannot replace provider-side transaction records.
- Do not count a dataset card as an independent study. Link companion papers and dataset artifacts into research families.
- Report all source-specific denominators, split definitions, thresholds, metrics, confidence intervals, and evaluation protocols. Do not compare AUC, balanced accuracy, 2AFC, Pixel-F1, IoU, TPR/TNR as if they were interchangeable.
- If a claim is uncertain, mark it uncertain and state what source would resolve it.

## 3. Existing repository work — inspect before changing

Read these files first; they contain completed work and should not be overwritten blindly:

- `README.md`
- `protocol/review-protocol.md`
- `protocol/prisma-scr-completion-matrix.md`
- `search/search-strategies.md`
- `search/search-log.md`
- `search/academic-discovery-execution-2026-12-18.md`
- `screening/preliminary-screening-register.md`
- `screening/deduplication-log.md`
- `extraction/data-charting-worksheet.md`
- `extraction/preliminary-source-charting.md`
- `extraction/supplementary-source-charting-2026-12-18.md`
- `extraction/fulltext-access-log-2026-12-18.md`
- `analysis/external-recovery-report-audit-2026-12-18.md`
- `analysis/source-note-aiforgedoc-release-audit-and-new-forensics-2026-12-18.md`
- `analysis/critical-appraisal-matrix-preliminary-2026-12-18.md`
- `analysis/source-note-whatsapp-and-arabic-ocr-resources-2026-12-18.md`
- `analysis/source-note-payment-screenshot-verification-2026-12-18.md`
- `analysis/execution-status-and-gemini-handoff-2026-12-18.md`
- `manuscript/main.md`
- `references/references.bib`

The repository currently has 38 numbered manuscript references and 38 BibTeX entries. Re-verify this; do not assume it is still true after your edits.

## 4. Current known record set and critical cautions

The first recovery batch has REC-001 through REC-030. A later supplementary pass added:
- REC-031: *When the Forger Is the Judge* (arXiv:2604.25213), a separate AIForge-Doc v2 measurement paper.
- REC-032: AIForge-Doc v1.0.2/v2.0.2 official dataset cards; **dataset artifacts, not an independent study**.
- REC-033: EviForensics (arXiv:2612.26038).
- REC-034: SC-RF (ACM MM 2026; DOI 10.1145/3767308.3836003).
- REC-035: SEED (ACM MM 2026; DOI 10.1145/3767308.3837701).
- REC-036: MLLM-Edit (NeurIPS 2026), a large MLLM-editing benchmark with photographed receipts and screenshot sources; close/component evidence, not direct Arabic-wallet evidence.
- REC-037: JASTE-hosted WhatsApp screenshot forensic workflow technical review; full PDF charted, no empirical results; journal self-reports double-blind peer review and is listed in Garuda, but article-level review dates/ISSN remain placeholders.
- REC-038: 2026 Arabic OCR UAE technical benchmark; not peer-reviewed and explicitly excludes receipts/invoices/forms.
- REC-039: Egyptian Receipts OCR synthetic dataset; HF viewer shows 8.5k rows vs narrative about 50k; licence unclear.
- REC-040: Alhazen-OCR Arabic dataset; 52,726 train / 1,000 eval, mostly synthetic docs/invoices/handwriting; no forgery labels.
- REC-041: Seetharaman & Bulusu, “Payment Screenshot Verification for Fraud Prevention” (Technical Disclosure Commons, 2024), a direct conceptual disclosure for payment screenshot field extraction plus provider-record corroboration; no empirical validation.

Critical facts that must survive any rewrite:
1. AIForge-Doc v1.0.2 has 3,970 paired forged/authentic images (3,189 train / 781 test), not 4,061 current-release images. v1.0.1 removed 91 records and fixed a serious v1.0.0 train/test leakage: 527 training forgeries had their authentic originals in the test authentic pool. Original paper baselines (e.g. TruFor AUC 0.751) were computed on v1.0.0 and are not directly comparable to corrected v1.0.1/v1.0.2. The v1 paper's source-count sum is 4,061, while the v2 paper/card use a 4,062-spec catalogue (XFUND 419 vs. 420); this one-spec discrepancy remains unresolved.
2. AIForge-Doc v1.0.2 has a grayscale shortcut (57.5% balanced accuracy overall; 81.0% SROIE). Source-stratified and grayscale-converted evaluations are necessary.
3. AIForge-Doc v2.0.2 contains 3,066 GPT-Image-2 forgeries with paired originals. Its split is 2,453 train / 613 test, but its published zero-shot baseline evaluates all 3,066 pairs across both partitions. Do not describe it as a test-only 613-pair result.
4. AIForge v2: TruFor AUC .599; DocTamper .585; self-judge .532 is binary balanced accuracy, not directly comparable continuous-score ROC-AUC. Human 2AFC .501 from 120 website visitors / 365 votes.
5. AIForge v2 documents 479/613 test records sharing source pages with v1 training; use `cross_generation_split.csv` for cross-generator transfer. Six v2 test rows also duplicate a page in v2 training. There is a grayscale shortcut (52.4% overall; 65.3% SROIE). Current dataset cards specify CC BY-NC-SA 4.0.
6. TruFor explicitly evaluates Facebook/WhatsApp post-upload images, but on general image-forgery datasets, not Arabic wallet receipts.
7. FSTS (NeurIPS 2025) includes STFD screenshot data, including money-transfer receipt scenes, but does not establish Arabic/Yemeni wallet-only coverage or a dedicated WhatsApp/Telegram forwarding experiment.
8. STFD's IEEE record and full abstract are now retrieved, but the complete original ICASSP PDF has not yet been retrieved/charted. Do not claim full-text completion.
9. DOCFORGE-BENCH v3 has an author-metadata discrepancy between arXiv metadata and the retrieved PDF; it also has table-denominator and calibration-scope caveats documented in the source audit.
10. No final PRISMA counts have been approved. Do not convert provisional screening states into reports-sought or included-study totals.
12. REC-037's JASTE PDF contains unfilled ISSN and editorial-date placeholders and no experiment or performance data; the journal self-reports double-blind review and Garuda lists it, but article-level review history is not independently confirmed. REC-038's Arabic OCR benchmark does not test receipts/invoices/forms. REC-039 and REC-040 are dataset artifacts only, not independent studies.
13. REC-041 is a CC BY 4.0 defensive technical disclosure (not a peer-reviewed study or patent grant) that proposes extracting transaction fields from payment screenshots and comparing them with payment-platform records; it has no implementation, dataset, experiment, or performance metrics.

## 5. Execute the remaining systematic database searches

Use the protocol's `search/search-strategies.md` as the starting point. Run each source separately and adapt syntax/field tags. At minimum attempt:

- Scopus
- Web of Science Core Collection
- IEEE Xplore
- ACM Digital Library
- ScienceDirect
- SpringerLink
- Crossref
- Semantic Scholar
- Google Scholar as supplementary discovery only

If institutional or personal subscriptions are available through a browser or connected service, use only authorized access. If a database is not accessible, record the exact reason (no subscription, login unavailable, export disabled, tool limitation, etc.) and do not invent a result count.

Search terms must cover:
- "mobile wallet", e-wallet, digital wallet, mobile payment, payment receipt, transaction receipt, proof of payment, payment screenshot;
- screenshot forgery, text tampering, document forgery, image manipulation, copy-move, splicing, inpainting, image authentication;
- Arabic OCR, Arabic script, Arabic text recognition, RTL, mixed Arabic-Latin, numerals;
- WhatsApp, Telegram, messaging app, social media, recompression, JPEG, resize, resampling, screenshot capture, forwarding;
- semantic validation, receipt field consistency, transaction verification.

Use multiple targeted queries rather than one unmanageably long query. Preserve exact executed query, database/platform, interface/field, date/time/timezone, filters, coverage years, returned hit count, export count, and any error.

**Required search outputs:**
- `search/execution-log-final.csv`
- `search/exports/<database>/<original-export-files>` (only actual exports)
- `search/search-log-final.md`
- `search/search-strategies-final.md` (only if strategies materially changed)
- `search/source-access-limitations.md`

If a database export cannot be downloaded, preserve a reproducible record of the exact search and the displayed hit count. Never substitute search-engine estimates for database counts.

## 6. Reconcile all records and deduplicate

- Merge the 30 initial records and REC-031–REC-041 with all new database results.
- Preserve original IDs; assign new IDs sequentially starting REC-042.
- Normalize DOI, title, author names, publication year, venue, publication type, URL, language, and study family.
- Deduplicate using DOI, exact/normalized title, author/year, and manual inspection.
- Distinguish duplicate versions/preprints from companion dataset papers and independent follow-up studies.
- Specifically resolve REC-007 as a companion to REC-006; REC-023 as a dataset companion if applicable; REC-032 as dataset documentation linked to AIForge papers; REC-004 and REC-031 as distinct studies within one AIForge research family.
- Do not count a dataset, benchmark card, code repository, or challenge website as a separate empirical paper unless it contains an independent study eligible under the protocol.

**Required outputs:**
- `screening/master-records-final.csv`
- `screening/deduplication-log-final.md`
- `screening/study-family-map.csv`
- `screening/supplementary-title-abstract-decisions-final.csv`

## 7. Complete title/abstract screening and full-text eligibility

Screen every unique record using the protocol criteria. Record:
- Include / Exclude / Awaiting full text / Unclear.
- A short, explicit reason.
- Reviewer and date.
- Whether the source is peer-reviewed, preprint, thesis, technical report, dataset card, or other.
- Whether it is direct, close, component, or contextual evidence.

For all potentially eligible studies:
1. Search for legal full text via publisher OA, arXiv, institutional repository, author page, or legal repository.
2. Record every attempt and outcome.
3. Extract the full paper, tables, appendices, dataset card, and errata when accessible.
4. For inaccessible papers, mark not retrieved and record the exact barrier. Do not infer methods/results from the abstract.
5. Record full-text exclusion reasons for all excluded full texts.

Special tasks:
- Continue attempting the complete original ICASSP STFD paper through IEEE, author pages, institutional repositories, and author-hosted versions. The author page says parts of STFD were used in the 2022 Real-World Image Forgery Detection Challenge and a portion in ICDAR 2023 DTT challenges without public source disclosure; investigate possible benchmark overlap, but do not call it verified leakage without evidence. If no lawful complete version is available, retain the abstract/repository evidence as partial only.
- REC-036 MLLM-Edit has already been full-text charted. Verify the latest NeurIPS paper/repository/dataset card for changes, but do not create a duplicate record. Its exact receipt/payment/wallet counts and Arabic coverage are not reported; the dataset is non-commercial and redistribution is prohibited.
- Reconcile DOCFORGE-BENCH v3 authors using the canonical arXiv record, publisher/author page, and PDF; report unresolved conflicts rather than guessing.
- Verify the current AIForge dataset cards and any version changes before citing counts, splits, metrics, or licenses.
- Verify whether REC-005 ReceiptSense has a peer-reviewed version or remains an arXiv preprint.
- Verify uncertain records REC-007, 009, 014, 018, 019, 020, 021, 022, 023, 024, 027, 028 against primary sources and classify them individually.

**Required outputs:**
- `extraction/fulltext-access-log-final.csv`
- `screening/fulltext-eligibility-decisions-final.csv`
- `screening/fulltext-exclusion-reasons-final.csv`
- `analysis/primary-source-notes/<REC-ID>-<slug>.md` for each charted source.

## 8. Finish data charting and critical appraisal

Use the existing data-charting worksheet and supplementary charting file. Pilot/update the fields if needed, then chart every finally eligible source:
- citation and publication status;
- country/region, language and script;
- image/source type and device/platform;
- sample sizes, split, data provenance, source overlap, and license;
- manipulation types and how they were created;
- OCR method and language coverage;
- image transformations (JPEG quality, resize, screenshot, app forwarding, platform/version);
- ground truth (image mask, text box, transaction truth, metadata);
- model/method, training and test protocol;
- metrics, threshold, confidence intervals, and per-source results;
- findings, limitations, reproducibility, and target relevance.

For quality appraisal, follow section 12 of the protocol and the preliminary matrix. Choose a defensible source-specific tool or transparent criteria. Do not assign arbitrary quality scores. Mark Yes/No/Unclear/Not applicable and quote/source the rationale. Distinguish study quality, dataset quality, and target-domain applicability. If only one reviewer is available, disclose it.

**Required outputs:**
- `extraction/data-charting-final.csv`
- `analysis/critical-appraisal-matrix-final.csv`
- `analysis/evidence-map-final.md`
- `analysis/evidence-gap-matrix-final.csv`

## 9. Reconcile PRISMA-ScR and synthesize

Only after database exports, deduplication, screening, and full-text decisions are complete:
- Reconcile record-level counts to database exports.
- Compute records identified, duplicates removed, records screened, records excluded, reports sought, reports not retrieved, reports assessed, reports excluded with reasons, and sources of evidence included.
- Keep "reports sought" distinct from title/abstract screening states.
- Distinguish reports from studies and datasets where multiple reports describe one study.
- Complete the PRISMA-ScR flow diagram and checklist using the actual counts.
- Provide narrative synthesis grouped by the review questions and evidence layers.
- Separate direct evidence (Arabic/mobile-wallet/screenshot) from close, component, and contextual evidence.
- State what is known, what is not known, and which claims remain unsupported.
- Do not claim a validated Arabic-wallet detector exists unless a primary source demonstrates it.
- Explicitly distinguish image authenticity from transaction authenticity.

**Required outputs:**
- `protocol/prisma-scr-flow-final.md`
- `protocol/prisma-scr-flow-final.svg` or editable source + rendered diagram
- `protocol/prisma-scr-checklist-final.csv`
- `analysis/final-synthesis.md`
- `analysis/research-gap-and-recommendations.md`

## 10. Manuscript and bibliography finalization

Update `manuscript/main.md` only after evidence reconciliation. Ensure:
- Every numerical statement has a primary citation and exact metric/denominator.
- Preprints and peer-reviewed papers are clearly distinguished.
- Dataset release corrections and leakage are described.
- All limitations and conflicting source details are reported.
- No fabricated PRISMA numbers, study counts, or empirical results.
- No unsupported claims of publication readiness.
- The research gap is framed as the intersection of Arabic wallet screenshots, realistic wallet-specific manipulation, messaging-app transformations, and independent transaction ground truth—not as a claim that receipt or screenshot forensics has never been studied.
- References are sequential, complete, and consistent with BibTeX; no duplicate keys or missing citations.
- Preserve the existing manuscript structure unless an evidence-based reason justifies change.

Create:
- `manuscript/main-final.md`
- `references/references-final.bib`
- `analysis/manuscript-reference-audit.md`

## 11. Quality assurance and repository delivery

Before committing:
- Validate every DOI and URL.
- Check CSV column consistency and encoding.
- Check duplicate IDs and duplicate BibTeX keys.
- Verify all manuscript citations map to references and all cited references are used.
- Reconcile all counts across the master register, screening tables, PRISMA flow, and manuscript.
- Check that no dataset artifact is counted as a study.
- Check that no v1.0.0 AIForge baseline is described as a v1.0.2 result.
- Check that AIForge v2 full-set zero-shot results are not described as test-only.
- Check that the original STFD paper is not marked full text retrieved unless it truly is.
- Keep all raw exports and original files immutable.

If GitHub access is available, commit completed artifacts to the repository using clear, atomic commit messages. Do not rewrite history. If you cannot write to the repository, provide every generated file as a downloadable artifact plus its intended path and exact content/patch; do not claim it was saved to GitHub.

## 12. Final report required

Return a concise but complete report with:
1. Databases actually searched and exact search dates.
2. Raw hit counts and export counts by database.
3. Number of unique records after deduplication (with record IDs and study-family logic).
4. Title/abstract screening counts.
5. Reports sought / not retrieved / assessed / excluded with reasons.
6. Sources finally included, separated by publication type and direct/close/component/contextual evidence.
7. Full-text charting completion percentage and list of records still incomplete.
8. Critical appraisal summary and high-risk limitations.
9. Final PRISMA-ScR counts and where each count is evidenced.
10. Files created/updated, Git commit SHAs, and QA results.
11. Exact remaining blockers that require institutional access, author contact, or another human action.

**Execution instruction:** Start by inspecting the current repository and this handoff. Then perform the searches and retrievals. Do not stop after writing a plan. Complete every task possible with your current authorized tools. If blocked, continue with all other tasks and produce a precise blocker list. Never ask the user to repeat existing context.
