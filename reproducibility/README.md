# TRACE-HR 2026 — Reproducibility Package

**Paper:** Targeted Human Review of Automated Property Assessments:
A Pre-Registered Test of Review-Allocation Strategies for Cook County's
2026 Residential Model

**Author:** Gagan Athresh Kalavathi Nanjunda Jetty  
**Conference:** IAMOT 2027

---

## Reproducibility Tier

This package supports **Tier 2 (Partial Reproduction)** out of the four-tier
framework below:

| Tier | Label | What it means |
|------|-------|---------------|
| 1 | Full reproduction | Re-running code on re-acquired data reproduces every reported number |
| 2 | **Partial reproduction** | **Code runs end-to-end on re-acquired data; directional conclusions match (23/24 verdict cells); quantitative thresholds differ due to a documented proxy** |
| 3 | Verification only | Frozen intermediate outputs can be inspected but not regenerated |
| 4 | Description only | Methodology described but no executable code |

### Why Tier 2, not Tier 1

The CCAO's residential AVM (commit `39f112d8`) requires `runs.csv` to generate
model-predicted values. This file is not publicly available. The pipeline
therefore uses **mailed values** (from the data portal) as a proxy for model
values. The manuscript (paragraph 145) reports that mailed values differ from
rounded model values by more than 0.5 % for 40.9 % of parcels. This shifts:

- The percentage-gap threshold from 47.29 % (manuscript) to 65.14 % (pipeline)
- The base rate from 12.1 % to 6.3 %
- Two hypothesis-level conclusions:
  - H2 is SUPPORTED in the pipeline but NOT SUPPORTED in the manuscript
  - RQ4 is MIXED in the pipeline but NEGATIVE in the manuscript

H1 and H3 match directionally. At the hypothesis level, 2 of 4 conclusions
agree. Verdict-cell agreement (strategy × budget) is 23/24 (95.8%).

---

## Requirements

- Python 3.9+
- Internet access to query Cook County's Socrata open-data API (no key required)
- ~500 MB disk space for downloaded data

### Python dependencies

```
pandas
numpy
scipy
matplotlib
requests
```

Install with:
```bash
pip install pandas numpy scipy matplotlib requests
```

---

## Data Sources

All data are retrieved programmatically from the Cook County open-data portal.
No manual downloads are needed.

| Dataset | Portal ID | Description |
|---------|-----------|-------------|
| Assessed Values 2026 | `uzyt-m557` | Mailed and certified values |
| Assessed Values 2025 | `uzyt-m557` | Prior-year certified values (year filter) |
| Parcel Sales | `wvhk-k5uv` | 2024–2026 arm's-length sales |
| Appeals | `y282-6ig3` | 2026 appeal filings |

**Privacy note:** The pipeline downloads public administrative records about
properties. No parcel identifiers, owner names, or transaction parties appear
in any output file. Intermediate parcel-level files are created locally during
execution but are not included in this package.

---

## Reproduction Steps

### Step 1 — Build allocation queues (Stage A)

```bash
python -I stage_a_queues.py
```

**Inputs:** Downloads data from Socrata API  
**Outputs:**
- `output/signal_scores.csv` — 8 signal scores for all parcels
- `output/queue_memberships.csv` — binary queue membership (48 queues)
- `output/stage_a_metadata.csv` — parameter comparison vs manuscript
- `output/held_out_sales.csv` — 2024–2025 sales for threshold calibration

**Expected runtime:** 3–5 minutes (depends on network speed)

### Step 2 — Evaluate outcomes (Stage B)

```bash
python -I stage_b_outcomes.py
```

**Inputs:** `output/` files from Stage A, plus downloads 2026 sales  
**Outputs:**
- `output/outcome_sales.csv` — filtered 2026 sales
- `output/stage_b_results.csv` — precision and p-values for all 48 queue × design combinations

**Expected runtime:** 5–10 minutes (bootstrap uses 1,000 replicates)

### Step 3 — Diagnostics and figure data (Stage C)

```bash
python -I stage_c_figures.py
```

**Inputs:** `output/` files from Stages A and B  
**Outputs:**
- `output/figure_data.json` — data for Figures 1–3
- `output/stage_c_diagnostics.txt` — full diagnostics including IAAO ratio study

**Expected runtime:** < 1 minute

### Step 4 — Generate publication figures

```bash
python -I generate_figures.py
```

**Inputs:** `output/figure_data.json`  
**Outputs:**
- `output/figure_1_precision.pdf` and `.png`
- `output/figure_2_bootstrap_ci.pdf` and `.png`
- `output/figure_3_heatmap.pdf` and `.png`

**Expected runtime:** < 30 seconds

---

## Verifying Results

After running all four steps, compare:

1. **`output/stage_c_diagnostics.txt`** against the reconciliation report
   (`reports/RECONCILIATION_REPORT.md`) — the diagnostics file reports
   population counts, thresholds, base rates, hypothesis verdicts, and
   the 24-cell verdict table.

2. **`output/stage_b_results.csv`** against manuscript Table 2 — precision
   values will differ quantitatively (proxy effect) but directional
   conclusions (which strategies beat random) should match for H1 and H3.
   H2 and RQ4 differ due to the proxy limitation.

3. **Figures** against the manuscript — patterns should match; exact values
   reflect the proxy threshold.

---

## SHA-256 Checksums

The file `SHA256SUMS.txt` in the repository root contains checksums for all
deliverables at the time of the final commit. Verify with:

```bash
sha256sum -c SHA256SUMS.txt
```

---

## Known Limitations

1. **Proxy limitation** — mailed values used in place of model values (see above)
2. **Data volatility** — Socrata API returns current portal data; counts may
   shift if the Assessor updates records after this study's retrieval date
   (19 December 2026)
3. **Board of Review data** — dataset `7pny-nedm` returned HTTP 400 at time
   of retrieval; manuscript notes BOR values did not yet exist

---

## License and Citation

If you use this code or data, please cite:

> Jetty, G. A. K. N. (2027). Targeted human review of automated property
> assessments: A pre-registered test of review-allocation strategies for
> Cook County's 2026 residential model. In *Proceedings of the 36th IAMOT
> Conference*. Springer LNCS.

## Contact

Gagan Athresh Kalavathi Nanjunda Jetty  
gaganathresh07@gmail.com
