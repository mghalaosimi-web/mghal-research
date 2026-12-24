# Reproducibility and Evidence Reconciliation

**Project:** AIF-2037-001 — *The Future of Artificial Intelligence: Technological Evolution, Emerging Capabilities, and Long-Term Trajectories Toward 2037*  
**Framework:** AITEF-2037 · **Version:** 3.1  
**Evidence corpus:** 68 unique source records (S01–S68)

## 1. Review protocol summary

This project uses an **adapted PRISMA-ScR** approach to structure a technology-focused scoping review and evidence map. The workflow is intended to make the search, screening, source classification, extraction, and synthesis decisions traceable. Sources are recorded as unique evidence records (S01–S68), checked for bibliographic identity, assigned an evidence tier, and mapped to the framework's technical domains (A–H), quantitative anchors, constraint loops, and scenario signposts.

The protocol is adapted for a heterogeneous corpus spanning peer-reviewed research, preprints, technical reports, and policy/foresight material. It should not be interpreted as a claim of a fully registered systematic review or as a completed PRISMA flow with verified screening counts.

### Evidence distribution

| Evidence tier | Operational description | Count | Share |
|---|---|---:|---:|
| Tier A | Peer-reviewed journals/conferences and authoritative institutional reports | 30 | 44.1% |
| Tier B | Preprints, technical reports, and workshop papers | 35 | 51.5% |
| Tier C | Policy foresight and landscape-mapping reports | 3 | 4.4% |
| **Total** | **Unique source records (S01–S68)** | **68** | **100%** |

Tier labels describe the source's publication/evidence class in this project; they do not imply that every claim within a source has equal certainty or that Tier B material has undergone peer review.

## 2. Discrepancy reconciliation log

| ID | Topic | Discrepancy / decision | Resolution used in AIF-2037-001 |
|---|---|---|---|
| D01 | OSWorld benchmark | Conflicting OSWorld success-rate figures appeared in secondary summaries and draft notes. | Use the benchmark result anchored to the original NeurIPS 2024 paper, source **S45**. Do not substitute later agent-system results or secondary retellings for the original benchmark baseline. |
| D02 | Global data-centre electricity in 2030 | Forecast values differ across IEA presentations and scenario framing. | Report the IEA 2030 estimate as an explicitly approximate range of **~945–950 TWh**; retain the source-specific scenario context and avoid false precision. |
| D03 | Data Wall / effective available text | Drafts mixed estimates of available human-generated text and projected exhaustion windows. | Reconcile using **ICML 2024 S59** together with **Nature 2024 S61**. Preserve the distinction between estimated stock, usable high-quality data, and projected exhaustion interval rather than treating them as one directly observed quantity. |
| D04 | Undisclosed frontier-model parameters | Some frontier-model training details are not publicly disclosed or independently verifiable. | Leave undisclosed parameter values intentionally blank. Do not infer, reverse-engineer, or invent model sizes, compute budgets, or training details. |

These decisions document the selected treatment for the synthesis. They do not remove uncertainty from the underlying studies or make unlike estimates directly comparable.

## 3. Bibliographic corrections recorded

The following corrected bibliographic records should be used consistently in the project bibliography:

- **S55 — Boiko, MacKnight, Kline, & Gomes (2023).** *Nature*, **624**(7992), 570–578. Use the corrected author order and publication details in the reference record.
- **S61 — Shumailov et al. (2024).** *Nature*, **631**(8022), 755–759. DOI: [10.1038/s41586-024-07566-y](https://doi.org/10.1038/s41586-024-07566-y).

The DOI above is attached only to S61 as specified by its bibliographic record. No DOI is assigned here to S55.

## 4. Methodological limitations and reporting safeguards

1. **Database export limitation:** No automated export files from Scopus or Web of Science are available in the project repository. Accordingly, this document does not claim a reproducible database-export snapshot from either service.
2. **Tier B proportion:** Tier B comprises **35 of 68 sources (51.5%)**. This substantial share reflects the inclusion of preprints, technical reports, and workshop papers in a fast-moving technical field. Conclusions relying on these sources should be interpreted with that evidence-class limitation in view.
3. **PRISMA counts:** Full identification, duplicate-removal, screening, exclusion, and inclusion counts are not reported here. Do not invent PRISMA flow numbers or back-calculate them from the final corpus size. Publish such counts only after the underlying records have been collated and deduplicated and each screening decision can be audited.
4. **Heterogeneity:** Benchmarks, forecasts, technical reports, and policy scenarios use different assumptions, units, time horizons, and evaluation protocols. Cross-source comparisons are analytical, not necessarily like-for-like.
5. **Frontier-model transparency:** Where primary sources do not disclose parameters, the corresponding values remain blank rather than being estimated without evidence.
6. **Evidence currency:** The corpus is bounded by its recorded source set (1950–2026). Later publications or corrections require a versioned update to the source register and synthesis.

## 5. Local or Overleaf build procedure

The manuscript source and bibliography are expected to be uploaded as separate project artifacts. Once the actual TeX and BibTeX files are available, compile from the manuscript working directory using the following sequence (the BibTeX command uses the TeX filename without its extension):

    pdflatex AIF_2037_TMLR.tex
    bibtex AIF_2037_TMLR
    pdflatex AIF_2037_TMLR.tex
    pdflatex AIF_2037_TMLR.tex

The same sequence can be run locally or in an Overleaf project configured for the manuscript's actual class/style dependencies. If the bibliography filename or main TeX filename changes, update the command arguments to match the uploaded files. Resolve missing packages, bibliography-key warnings, and cross-reference warnings before treating the generated PDF as final.

**Important:** This procedure documents the build sequence; it does not assert that the binary manuscript, source, bibliography, or figure files are present in this repository. Their upload state is tracked in the [project README](README.md) and [manual upload guide](manuscript/UPLOAD_INSTRUCTIONS.md).
