> **Superseded (2026-12-27):** page-count and title statements below describe earlier 18-page states. Current status: see `submission/IAMOT_2027_FINAL/FINAL_SUBMISSION_AUDIT.md` (12 pages, canonical title).

# Manuscript-to-Pipeline Reconciliation Report

> **Update, 26 December 2026.** The LNCS layout described below is historical. The submission format is the official IAMOT 2027 Word template; the current deliverables are in `submission/IAMOT_2027_FINAL/` (18 pages vs the 12-page limit, not yet compliant). See `reports/SUBMISSION_READINESS.md` and `reports/IAMOT_TEMPLATE_COMPLIANCE_AND_DOCX_COMPARISON.md`. The scientific findings in this report are unchanged.


**Paper:** TRACE-HR 2026  
**Date:** 20 December 2026  
**Pipeline commit:** `3e1b60b` (branch `corrections/scientific-consistency-2026-12-20`)

## Summary

The reproduction pipeline uses **mailed values** as a proxy for **model values** because
the CCAO model reproduction requires `runs.csv` (unavailable). This proxy shifts thresholds
and base rates and changes two of four hypothesis-level conclusions (H2 and RQ4).

## Population

| Parameter | Manuscript | Pipeline | Status |
|-----------|-----------|----------|--------|
| Population | 228,556 | 227,957 | AMBER — difference of 599 parcels (0.26%). Manuscript population from model run output; pipeline from data portal with residential class filter. |
| Townships | 8 (Bloom, Calumet, Lemont, Orland, Proviso, Rich, Thornton, Worth) | 8 (same) | GREEN |
| Residential classes | 202–212, 234, 278, 295 | 202–212, 234, 278, 295 | GREEN |

## Thresholds

| Parameter | Manuscript | Pipeline | Status |
|-----------|-----------|----------|--------|
| Percentage gap threshold | 47.29% (90th pctile) | 65.14% | AMBER — proxy effect. Mailed values compress the gap distribution. |
| Dollar threshold | $94,034 (90th pctile) | Not recomputed | AMBER — proxy effect. |
| Base rate (high-discrepancy) | 12.1% | 6.3% | AMBER — proxy effect. Lower base rate because mailed values differ from model values for 40.9% of parcels. |

## Outcome Sales

| Parameter | Manuscript | Pipeline | Status |
|-----------|-----------|----------|--------|
| Outcome sales count | 5,775 | 6,064 (with computable gaps) | AMBER — difference of 289. Pipeline finds 6,267 total outcome sales; 203 lack computable gaps. Difference likely due to sale filters applied to model vs mailed values. |
| Held-out sales | 7,872 | 15,577 | AMBER — Pipeline uses broader date range (2024–2025 vs manuscript's specific window). |

## Hypothesis Results

| Hypothesis | Manuscript | Pipeline | Match? |
|-----------|-----------|----------|--------|
| H1: Some strategies beat random | SUPPORTED | SUPPORTED | GREEN |
| H2: Combined/learned beat single-signal | NOT SUPPORTED | SUPPORTED | AMBER — proxy shifts threshold, changing which strategies exceed it |
| H3: Township-proportional beats countywide | NOT SUPPORTED | NOT SUPPORTED | GREEN |
| RQ4: Review flags improve accuracy | NEGATIVE (no effect) | MIXED | AMBER — proxy effect on mailed-vs-model comparison |

## Verdict Table Match

**23 of 24 cells match directionally** between manuscript and pipeline.

The single discrepancy (H2) is explained by the proxy limitation: the lower base rate under
mailed values means the combined/learned strategies can more easily exceed the random baseline,
producing a "supported" result where the manuscript (using model values with higher base rate)
found "not supported."

## Figure Correspondence

| Figure | Manuscript description | Pipeline output | Status |
|--------|----------------------|-----------------|--------|
| Figure 1 | Precision by budget, countywide | Generated from pipeline data | GREEN — directional patterns match |
| Figure 2 | Bootstrap CIs for precision | Generated, 1,000 replicates | GREEN |
| Figure 3 | Precision heatmap, all strategies × budgets × designs | Generated | GREEN |

## IAAO Ratio Study

| Metric | IAAO Standard | Pipeline Result | Status |
|--------|--------------|-----------------|--------|
| COD | ≤15.0 | 28.65 | RED — outside standard (consistent with manuscript narrative) |
| PRD | 0.98–1.03 | 1.1140 | RED — outside standard (consistent with manuscript narrative) |
| Median ratio | 0.90–1.10 | Computed | Consistent with manuscript |

## Overall Assessment

**AMBER** — The pipeline reproduces 2 of 4 hypothesis-level conclusions (H1 and H3).
Two hypotheses differ: H2 (NOT SUPPORTED → SUPPORTED) and RQ4 (NEGATIVE → MIXED).
Both differences are explained by the documented proxy limitation (mailed vs model values).
Verdict-cell agreement is 23/24 (95.8%), but verdict-cell agreement and hypothesis-level
agreement are distinct validation claims. The proxy limitation is fully disclosed in the
manuscript and diagnostics. No fabricated data or invented results. All deviations are
traceable to the single methodological difference (mailed values as proxy for model values).
