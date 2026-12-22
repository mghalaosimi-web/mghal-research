# Aleryani 41-record bibliographic audit — v1.1

**Audit date:** 2026-12-22  
**Scope:** `research/waynah/` only. This is an incremental audit, not a completed verification of all 41 references.

## Method and status definitions
- **Verified:** supported by an identifiable primary publisher/institutional record or a primary full-text copy with matching bibliographic fields.
- **Candidate:** a credible secondary index, citation, author-uploaded copy, or partial record supports the lead but the primary record or a field is not yet settled.
- **Unverified:** no adequate evidence was found in this run.
- **Unavailable:** no DOI or legally accessible full text was confirmed; this is not proof that none exists.
- Legal full text is marked Verified only where a readable full-text file is hosted by a publisher or institutional repository. OpenAlex metadata alone is not accepted as legal-access evidence.

## Results
The reconstructed register contains 41 backward-citation leads. This run established item-level evidence for a limited subset:

| ID | Lead | Outcome |
|---|---|---|
| ALERYANI-02 | Al-Eryani (2009), *E-Government Services in Yemen: Success and Failure Factors* | Candidate: ResearchGate displays a full-text author upload and extracted article header; original journal archive not independently located. |
| ALERYANI-03 | Al-Hagery (2010), *Basic Criteria…* | Candidate: cited in a UTM journal record, but the original item itself was not retrieved. |
| ALERYANI-11 | Al-Aghbari et al. (2015), *The Readiness and Limitations of E-Government in Yemen* | Verified: institutional bibliographic record, DOI 10.11113/jt.v73.4201, and repository PDF. |
| ALERYANI-13 | Almutawkkil et al. (2016), G2C e-commerce services | Verified: primary journal PDF identifies four authors, title, issue and date; no DOI shown. |
| ALERYANI-22 | Al-Ajam & Nor (2013), *Adoption of Internet Banking by Yemeni Consumers* | Verified: primary PDF identifies title, authors and journal issue; no DOI shown. |
| ALERYANI-29 | Al-Fadhli et al. (2015), *Telehealth in Yemen* | Verified title and proceedings context via UUM repository PDF; author-field completeness remains Candidate pending first-page check. |
| ALERYANI-41 | Thabit, Alhomdy & Jagtap (2019), *Toward a Model for Cloud Computing Banking in Yemen* | Verified journal archive metadata and SSRN full-text copy; SSRN DOI is not treated as journal DOI. |

The CSV records field-level states separately. All other rows remain unverified leads unless explicitly marked Candidate. No record has been promoted to included-study status.

## Important corrections / cautions
1. The Aleryani review itself is confirmed as Arwa Aleryani, 2020, *International Journal of Scientific and Research Publications*, 10(10), 412–427, DOI 10.29322/IJSRP.10.10.2020.p10657. Its own publisher landing page and PDF are available:
   - https://www.ijsrp.org/research-paper-1020.php?rp=P10610625
   - https://www.ijsrp.org/research-paper-1020/ijsrp-p10657.pdf
2. The issue table of contents exposes a DOI ending in p10656 for the same review while the article landing page and PDF state p10657. Preserve the article-level DOI p10657 and log the TOC discrepancy; do not silently substitute.
3. Aleryani's 41 are backward-citation leads, not 41 peer-reviewed journal articles. The source review explicitly includes theses/dissertations and mixed publication types.
4. Similar topic or shared authorship is not proof of duplicate samples. Sample independence remains unassessed for the majority.
5. No inference of “no free copy exists” is made from a failed search.

## Evidence consulted in this run
- Aleryani publisher landing page: https://www.ijsrp.org/research-paper-1020.php?rp=P10610625
- Aleryani primary PDF: https://www.ijsrp.org/research-paper-1020/ijsrp-p10657.pdf
- Issue TOC discrepancy: https://www.ijsrp.org/research-journal-1020.php
- Al-Aghbari et al. institutional record: https://pureportal.bcu.ac.uk/en/publications/the-readiness-and-limitations-of-e-government-in-yemen/
- Al-Aghbari et al. repository PDF: https://www.aau.edu.jo/sites/default/files/2020-11/The%20Readiness%20and%20Limitations%20of%20E-Gover.pdf
- Almutawkkil et al. primary PDF: https://ijiset.com/vol3/v3s10/IJISET_V3_I10_53.pdf
- Al-Ajam & Nor primary PDF: https://ajbasweb.com/old/ajbas/2013/February/182-189.pdf
- Al-Fadhli et al. UUM repository PDF: https://repo.uum.edu.my/id/eprint/15534/1/PID104.pdf
- Thabit et al. journal archive: https://allengineeringjournal.in/archives/2019/vol5/issue4/5-4-11
- Thabit et al. SSRN manuscript: https://papers.ssrn.com/sol3/Delivery.cfm/SSRN_ID3484881_code3820464.pdf
- Al-Eryani 2009 ResearchGate record: https://www.researchgate.net/publication/315756941_E-GOVERNMENT_SERVICES_IN_YEMEN_SUCCESS_AND_FAILURE_FACTORS
- Al-Hagery citation lead: https://journals.utm.my/jurnalteknologi/article/view/4201

## Remaining work
- Verify the remaining 34 item-level records against publisher, university repository, proceedings, or authoritative catalogue records.
- Inspect original first pages for complete author lists and publication details where only snippets were available.
- Search for legal full text and record license/host separately from metadata.
- Resolve ALERYANI-03 original publication and all uncertain DOI values.
- Identify sample frames, dates, and overlap among the Al-Ajam/Nor banking papers, Isaac et al. employee studies, and education/mobile-learning series.
- Appraise methods and quality only after obtaining the actual full text.
- Reconcile these 41 leads with the core candidate register without double counting.

## Change log
- v1.1 (2026-12-22): added field-level status columns and evidence URLs; independently verified a limited subset; retained all 41 source rows; no deletion, no silent replacement, no change to master plan v2.1.
