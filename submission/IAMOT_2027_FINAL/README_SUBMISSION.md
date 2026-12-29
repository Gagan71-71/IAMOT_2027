# IAMOT 2027 submission package — TRACE-HR 2026

**Title (exact, for EasyChair):** Targeted Human Review of Automated Property Assessments: A Pre-Registered Test of Review-Allocation Strategies for Cook County's 2026 Residential Model
**Conference:** 36th IAMOT, University of Miami, 17–22 April 2027
**Full-paper deadline:** 31 December 2026 (23:59 Eastern Time), via EasyChair. The "15 November" date printed in the Word template is outdated.
**Status:** both manuscripts are 12 pages (limit 12): both PDFs checked programmatically; both DOCX files confirmed by the author in Microsoft Word for Mac. Author-facing code repository: https://github.com/Gagan71-71/IAMOT_2027 (set to private; not linked or named in the blind version).

## Files

| File | Purpose |
|---|---|
| `IAMOT2027_BLIND_MANUSCRIPT.docx` / `.pdf` | Double-blind review version. This is the file to upload for review. |
| `IAMOT2027_AUTHOR_MANUSCRIPT.docx` / `.pdf` | Author version (name, affiliation, e-mail, code link, author contributions). Not for the review system. |
| `FINAL_SUBMISSION_AUDIT.md` | Every check run, with PASS / FAIL / NOT VERIFIED / NOT APPLICABLE status. |
| `SHA256SUMS` | Checksums of the four manuscripts, the audit and this README (`sha256sum -c SHA256SUMS`). |

Both Word files are built on the official template (`../../conference_materials/IAMOT2027_Full_Paper_Template.docx`): A4, template margins, template styles. PDFs were exported with LibreOffice 24.2 (Times New Roman rendered as Liberation Serif), so line and page breaks in Word may differ slightly. The author confirmed 12 pages for both DOCX files in Word.

The two versions differ only in the author block, the code link and the author-contributions sentence.

## Measured figures

| Item | Value |
|---|---|
| Pages (author / blind PDF) | 12 / 12 (limit 12) |
| Abstract | 236 words (template: 150–250) |
| Keywords | 5 (template: 3–5) |
| Body text incl. headings, captions, declarations, abstract, excl. references and table cells | about 4,041 words (blind) |
| Table cells / references | 205 / 397 words |
| Figures / tables | 3 / 2 (captions below / above) |

## Content changes made to reach 12 pages

The 18-page version was compressed by editing, not by changing fonts, margins or spacing. Material moved out of the paper (still in the repository reports): Table 3 (its numbers are now in Section 5.3 prose), several exploratory sub-details (value-tier-proportional allocation, queue-composition and township detail, one decile detail), the contributions paragraph in the Introduction and a generalisation sentence in the Discussion. The Figure 3 caption was corrected to match the plotted content (precision by strategy and budget, countywide design). All 14 references remain cited; all limitations and disclosures were kept. In the closeout, the blind version's bracketed anonymisation phrases were replaced with plain wording, two stale in-text figure pointers were removed, and the figures were re-drawn at print size from the same data.

## Conflicts in conference instructions (unresolved)

- **Length:** the website states 6,000–8,000 words; the template and CFP state at most 12 pages. This package follows 12 pages and is not padded. The author chose to follow the official Word template; the organisers have not been contacted and have not formally resolved the conflict.
- **Abstract:** the template says 150–250 words; the website/CFP say 250–500 for the abstract submission. This package uses the 236-word abstract.
- **Track** is an EasyChair form field: suggested Track 1 (Algorithmic Governance), alternative Track 4.

## Rebuilding

```
python3 manuscript/source/build_iamot_docx.py \
  --template conference_materials/IAMOT2027_Full_Paper_Template.docx \
  --body manuscript/source/iamot_body.tex --back manuscript/source/iamot_back.tex \
  --abstract manuscript/source/abstract_iamot_150-250w.txt \
  --figdir figures --outdir submission/IAMOT_2027_FINAL
```
Needs `pandoc` and `python-docx`. PDFs: `soffice --headless --convert-to pdf <file>.docx`.

## Author actions still required (not done here)

1. Submit the blind version through EasyChair by 31 December 2026 and complete registration. Nothing was submitted or paid.
