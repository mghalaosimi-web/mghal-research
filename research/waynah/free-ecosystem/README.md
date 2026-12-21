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
