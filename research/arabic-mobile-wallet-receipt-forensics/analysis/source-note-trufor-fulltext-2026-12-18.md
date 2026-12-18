# REC-015 Full-Text Audit — TruFor (18 December 2026)

**Citation:** Fabrizio Guillaro, Davide Cozzolino, Avneesh Sud, Nicholas Dufour, and Luisa Verdoliva, “TruFor: Leveraging All-Round Clues for Trustworthy Image Forgery Detection and Localization,” *Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)*, 2023, pp. 20606–20615, DOI 10.1109/CVPR52729.2023.01974.

- **Full PDF:** https://zenodo.org/records/8139135/files/Guillaro_TruFor_Leveraging_All-Round_Clues_for_Trustworthy_Image_Forgery_Detection_and_CVPR_2023_paper.pdf
- **Official project/code:** https://grip-unina.github.io/TruFor/
- **IEEE record:** https://ieeexplore.ieee.org/document/10205460/

## Method

TruFor combines RGB semantic features with Noiseprint++, a learned noise-sensitive fingerprint that models camera and editing-history traces. It produces a pixel-level anomaly/localization map, a whole-image integrity score, and a confidence/reliability map intended to suppress uncertain false-positive regions. Noiseprint++ is trained self-supervised on pristine images using 512 editing-history pipelines; the localization/anomaly stage is separately trained with pixel-level supervision.

## Data and evaluation

- Traditional manipulation test sets include CASIAv1+, Coverage, Columbia, NIST16, DSO-1, and VIPP; collectively the paper reports 1,530 fake and 1,412 real images across these classic datasets.
- Additional evaluation includes 2,000 sampled OpenForensics GAN-manipulated images and 512 GLIDE-generated CocoGlide images.
- The paper compares 13 prior methods and reports average localization F1 of 0.785 using the best per-image threshold and 0.696 using the fixed 0.5 threshold.
- Average image-level detection AUC is 0.857 and balanced accuracy is 0.781.

## WhatsApp/Facebook robustness

The paper explicitly tests three datasets uploaded and downloaded through Facebook (Fb) and WhatsApp (Wa): CASIAv1+, DSO-1, and CocoGlide. Table 4 reports fixed-threshold pixel-level F1:

| Dataset | Facebook | WhatsApp |
|---|---:|---:|
| CASIAv1+ | 0.716 | 0.713 |
| DSO-1 | 0.685 | 0.465 |
| CocoGlide | 0.460 | 0.461 |

This is direct evidence that messaging/social-platform laundering has dataset-dependent effects. The DSO-1 WhatsApp result drops notably relative to Facebook. It is not a wallet-receipt experiment, does not test Arabic text, and does not include Telegram. The reported values are fixed-threshold localization F1, not a universal probability of successful detection.

## Critical limitations and decision

- The authors explicitly state that TruFor cannot detect fully generated images.
- The localization/anomaly map and detection score are trained in separate phases and require full pixel-level supervision.
- The robustness experiment is on generic image-forgery datasets, not Arabic mobile-wallet screenshots.
- No receipt OCR, Arabic script, wallet UI, or provider-side transaction verification is evaluated.

**Decision:** Include — Component evidence for generic image-forgery detection/localization and messaging-platform recompression robustness. It supports a discussion of WhatsApp laundering but cannot validate the target Arabic wallet domain.
