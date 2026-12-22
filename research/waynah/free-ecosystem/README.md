# WAYNAH — Free & Open Academic Research Ecosystem (v1.0 Complete Package)

**Repository Target:** `https://github.com/mghalaosimi-web/mghal-research`  
**Target Directory:** `research/waynah/free-ecosystem/`  
**Snapshot Date:** `2026-12-21`

## Safe Upload Instructions (Zero Overwrite)
1. Unzip `WAYNAH_Free_Academic_Research_Ecosystem_v1.0_Complete.zip` into the root of your local clone of `mghal-research`.
2. Verify it places all files inside `research/waynah/free-ecosystem/` **without modifying** Governing Protocol `v2.1` or any prior screening/manuscript files.
3. Run the automated audit on your local crosswalk file:
   ```bash
   export OPENALEX_API_KEY="your_free_key"
   export CROSSREF_MAILTO="your_email@example.com"
   python3 research/waynah/free-ecosystem/scripts/audit_aleryani_crosswalk.py \
     research/waynah/screening/yemen-egov-2020-review-41-records-crosswalk-v0.1.md
   ```
4. Commit and push:
   ```bash
   git add research/waynah/free-ecosystem/
   git commit -m "waynah: add verified free/open academic research ecosystem v1.0"
   git push origin main
   ```

## Core Integrity Rules
- Never cite paywalled papers (`paywalled-and-unavailable-sources-v1.0.csv`) for methodological/sample details without legally reading the full text.
- Never use shadow libraries or paywall-bypass tools.
- Never scrape Google Scholar automatically.
- Keep `UTF-8-SIG` encoding when editing CSV files in Excel.


## Additive audit and evidence updates (2026-12-22)

The v1.0 package is retained as the original snapshot. Subsequent verification work is recorded in separate versioned files; do not infer that the original v1.0 package was fully verified.

- [Aleryani (2020) primary-source verification v1.1](aleryani-review-source-verification-v1.1.md): verifies the review article itself; its 41 underlying leads remain individually unverified.
- [Free full-text source inventory v1.1](free-fulltext-source-inventory-v1.1.csv): retains the 40 prior records and adds four sources WYN-FT-041–044. These include official statistics and policy reports, not four peer-reviewed journal studies.
- [Free evidence coverage update v1.1](coverage-evidence-update-v1.1.md): explains new evidence, domain implications and limits; domain G remains open.
- [Search execution log delta v1.1](free-search-execution-log-delta-v1.1.csv): records additional searches from 2026-12-22 separately from the historic v1.0 log.
- [Consolidated parallel work report v1.0](../analysis/parallel-work-consolidated-report-v1.0.md): records completed work and remaining verification.

**Current evidence status:** inventory v1.1 has 44 records; the historic v1.0 execution log has 26 entries, with eight new search records in the separate delta. The 41 Aleryani entries remain backward-citation leads, not verified included studies. No domain is declared closed by this update.

**Automation and script caution:** do not run the v1.0 scripts until their overwrite behavior, date filters, bilingual query handling, and legal-full-text validation limitations are addressed. API keys or personal email values must not be committed to the repository.

## Supplemental discovery batch — 2026-12-22

- [20 supplemental candidate records](supplemental-open-evidence-inventory-2026-12-22.csv) — separate from the 44-record main inventory until deduplicated.
- [Supplemental coverage matrix v1.1](free-evidence-coverage-matrix-v1.1.md).
- [Supplemental search log](free-search-execution-log-supplement-2026-12-22.md).
- [Domain G corrected evidence note v1.2](coverage-evidence-update-v1.2.md): five Yemen-specific tourism/hospitality candidates surfaced; digital booking/platform integration remains under-evidenced.
- [Supplemental evidence validation addendum](../analysis/supplemental-evidence-validation-addendum-v1.0.md).
- [Master index v1.3](free-research-master-index-v1.3.md).

Do not add the 20 supplemental candidates to the main 44-record count until duplicates and source identity have been checked.