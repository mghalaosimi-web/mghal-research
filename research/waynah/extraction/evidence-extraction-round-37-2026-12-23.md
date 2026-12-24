# WAYNAH — Full-text retrieval and preliminary evidence extraction Round 37
**Date:** 2026-12-23 UTC  
**Research ID:** MGHAL-RESEARCH-002  
**Parent discovery batch:** `search/source-retrieval-round-36-2026-12-23.md`  
**Protocol:** v2.1 unchanged  
**Purpose:** Record full texts retrieved from publisher pages, extract verifiable design/sample/limitations, and keep empirical results separate from author interpretations and current legal facts.

## 1. Retrieval outcome

Full-text PDFs were retrieved and inspected for seven Round 36 candidates:

| Candidate | Retrieved source | Full-text length | Retrieval result |
|---|---|---:|---|
| R36-003 | Al-Maleh, electronic payment means and financial inclusion | 45 pages | Publisher-hosted PDF retrieved; OCR of Arabic text is partially noisy. |
| R36-005 | Al-Hakimi & Al-Shaibany, cybersecurity governance in MCIT | 12 pages | Publisher-hosted PDF retrieved and key methods/results/limitations inspected. |
| R36-006 | Al-Amdi, substantive provisions of cybercrimes | 41 pages | Publisher-hosted PDF retrieved; doctrinal text inspected. |
| R36-007 | Al-Walidi, privacy of correspondence and communications | 21 pages | Publisher-hosted PDF retrieved; method and legal argument inspected. |
| R36-008 | Al-Mhbashi, judicial evaluation of electronic evidence | 26 pages | Publisher-hosted PDF retrieved; method and legal discussion inspected. |
| R36-009 | Al-Ghushami, legal protection of e-commerce data | 13 pages | ASJP full-text PDF retrieved; English and Arabic abstract/text inspected. |
| R36-010 | Alammar, customs valuation determinants | 28 pages | Publisher-hosted PDF retrieved; sample, scope, model and references inspected. |

Not retrieved as full text in this round:
- R36-001 IEEE e-wallet readiness: abstract/publisher record only.
- R36-002 financial-service awareness: abstract/index metadata only.
- R36-004 cybersecurity protection of e-government: publisher abstract only; page retrieval did not expose an accessible PDF in this session.
- R36-011 UN Global Survey: institutional country profile, not a scholarly full-text article.
- R36-012 IMF customs diagnostic: institutional landing page indexed; full report content not retrieved through this interface.
- R36-013 displaced women's digital gap: indexed FMR record only; original full item not retrieved.

No author was contacted. No participant was contacted. Existing PDFs were read from publisher/official pages; no paid access was used.

## 2. Extracted empirical evidence

### R36-003 — Al-Maleh (2026), electronic payment and financial inclusion

**Citation:** Al-Maleh, Abdulrahman Sultan Ahmed (2026). *The role of electronic payment means in enhancing financial inclusion in Yemen*. Administrative and Economic Sciences Journal, issue 4 (June 2026). Publisher page: https://tuaesj.org/index.php/aesj/en/article/view/29. Full text: https://tuaesj.org/index.php/aesj/en/article/download/29/24/47.

**Design and data**
- The paper describes a quantitative panel-data analysis of Yemeni banks and financial institutions providing microfinance and electronic-payment services.
- Period stated: 2018 Q2 through 2019 Q4 (seven quarters).
- The analytical dataset reports 28 valid observations, balanced panel, with no missing values in the two variables.
- The model's dependent variable is labelled INC (financial inclusion); independent variable TEC (electronic-payment services).
- The PDF describes four cross-sectional units across seven periods (4 × 7 = 28); the institution-category wording around the list of banks/microfinance/payment providers needs a source-level transcription check because the Arabic OCR is noisy.
- Descriptive statistics reported: INC mean 535,322.79; TEC mean 463.189; both 28 valid observations.
- The author estimates pooled regression, fixed effects and random effects. The coefficient for TEC is positive and statistically significant in all three reported models (p=0.0000); coefficients shown are 982.6277 (pooled), 450.4012 (fixed effects) and 794.7121 (random effects). Reported R-squared values are 0.915922, 0.982182 and 0.799553 respectively.

**What the data support**
The paper reports a positive within-sample association between its TEC indicator and INC indicator for a small balanced panel during 2018 Q2–2019 Q4.

**What the data do not establish**
- It does not establish that electronic payments caused an increase in national financial inclusion.
- It does not measure current adoption in 2026, household-level access, individual use, failed transactions, geographic reach or gender gaps.
- The small panel (28 observations), single main explanatory variable and unclear operational construction of INC/TEC limit external validity and causal interpretation.
- The paper reports model alternatives but the retrieved sections do not provide a complete transparent identification strategy, robust standard-error discussion, endogeneity treatment or clear model-selection justification.
- No reusable panel dataset was located in the retrieved article.

**Preliminary appraisal:** Low-strength empirical association; useful as contextual historical evidence for D, not as a national prevalence or causal estimate. Keep exact period and variables attached to every claim.

### R36-005 — Al-Hakimi & Al-Shaibany (2026), cybersecurity governance in MCIT

**Citation:** *Cybersecurity Governance in the Ministry of Communications and Information Technology in Yemen: Empirical Evidence and a Context-Sensitive Framework*. Sana'a University Journal of Applied Sciences and Technology, 4(7), 2026. https://journals.su.edu.ye/index.php/jast/en/article/view/2763. PDF: https://journals.su.edu.ye/index.php/jast/en/article/download/2763/1534/35048.

**Design and sample**
- Single-institution case study of Yemen's Ministry of Communications and IT.
- Population: 70 cybersecurity decision-makers; sample: 30 respondents; response rate 42.8%.
- Structured questionnaire based on ISO/IEC 27014; content reviewed by three cybersecurity experts; pilot test with five ministry respondents.
- Six governance dimensions: leadership/commitment, strategic policy, risk assessment/management, control/monitoring, awareness/training, continuous improvement.
- Five-point Likert items; reliability/validity assessed with Cronbach's alpha, composite reliability and AVE.
- PLS-SEM with 5,000 bootstrap subsamples.
- The paper reports a post-hoc power value of 0.42 for n=30 at alpha 0.05 and medium effect f²=0.15.

**Findings and limits**
- The authors report moderate-to-high implementation levels but no statistically significant impact of governance dimensions on strategic cybersecurity effectiveness; risk assessment/management is reported as negative and non-significant.
- The authors explicitly acknowledge cross-sectional design, self-reported questionnaire data, small n=30, limited statistical power and single-ministry generalizability.
- The study supports a bounded case-level description of perceptions among selected MCIT decision-makers. It is not a technical audit, an incident-rate estimate, a national government maturity measure or proof of causal effects.

**Preliminary appraisal:** Exploratory, context-specific, low statistical power; potentially useful for N/L as a case study if caveats remain prominent. The article is licensed CC BY 4.0 on the publisher PDF.

### R36-010 — Alammar (2026), customs valuation in Sana'a

**Citation:** Alammar, Yussef Ali Mohammad Saleh (2026). *The impact of customs valuation determinants in achieving fair customs value in the Republic of Yemen*. Sana'a University Journal of Human Sciences, 5(7), 403–430. DOI: 10.59628/jhs.v5i7.2348. https://journals.su.edu.ye/index.php/jhs/en/article/view/2348. PDF: https://journals.su.edu.ye/index.php/jhs/en/article/download/2348/1552/30463.

**Design and sample**
- Descriptive-correlational cross-sectional survey.
- Population stated as 320 senior/middle managers and specialists in the Yemen Customs Authority, with the geographic focus described around Sana'a Customs Authority.
- Simple random sample claimed; 230 questionnaires distributed, 185 returned, five outliers excluded, final analytic n=180.
- The paper calls the response rate 74%; this corresponds to 180/230 (final analytic cases/distributed), while the returned-questionnaire rate is 185/230 = 80.4%. Preserve both figures and flag the denominator ambiguity.
- Three predictor dimensions: valuation database, capacity building and customs enforcement procedures; outcome: fair customs valuation.
- Analysis uses SPSS and SmartPLS/PLS-SEM.
- The article reports positive statistically significant relationships at alpha ≤ 0.05.

**Geographic and inference boundaries**
- The abstract and sampling description center on Sana'a Customs Authority. The human boundary is management/specialist personnel, not importers, brokers or national consumers.
- The paper discusses other ports and national customs practice in its theoretical sections, but the sample cannot establish all-Yemen operational conditions.
- It measures employee perceptions/constructs, not independently observed customs values, clearance times, shipment costs, revenue leakage or ASYCUDA transaction logs.
- The paper's recommendation to improve a customs valuation database is a recommendation, not proof of system performance.

**Preliminary appraisal:** Moderate-low survey evidence for perceptions within a bounded authority population; not direct logistics-performance evidence. Keep returned n=185 separate from final analyzed n=180 and preserve the response-rate denominator issue.

## 3. Extracted legal/doctrinal evidence

### R36-006 — Al-Amdi (2026), substantive provisions of cybercrimes

**Citation:** Al-Amdi, Mujahid Ahmed Ahmed (2026). *The Substantive Provisions of Cybercrimes*. Sana'a University Journal of Human Sciences, 5(10), 378–418. DOI: 10.59628/jhs.v5i10.3046. https://journals.su.edu.ye/index.php/jhs/en/article/view/3046. PDF: https://journals.su.edu.ye/index.php/jhs/en/article/download/3046/1717/34842.

**Method and content**
- The article identifies a doctrinal legal analysis using inductive-analytical and comparative methods.
- It classifies cybercrime issues involving individuals, personal data, property, bank accounts, digital currencies and intellectual property.
- The abstract concludes that Yemeni law has legislative deficiencies regarding personal data and digital currencies and argues for specialized legislation/harmonization.

**Evidence boundary**
- This is a legal argument, not a measurement of cybercrime prevalence or enforcement performance.
- The claim of a legislative gap must be tested against the complete current primary legal corpus, amendments, implementing instruments and treaties before being repeated as a factual statement.
- No empirical sample or quantitative data are reported in the retrieved sections.

**Preliminary appraisal:** Relevant legal scholarship for L/N; primary-source verification is mandatory before using the conclusion as a statement of current law.

### R36-007 — Al-Walidi (2026), privacy of correspondence and communications

**Citation:** Al-Walidi, Mohammed Haider Saleh (2026). *Criminal Liability for the Violation of Privacy of Correspondence and Communications through Information and Communication Technology in Yemeni and Comparative Law*. Sana'a University Journal of Human Sciences, 5(4), 108–128. DOI: 10.59628/jhs.v5i4.2540. https://journals.su.edu.ye/index.php/jhs/en/article/view/2540. PDF: https://journals.su.edu.ye/index.php/jhs/en/article/download/2540/1372/25830.

**Method and content**
- The paper uses descriptive analysis of legal texts and a comparative method across jurisdictions.
- Its question concerns legal protection of communications privacy and criminal responsibility for violations using ICT.
- The paper argues that traditional legal provisions require modernization for technology-mediated privacy violations.

**Evidence boundary**
- No empirical sample or user-level privacy incident data are reported.
- Its statement that specialized Yemeni legislation is absent or insufficient must be checked against primary legislation and the amendment chain current to the study's publication date.
- Do not convert the author's doctrinal conclusion into an independently verified legal fact.

**Preliminary appraisal:** Legal/doctrinal evidence for L/N, pending primary legal-source audit.

### R36-008 — Al-Mhbashi (2025), judicial evaluation of electronic evidence

**Citation:** Al-Mhbashi, Abdualsalam Abdualkareem Abdullah (2025). *Constraints on the Criminal Judge's Authority in Evaluating Electronic Evidence*. Sana'a University Journal of Human Sciences, 4(8), 439–464. DOI: 10.59628/jhs.v4i8.1724. https://journals.su.edu.ye/index.php/jhs/en/article/view/1724. PDF: https://journals.su.edu.ye/index.php/jhs/en/article/download/1724/984/16408.

**Method and content**
- Explicitly uses descriptive-analytical legal research and comparative analysis of legal systems.
- Examines admissibility/legality of electronic evidence, judicial authority, authenticity and procedural rules in Yemen.
- Discusses Yemeni criminal procedure provisions and comparative Egyptian rules.

**Evidence boundary**
- No empirical case-file sample, court-decision dataset or measured judicial outcome is reported in the inspected sections.
- Legal assertions need cross-checking against official promulgated laws, amendments and actual court practice; a doctrinal article does not establish how courts consistently behave.

**Preliminary appraisal:** Relevant doctrinal source for legal trust and evidence governance, not a measure of cybersecurity or platform reliability.

### R36-009 — Al-Ghushami (2020), legal protection of e-commerce data

**Citation:** Al-Ghushami, Hussein (2020). *Legal Protection of Electronic Commerce Data in Yemeni Law*. Elmofakir Review, 15(1), 74–86. DOI: 10.37136/0516-015-001-004. ASJP record: https://asjp.cerist.dz/en/article/108621. Full PDF: https://asjp.cerist.dz/en/downArticle/131/15/1/108621.

**Method and content**
- Descriptive-analytical legal review of Yemeni texts concerning protection of e-commerce data.
- The paper cites Article 2 of Law No. 40 of 2006 on payment systems and electronic financial/banking transactions for the definition of a data message.
- It discusses data confidentiality, unauthorized access, integrity, databases and legal protection.
- The paper's 2020 text states that a draft cybercrime law was still under study/debate at that time and describes a legislative gap.

**Critical currentness warning**
- This is a 2020 legal snapshot. Its statement about a draft law cannot be treated as a current 2026 legal-status statement without checking official gazettes, promulgated laws, later amendments and authoritative government sources.
- The article's recommendations and interpretation are not themselves law.
- No empirical data or representative sample are reported.

**Preliminary appraisal:** Useful historical legal analysis for B/L/N; high value for tracing the 2020 state of scholarly legal argument, but low authority for current law without primary-source corroboration.

## 4. Cross-source synthesis that is justified at this stage

1. Yemen-specific research exists across payments, cybersecurity governance, customs administration and digital legal protections; the evidence base is not limited to generic international frameworks.
2. The empirical records are bounded: Al-Maleh uses a 28-observation panel over 2018–2019; Al-Hakimi & Al-Shaibany use 30 decision-makers in one ministry; Alammar uses 180 analyzed customs employees in a Sana'a-centred authority study.
3. These designs support localized historical/institutional findings, not nationally representative estimates or causal claims about current platform use, transaction success or countrywide service quality.
4. The legal scholarship spans 2020–2026, but the 2020 and 2025/2026 doctrinal conclusions must be reconciled with primary legal texts and amendment history. The publication of a newer legal article does not itself settle the current law.
5. There is a notable distinction between user-facing platform outcomes (actual discovery, booking, payment, fulfilment) and institutional readiness/perception indicators; the retrieved empirical papers mostly measure the latter.

## 5. Screening and appraisal disposition

- Full-text retrieved: R36-003, R36-005, R36-006, R36-007, R36-008, R36-009, R36-010.
- Metadata/abstract only: R36-001, R36-002, R36-004, R36-013.
- Institutional landing/profile only: R36-011, R36-012.
- No final Include/Exclude decision assigned. These remain candidates pending MR-01-approved eligibility criteria and duplicate-family reconciliation.
- Preliminary appraisal notes are descriptive and not a completed standardized risk-of-bias assessment.
- No PRISMA flow counts are generated.

## 6. Gate impact

- G1 Pass: protocol unchanged.
- G2 Blocked: formal source-database exports still incomplete; MR-01 pending.
- G3 Partial: seven full texts retrieved from the 13 candidates; not complete coverage.
- G4 Partial: overlap checks remain limited to the known DOI/title set.
- G5 Partial: no final eligibility decisions/reasons.
- G6 Partial: full texts now available for seven candidates; six others remain unresolved/metadata only.
- G7 Partial: preliminary appraisal notes added for seven candidates; standardized appraisal and final corpus remain pending.
- G8 Partial: four legal papers extracted; primary-law verification and amendment mapping still required.
- G9 Partial: no COD-AB changes.
- G10 Partial: evidence now includes detailed C/D/L/N material; all A–N remain open.
- G11 Partial: bounded synthesis recorded; not manuscript-ready.
- G12 Blocked: no defensible PRISMA accounting.
- G13 Blocked: MR-17 pending; no participant activity.
- G14 Partial: manuscript/reference audit not final.

**Next action:** continue full-text retrieval for the remaining candidates, then reconcile publication families and screen against the frozen protocol criteria once MR-01 is approved.


## 7. Journal identity and indexing verification addendum

### Sana'a University Journal of Human Sciences (ISSN 2958-8677)
- ISSN Portal confirms the journal's online ISSN and title identity, and the ISSN record lists Crossref and OpenAlex among its indexing/discovery services: https://portal.issn.org/resource/ISSN/2958-8677.
- This is **journal-level indexing metadata**. It does not prove that every article has complete Crossref/OpenAlex metadata or that a given article has citations. The publisher's article pages show DOI records, but some issue/article pages report zero Crossref/OpenAlex citations at the time of page capture.
- An OpenJR journal profile states “Not listed in DOAJ”; this is a secondary aggregator, not DOAJ itself. Direct official DOAJ journal-record URLs for ISSN 2958-8677 were not accessible through the current retrieval interface. Therefore the DOAJ status is **unverified**, not “not indexed”.
- The journal's publisher page describes it as refereed, monthly and Arabic/English. These are publisher statements, not independent evidence of review quality.

### Sana'a University Journal of Applied Sciences and Technology (ISSN 2958-9568)
- ISSN Portal confirms the online serial identity and Yemen publisher: https://portal.issn.org/resource/ISSN/2958-9568.
- The publisher describes the journal as peer-reviewed and open access; its author information page states that the journal has author charges (30,000 YER local; $100 international, with a stated waiver through 31 December 2026). These are publisher claims and fee disclosures, not an independent quality rating.
- The PDF for R36-005 confirms the DOI as **10.59628/jast.v4i7.2763**, authors **Riam Abdulbaset Al-Hakimi and Nagi Ali Al-Shaibany**, issue 4(7), pages 2306–2317, publication 28 July 2026, and CC BY 4.0 license.
- The official ISSN record confirms journal identity, but this round did not verify its DOAJ listing. No DOAJ inclusion is claimed.

### Crossref and Semantic Scholar boundary
- Search-engine results confirm publisher DOI pages and structured citation metadata for several JHS articles, including author/title/issue/DOI records. This is useful metadata evidence but is not a complete Crossref REST export.
- The JHS issue page exposes per-article “0 citations Crossref / 0 OpenAlex / 0 Europe PMC” counts for some articles at the capture date. These counts must not be interpreted as evidence that the articles are unregistered or invalid; they are citation counts, not DOI registration status.
- Direct Semantic Scholar search pages and the direct Crossref/OpenAlex APIs were not accessible in this session. Their absence from results is not evidence of non-indexing. Item-level checks remain open.
- DOAJ's own guidance says journal inclusion should be verified directly in its directory rather than inferred from publisher logos or claims: https://blog.doaj.org/2014/08/28/some-journals-say-they-are-in-doaj-when-they-are-not/.

**Indexing conclusion:** serial identities and DOI metadata are now better documented, but no journal is declared DOAJ-indexed or excluded from DOAJ on the basis of secondary sources. Formal item-level OpenAlex/Crossref/Semantic Scholar/DOAJ checks remain open.
