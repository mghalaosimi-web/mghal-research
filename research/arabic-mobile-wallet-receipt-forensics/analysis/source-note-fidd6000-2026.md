# Source note: FIDD-6000 social-media image-forgery benchmark (2026)

## Bibliographic identity
- Authors: Md. Mehedi Rahman Rana, Md. Anisur Rahman, Kamrul Hasan Talukder, Syed Md. Galib, and Nazmul Siddique.
- Title: “A Benchmark for Image Forgery Detection and Localization on Social Media Images.”
- Venue: *Journal of Sensor and Actuator Networks*, vol. 15, no. 3, article 40, 19 May 2026.
- DOI: https://doi.org/10.3390/jsan15030040
- Publisher full text: https://www.mdpi.com/2224-2708/15/3/40

## Dataset and experiment reported by the authors
- FIDD-6000 contains 6,000 social-media images: 1,000 authentic and 5,000 manipulated (reported class distribution 16%/84%).
- Manipulation categories reported in the descriptive statistics: splicing (45%), copy-move (35%), and retouching (20%); the article also refers to inpainting in other sections, so the exact taxonomy should be checked against the dataset release before reuse.
- Manipulated samples are accompanied by pixel-level masks.
- The authors benchmark 15 passive image-forgery localization methods, including JPEG-artifact, sensor-noise, resampling, and ELA-based methods.
- The abstract reports that these classical methods perform poorly under social-media-specific compression and transformation. The article reports a highest TPR of 83.34% for ADQ1 in its performance-insights summary.

## Critical interpretation
1. This is a social-media image-forgery benchmark, not a wallet receipt dataset and not an Arabic-language benchmark.
2. The class distribution is highly imbalanced (1,000 authentic versus 5,000 manipulated); accuracy alone is therefore inadequate. TPR/FPR, precision, F1, MCC, IoU, calibration, and class-specific results should be considered.
3. Platform-transformation relevance is high, but social-media scene photographs are not equivalent to digitally rendered wallet UI screenshots.
4. The paper reports an expanded benchmark relative to FIDD-1500; record lineage and overlap should be checked before treating it as independent from earlier FIDD work.
5. The paper's abstract and descriptive statistics emphasize three manipulation categories, while other sections mention inpainting; chart the exact released label taxonomy rather than resolving this inconsistency by assumption.
6. Reported results are author-reported and not independently reproduced in this review.

## Screening and charting status
Retain as close adjacent evidence for platform-transformed image forensics. Publisher full text was inspected for dataset size, class balance, methods, and reported limitations. Dataset artifact-level inspection and independent replication have not been performed.

## Primary source
Publisher article inspected 18 December 2026: https://www.mdpi.com/2224-2708/15/3/40
