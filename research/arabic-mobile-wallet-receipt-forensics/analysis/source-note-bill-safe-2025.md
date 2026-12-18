# Source note: Bill Safe retail receipt/billing forgery detector (2025)

## Bibliographic identity
- Author: Debjani Chakraborty.
- Title: “Bill Safe: Intelligent Forgery Detection with CNN and Upgrade Sand Cat Swarm Optimization.”
- Venue: *Discover Computing*, vol. 28, article 84, published 20 May 2025.
- DOI: https://doi.org/10.1007/s10791-025-09602-5
- Publisher full text: https://link.springer.com/article/10.1007/s10791-025-09602-5

## Author-reported approach and results
The abstract describes CNN-based classification, an updated sand cat swarm optimization method for hyperparameter tuning, GLCM features, image preparation, and use of SROIE plus a private retail-bill/receipt dataset. It reports 97.1% accuracy, 97.3% precision, and 97.5% recall for fake-text detection.

The detailed dataset section states that SROIE contains 1,000 scanned receipts, split into 600 training and 400 testing images. It also reports an additional 1,041 customer retail bills/receipts and later states that this private set contains 1,212 authentic and 802 counterfeit examples (2,014 total).

## Critical data-consistency issue
The paper's abstract describes a private dataset of 5,000 images, while the detailed dataset section describes 1,041 additional records and gives class counts totaling 2,014. These sample-size descriptions do not reconcile within the accessible article text. The paper also contains a passage about electricity-consumption/theft records that appears conceptually distinct from receipt forgery. These inconsistencies require careful verification before using its headline metrics or sample size in comparative synthesis.

The private dataset is not publicly available; the data availability statement says it may be requested from the corresponding author. The reported 97.1%/97.3%/97.5% metrics must remain attributed to the paper and cannot be independently checked from the described private data.

## Applicability
- Close adjacent evidence: retail bills and receipt forgery.
- Not direct target-domain evidence: no Arabic mobile-wallet screenshot evaluation or messaging-app transformation validation is established.
- Dataset provenance and reproducibility are constrained by the private dataset.

## Screening and charting status
Retain provisionally as a full-text candidate because the publisher article is accessible and the task is relevant. Flag major internal dataset-count inconsistencies and private-data reproducibility limits. Do not use the headline metrics as strong evidence without resolving the inconsistencies.

## Primary source
Springer Nature full text inspected 18 December 2026: https://link.springer.com/article/10.1007/s10791-025-09602-5
