# TRACE-HR 2026 — Reproduction Pipeline

Reconstruction of the analysis pipeline for "Targeted Human Review of Automated Property Assessments: A Pre-Registered Test of Review-Allocation Strategies for Cook County's 2026 Residential Model."

## Pipeline stages

| Script | Purpose |
|---|---|
| `stage_a_queues.py` | Builds all eight allocation queues across three budgets (5%, 15%, 25%) and two designs (countywide, township-proportional). |
| `stage_b_outcomes.py` | Evaluates Outcome 1 (risk identification), runs hypergeometric tests with Holm adjustment, neighbourhood bootstrap (1,000 replicates). |
| `stage_c_figures.py` | IAAO ratio-study statistics, figure data export, diagnostics. |
| `generate_figures.py` | Renders Figures 1–3 from `figure_data.json` (requires matplotlib). |

## Data requirements

The pipeline reads three datasets from the Cook County Data Portal (Socrata API):

- **Assessed Values** (`uzyt-m557`): residential parcels, South triad, 2025–2026
- **Parcel Sales** (`wvhk-k5uv`): 2024–2026 sales in South triad townships
- **Appeals** (`y282-6ig3`): 2026 appeals

Download with the Socrata API filtering on `township_code` ∈ {12, 14, 19, 28, 31, 32, 37, 39} and residential `class` codes 202–212, 234, 278, 295.

## Running

```bash
# 1. Place CSV files in ../data/
# 2. Run stages in order:
python stage_a_queues.py
python stage_b_outcomes.py
python stage_c_figures.py
python generate_figures.py
```

Output lands in `../output/`.

## Known limitation: mailed-value proxy

**This pipeline uses mailed assessed values as a proxy for model values.**

The manuscript's analysis uses the CCAO's internal model values (the rounded output of the residential model run, commit `39f112d8`). Reproducing those model values requires the `runs.csv` configuration file, which is not publicly available. The mailed value — the value sent to taxpayers — differs from the model value for 40.9% of parcels (manuscript §3.2).

### Impact of the proxy

| Metric | Manuscript (model values) | Pipeline (mailed proxy) |
|---|---|---|
| Percentage-gap threshold (90th pctl.) | 47.29% | 65.14% |
| Base rate (share above threshold) | 12.1% | 6.3% |
| Neighbourhoods with sales | 238 | 238 |

The proxy shifts the absolute threshold and base rate but preserves:
- **Rank ordering** of strategies (neighbourhood gap and value change remain top performers)
- **Verdict table** agreement on 23 of 24 strategy-budget cells
- **IAAO ratio-study findings** on regressivity (COD = 28.65, PRD = 1.1140, both outside IAAO standards)

However, the proxy changes two hypothesis-level conclusions:

| Hypothesis | Manuscript (model values) | Pipeline (mailed proxy) | Agreement |
|---|---|---|---|
| H1 (risk identification) | SUPPORTED | SUPPORTED | ✓ |
| H2 (accuracy improvement) | NOT SUPPORTED | SUPPORTED | ✗ |
| H3 (neighbourhood bootstrap) | NOT SUPPORTED | NOT SUPPORTED | ✓ |
| RQ4 (review effectiveness) | NEGATIVE | MIXED | ✗ |

**At the hypothesis level, 2 of 4 conclusions match.** The 23/24 verdict-cell agreement does not imply hypothesis-level agreement, because hypothesis conclusions aggregate across budgets and designs.

The single discrepant verdict cell (combined strategy at 5% budget) has a borderline Holm-adjusted p-value. The pipeline's pre-registered percentage threshold and held-out sale counts differ from the manuscript for the same reason.

## Validation tiers

This reproduction distinguishes three levels of validation:

1. **Verdict-cell agreement** (23/24 = 95.8%): directional match of individual strategy × budget cells in the precision table.
2. **Hypothesis-level agreement** (2/4 = 50%): whether the overall conclusion for each hypothesis matches. H1 and H3 match; H2 and RQ4 differ.
3. **Exact numerical reproduction**: not achieved. The mailed-value proxy produces different thresholds, base rates, and p-values. Full numerical reproduction requires the CCAO model run's `runs.csv`.

## Validation summary

The pipeline validates key aspects of the manuscript's findings:
- Five of eight strategies beat random allocation at the 15% budget (value change, neighbourhood gap, combined, learned, lowest value)
- Three strategies (parcel sale gap, low comparable support, stage disagreement) do not reliably outperform random
- The assessment system shows substantial regressivity (COD and PRD outside IAAO standards)
- No strategy achieves the IAAO-standard PRD of 0.98–1.03
- H1 and H3 conclusions are reproduced; H2 and RQ4 conclusions differ under the mailed-value proxy

## Citation

Athresh K N, G. (2026). Targeted Human Review of Automated Property Assessments: A Pre-Registered Test of Review-Allocation Strategies for Cook County's 2026 Residential Model. *Proceedings of IAMOT 2027*.
