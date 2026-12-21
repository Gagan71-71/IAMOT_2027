# TRACE-HR 2026 — IAMOT 2027 Submission Package

**Paper:** "Who Gets a Second Look? A Pre-Registered 2026 Test of Targeted Human Review for Algorithmic Property Assessment"

**Conference:** IAMOT 2027 (36th International Association for Management of Technology)  
**Venue:** University of Miami, April 17–22, 2027  
**Submission deadline:** 31 December 2026 (via EasyChair)  
**Branch:** `corrections/scientific-consistency-2026-12-20`

## Repository structure

```
├── lncs/
│   ├── TRACE_HR_2026_LNCS.tex                  # Base LaTeX source
│   ├── TRACE_HR_2026_LNCS_AUTHOR.tex           # Author-identified version
│   ├── TRACE_HR_2026_LNCS_AUTHOR.pdf           # Compiled author PDF (21 pp)
│   ├── TRACE_HR_2026_LNCS_BLIND.tex            # Double-blind version
│   └── TRACE_HR_2026_LNCS_BLIND.pdf            # Compiled blind PDF (21 pp)
├── manuscript/
│   ├── TRACE_HR_2026_MANUSCRIPT_FULL.docx       # Original full manuscript
│   ├── TRACE_HR_2026_MANUSCRIPT_CORRECTED.docx  # Corrected manuscript
│   ├── TRACE_HR_2026_MANUSCRIPT_BLINDED.pdf     # Blinded PDF
│   ├── TRACE_HR_2026_LNCS.tex                   # LaTeX copy
│   └── MANUSCRIPT_CORRECTIONS.md                # Corrections log
├── figures/
│   ├── figure_1_precision.{pdf,png}             # Precision-at-budget curves
│   ├── figure_2_bootstrap_ci.{pdf,png}          # Bootstrap confidence intervals
│   └── figure_3_heatmap.{pdf,png}               # Strategy × budget heatmap
├── pipeline/
│   ├── stage_a_queues.py                        # Queue construction (228K parcels)
│   ├── stage_b_outcomes.py                      # Outcome evaluation & statistics
│   ├── stage_b_results.csv                      # Stage B outputs
│   ├── stage_c_diagnostics.txt                  # IAAO ratio study outputs
│   ├── stage_c_figures.py                       # Diagnostics & ratio studies
│   ├── generate_figures.py                      # Publication figure generation
│   ├── figure_data.json                         # Data for figure generation
│   └── README.md                                # Pipeline instructions
├── reproducibility/
│   ├── stage_a_queues.py                        # Frozen reproduction scripts
│   ├── stage_b_outcomes.py
│   ├── stage_c_figures.py
│   ├── generate_figures.py
│   └── README.md                                # Reproduction instructions
├── reports/
│   ├── FINAL_READINESS_REPORT.md                # Submission readiness (GREEN)
│   ├── RECONCILIATION_REPORT.md                 # Manuscript vs proxy comparison
│   ├── SCIENTIFIC_INTEGRITY_REPORT.md           # Scientific integrity assessment
│   └── SUBMISSION_READINESS.md                  # Deliverable checklist
├── review/
│   ├── reference_audit.md                       # DOI verification (15 refs)
│   └── proofread_and_drafts.md                  # Proofread findings
├── SHA256SUMS.txt                               # File integrity checksums
├── SUBMISSION_CHECKLIST.md                       # Author action checklist
└── README.md
```

## Key results

- **Verdict-cell agreement:** 23 of 24 strategy × budget cells match (95.8%)
- **Hypothesis-level agreement:** 2 of 4 (H1 and H3 match; H2 and RQ4 differ due to proxy limitation)
- **IAAO ratio study:** COD = 28.65, PRD = 1.1140 (both outside IAAO standards)
- **Word count:** ~6,431 (within IAMOT's 6,000–8,000 range)

## Proxy limitation

The reproduction pipeline uses **mailed values** as a proxy for **model values** because the CCAO model reproduction requires `runs.csv`, which is not publicly available. This proxy shifts thresholds and base rates and changes 2 of 4 hypothesis-level conclusions. The limitation is disclosed in the manuscript text, the Limitations section, and all figure captions. See `reports/RECONCILIATION_REPORT.md` for full details.

## IAMOT 2027 format requirements

**Status: Author verification required.** The IAMOT 2027 registration page (iamot2027.com/registration) specifies 6,000–8,000 words and links an "IAMOT2027 Full Paper Template & Instructions.docx" Word template. No LNCS requirement is stated. The current LNCS-formatted manuscript is within word limits (~6,431 words). The author should verify whether IAMOT 2027 accepts LNCS or requires conversion to the Word template.

## Remaining author actions

1. **Verify IAMOT 2027 format** — download Word template from iamot2027.com; convert from LNCS if required
2. **Review corrections branch** — `corrections/scientific-consistency-2026-12-20`
3. **Merge to main** when satisfied
4. **Submit BLIND PDF** via EasyChair before 31 December 2026
5. **Conference registration** when acceptance notification received
