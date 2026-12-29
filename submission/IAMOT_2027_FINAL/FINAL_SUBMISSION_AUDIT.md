# FINAL SUBMISSION AUDIT — IAMOT 2027 (official Word template)

Statuses: PASS, FAIL, NOT VERIFIED, NOT APPLICABLE. The source of each check is named: **programmatic** (scripts run by Claude), **Claude visual** (Claude viewed rendered PDF pages) or **author-confirmed** (reported by the author). Claude did not inspect Microsoft Word.
Renderer for the PDFs: LibreOffice 24.2 (Liberation Serif substitutes for Times New Roman).

## 1. Pagination

| Check | Status | Source |
|---|---|---|
| Author PDF ≤ 12 pages | PASS (12) | programmatic (`pdfinfo`) |
| Blind PDF ≤ 12 pages | PASS (12) | programmatic |
| Author DOCX in Microsoft Word | PASS — author-confirmed ("Page 1 of 12") | author-confirmed |
| Blind DOCX in Microsoft Word | PASS — author-confirmed ("Page 1 of 12") | author-confirmed |

Note: the Word page counts are the author's own report; Claude did not inspect Word.

## 2. Length, abstract, keywords, title

| Check | Status | Evidence |
|---|---|---|
| Abstract 150–250 words | PASS | 236 words (programmatic) |
| Keywords 3–5 | PASS | 5 |
| Word count | recorded | Blind: 4,041 words of body text (abstract, headings, captions, declarations; excl. references and table cells); table cells 205; references 397; all paragraphs 4,438 |
| Canonical title identical in author/blind DOCX text, DOCX properties, PDF text, PDF metadata, README | PASS | exact string match, straight apostrophe |
| Alternative title absent from the ZIP package | PASS | text search of extracted ZIP |

## 3. Placeholder and incomplete-content audit (DOCX text and tables, PDF text, README, audit, properties, ZIP)

Patterns searched: TODO, TBD, FIXME, INSERT, PLACEHOLDER, [insert…], withheld, [author/institution/email], lorem ipsum, sample text, template instructions, "??", empty headings, comments, tracked changes, bracketed phrases.

| Class | Finding | Status |
|---|---|---|
| Genuine unfinished placeholders | **0 found** | PASS |
| Template instructions left in the manuscript | none | PASS |
| Empty headings / declaration fields | none | PASS |
| Unresolved cross-references | 2 found and fixed (see below); remaining Figure/Table/Section references checked | PASS |
| Comments, tracked changes, embedded objects | none | PASS |
| Editorial artefacts in blind version | 2 bracketed phrases found and replaced (see section 4) | PASS |
| Legitimate bracketed/technical text | none needing change (research terminology only) | PASS |

Cross-reference fixes (no scientific content changed): the text pointed to "Figure 2" (sale-price-decile plot) and "Figure 3" (discontinuity plot). Those were figures of the original manuscript analysis and are not in this paper; the figures now in the paper are the proxy-pipeline Figures 1–3 with different content. The two pointers were removed; the numbers they accompanied are unchanged text statistics from the original analysis. The Figure 1 caption claimed a "shaded band" that the plot does not contain; it now says the dashed line is the mean precision of random selection.

## 4. Blind anonymisation wording

| Item | Before | After |
|---|---|---|
| Code availability (blind) | `[Repository link withheld for double-blind review.]` | "Code and figure-generation scripts are held in a replication package that is not linked in this review version." |
| Author contributions (blind) | "…performed by the author [name withheld for review]." | "Sole author; the author performed all contributor roles." |
| Funding/AI paragraph heading (blind) | "Acknowledgments." | "Funding and use of generative AI." (the official template asks that acknowledgments be removed from the review version; the funding statement and the AI-use disclosure are kept) |

The author version is unchanged in these places and remains identified and complete.

## 5. Blind identity audit (after the edits)

| Surface | Status |
|---|---|
| DOCX XML (all parts) | PASS: no name, affiliation, e-mail, repository account or URL |
| Core document properties | PASS: author and last-modified-by empty; title is the canonical title |
| Headers/footers | PASS: page number only |
| Comments / tracked changes / embedded objects | PASS: none |
| Embedded images | PASS: no identifying strings |
| PDF text | PASS |
| PDF metadata | PASS: no Author field |
| Mention of the AI tool (Claude, Anthropic) in the AI-use disclosure | retained deliberately; it names a tool, not the author |

## 6. Visual inspection (Claude visual, rendered PDFs)

| Item | Status |
|---|---|
| All 12 pages of both PDFs viewed at contact-sheet level; figure/table pages viewed at 110–130 dpi | PASS (author PDF figure pages re-viewed after rebuild) |
| No blank pages, clipped content, text over images | PASS |
| Table 1 and Table 2 readable, headings and notes present, captions above | PASS |
| Figure captions below figures; references legible | PASS |
| Figure text readability | PASS after regeneration. Earlier the plotted text was about 5.6 pt at print size (figures were drawn 5.5 in wide and shown 4.1 in wide). Figures were re-drawn from the unchanged `figure_data.json` at the printed width with 7–8.5 pt text; Figure 1's legend no longer overlaps data and Figure 2's no longer overlaps an interval. Data values are unchanged (data file hash identical before and after) |
| Orphaned headings | none observed |
| Word-rendered appearance | NOT VERIFIED by Claude (author opened the files in Word and read the page count only) |

## 7. References and declarations

| Check | Status | Evidence |
|---|---|---|
| Every in-text citation has a reference; every reference is cited | PASS | programmatic: 14 of 14 both ways |
| DOI formatting present | PASS | 13 of 14 have a DOI (IAAO standard has none) |
| DOI resolution | PARTIAL | re-checked this pass via Crossref: Doerner & Ihlanfeldt (2014), title, year, journal, volume, issue and pages match. The other 12 lookups were not completed in this pass (shell access to publisher hosts is blocked, and web lookups awaited approval). They were checked in an earlier audit pass of this project. Status for those 12 in this pass: NOT VERIFIED |
| No fabricated bibliographic information | PASS (no reference was added or changed) | |
| Funding statement | PASS: "This research received no external funding or sponsorship." |
| Competing-interest statement (Disclosure of Interests) | PASS: "The author declares no known financial or organizational conflicts of interest related to this research." |
| AI-use disclosure | PASS: Claude (Anthropic) used for code drafting, data-pipeline development, statistical verification, manuscript formatting and copy-editing; not an author; analytical decisions, design, hypotheses, pre-registration, data acquisition and interpretation by the author |
| Data/code availability | PASS: author version gives https://github.com/Gagan71-71/IAMOT_2027 (repository set to private); blind version states the package exists but is not linked, with no URL, user name or author name |
| Pre-registration wording | PASS: described as an internal pre-registration, hashed, not lodged with a public registry (stated in Methods and Limitations) |
| 23/24 strategy-budget cells (95.8%) vs 2/4 hypothesis-level agreement (50%) | PASS: both stated in Limitations; H1 and H3 match, H2 and RQ4 differ |
| Mailed-value proxy limitation; no causal claim that review improves accuracy | PASS |

## 8. Template and conference-instruction conflicts

| Item | Status |
|---|---|
| Official IAMOT Word template controls formatting (A4, margins 4.40/5.20 cm, template styles, 12-page maximum) | PASS |
| Website: 6,000–8,000 words vs template: 12 pages | UNRESOLVED; 12 pages followed, manuscript not padded |
| Template abstract 150–250 words vs website/CFP 250–500 words | UNRESOLVED; 236-word abstract kept |
| Author decision | The author chose to follow the official Word template. IAMOT has not been contacted and has not formally resolved the conflict. |

## 9. Changes made in this closeout

Blind wording (section 4); two stale figure pointers removed and one inaccurate caption sentence corrected (section 3); figures re-drawn at print size from unchanged data, plotting script `pipeline/generate_figures.py` updated for size, font and legend placement only; this audit and README refreshed. No findings, numbers, citations or conclusions changed.

## 9b. Administrative closeout (28 Dec, later pass)

- AI-use disclosure compared in the final author and blind DOCX files: identical wording (the blind version heads the paragraph "Funding and use of generative AI", the author version "Acknowledgments"). Checked against the work performed (code drafting, data-pipeline development, statistical verification, formatting, copy-editing; decisions, design, hypotheses, pre-registration, data acquisition and interpretation by the author). No correction needed; unchanged.
- Author version Code availability now gives https://github.com/Gagan71-71/IAMOT_2027 (previously a lower-case variant of the path). Blind version unchanged: no URL, user name or author name.
- The clarification email draft was removed from the package, README and audit.
- The repository was changed from public to private after the push. Making it private does not undo earlier public exposure, forks, caches or existing clones. Reviewers cannot open a private repository, which is why the blind version does not link it.

## 10. Package integrity and Git

| Check | Status |
|---|---|
| `SHA256SUMS` regenerated and every file verified | PASS (recorded in the final report; the checksum of the ZIP itself is given in the report, not inside the ZIP) |
| ZIP extracted to a clean directory; expected files present; no temp files, secrets, env files or drafts | PASS |
| Standalone audit/checksum files match their ZIP copies | PASS |
| CI | NOT APPLICABLE (none configured) |
| EasyChair submission and registration | NOT VERIFIED / NOT DONE: author action |
| PR #2 merge | not merged; needs the author's approval |

Not claimed: Word-rendered equivalence checked by Claude; exact replication of the official model; public registration of the pre-registration.
