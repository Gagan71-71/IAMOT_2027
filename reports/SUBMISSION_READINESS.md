# IAMOT 2027 Submission Readiness Assessment

**Paper:** TRACE-HR 2026 — Targeted Human Review of Automated Property Assessments  
**Author:** Gagan Athresh Kalavathi Nanjunda Jetty  
**Conference:** IAMOT 2027 (36th International Association for Management of Technology)  
**Deadline:** 31 December 2026  
**Date of assessment:** 21 December 2026 (updated)  
**Repository:** https://github.com/Gagan71-71/IAMOT_2027  
**Branch:** `corrections/scientific-consistency-2026-12-20`

---

## Deliverable Status

| # | Deliverable | File | Status |
|---|------------|------|--------|
| 1 | Anonymised LNCS .tex | `lncs/TRACE_HR_2026_LNCS_BLIND.tex` | GREEN |
| 2 | Author-identified LNCS .tex | `lncs/TRACE_HR_2026_LNCS_AUTHOR.tex` | GREEN |
| 3 | Compiled blind PDF | `lncs/TRACE_HR_2026_LNCS_BLIND.pdf` | GREEN (21 pp, 0 errors) |
| 4 | Compiled author PDF | `lncs/TRACE_HR_2026_LNCS_AUTHOR.pdf` | GREEN (21 pp, 0 errors) |
| 5 | Corrected manuscript (.docx) | `manuscript/TRACE_HR_2026_MANUSCRIPT_CORRECTED.docx` | GREEN |
| 6 | Original full manuscript (.docx) | `manuscript/TRACE_HR_2026_MANUSCRIPT_FULL.docx` | GREEN |
| 7 | Blinded manuscript (.pdf) | `manuscript/TRACE_HR_2026_MANUSCRIPT_BLINDED.pdf` | GREEN |
| 8 | Figure 1 — Precision plot | `figures/figure_1_precision.pdf` | GREEN |
| 9 | Figure 2 — Bootstrap CIs | `figures/figure_2_bootstrap_ci.pdf` | GREEN |
| 10 | Figure 3 — Heatmap | `figures/figure_3_heatmap.pdf` | GREEN |
| 11 | Pipeline Stage A | `pipeline/stage_a_queues.py` | GREEN |
| 12 | Pipeline Stage B | `pipeline/stage_b_outcomes.py` | GREEN |
| 13 | Pipeline Stage C | `pipeline/stage_c_figures.py` | GREEN |
| 14 | Figure generation | `pipeline/generate_figures.py` | GREEN |
| 15 | Pipeline results | `pipeline/stage_b_results.csv` | GREEN |
| 16 | Diagnostics | `pipeline/stage_c_diagnostics.txt` | GREEN |
| 17 | Pipeline README | `pipeline/README.md` | GREEN |
| 18 | Reconciliation report | `reports/RECONCILIATION_REPORT.md` | GREEN |
| 19 | Integrity report | `reports/SCIENTIFIC_INTEGRITY_REPORT.md` | GREEN |
| 20 | SHA-256 checksums | `SHA256SUMS.txt` | GREEN |
| 21 | Reference audit | `review/reference_audit.md` | GREEN |
| 22 | Manuscript corrections log | `manuscript/MANUSCRIPT_CORRECTIONS.md` | GREEN |

## Format Compliance

| Requirement | Status | Notes |
|------------|--------|-------|
| Springer LNCS format (`llncs` class) | GREEN | `\documentclass[runningheads]{llncs}` |
| Author block (identified version) | GREEN | Full name, affiliation, email |
| Double-blind (anonymised version) | GREEN | All identifying info removed; grep-verified |
| Section hierarchy | GREEN | `\section` / `\subsection` properly nested |
| Figures as PDF | GREEN | All 3 figures as vector PDF |
| Figure environments with captions/labels | GREEN | Proxy limitation disclosed in all 6 captions |
| Required packages | GREEN | longtable, booktabs, graphicx, array, calc |
| Declarations section | GREEN | Data, code, ethics, funding, competing interests, AI-use, author contribution |
| Word count | GREEN | ~6,431 words (within IAMOT's 6,000–8,000 range) |
| LaTeX compilation | GREEN | Both versions compile to 21-page PDF, 0 errors |

## Scientific Rigour

| Check | Status | Notes |
|-------|--------|-------|
| Pre-registration integrity | GREEN | Temporal separation maintained |
| Data provenance | GREEN | All from Cook County open data |
| Verdict-cell agreement | GREEN (23/24 cells) | 95.8% strategy-budget cell match |
| Hypothesis-level agreement | AMBER (2/4 hypotheses) | H1, H3 match; H2 and RQ4 differ due to proxy |
| Proxy limitation disclosed | GREEN | Mailed vs model values documented in text, Limitations section, and all figure captions |
| No fabricated data | GREEN | All outputs from pipeline execution |
| No overstated claims | GREEN | Manuscript does not claim full reproduction |
| AI-use disclosed | GREEN | Accurate statement in declarations |
| Conflicts disclosed | GREEN | No conflicts declared |
| Placeholder citation | GREEN | Removed; inline reference to 2019–2020 demonstration |
| Identity handling | GREEN | BLIND version grep-verified clean |

## IAMOT 2027 Format — Author Action Required

The IAMOT 2027 registration page (iamot2027.com/registration) specifies 6,000–8,000 words and links an "IAMOT2027 Full Paper Template & Instructions.docx" Word template. **No LNCS requirement is stated.** The current LNCS manuscript is within word limits. The author should download the Word template, verify format requirements, and convert if necessary.

## Items Requiring Author Action

| # | Item | Priority |
|---|------|----------|
| 1 | **Verify IAMOT 2027 format** — download Word template from iamot2027.com/registration; convert from LNCS if required | HIGH |
| 2 | **Review corrections branch** — `corrections/scientific-consistency-2026-12-20` | HIGH |
| 3 | **Merge to main** when satisfied | HIGH |
| 4 | **Submit BLIND PDF** via EasyChair before 31 December 2026 | HIGH |
| 5 | **Conference registration** when acceptance notification received | MEDIUM |

## Overall Assessment

### GREEN — Submission-ready, pending author format verification and portal submission

The manuscript is complete with all corrections applied:
- Full LNCS-formatted LaTeX source (author-identified and double-blind versions), both compiled to 21-page PDFs
- All three publication-quality figures with proxy limitation disclosed in captions
- Complete reproduction pipeline with documentation
- Transparent disclosure of proxy limitation throughout
- Correctly distinguished verdict-cell agreement (23/24) from hypothesis-level agreement (2/4)
- All required declarations filled and verified
- SHA-256 integrity verification current
- No identity leaks in BLIND version
- No placeholder citations remaining

The primary remaining steps are author-side: verifying IAMOT 2027 format requirements (Word template vs LNCS), and submitting through EasyChair.

---

**Branch:** `corrections/scientific-consistency-2026-12-20`  
**HEAD commit:** `3e1b60b` — fix: final closeout — placeholder citation, identity audit, checksums
