> **Superseded (2026-12-27):** page-count and title statements below describe earlier 18-page states. Current status: see `submission/IAMOT_2027_FINAL/FINAL_SUBMISSION_AUDIT.md` (12 pages, canonical title).

# IAMOT 2027 template compliance and DOCX comparison

Date: 26 December 2026. Sources: `conference_materials/IAMOT2027_Full_Paper_Template.docx` and `conference_materials/IAMOT2027_CFP.pdf` (both supplied by the author).

## 1. Which manuscript is authoritative

Three Word versions exist. A paragraph, table, style, comment, tracked-change, footnote and metadata comparison gave:

| Version | SHA-256 (first 12) | Difference from the others |
|---|---|---|
| `FULL.docx` as first uploaded (committed in git at `57beb8e`) | `dfcab95ac645` | Says 7,873 held-out sales in two places; "(Table 3)" cross-reference missing |
| `FULL.docx` working-tree copy (uncommitted until this closeout) | `fd2fbb2af47c` | 7,872 in both places; "(Table 3)" appended to "…as follows" in §5.5 |
| `CORRECTED.docx` | `deee8d7dc2bb` | 7,872 in both places; "(Table 3)" placed after "same picture" in §5.5 |

- Tables (3), embedded images (3, byte-identical), footnotes and document properties (title, dates; no author) are identical across the three; none has header or footer parts. None has comments or tracked changes. `styles.xml` and `settings.xml` differ only between the first upload and the other two (re-serialisation).
- **Correction to an earlier statement:** the earlier claim that all DOCX files had identical extracted text was wrong. The first upload differs from the other two by the 7,873 → 7,872 correction and the cross-reference.
- The two corrected files differ only in where "(Table 3)" is placed. No unique scientific content exists in the modified `FULL.docx`; nothing was lost.
- **Decision:** `CORRECTED.docx` is the authoritative Word source (its cross-reference placement matches the LaTeX author manuscript, which reads "Mailed values show the same picture (Table 3)"). All three files are preserved: the first upload remains in git history, the other two are committed.
- The IAMOT manuscripts were built from the LaTeX author manuscript (`lncs/TRACE_HR_2026_LNCS_AUTHOR.tex`) because it is the most recently corrected text. A numeric-token comparison of the final author DOCX against `CORRECTED.docx` shows no body-number differences; the only differences are section numbers, list numbers, figure-caption numbers, and "41%" (kept in the new abstract, absent from this comparison only because the abstract is reworded).

**Title discrepancy (author decision):** the Word manuscripts are titled "[superseded earlier title; canonical title is in submission/IAMOT_2027_FINAL/README_SUBMISSION.md]"; the LaTeX manuscripts, the pipeline README and the new IAMOT files use "Targeted Human Review of Automated Property Assessments: A Pre-Registered Test of Review-Allocation Strategies for Cook County's 2026 Residential Model". The LaTeX title was kept; the choice is the author's. The Word manuscripts also carry a suggested track (Track 1, alternative Track 4), which is an EasyChair field.

## 2. Template requirements and status

| Requirement | Status | Evidence |
|---|---|---|
| A4, template margins and styles | PASS | Page 21.0 × 29.7 cm, margins 4.4 / 5.2 cm read back from the output DOCX; template styles used throughout |
| Maximum 12 pages incl. abstract, figures, tables, references | **FAIL** | 18 pages (both PDFs, LibreOffice render). Not cut without author judgement; see §4 |
| Abstract 150–250 words | PASS | 236 words (working abstract); original 282-word abstract retained |
| 3–5 keywords | PASS | 5 (algorithmic governance, human-in-the-loop review, automated valuation, property assessment, vertical equity). "Pre-registration" and "review allocation" dropped from the earlier seven |
| Title centred 14 pt bold | PASS | `papertitle` style |
| Heading levels, only two numbered | PASS | `heading1` / `heading2` with the template's automatic numbering; no deeper levels used. Run-in bold labels are used for paragraph labels |
| Table captions above, figure captions below | PASS | Inspected on rendered pages |
| Raster figures ≥ 300 dpi, legible in grayscale | PASS | 370–425 dpi at the inserted size; figures were already grayscale-readable |
| Prefer vector figures for line art | PARTIAL | PNG versions inserted (Word cannot embed the source PDFs). Vector PDFs remain in `figures/` |
| Consistent citation style | PASS | Author–year (template: "also acceptable"), 14 references with DOIs where available, plus a data-and-software-sources note |
| Acknowledgments, Disclosure of Interests | PASS | Both present before References |
| Generative AI not an author; use beyond language editing disclosed | PASS | Claude (Anthropic) disclosed in Acknowledgments for code drafting, pipeline development, statistical verification, formatting and copy-editing |
| Double-blind: no names, affiliations, acknowledgments identifying the author, identifying metadata | PASS | Text, XML parts, core properties and PDF metadata searched; template's own creator metadata ("Heba Kaoud") removed from both outputs |
| Submission date | Updated | 31 December 2026 used everywhere; the template's "15 November" is outdated |

## 3. Conflicts in the conference materials (not resolved by us)

1. Abstract length: template 150–250 words vs website/CFP 250–500 words (abstract submission).
2. Paper length: website 6,000–8,000 words vs CFP "up to 12 pages (approx. 6,000 words)" vs template maximum of 12 pages. At this template's text area (12.2 × 19.3 cm, 10 pt) 12 pages hold roughly 4,000–4,500 words with figures, tables and references.
3. CFP lists "Final Paper & Copyright Transfer" as 21 February 2027, after the author registration deadline of 14 February 2027. Both are later than the 31 December 2026 submission deadline and are not affected.

## 4. Why the manuscript is still 18 pages and how to reach 12

The content equals the previously reviewed 21-page LNCS manuscript, re-set in the template. To reach 12 pages, about 6 pages (≈ 33%) must go. Candidate reductions that do not touch results, hypotheses, methods needed to reproduce them, or limitations:

| Section | Candidate | Saves (approx.) |
|---|---|---|
| 2 Background (2.1–2.4) | Merge into one subsection of ~350 words | 1.0 page |
| 1 Introduction | Drop the restated design bullet lists (RQs and hypotheses are repeated in §4–5) | 0.7 page |
| 4.3–4.5 Methods | Fold the outcome/statistics lists into prose; move §4.5 Reproducibility to one paragraph | 1.0 page |
| 5.3–5.4 | Shorten the explanations of the value benchmark; keep Table 2 and the figures | 1.0 page |
| 6 Discussion (6.3–6.5) | Merge into one subsection | 1.2 pages |
| Figures | Combine Figs 1–2 into one two-panel figure | 0.7 page |
| Table 1 | Shorten the score column text | 0.3 page |

These are proposals for author review, not applied changes. Anything scientific that moves should keep: the 23/24 vs 2/4 distinction (reported in the project reports, not in the paper), the H1/H2/H3/RQ4 outcomes, the mailed-value proxy captions, the Limitations section and the model-to-sale-gap caveat.

## 5. Conversion method and fidelity

`manuscript/source/build_iamot_docx.py` parses the LaTeX body with pandoc and writes template-styled paragraphs with python-docx. Known conversion choices: "Figure N" in text became "Fig. N" (template style); bullet and numbered lists are literal paragraphs with hanging indents; the one inline `\pm` was converted to "±"; three `longtable`s became Word tables with the template's rule style; PNG figures replace PDF figures; headings were set in sentence case; references are an unnumbered alphabetical author–year list.
