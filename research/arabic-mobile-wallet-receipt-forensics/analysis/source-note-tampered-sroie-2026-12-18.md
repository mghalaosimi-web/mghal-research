# REC-023 Source Audit — Tampered-SROIE / RGB-Frequency Text Tampering (18 December 2026)

**Citation:** Yuxin Wang, Boqiang Zhang, Hongtao Xie, and Yongdong Zhang, “Tampered text detection via RGB and frequency relationship modeling,” *Chinese Journal of Network and Information Security*, vol. 8, no. 3, pp. 29–40, 2022, DOI 10.11959/j.issn.2096-109x.2022035.

- **Official project repository:** https://github.com/wangyuxin87/Tampered_sroie
- **Journal article DOI:** https://doi.org/10.11959/j.issn.2096-109x.2022035
- **Journal abstract page:** http://www.infocomm-journal.com/cjnis/CN/abstract/article_172502.shtml

## Dataset and method (publisher abstract and author repository)

- The authors introduce Tampered-SROIE for the Tampered Scene Text Detection (TSTD) task.
- Dataset size: 986 receipt images, split into 626 training images and 360 test images.
- The proposed model extracts RGB-domain and frequency-domain features with separate feature extractors, then uses a Global RGB-Frequency Relationship Module (GRM) to model authenticity relationships among text instances in the same image.
- The paper reports F-measure of 95.97% for real-world text and 96.80% for tampered text on Tampered-SROIE, and a 1.13% reduction in the reported detection-accuracy imbalance between the two classes.

## Evidence boundary

The figures above are reported in the publisher abstract and the authors' official repository; the full journal article was not inspected in this pass. Therefore, this record is marked abstract/repository-verified, not full-text charted.

Tampered-SROIE is a retail-receipt text-tampering benchmark derived from the SROIE receipt domain. It is not an Arabic mobile-wallet dataset. No Arabic-script evaluation, mobile-wallet interface, WhatsApp/Telegram recompression protocol, or transaction-provider verification is identified in the verified materials. The reported F-measures are dataset-specific author results and must not be presented as expected performance on Arabic wallet screenshots.

The official repository lists data mirrors but does not provide a clear open license statement in its README. Do not infer unrestricted reuse rights from the presence of download links.

**Decision:** Include — Close/component evidence for receipt text tampering. Full-text eligibility and quality appraisal remain separate from the verified abstract-level facts.
