# IAMOT 2027 submission package — TRACE-HR 2026

**Paper:** Targeted Human Review of Automated Property Assessments: A Pre-Registered Test of Review-Allocation Strategies for Cook County's 2026 Residential Model
**Conference:** 36th IAMOT, University of Miami, 17–22 April 2027
**Full-paper deadline:** 31 December 2026 (23:59 Eastern Time), via EasyChair. The "15 November" date printed in the Word template is outdated.
**Status:** working version, **not yet page-limit compliant** (18 pages vs 12-page maximum). See "Open blocker" below.

## Files

| File | Purpose |
|---|---|
| `IAMOT2027_AUTHOR_MANUSCRIPT.docx` / `.pdf` | Author version (name, affiliation, e-mail, code link, author contributions). Not for the review system. |
| `IAMOT2027_BLIND_MANUSCRIPT.docx` / `.pdf` | Double-blind review version. This is the file to upload for review. |
| `FINAL_SUBMISSION_AUDIT.md` | Every check run, with PASS / FAIL / BLOCKED / NOT RUN status. |
| `SHA256SUMS` | Checksums of the four manuscript files, the audit and this README (verify with `sha256sum -c SHA256SUMS`). |

Both Word files are editable and built on the official IAMOT 2027 template (`../../conference_materials/IAMOT2027_Full_Paper_Template.docx`): A4, template margins, template paragraph styles (`papertitle`, `author`, `address`, `abstract`, `keywords`, `heading1`, `heading2`, `p1a`, `tablecaption`, `figurecaption`, `referenceitem`). The PDFs were exported from the Word files with LibreOffice 24.2 (Times New Roman is rendered with the metric-compatible Liberation Serif), so page breaks in Microsoft Word may differ slightly.

The two versions differ only in the author block, the code link and the author-contributions sentence.

## Measured figures

| Item | Value |
|---|---|
| Pages (author / blind PDF) | 18 / 18 (limit 12) |
| Abstract | 236 words (template: 150–250) |
| Keywords | 5 (template: 3–5) |
| Main text incl. captions and declarations, excluding references and table cells | 6,031 words |
| Table cells / references | 262 / 397 words |
| Figures | 3, embedded at 370–425 dpi, captions below |
| Tables | 3, captions above |

## Open blocker: the 12-page limit

The template's text area is 12.2 × 19.3 cm at 10 pt, so the same content that took 21 pages in the earlier LNCS layout takes 18 here. Meeting 12 pages needs about a one-third reduction (roughly 1,900–2,200 words plus tighter tables). That is a substantive editing decision about which scientific material to compress, and it was not made without the author. Nothing was cut from this version except the items listed in the audit (abstract shortened, keywords reduced to five). A cut plan is in `../../reports/IAMOT_TEMPLATE_COMPLIANCE_AND_DOCX_COMPARISON.md`.

Further points for the author:

- **Abstract limits conflict.** The template says 150–250 words; the website and CFP say 250–500 for the abstract submission. This version uses a 236-word abstract; the original 282-word abstract is kept in `../../manuscript/source/abstract_source_lncs_282w.txt`.
- **Word count vs pages.** The website says 6,000–8,000 words, the CFP says "up to 12 pages (approx. 6,000 words)". At this template's density 12 pages hold roughly 4,000–4,500 words once figures, tables and references are included.
- **Title differs between Word and LaTeX sources.** The original Word manuscripts are titled "Who Gets a Second Look? A Pre-Registered 2026 Test of Targeted Human Review for Algorithmic Property Assessment". The LaTeX/LNCS manuscripts (used here, and cited in the pipeline README) use the longer "Targeted Human Review of Automated Property Assessments…" title shown above. Choose one before submission and keep the EasyChair title identical.
- **Track.** The original Word manuscript suggested Track 1 (Artificial Intelligence, Digital Transformation & Responsible Innovation: Algorithmic Governance), alternative Track 4 (Socio-Technical Transitions: Responsible, Ethical and Trustworthy Technology Adoption). It is an EasyChair form field, not part of the new Word files.
- **AI use** is disclosed in the Acknowledgments paragraph, as the template requires for use beyond language editing.
- **Disclosure of Interests** is present. The funding statement sits in Acknowledgments.
- **Scientific caveats preserved:** mailed-value proxy captions on all three figures, the Limitations section, and the model-to-sale-gap caveat.

## Rebuilding

```
python3 manuscript/source/build_iamot_docx.py \
  --template conference_materials/IAMOT2027_Full_Paper_Template.docx \
  --body manuscript/source/iamot_body.tex --back manuscript/source/iamot_back.tex \
  --abstract manuscript/source/abstract_iamot_150-250w.txt \
  --figdir figures --outdir submission/IAMOT_2027_FINAL
```
Needs `pandoc` and `python-docx`. PDFs: `soffice --headless --convert-to pdf <file>.docx`.

## Author actions still required

1. Decide the cuts needed for 12 pages (or confirm with iamot@miami.edu whether the limit applies to this template at this density).
2. Open the DOCX files in Word, check pagination and fonts.
3. Submit the blind version through EasyChair before 31 December 2026 and register an author by 14 February 2027. These steps were not performed.
