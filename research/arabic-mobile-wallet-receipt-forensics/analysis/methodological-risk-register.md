# Methodological Risk Register

**Purpose:** Track threats that could make a scoping-review conclusion or a future wallet-screenshot detector misleading. This is a protocol-level risk register, not a completed risk-of-bias assessment of included studies.

## 1. Risks to the review process

| Risk | Why it matters | Required control | Current status |
|---|---|---|---|
| Planned databases not searched | The evidence map may omit relevant papers | Execute each database strategy, preserve date, exact query, filters, and export | Open |
| Search-interface discovery mistaken for database search | Web discovery is not reproducible database coverage | Keep supplementary web discovery separate from database execution | Controlled in current log |
| Duplicate records | Inflates identification totals and wastes screening effort | Deduplicate by DOI, normalized title, author/year, then manual review | Open |
| Single-reviewer screening | Increases selection error | Prefer two independent reviewers; if unavailable, disclose single-reviewer process and use a documented second-check sample | Open |
| Unrecorded exclusion reasons | PRISMA flow and selection decisions become unauditable | Record one primary exclusion reason at full-text stage | Open |
| Incomplete full-text access | Abstract-only interpretation may misclassify methods | Mark full text unavailable; do not infer unreported details | Open |
| Unpiloted charting form | Important fields may be missed or inconsistently recorded | Pilot on a small varied sample, revise once, preserve version | Open |
| Citation drift | Claims may exceed what the cited source reports | Verify each material claim against the primary source and keep source notes | Ongoing |
| PRISMA counts invented or inferred | Makes the review irreproducible | Populate counts only from exported records and completed screening logs | Controlled: no counts asserted |

## 2. Risks to evidence interpretation

| Risk | Typical failure | Required control |
|---|---|---|
| Domain shift | Treating scanned retail receipts as native wallet screenshots | Classify acquisition pathway and document domain separately |
| Language mismatch | General OCR results assumed to apply to Arabic mixed-direction interfaces | Record script, language mix, digit system, and field-level OCR metrics |
| Synthetic-data optimism | Synthetic manipulations mistaken for naturally occurring fraud | Separate synthetic and naturally sourced examples in all tables and metrics |
| Dataset leakage | Near-duplicate templates or source images cross train/test splits | Require source-, template-, or provider-level split where feasible |
| Label uncertainty | Annotator judgment treated as authoritative truth | Record label provenance, annotator count, agreement, and adjudication |
| Metric incomparability | Accuracy values compared across different datasets and class balances | Report dataset, task, split, class balance, and metric definition alongside each score |
| Localization/classification conflation | Image-level accuracy described as field-level detection | Chart image classification, region localization, OCR, and field extraction separately |
| Compression over-interpretation | Recompression treated as proof of fraud | Interpret compression as processing evidence, not intent or transaction truth |
| OCR over-interpretation | Correctly read text treated as authentic | Treat OCR as transcription, not authenticity verification |
| Semantic over-interpretation | Plausible fields treated as proof of a real payment | Separate internal consistency from provider-side transaction verification |
| Platform overgeneralization | One messaging-app/version result generalized to all apps | Record app version, OS, file type, send mode, and transfer path |
| Privacy harm | Receipts expose personal or financial identifiers | Require consent, minimization, de-identification, controlled access, and retention limits |

## 3. Minimum source-charting record

For every candidate study or dataset, capture:

1. Full citation and persistent identifier.
2. Publication type and peer-review status.
3. Research objective and task definition.
4. Image/document domain and acquisition pathway.
5. Language/script and mixed-direction text characteristics.
6. Dataset size, provenance, licensing, and access conditions.
7. Authentic/manipulated/benignly edited class definitions.
8. Real versus synthetic sample construction.
9. Manipulation types and region/field annotation granularity.
10. Ground-truth source and annotation quality controls.
11. Preprocessing and transformation history.
12. Model/method and comparator baselines.
13. Train/validation/test split and leakage controls.
14. Metrics, confidence intervals, and class balance.
15. External validation and robustness tests.
16. Limitations and evidence-strength classification.
17. Whether authoritative transaction records were used.

## 4. Decision rules for synthesis

- Do not pool performance metrics across datasets unless task, labels, acquisition, and evaluation protocol are sufficiently comparable.
- Do not rank studies by accuracy alone.
- Do not describe a dataset as “real-world” solely because images appear visually realistic.
- Do not treat a preprint, dataset card, source-code repository, or technical report as equivalent to a peer-reviewed empirical study.
- Do not use a paper's broad motivation as evidence that its dataset matches the target domain.
- Do not infer payment completion, settlement, or recipient identity from screenshot pixels.
- If evidence is too heterogeneous for quantitative synthesis, use structured narrative mapping and explain why.

## 5. Release gate

The review cannot be labeled a completed scoping review until the formal searches, deduplication, screening, data charting, and results synthesis have been performed and their records are preserved. The manuscript may be circulated as a protocol/development draft before that gate, but not represented as a completed evidence review.
