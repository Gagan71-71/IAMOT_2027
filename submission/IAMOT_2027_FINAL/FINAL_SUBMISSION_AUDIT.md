# Final submission audit — IAMOT 2027 package

Date: 26 December 2026. Statuses: PASS, FAIL, BLOCKED, NOT RUN. Each PASS was produced by a command or by inspecting the rendered pages in this session.

## Summary

The package is **not submission-ready as it stands**: the manuscripts are 18 pages and the template limit is 12 (FAIL). Everything else that could be checked passed. The 12-page reduction is blocked on author decisions about which scientific content to compress.

## A. Inputs

| Check | Status | Evidence |
|---|---|---|
| Uploaded ZIP integrity | PASS | `unzip -t`: no errors |
| ZIP manifest | PASS | 37/37 `SHA256SUMS.txt` entries OK; no missing or unmanifested files |
| ZIP identical to repository working tree | PASS | byte comparison of all 37 files: no differences |
| Official template and CFP present | PASS | both read; template parsed for styles, margins and sample text |
| Template website cross-check (live iamot2027.com) | NOT RUN | host blocked in this session (HTTP 403); template and CFP were taken from the author's uploads |

## B. Manuscript reconciliation

| Check | Status | Evidence |
|---|---|---|
| Three Word versions compared (text, tables, images, comments, tracked changes, styles, properties) | PASS | see `reports/IAMOT_TEMPLATE_COMPLIANCE_AND_DOCX_COMPARISON.md` |
| Authoritative source chosen | PASS | `CORRECTED.docx` for Word; the LaTeX author manuscript is the build source; modified `FULL.docx` has no unique content |
| Body numbers vs `CORRECTED.docx` | PASS | numeric-token comparison: no body differences beyond section, list and caption numbering |
| Title consistent between Word and LaTeX sources | FAIL (author decision) | Word: "Who Gets a Second Look?…"; LaTeX and this package: "Targeted Human Review of Automated Property Assessments…" |

## C. Template compliance and length

| Check | Status | Evidence |
|---|---|---|
| A4, template margins and styles | PASS | 21.0 × 29.7 cm; margins 4.4 / 5.2 cm read from the DOCX; template styles applied |
| Maximum 12 pages | **FAIL** | 18 pages, both PDFs (`pdfinfo`) |
| Abstract 150–250 words | PASS | 236 words |
| 3–5 keywords | PASS | 5 |
| Abstract limit conflict with website/CFP (250–500) | BLOCKED | no official resolution available; not invented |
| Template placeholder text and "15 November" removed | PASS | text search of both PDFs: 0 hits |
| Word count vs website range (6,000–8,000) | PASS | 6,031 words main text (6,741 incl. tables and references) |
| Word count vs 12 pages | FAIL | see above |

## D. Content preservation

| Check | Status | Evidence |
|---|---|---|
| Results, hypotheses, figures unchanged | PASS | body built from the reviewed LaTeX text; figures are the existing PNGs |
| Mailed-value proxy caption on all three figures | PASS | captions read in the DOCX |
| Limitations section and model-to-sale-gap caveat present | PASS | Section 7 present |
| Content removed or changed in conversion | Documented | abstract shortened 282 → 236 words; keywords 7 → 5; "Figure" → "Fig."; headings in sentence case; declarations regrouped under template headings (funding and AI use in Acknowledgments, competing interests as Disclosure of Interests); author-contribution line in the blind version carries no name |
| 23/24 vs 2/4 distinction | PASS | preserved in README and reports (not stated in the paper text) |

## E. Identity

| Check | Status | Evidence |
|---|---|---|
| Author version identifies the correct author and affiliation | PASS | name, affiliation, e-mail in the author block; document properties name the author |
| Blind DOCX: no name, affiliation, e-mail, repository link | PASS | searched all XML parts and `.rels`: 0 hits |
| Blind DOCX: no comments, tracked changes, headers/footers with identity | PASS | 0 comment references, 0 insertions/deletions; the only header content is the page number |
| Blind metadata | PASS | creator and last-modified-by empty; title generic; the template's original creator metadata removed |
| Blind PDF | PASS | text search: 0 hits; PDF Author field absent |
| PMI / CMAA not mentioned | PASS | absent from both manuscripts |
| Author and blind versions otherwise identical | PASS | paragraph diff shows only the author block, code link and author-contributions sentence |

## F. Rendering

| Check | Status | Evidence |
|---|---|---|
| Both DOCX open | PASS | `python-docx` loads both (219/217 paragraphs, 3 tables, 3 images); LibreOffice converts both |
| Both PDFs open | PASS | `pdfinfo` |
| PDF text matches DOCX | PASS | word-type comparison: differences are only line-break hyphenation of long identifiers |
| Every page of both PDFs viewed | PASS | all 18 pages of each reviewed as rendered images at contact-sheet resolution (about 60 dpi); no blank page, clipped text or missing image seen. Fine print (e.g. table cells) was not read at high zoom |
| Figure captions below, table captions above | PASS | seen on rendered pages |
| Page numbering | PASS | numbers 2–18 top right; none on page 1 (template `titlePg`) |
| Fonts | PASS (with note) | PDFs embed Liberation Serif/Mono (LibreOffice substitution for Times New Roman / Courier New); Word will use the template fonts, so pagination may shift slightly |
| Equations | PASS | one inline "±"; no displayed equations |
| Rendering in Microsoft Word | NOT RUN | no Word available |
| Internal references | PASS | Fig. 1–3, Table 1–3, Sections 4.4, 5.4 and 7 all resolve to existing items |
| Placeholders / unresolved comments | PASS | none found |
| References vs citations | NOT RUN (full) | the 14-entry reference list is unchanged from the audited version (`review/reference_audit.md`); in-text citations were not re-matched one by one |

## G. Declarations

| Item | Status |
|---|---|
| Disclosure of Interests (required) | PASS |
| Acknowledgments with funding statement | PASS |
| Generative AI use (Claude, Anthropic; code drafting, pipeline development, statistical verification, formatting, copy-editing) | PASS |
| AI not listed as author | PASS |

## H. Not done by design

EasyChair submission, registration and fees: author actions.
