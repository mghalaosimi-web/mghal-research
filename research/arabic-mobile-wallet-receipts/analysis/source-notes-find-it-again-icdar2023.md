# Source note: Find it again! receipt forgery dataset (ICDAR 2023)

## Bibliographic identity
- Authors: Beatriz Martínez Tornés, Théo Taburet, Emanuela Boros, Kais Rouis, Petra Gomez-Krämer, Nicolas Sidere, Antoine Doucet, and Vincent Poulain d'Andecy.
- Title: “Receipt Dataset for Document Forgery Detection.”
- Venue: Proceedings of the 17th International Conference on Document Analysis and Recognition (ICDAR 2023), volume 3, pages 454–469.
- DOI: https://doi.org/10.1007/978-3-031-41682-8_28
- Dataset project: https://l3i-share.univ-lr.fr/2023Finditagain/

## Reported dataset characteristics
The project page describes 988 scanned receipt images and transcriptions derived from SROIE. It states that 163 images contain realistic fraudulent modifications. The release includes authenticity ground truth, bounding boxes for fraudulent regions, entity types affected, and attributes describing whether source receipts contain benign handwritten or digital annotations.

## Critical methodological point: benign edits are not automatically fraud
The dataset documentation explicitly distinguishes benign notes and markings on otherwise authentic receipts from fraudulent changes. Examples include contextual notes, names, numbers, and highlighting. The dataset records these as annotations that do not necessarily compromise receipt meaning. A future wallet-receipt corpus should adopt similarly explicit label semantics: visible edit, benign annotation, suspicious alteration, confirmed manipulation, and verified transaction status must not be collapsed into a single binary label.

## Applicability
- Direct relevance: receipt-image forgery detection and localization.
- Adjacent relevance: methods for altered monetary fields and document-region annotation.
- Not established: Arabic-language wallet UI coverage, mobile-wallet screenshot acquisition, messaging-app transfer histories, or authoritative payment-system ground truth.
- Transferability caution: SROIE-derived scanned retail receipts differ from app-rendered mobile-wallet confirmations in layout, text rendering, field semantics, image acquisition, and provenance.

## Screening status
Discovery-stage source note. The record has not been counted as a formally included source because database searching, deduplication, and eligibility screening remain incomplete.

## Source verification
Dataset project page inspected 18 December 2026. Publication metadata cross-checked against DBLP and DOI record. No independent re-annotation or model replication was performed.
