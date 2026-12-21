# IAMOT 2027 Submission Readiness Assessment

**Paper:** TRACE-HR 2026 — Targeted Human Review of Automated Property Assessments  
**Author:** Gagan Athresh Kalavathi Nanjunda Jetty  
**Conference:** IAMOT 2027 (36th International Association for Management of Technology)  
**Deadline:** 30 December 2026  
**Date of assessment:** 20 December 2026  
**Repository:** https://github.com/Gagan71-71/IAMOT_2027

---

## Deliverable Status

| # | Deliverable | File | Status |
|---|------------|------|--------|
| 1 | Anonymised LNCS .tex | `lncs/TRACE_HR_2026_LNCS_BLIND.tex` | GREEN |
| 2 | Author-identified LNCS .tex | `lncs/TRACE_HR_2026_LNCS_AUTHOR.tex` | GREEN |
| 3 | Corrected manuscript (.docx) | `manuscript/TRACE_HR_2026_MANUSCRIPT_CORRECTED.docx` | GREEN |
| 4 | Original full manuscript (.docx) | `manuscript/TRACE_HR_2026_MANUSCRIPT_FULL.docx` | GREEN |
| 5 | Blinded manuscript (.pdf) | `manuscript/TRACE_HR_2026_MANUSCRIPT_BLINDED.pdf` | GREEN |
| 6 | Figure 1 — Precision plot | `figures/figure_1_precision.pdf` | GREEN |
| 7 | Figure 2 — Bootstrap CIs | `figures/figure_2_bootstrap_ci.pdf` | GREEN |
| 8 | Figure 3 — Heatmap | `figures/figure_3_heatmap.pdf` | GREEN |
| 9 | Pipeline Stage A | `pipeline/stage_a_queues.py` | GREEN |
| 10 | Pipeline Stage B | `pipeline/stage_b_outcomes.py` | GREEN |
| 11 | Pipeline Stage C | `pipeline/stage_c_figures.py` | GREEN |
| 12 | Figure generation | `pipeline/generate_figures.py` | GREEN |
| 13 | Pipeline results | `pipeline/stage_b_results.csv` | GREEN |
| 14 | Diagnostics | `pipeline/stage_c_diagnostics.txt` | GREEN |
| 15 | Pipeline README | `pipeline/README.md` | GREEN |
| 16 | Reconciliation report | `reports/RECONCILIATION_REPORT.md` | GREEN |
| 17 | Integrity report | `reports/SCIENTIFIC_INTEGRITY_REPORT.md` | GREEN |
| 18 | SHA-256 checksums | `SHA256SUMS.txt` | GREEN |
| 19 | Reference audit | `review/reference_audit.md` | GREEN |
| 20 | Manuscript corrections log | `manuscript/MANUSCRIPT_CORRECTIONS.md` | GREEN |

## Format Compliance

| Requirement | Status | Notes |
|------------|--------|-------|
| Springer LNCS format (`llncs` class) | GREEN | `\documentclass[runningheads]{llncs}` |
| Author block (identified version) | GREEN | Full name, affiliation, email |
| Double-blind (anonymised version) | GREEN | All identifying info removed |
| Section hierarchy | GREEN | `\section` / `\subsection` properly nested |
| Figures as PDF | GREEN | All 3 figures as vector PDF |
| Figure environments with captions/labels | GREEN | `\begin{figure}...\caption...\label` |
| Required packages | GREEN | longtable, booktabs, graphicx, etc. |
| Declarations section | GREEN | Data, code, ethics, funding, competing interests, AI-use, author contribution |

## Scientific Rigour

| Check | Status | Notes |
|-------|--------|-------|
| Pre-registration integrity | GREEN | Temporal separation maintained |
| Data provenance | GREEN | All from Cook County open data |
| Verdict-cell agreement | GREEN (23/24 cells) | 95.8% strategy-budget cell match |
| Hypothesis-level agreement | AMBER (2/4 hypotheses) | H1, H3 match; H2 and RQ4 differ due to proxy |
| Proxy limitation disclosed | GREEN | Mailed vs model values documented |
| No fabricated data | GREEN | All outputs from pipeline execution |
| No overstated claims | GREEN | Manuscript does not claim full reproduction |
| AI-use disclosed | GREEN | Statement in declarations |
| Conflicts disclosed | GREEN | No conflicts declared |

## Items Requiring Author Action

| # | Item | Priority |
|---|------|----------|
| 1 | **Compile LNCS .tex to PDF** — requires LaTeX installation with `llncs.cls`. Author should compile both BLIND and AUTHOR versions | HIGH |
| 2 | **Review AI-use statement** — verify accuracy and completeness per IAMOT/Springer policy | HIGH |
| 3 | **Verify figure captions** — ensure captions in .tex match manuscript intent (Figure 2 and 3 captions were updated for pipeline figures) | MEDIUM |
| 4 | **Submit via IAMOT portal** — this assessment does not include portal submission | HIGH |
| 5 | **Check IAMOT 2027 page length limit** — LNCS proceedings typically allow 12–16 pages; verify against call for papers | MEDIUM |
| 6 | **Verify IAMOT 2027 deadline** — assumed 30 December 2026; confirm when CFP is published | HIGH |

## Overall Assessment

### AMBER — Near submission-ready, pending LaTeX compilation verification, figure caption corrections, and portal submission

The manuscript is complete with:
- Full LNCS-formatted LaTeX source (author-identified and double-blind versions)
- All three publication-quality figures
- Complete reproduction pipeline with documentation
- Transparent disclosure of proxy limitation
- All required declarations filled
- SHA-256 integrity verification
- Reconciliation and scientific integrity reports

The primary remaining steps are author-side: compiling the .tex to PDF, reviewing the AI-use
statement, and submitting through the IAMOT conference portal.

---

**Commits:**
- `e190b88` — Review materials
- `57beb8e` — Manuscript files and checklist
- `4ea84f8` — Pipeline, figures, corrected manuscript
- `d803796` — Initial LNCS conversion
- `43cb0c7` — Submission-ready manuscripts, reports, checksums
