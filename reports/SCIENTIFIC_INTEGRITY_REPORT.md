# Scientific Integrity and Limitations Report

**Paper:** TRACE-HR 2026  
**Date:** 20 December 2026

## 1. Pre-registration Integrity

- **Selection freeze date:** 30 July 2026 (before 2026 outcome data)
- **Method:** SHA-256 hash-stamped freeze of queues and thresholds
- **Verification:** Queue construction uses only pre-freeze information (2024–2025 sales, prior-year values)
- **Status:** GREEN — temporal separation maintained. Queues built from lagged data only.
- **Caveat:** Pre-registration was not publicly registered on a third-party platform (e.g., OSF, AsPredicted). The manuscript does not claim public registration.

## 2. Data Provenance

All data sourced from Cook County open data portal (data.cookcountyil.org):
- **Assessed values** (uzyt-m557): 227,957 rows, retrieved 19 December 2026
- **Parcel sales** (wvhk-k5uv): 35,766 rows, retrieved 19 December 2026
- **Appeals** (y282-6ig3): 66,039 rows, retrieved 19 December 2026
- **Board of Review decisions** (7pny-nedm): Not retrievable (HTTP 400 — consistent with manuscript statement that BOR values did not yet exist)

**Status:** GREEN — all data publicly available; no proprietary sources.

## 3. Known Limitations

### 3.1 Proxy Limitation (CRITICAL)
The pipeline uses **mailed values** as proxy for **model values**. The CCAO model reproduction (commit 39f112d8) requires `runs.csv` to generate model outputs; this file is not publicly available. The manuscript (para 145) reports that mailed values differ from rounded model values by >0.5% for 93,500 of 228,415 parcels (40.9%).

**Impact:** Shifts threshold from 47.29% to 65.14% and base rate from 12.1% to 6.3%. Affects H2 and RQ4 directional conclusions. H1 and H3 match directionally; H2 and RQ4 differ.

**Manuscript disclosure:** Yes — the proxy limitation is documented.

### 3.2 No Causal Identification of Review Effect
The study cannot prove that human review improves assessments. It tests whether allocation strategies identify at-risk parcels (Outcome 1), not whether review changes those assessments for the better (Outcome 3). The manuscript correctly characterises this as a limitation.

### 3.3 Sale Filter Sensitivity
Outcome sale counts differ between manuscript (5,775) and pipeline (6,064). The difference arises from applying sale filters to model values vs mailed values. This is a consequence of the proxy limitation, not independent error.

### 3.4 External Validity
Results are specific to Cook County's 2026 South-triad residential model. Generalisation to other jurisdictions, model types, or assessment years requires separate testing.

## 4. Claims Audit

| Claim | Evidence | Status |
|-------|----------|--------|
| Some strategies beat random allocation (H1) | Hypergeometric test, Holm-adjusted p-values | GREEN — SUPPORTED in both manuscript and pipeline |
| Combined/learned strategies outperform single-signal (H2) | Precision comparison | AMBER — NOT SUPPORTED in manuscript, SUPPORTED in pipeline (proxy effect) |
| Township-proportional design outperforms countywide (H3) | Precision comparison across designs | GREEN — NOT SUPPORTED in both |
| Review flags improve assessment accuracy (RQ4) | Mailed vs certified value comparison | AMBER — NEGATIVE in manuscript, MIXED in pipeline (proxy effect) |
| Population = 228,556 | Data portal returns 227,957 | AMBER — difference of 599 (0.26%), expected from model run vs portal filter |
| 8 South-triad townships | Explicit in both | GREEN |
| IAAO standards not met | COD=28.65, PRD=1.1140 | GREEN — consistently outside IAAO standards |

## 5. Ethical Considerations

- No human subjects contacted
- No parcel identifiers, owner names, or transaction parties in outputs
- All data are public administrative records
- No IRB required (public records analysis)

## 6. AI Use Disclosure

Generative AI (Claude, Anthropic) was used for:
- Code drafting and data-pipeline development
- Statistical verification
- Manuscript formatting and copy-editing

All analytical decisions, research design, hypothesis specification, pre-registration,
data acquisition, and interpretation of results were performed by the author.

## 7. Conflicts of Interest

- No external funding or sponsorship
- No known financial or organisational conflicts of interest
- Professional memberships (PMI, CMAA) are not research sponsors or institutional employers
- ASU is the degree-granting institution; no claim of ASU sponsorship or supervision

## 8. Overall Integrity Assessment

**AMBER.** The research is methodologically sound with all limitations transparently
disclosed. The proxy limitation (mailed vs model values) is the single most significant
caveat; it affects quantitative thresholds and changes 2 of 4 hypothesis-level conclusions
(H2 and RQ4). The 23/24 cell match in the verdict table demonstrates robust reproduction
at the strategy-budget level, but hypothesis-level agreement (2/4) and verdict-cell agreement
(23/24) are distinct validation claims and should not be conflated.
