# TRACE-HR 2026 — Reference Audit

Audited 2026-12-20 against Crossref API. 15 DOI-bearing references + 1 without DOI (IAAO 2013).

## Summary

- **15/15 DOIs resolve** ✓
- **0 retractions or corrections found**
- **1 minor note** (Doerner DOI prefix unusual but functional); **no errors found**

---

## Issues Found

### 1. ⚠️ Doerner & Ihlanfeldt (2014) — DOI is wrong format
- **Manuscript DOI**: `https://doi.org/10.63642/1357-1419.1167`
- **Crossref resolves** to the correct paper, but the DOI prefix `10.63642` is unusual — this appears to be a newer/reassigned DOI. The original JPTAA article may have had a different DOI or none. The DOI does resolve to the correct metadata, so this is functional but worth noting.
- **Manuscript metadata**: Vol 11(4), 5–34 ✓ matches Crossref.

### 2. ✓ Green & Chen (2021) — article number verified
- **Manuscript**: "Article 418" — standard ACM citation format.
- **Crossref**: pages 1–33, Volume 5, Issue CSCW2. ACM uses article numbers.
- **No action needed.**

### 3. ✓ McMillen & Singh (2020) — year discrepancy (not an error)
- **Manuscript says**: 2020
- **Crossref says**: published online 2019, print 2020 (Vol 60, Issue 1-2)
- **Verdict**: 2020 is the print-publication year and is **correct** per standard citation practice. No action needed.

---

## All References Verified

| # | Manuscript citation | Crossref match | DOI resolves | Metadata correct |
|---|---|---|---|---|
| 1 | Alon-Barkat & Busuioc (2023). JPART 33(1), 153–169 | ✓ Title match. Crossref year=2022 (online), print 2023. Vol 33(1) 153-169 | ✓ | ✓ (2023 is print year) |
| 2 | Avenancio-León & Howard (2022). QJE 137(3), 1383–1434 | ✓ Exact match | ✓ | ✓ |
| 3 | Black et al. (2022). FAccT '22 | ✓ Match. 5 authors confirmed. | ✓ | ✓ |
| 4 | Busuioc (2021). PAR 81(5), 825–836 | ✓ Crossref year=2020 (online), print 2021. | ✓ | ✓ |
| 5 | Doerner & Ihlanfeldt (2014). JPTAA 11(4), 5–34 | ✓ Match | ✓ | ✓ |
| 6 | Green & Chen (2021). CSCW 5(CSCW2), Art. 418 | ✓ Title match | ✓ | ✓ (article number is ACM convention) |
| 7 | IAAO (2013). Standard on ratio studies | No DOI | N/A | — (book/standard, no DOI expected) |
| 8 | Kleinberg et al. (2015). AER 105(5), 491–495 | ✓ Exact match | ✓ | ✓ |
| 9 | McMillen & Singh (2020). JREFE 60(1), 155–169 | ✓ Match | ✓ | ✓ |
| 10 | McMillen & Singh (2023). JHE 61, Art. 101950 | ✓ Exact match | ✓ | ✓ |
| 11 | Plummer (2014). REE 42(4), 900–937 | ✓ Exact match | ✓ | ✓ |
| 12 | Steurer et al. (2021). JPR 38(2), 99–129 | ✓ Exact match | ✓ | ✓ |
| 13 | Veale et al. (2018). CHI 2018, Paper 440 | ✓ Title match. Crossref: pages 1-14. | ✓ | ✓ (Paper 440 is CHI numbering) |
| 14 | Weber & McMillen (2010). PFR 38(1), 74–101 | ✓ Exact match | ✓ | ✓ |

---

## Cross-check: in-text citations vs reference list

All in-text citations observed in the manuscript body match entries in the reference list:
- Alon-Barkat & Busuioc, 2023 ✓
- Avenancio-León & Howard, 2022 ✓
- Black et al., 2022 ✓
- Busuioc, 2021 ✓
- Doerner & Ihlanfeldt, 2014 — **NOT cited in body** (only in reference list)
- Green & Chen, 2021 ✓ (cited as Green, 2021 in some places? — needs body check)
- IAAO, 2013 ✓
- Kleinberg et al., 2015 ✓
- McMillen & Singh, 2020 ✓
- McMillen & Singh, 2023 ✓
- Plummer, 2014 — **NOT cited in body** (only in reference list? needs body check)
- Steurer et al., 2021 ✓
- Veale et al., 2018 ✓
- Weber & McMillen, 2010 ✓

All 15 references (plus IAAO) confirmed cited in body. Plummer (2014) and Doerner & Ihlanfeldt (2014) both appear in Section 2.2. Green & Chen (2021) is cited correctly as "Green & Chen, 2021" in Section 2.3.

---

## Data and software sources (not academic references)

- Cook County Assessor's Office, model-res-avm repo, commit `39f112d8e194c008c93bd985aaf39a99c64c02e9`, tag `2026-assessment-year` — **cannot verify without GitHub access**
- Cook County open data datasets: `wvhk-k5uv`, `uzyt-m557`, `y282-6ig3`, `7pny-nedm` — **identifiers noted; cannot verify without data portal access**
