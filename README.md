# TRACE-HR 2026 — IAMOT 2027 submission repository

**Paper:** Targeted Human Review of Automated Property Assessments: A Pre-Registered Test of Review-Allocation Strategies for Cook County's 2026 Residential Model
**Conference:** 36th IAMOT, University of Miami, 17-22 April 2027
**Full-paper deadline:** 31 December 2026 (EasyChair). The "15 November" in the Word template is outdated.
**Required format:** official IAMOT 2027 Word template, A4, **maximum 12 pages**, double-blind review.
**Working branch:** `corrections/scientific-consistency-2026-12-20`

## Status (26 December 2026)

- Author and blind manuscripts exist as editable DOCX plus PDF in the official template: `submission/IAMOT_2027_FINAL/`.
- **They run 18 pages, not 12.** The limit is not met; reaching it needs author decisions on cuts (plan in `reports/IAMOT_TEMPLATE_COMPLIANCE_AND_DOCX_COMPARISON.md`).
- The paper has not been submitted through EasyChair and no fees have been paid.

## Where things are

| Folder | Contents | Status |
|---|---|---|
| `submission/IAMOT_2027_FINAL/` | Final DOCX/PDF (author and blind), audit, checksums | **Current deliverables** |
| `conference_materials/` | Official template and CFP, unmodified | Reference |
| `manuscript/source/` | Body text, abstracts and the DOCX build script | Source of the Word files |
| `manuscript/` (top level) | Earlier Word manuscripts (`FULL`, `CORRECTED`), correction log | Historical |
| `lncs/` | LaTeX/LNCS author and blind manuscripts and 21-page PDFs | Historical, not for submission |
| `figures/` | Figures 1-3 (PDF and PNG) | Used by both formats |
| `pipeline/`, `reproducibility/` | Public-data proxy pipeline and frozen reproduction scripts | Research code |
| `reports/` | Readiness, reconciliation, integrity and template-compliance reports | Current |
| `review/` | Reference and proofreading audits | Historical |
| `SHA256SUMS.txt` | Checksums of repository files listed in it | Repo-wide |

No raw data, parcel extracts or credentials are in the repository; the study uses Cook County open data (see the manuscript's Data availability statement).

## Key results (unchanged by the format work)

- Verdict-cell agreement between the manuscript and the proxy pipeline: **23 of 24** strategy x budget cells (95.8%).
- Hypothesis-level agreement: **2 of 4** (H1 and H3 match; H2 and RQ4 differ). These are different metrics and must not be conflated.
- IAAO ratio study on the proxy data: COD 28.65, PRD 1.1140, both outside IAAO standards.

## Proxy limitation

The public pipeline uses **mailed values** as a stand-in for **model values**, because reproducing the CCAO model run needs `runs.csv`, which is not public. The pipeline is therefore not an exact replication of the model-value analysis in the paper. It shifts thresholds and base rates and changes two hypothesis-level conclusions. The paper discloses this in the figure captions and the Limitations section; see `reports/RECONCILIATION_REPORT.md`.

## Remaining author decisions and actions

1. Decide the cuts to reach 12 pages, or confirm the limit with iamot@miami.edu.
2. Resolve the title difference between the Word and LaTeX sources and the abstract-length conflict (template 150-250 vs website 250-500 words).
3. Check the DOCX files in Microsoft Word.
4. Upload the blind version through EasyChair before 31 December 2026; register an author by 14 February 2027.

See `SUBMISSION_CHECKLIST.md`.
