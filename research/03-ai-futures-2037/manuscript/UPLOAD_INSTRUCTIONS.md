# Manual Upload Instructions

**Project:** AIF-2037-001 · **Version:** v3.1  
**Target directory:** research/03-ai-futures-2037/

This guide is a path map for manually adding the prepared project artifacts to GitHub. It does not create, attach, or verify any local files. Upload only the genuine files from the author's working copy; do not create placeholder PDFs or image files.

## 1. Upload map

Use GitHub's web interface: open the target directory, choose **Add file → Upload files**, drag the real files into the browser, review the destination paths, and commit the upload to main (or an appropriately reviewed branch if repository policy requires it).

| Local file(s) | Destination in repository |
|---|---|
| AIF_2037_TMLR.pdf | research/03-ai-futures-2037/manuscript/AIF_2037_TMLR.pdf |
| AIF_2037_TMLR.tex | research/03-ai-futures-2037/manuscript/AIF_2037_TMLR.tex |
| MANUSCRIPT_FINAL_COMPLETE.md | research/03-ai-futures-2037/manuscript/MANUSCRIPT_FINAL_COMPLETE.md |
| AIF_2037_REFERENCES.bib | research/03-ai-futures-2037/references/AIF_2037_REFERENCES.bib |
| F1.png … F6.png | research/03-ai-futures-2037/figures/F1.png … F6.png |
| F1.svg … F6.svg | research/03-ai-futures-2037/figures/F1.svg … F6.svg |

## 2. Suggested upload order

1. Upload the manuscript source and its bibliography (TeX, BibTeX, and unified Markdown).
2. Upload all twelve figure files (six PNG and six SVG), preserving the F1–F6 names.
3. Upload the compiled PDF after checking that it corresponds to the exact source and bibliography versions uploaded.
4. Review the commit diff and confirm that every binary opens and every relative reference resolves.

If GitHub's web uploader does not preserve the intended subdirectories in one batch, upload each destination folder separately. Keep the filenames exact; do not upload unrelated drafts, temporary build products, or duplicate versions.

## 3. TMLR scope inquiry — hold before anonymization

**Wait for a reply from tmlr-editors@jmlr.org before preparing the final anonymized TMLR submission package.** The scope inquiry is not a manuscript submission, and no acceptance or editorial decision is implied.

The project record states that TMLR submissions reopen on **January 4, 2027**. After the editorial scope response and confirmation of the applicable submission requirements, prepare the anonymized submission copy and configure the correct tmlr.sty version. Do not assume that the current working manuscript is already compliant with the final anonymization or style requirements.

## 4. Integrity checklist

- [ ] Each uploaded file is an authentic local artifact, not a generated placeholder.
- [ ] The PDF was built from the uploaded TeX source and bibliography.
- [ ] Figure names F1–F6 match all manuscript references.
- [ ] No author-identifying information remains in the anonymized submission copy when that copy is prepared.
- [ ] The correct tmlr.sty and submission instructions have been confirmed after the scope reply.
- [ ] The repository README's artifact-status table is updated only after successful upload and verification.

For the evidence protocol, discrepancy log, and build commands, see [REPRODUCIBILITY.md](../REPRODUCIBILITY.md). For the project's overall status and artifact inventory, see the [project README](../README.md).
