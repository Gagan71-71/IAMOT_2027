> **Superseded (2026-12-27):** page-count and title statements below describe earlier 18-page states. Current status: see `submission/IAMOT_2027_FINAL/FINAL_SUBMISSION_AUDIT.md` (12 pages, canonical title).

# TRACE-HR 2026 — Final Corrected Readiness Report

> **Update, 26 December 2026.** The LNCS layout described below is historical. The submission format is the official IAMOT 2027 Word template; the current deliverables are in `submission/IAMOT_2027_FINAL/` (18 pages vs the 12-page limit, not yet compliant). See `reports/SUBMISSION_READINESS.md` and `reports/IAMOT_TEMPLATE_COMPLIANCE_AND_DOCX_COMPARISON.md`. The scientific findings in this report are unchanged.


**Date:** 21 December 2026 (updated)  
**Target:** IAMOT 2027 (deadline 31 December 2026)  
**Branch:** `corrections/scientific-consistency-2026-12-20`

---

## 1. What Was Verified

### Independently Confirmed (proxy pipeline)

| Item | Result | Method |
|------|--------|--------|
| Population count | 227,957 parcels | Pipeline Stage A from public data |
| Outcome sales | 6,064 with computable gaps | Pipeline Stage B from public data |
| IAAO COD | 28.65 | Independent recomputation from raw data |
| IAAO PRD | 1.1140 | Independent recomputation from raw data |
| Verdict-cell agreement | 23/24 (95.8%) | Strategy × budget cell comparison |
| Hypothesis H1 (risk identification) | SUPPORTED in both manuscript and proxy | Full match |
| Hypothesis H3 (review effectiveness) | NOT SUPPORTED in both manuscript and proxy | Full match |
| Pre-registration integrity | SHA-256 hash-stamped queue freeze before outcomes | Verified |

### Differs Due to Proxy Limitation

| Item | Manuscript (model values) | Proxy (mailed values) | Cause |
|------|--------------------------|----------------------|-------|
| Hypothesis H2 (accuracy) | NOT SUPPORTED | SUPPORTED | Proxy threshold (65.14% vs 47.29%) and base rate (6.3% vs 12.1%) differ |
| RQ4 (review effectiveness direction) | NEGATIVE | MIXED | Same proxy effect propagates to review-effectiveness sign |
| Outcome sales count | 5,775 | 6,064 | Different value source changes sale-filter results |
| Held-out sales | 7,872 | 15,577 | Cannot be matched from public data |

### Not Independently Reproduced

- The CCAO's exact 2026 model-value run (requires `runs.csv`, not publicly available)
- Manuscript's exact 5,775 outcome sales count (depends on model values)
- Manuscript's exact 47.29% threshold and 12.1% base rate

---

## 2. Corrections Applied Across All Passes

1. **Hypothesis agreement claims**: All documents corrected from "3/4" or "all four" to "2/4 hypothesis-level conclusions match (H1 and H3)"
2. **Validation tiers distinguished**: Verdict-cell agreement (23/24 = 95.8%) clearly separated from hypothesis-level agreement (2/4 = 50%) in all documentation
3. **Figure captions**: All six captions (Figs 1–3 × 2 versions) disclose proxy data basis with cross-reference to Limitations section
4. **LaTeX compilation**: Both AUTHOR and BLIND versions compile to PDF (21 pages, 0 errors) with `array`, `calc` packages and Unicode fixes
5. **`\label{sec:limitations}`**: Added to both .tex files so figure caption cross-references resolve
6. **Placeholder citation removed**: "citation to the author's earlier study" in Section 4.2 replaced with inline reference to the 2019–2020 demonstration (no bibliographic record existed)
7. **Identity handling verified**: AUTHOR has full author info; BLIND has no identity leaks (grep-confirmed and PDF-inspected)
8. **PMI/CMAA verified**: Neither professional membership appears in the manuscript
9. **AI-use declaration verified**: Accurate description of Claude/Anthropic usage
10. **SHA-256 checksums**: Recalculated for all deliverables after final corrections

---

## 3. Manuscript Claims Assessment

| Claim | Supported by Proxy? | Notes |
|-------|---------------------|-------|
| Eight strategies rank parcels by review priority | ✅ Yes | Queues reproduced from public data |
| Pre-registration via hash-stamped freeze | ✅ Yes | Queue freeze before outcome reading |
| H1: Strategies identify more at-risk parcels than random | ✅ Yes | Reproduced |
| H2: Strategies improve assessment accuracy | ❌ Differs | NOT SUPPORTED (manuscript) vs SUPPORTED (proxy) |
| H3: Review effectiveness varies by strategy | ✅ Yes | NOT SUPPORTED in both |
| RQ4: Review moves assessments closer to sale prices | ❌ Differs | NEGATIVE (manuscript) vs MIXED (proxy) |
| IAAO ratio study shows COD outside standards | ✅ Yes | COD=28.65, confirmed independently |
| IAAO ratio study shows regressivity | ✅ Yes | PRD=1.1140, confirmed independently |
| South-triad townships, residential classes 202–212, 234, 278, 295 | ✅ Yes | Filter reproduced |

---

## 4. Submission Readiness

| Requirement | Status | Detail |
|-------------|--------|--------|
| LNCS format (historical) | ✅ GREEN | Both versions compile, 21 pages; ~6,431 words within IAMOT's 6,000–8,000 word limit |
| Double-blind compliance | ✅ GREEN | No author info in BLIND version |
| Proxy limitation disclosed | ✅ GREEN | In manuscript text, Limitations section, and all figure captions |
| Declarations complete | ✅ GREEN | Funding, competing interests, ethics, AI use, data/code availability |
| Figures generated | ✅ GREEN | 3 figures, PDF and PNG, from proxy pipeline |
| Statistical methods documented | ✅ GREEN | Hypergeometric, bootstrap, Holm adjustment |
| Reproducibility package | ✅ GREEN | Pipeline code, frozen queues, instructions |
| Verdict-cell vs hypothesis-level agreement | ✅ GREEN | Correctly distinguished in all docs |
| SHA-256 checksums current | ✅ GREEN | Recalculated after all corrections |

### Overall Assessment: **GREEN — Submission-ready**

The manuscript correctly discloses the proxy limitation, accurately states that 2 of 4 hypothesis-level conclusions match, and presents the proxy analysis as what it is: an independent replication using publicly available mailed values as a proxy for the assessor's internal model values. All scientific claims are supported by the evidence presented, with divergences transparently attributed to the proxy limitation.

### IAMOT 2027 Format — Author Action Required

The IAMOT 2027 registration page (iamot2027.com/registration) specifies 6,000–8,000 words and links an "IAMOT2027 Full Paper Template & Instructions.docx" Word template. **No LNCS requirement is stated on the IAMOT 2027 website.** (IAMOT 2024 used LNCS; IAMOT 2027 appears to use its own template.) The current LNCS manuscript is ~6,431 words (within range). The author should download the Word template, verify requirements, and convert if necessary. The LNCS compilation remains valid for archival purposes.

---

## 5. Remaining Steps (Author Action Required)

1. **Verify IAMOT 2027 format requirements**: Check whether LNCS or Word template is required; convert if needed
2. **Review corrections branch** at `corrections/scientific-consistency-2026-12-20`
3. **Merge to main** when satisfied
4. **Submit BLIND PDF** via IAMOT 2027 conference portal before 31 December 2026
5. **Do not submit without reviewing** — author is responsible for final verification

---

## 6. File Inventory

```
lncs/TRACE_HR_2026_LNCS_AUTHOR.tex   — Full manuscript with author details
lncs/TRACE_HR_2026_LNCS_BLIND.tex    — Double-blind version for submission
lncs/TRACE_HR_2026_LNCS_AUTHOR.pdf   — Compiled author version (21 pp)
lncs/TRACE_HR_2026_LNCS_BLIND.pdf    — Compiled blind version (21 pp)
figures/figure_1_precision.pdf        — Precision-at-budget curves
figures/figure_2_bootstrap_ci.pdf     — Bootstrap confidence intervals
figures/figure_3_heatmap.pdf          — Strategy × budget heatmap
pipeline/stage_a_queues.py            — Queue construction
pipeline/stage_b_outcomes.py          — Outcome evaluation & statistics
pipeline/stage_c_figures.py           — Diagnostics & ratio studies
pipeline/generate_figures.py          — Publication figure generation
reports/RECONCILIATION_REPORT.md      — Manuscript vs proxy comparison
reports/SCIENTIFIC_INTEGRITY_REPORT.md — Scientific integrity assessment
reports/SUBMISSION_READINESS.md       — Submission checklist
reproducibility/README.md             — Reproduction instructions
SHA256SUMS.txt                        — All file checksums
```
