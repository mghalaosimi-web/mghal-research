# Source note: FORENSIQ multimodal financial-document forgery framework (ICDCA 2026)

## Bibliographic identity
- Authors: Chanchala Sai Gowtham, Gurusankeerth T, Gannamaneni Lakshmi Priya, and Andrews Samraj.
- Title: “A Multi-Modal Approach to Automated Financial Document Forgery Detection Using CNN and Semantic Validation.”
- Venue: 2026 International Conference on Data Science for Cyber-Physical Systems Resilience using Advanced Applications (ICDCA 2026).
- DOI: https://doi.org/10.1109/ICDCA69396.2026.11620092
- IEEE Xplore record: https://xplorestaging.ieee.org/document/11620092/
- Conference dates: 5–6 June 2026; IEEE record states added to Xplore 4 August 2026.

## Reported framework and evaluation
The paper describes FORENSIQ as a four-stream system combining visual image-forensics signals, consensus OCR using Tesseract/EasyOCR/PaddleOCR, arithmetic semantic validation, and a vendor registry/context component. The IEEE record reports evaluation on 3,786 financial invoices and gives overall accuracy of 85.0% and AUC of 0.926.

The paper's introduction states that real-world forged corporate invoices were unavailable to the authors. It therefore constructed 1,972 counterfeit examples using copy-move cloning, region splicing, and multi-stage JPEG recompression, alongside 1,814 authentic samples drawn from SROIE and CORD.

## Applicability
- Directly relevant to multimodal financial-document forgery analysis and component fusion.
- Adjacent to wallet receipt screenshots: invoices/retail receipt datasets are not mobile-wallet UI captures.
- The use of generated counterfeit examples provides controlled attack labels but does not establish performance on naturally occurring fraud or adaptive adversaries.
- No Arabic-specific evaluation, messaging-app forwarding evaluation, or authoritative wallet transaction-state verification is established in the inspected record.

## Critical interpretation safeguards
1. Treat the 85.0% accuracy and 0.926 AUC as author-reported results, not independently reproduced results.
2. Separate the system's invoice-fraud classification from proof of a real payment event.
3. Record the synthetic nature of the counterfeit subset as a major external-validity limitation.
4. Do not claim that the paper validates detection of Arabic mobile-wallet screenshot manipulation.
5. The vendor registry and invoice arithmetic checks may not transfer to person-to-person wallet transfers, where vendor tax identifiers and invoice totals may not exist.

## Screening status
Discovery-stage source note. No formal eligibility decision or PRISMA inclusion count is recorded. The paper should be considered a close adjacent source for multimodal system architecture and synthetic attack construction, subject to full-text screening.

## Source verification
IEEE Xplore metadata and abstract/introductory record inspected 18 December 2026. Author names cross-checked against conference-related author disclosure and proceedings indexing. This note does not independently reproduce the reported experiments.
