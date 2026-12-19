# WAYNAH — Pilot Eligibility and Deduplication Log v0.1
**Date:** 2026-12-20 | **Research ID:** MGHAL-RESEARCH-002
**Governing protocol:** research/waynah/protocol/comprehensive-research-plan-v2.1.md

## 1. Purpose and boundary
This is a reproducibility preparation and limited source-level pilot. It is not completed systematic screening, a deduplicated bibliographic corpus or a PRISMA flow.

## 2. Available record inventory
The cumulative candidate register is a Markdown pre-screening register, not a machine-readable export set. The database execution log records no verifiable original exports from Scopus, Web of Science Core Collection, IEEE Xplore or ACM Digital Library. Targeted public-web retrieval rounds are selected source records, not complete database result sets. A complete record-level corpus containing title, authors, year, abstract, DOI, database provenance and retrieval metadata is not present.
Therefore global raw-record count, unique-record count, deduplication rate, title/abstract screening count and full-text exclusion count cannot be calculated.

## 3. Pilot source-level decisions
| Source | Type | Pilot disposition | Rationale |
|---|---|---|---|
| Yemen Customs Law 14/1990, amendment 12/2010 | Primary legal text | Retain for legal/context synthesis; exclude from peer-reviewed study count | Article 53 concerns postal parcels; current amendments and implementation need review |
| Yemen Customs Authority personal-import page | Official service description | Retain for process mapping; exclude from empirical outcome count | Published personal import workflow; no processing/outcome dataset |
| Yemen Post personal postal parcel page | Provider service description | Retain as service-scope evidence only | Tracking, insurance and advertised delivery windows; no KPI data |
| Open Admin Data Yemen divisions | Third-party open administrative dataset | Retain as secondary data candidate; exclude from authoritative COD-AB validation | JSON hierarchy checks pass; no polygons or record-level provenance |
| ACD Yemen portal | Portal/operator claim | Hold pending legal corroboration | Mandatory ACD claim not tied to inspected primary legal instrument |

## 4. Deterministic deduplication protocol for future exports
1. Preserve original exports byte-for-byte; record database, query, date, filters, row count, size and SHA-256.
2. Normalize DOI by lowercasing and removing doi.org prefix, doi: prefix, whitespace and trailing punctuation.
3. Primary exact duplicate key: normalized DOI.
4. Secondary key where DOI is absent: normalized title + first-author surname + publication year.
5. Flag, do not auto-delete, near-identical titles, preprint/published pairs, conference/journal extensions, corrections/retractions and shared dataset cohorts.
6. Preserve every source database ID and adjudicate conflicts manually.

## 5. Eligibility rules
Include studies concerning Yemen or explicitly comparable settings with a reasoned transferability argument, and at least one of the fourteen domains. Separate peer-reviewed empirical studies, reviews, legal texts, institutional data, technical documentation and provider descriptions. Do not use marketing pages or unmeasured provider claims as empirical effectiveness evidence. Record publication date and data-collection period separately. Arabic/English sources are eligible; other languages require a documented translation procedure.

## 6. Shared-sample caution
Murshed (2023) and Murshed & Ugurlu (2023) report the same n=395 and overlapping fieldwork windows. Treat as one likely dataset family until respondent-level or methods evidence proves independent samples. Multiple reports of one survey must not be counted as independent samples.

## 7. Current status
- Global deduplication: not performed; no complete export corpus.
- Complete title/abstract screening: not started.
- Full-text eligibility: partial source-level appraisal only.
- Corpus-wide exclusion reasons: unavailable.
- PRISMA counts: unavailable; do not estimate.

## 8. Completion evidence required
Original exports, checksums, normalized records, duplicate clusters, adjudication log, two-stage screening decisions, exclusion reasons, reviewer roles/conflict resolution and dated PRISMA counts generated from those records.
