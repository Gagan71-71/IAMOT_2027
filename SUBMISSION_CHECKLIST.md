# IAMOT 2027 Submission Checklist

**Deadline:** 30 December 2026  
**Conference:** 36th IAMOT, Track 1 (Algorithmic Governance)

## Corrections to apply before submission

### Must fix
- [ ] **7,873 vs 7,872 held-out sales** — The body text (Sections 4.3 and 5.4) says "7,873" but Table 1 says "7,872". Check the actual data to determine the correct count. Update whichever is wrong.
- [ ] **Table 3 cross-reference** — Section 5.5, paragraph beginning "Ratio statistics for the mailed roll are as follows:" should end with "(Table 3)" to match the convention used for Tables 1 and 2.

### Optional polish
- [ ] Consider adding "per cent" after "91.5" in Section 5.4 for clarity (currently reads "91.5% or more in the others")
- [ ] Consider whether "7,211 / 179,040 = 4.0%" in Section 5.6 should be explicitly labelled as an appeal rate

## Author actions

- [ ] Fill author name, affiliation, ORCID in full DOCX (currently placeholders)
- [ ] Fill self-citation in Section 4.2 (currently "[citation to the author's earlier study]")
- [ ] Finalise AI-use statement (draft in `review/proofread_and_drafts.md`)
- [ ] Finalise competing-interests declaration
- [ ] Finalise code-availability statement
- [ ] Regenerate blinded PDF after all edits

## Formatting

- [ ] Confirm IAMOT 2027 template requirements (LNCS likely based on IAMOT 2024 precedent)
- [ ] Apply template if required (Springer LNCS Overleaf template available)
- [ ] Check page/word limits once template announced

## Submission

- [ ] Create IAMOT 2027 submission account
- [ ] Upload blinded manuscript
- [ ] Enter author details in submission system
- [ ] Pay conference fee if required at submission
- [ ] Confirm submission received

## Blocked on analysis repository

These items require the original analysis code and data pipeline:

- [ ] Table 1 reconciliation against scoring code
- [ ] Post-30-July sensitivity recalculation
- [ ] Clean-clone reproduction test
- [ ] Automated test suite
- [ ] GitHub release with tagged version
