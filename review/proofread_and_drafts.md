# TRACE-HR 2026 — Proofread, IAMOT Requirements & Draft Declarations

**Prepared:** 20 December 2026  
**Manuscript:** "Who Gets a Second Look? A Pre-Registered 2026 Test of Targeted Human Review for Algorithmic Property Assessment"

---

## 1. Manuscript Proofread Findings

### 1.1 Numerical inconsistency (action required)

**7,873 vs 7,872 held-out sales.**  
Section 4.3 says the percentage threshold is "the 90th percentile of the model's held-out errors on **7,873** single-card validated sales from 2024–2025."  
Table 1 (learned-model row) says the model is "trained on **7,872** held-out 2024–2025 sales."  
One of these counts is off by one. Verify against the pipeline and correct whichever is wrong.

### 1.2 Missing table cross-reference

Table 3 (ratio study statistics: Median ratio, COD, PRD for mailed and certified rolls) is **never referenced by its number** in the body text. Section 5.5 introduces the data with "Ratio statistics for the mailed roll are as follows:" but does not say "(Table 3)." Add a "(Table 3)" reference in Section 5.5 where the ratio statistics are introduced.

### 1.3 Placeholders still present (all require author action)

| Location | Placeholder text |
|---|---|
| Author line | `[Author name(s)]`, `[Affiliation(s)]`, `[Corresponding author email]`, `[ORCID, optional]` |
| Section 4.2 | `[citation to the author's earlier study]` — self-citation withheld for blinding |
| Declarations: Code | `[Repository link withheld for double-blind review.]` |
| Declarations: AI tools | `[To be completed by the author before submission...]` |
| Declarations: Competing interests | `[To be completed by the author.]` |

The blinded PDF correctly omits author details. The full DOCX needs all of these filled before the full-paper submission.

### 1.4 Minor numerical notes (no action needed unless preferred)

- **Abstract PRB rounding.** Abstract says "price-related bias of −0.32"; body says "PRB −0.315 (SE 0.012)." −0.315 rounds to −0.32 at two decimal places. Acceptable, though −0.32 could also be read as a distinct value. Consider using −0.315 in the abstract for precision.

- **228,415 vs 228,556 parcels in Section 5.6.** The model-to-mailed comparison uses 228,415 parcels (93,500 changed of 228,415), while the population is 228,556. The difference of 141 parcels presumably have missing mailed values. This is implicitly clear from context but a brief note ("228,415 of 228,556 parcels with mailed values") would forestall reviewer questions.

- **Random baseline rate.** Text says "Random selection's precision averages 12.1%" (the population rate: 697/5,775 = 12.07%). Table 2's Random row shows 12.2%, 12.0%, 12.1% at the three budgets (simulation means). These are consistent but differ slightly because the simulated rate converges to the population rate. No action needed.

### 1.5 Formatting and style

- **British spelling** used consistently throughout: "neighbourhood" (19 occurrences). No mixing with American "neighborhood." Consistent — no change needed.
- **Percent notation** consistent: uses % symbol throughout (115 occurrences), never "percent" or "per cent."
- **Figure and Table numbering** correct: Figures 1–3 and Tables 1–3 all exist. All figures and tables are captioned.
- **No "et al." without period** found.
- **No word repetitions** detected (the "===" repetitions are from the extraction format, not the manuscript).
- **No mismatched parentheses** detected.

### 1.6 Verified correct (sample of key cross-checks)

| Claim in text | Verification |
|---|---|
| 5,775 = 2.5% of 228,556 | 5775/228556 = 2.526% ✓ |
| Quartile shares sum to ~100% | 25.6+25.8+24.8+23.8 = 100.0% ✓ |
| 697/5,775 = 12.1% | 12.07% ✓ |
| 1,042/5,775 = 18.0% | 18.04% ✓ |
| 7,211/179,040 = 4.0% | 4.03% ✓ |
| 93,500/228,415 = 40.9% | 40.93% ✓ |
| Table 2 benchmark 15% = 29.2% | matches Section 6.3 claim ✓ |
| Table 3 Mailed PRD = 1.120 | matches body text ✓ |
| Table 3 Certified COD = 21.4 | matches body text ✓ |
| Table 1 Parcel sale gap = 13,425 parcels | matches Section 5.4 ✓ |
| Table 1 Stage disagreement = 2,569 non-zero | matches Section 5.4 ✓ |
| Budgets = 11,428 / 34,284 / 57,139 | 228556×0.05=11427.8, ×0.15=34283.4, ×0.25=57139 ✓ |

### 1.7 Structure and content assessment

- **Word count:** ~6,362 words (body text, excluding tables, captions and references).
- **Sections:** Abstract, 1 Introduction, 2 Background (2.1–2.4), 3 Setting and data, 4 Methods (4.1–4.5), 5 Results (5.1–5.6), 6 Discussion (6.1–6.5), 7 Limitations, 8 Conclusion, Declarations, References. Well-structured.
- **15 references**, all DOIs verified (see reference audit). No retractions.
- **3 figures**, **3 tables**. All referenced in text (Table 3 needs explicit reference — see 1.2).
- The blinded PDF and author DOCX are structurally identical. The only differences are author information (correctly present in DOCX, correctly absent in blinded PDF).

---

## 2. IAMOT 2027 Submission Requirements

### What could be established

IAMOT 2027 (the 36th International Association for Management of Technology conference) has **not been publicly announced** as of 20 December 2026. Web searches for "IAMOT 2027" found no conference website, dates, or venue.

Based on IAMOT 2024–2026 patterns:

- **Proceedings publisher:** Springer (indexed in Scopus).
- **Template:** IAMOT 2024 (Copenhagen) used the **Springer LNCS (Lecture Notes in Computer Science)** format, available as an Overleaf template. IAMOT 2026 (Cairo, 35th) also used Springer proceedings.
- **Page/word limits:** Not found on IAMOT 2026's public website. The IAMOT 2026 site linked to a Google Docs template but did not publish explicit limits on its web pages.
- **Typical Springer LNCS limits:** 12–16 pages for a full paper (varies by conference).

### Recommendations

1. **Check your acceptance notification.** The deadline (30 December 2026) and any formatting requirements should be in the email from the conference organisers.
2. **If Springer LNCS format is required:** The manuscript at ~6,362 words + 3 tables + 3 figures will likely fit within 14–16 pages in LNCS format. The HANDOFF.md notes that the "IAMOT Word template [is] not applied." The Springer LNCS Word template is available from Springer's author guidelines page.
3. **If formatting requirements differ:** Adjust accordingly. The manuscript's current structure (numbered sections, numbered tables and figures) is compatible with most conference formats.

---

## 3. Draft Declarations (for author review and personalisation)

### 3.1 Draft AI-use statement

> **Use of AI tools.** The author used Claude (Anthropic) to assist with aspects of code development, data-pipeline construction, manuscript drafting and editing. All research design decisions, the pre-registration, the statistical analysis, the interpretation of results and the final text are the author's own. The author reviewed and takes responsibility for all content. [Adjust to describe actual usage accurately.]

**Note:** This is a template. IAMOT/Springer may have specific wording requirements. Adapt to describe your actual usage honestly and accurately. Some conferences require specifying which AI tool, which version, and which tasks it assisted with.

### 3.2 Draft competing-interests statement

> **Competing interests.** The author declares no competing interests.

**Or, if applicable:**

> **Competing interests.** [Describe any relevant interests, e.g., relationship with the Cook County Assessor's Office, funding sources, or other potential conflicts.]

### 3.3 Code availability (for the full-paper version)

> **Code availability.** The replication package, including the analysis pipeline, frozen queues, automated tests and instructions to re-acquire the data, is available at [repository URL]. The model reproduction uses the Cook County Assessor's Office model-res-avm repository (commit 39f112d8e194c008c93bd985aaf39a99c64c02e9).

---

## 4. Summary of what's done and what remains

### Done (this session)

| Item | Status |
|---|---|
| Reference audit (all 15 DOIs) | ✅ Complete — all verified, no retractions |
| Triage of execution directive | ✅ Complete — categorised into actionable / blocked / researcher-only |
| IAMOT 2027 requirements check | ✅ Complete — IAMOT 2027 not yet public; patterns from 2024–2026 documented |
| Manuscript proofread | ✅ Complete — 2 items needing correction found (7873 vs 7872; Table 3 ref) |
| Draft declarations | ✅ Complete — AI-use, competing interests, code availability templates above |

### Corrections to make (researcher action)

1. **Resolve 7,873 vs 7,872** — check pipeline, correct whichever is wrong
2. **Add Table 3 cross-reference** in Section 5.5
3. **Consider** adding "(of 228,556)" after the 228,415 figure in Section 5.6
4. **Consider** using PRB −0.315 in the abstract instead of −0.32

### Blocked (needs repository and data)

- Table 1 reconciliation against scoring code
- Post-30-July sensitivity recalculation
- Clean-clone reproduction
- Automated testing
- GitHub release packaging

### Researcher-only

- Fill author details, self-citation, and declarations in the full DOCX
- IAMOT submission account and fee
- Apply IAMOT Word template (if Springer LNCS required)
- FOIA records requests (drafts only — researcher must file)
- Code hosting decision (GitHub public vs private)
- Final submission by **30 December 2026**
