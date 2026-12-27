# FINAL SUBMISSION AUDIT — IAMOT 2027 (official Word template)

Statuses: PASS = performed and met; FAIL; NOT VERIFIED = not performed or not possible here; NOT APPLICABLE.
Renderer: LibreOffice 24.2 (Liberation Serif substitutes for Times New Roman). Microsoft Word was not available.

| # | Check | Status | Evidence |
|---|---|---|---|
| 1 | Author PDF ≤ 12 pages | PASS (LibreOffice) | 12 pages (`pdfinfo`) |
| 2 | Blind PDF ≤ 12 pages | PASS (LibreOffice) | 12 pages |
| 3 | 12 pages in Microsoft Word | PASS for blind DOCX (confirmed by the author); NOT VERIFIED for author DOCX | Author's screenshot of the blind DOCX in Word for Mac shows "Page 1 of 12" (status bar word count 4,674, which includes tables, references and the abstract). Not performed by the assistant; the author DOCX page count in Word was not reported |
| 4 | Abstract 150–250 words | PASS | 236 words, counted programmatically from the DOCX |
| 5 | Keywords 3–5 | PASS | 5 |
| 6 | Final manuscript word count | PASS (recorded) | Blind: 4,035 words of body text (headings, abstract, captions, declarations; excl. references and table cells); table cells 205; references 397; total paragraphs 4,432. Author: 4,465 paragraph words |
| 7 | Canonical title in author DOCX/PDF, blind DOCX/PDF, README, document properties | PASS | Exact string (straight apostrophe) found in all four manuscripts' text and DOCX core title; PDF title metadata matches |
| 8 | Alternative title absent from final package | PASS | string search of the submission folder and ZIP contents found no occurrence |
| 9 | Template: A4, margins, styles | PASS | 21.0 × 29.7 cm; margins 4.40 / 5.20 cm; styles papertitle, author, address, abstract, keywords, heading1/2, p1a, tablecaption, figurecaption, referenceitem |
| 10 | Heading numbering (two levels), table captions above, figure captions below | PASS | style counts and visual inspection |
| 11 | Font size/spacing not reduced below template | PASS | template styles unchanged; tables use 9 pt in line with template caption/reference size |
| 12 | Blind identity audit | PASS | no name, e-mail, affiliation, repository account in DOCX XML, core properties (author blank), headers/footers, PDF text, PDF metadata; no comments, no tracked changes. The AI-use statement names Claude/Anthropic (tool, not author identity) |
| 13 | Author version identity and declarations | PASS | name, ASU affiliation, e-mail, funding, competing-interest, AI-use statements present |
| 14 | Author vs blind scientific parity | PASS | paragraph diff shows only author block, code link and author-contribution sentence differ |
| 15 | Citations ↔ references | PASS | 14 in-text author-year citations each match a reference entry and vice versa (programmatic); DOIs present for 13 of 14 (IAAO standard has none) |
| 16 | DOI resolution online | NOT VERIFIED in this run | resolved in earlier audit passes; not rerun |
| 17 | Scientific findings and limitations preserved | PASS | 23/24 cells (95.8%) vs 2/4 hypothesis-level; H1 and H3 match, H2 and RQ4 differ; proxy disclosure; no causal claim; limitations and pre-registration disclosure kept |
| 18 | Figures are proxy-pipeline figures, captioned as such | PASS | all three captions state mailed-value proxy |
| 19 | Visual inspection of all pages (both PDFs) | PASS at 60 dpi contact-sheet level; NOT VERIFIED at Word level | no blank pages, no clipped content, figures and tables present. Small figure text is about 5 pt in the plotted image |
| 20 | No comments / tracked changes | PASS | DOCX XML |
| 21 | Content removed to reach 12 pages | RECORDED | Table 3 converted to prose; exploratory details trimmed; Figure 3 caption corrected to match the image. See README |
| 22 | Conflict: website 6,000–8,000 words vs 12-page limit | UNRESOLVED | 12 pages followed; not padded |
| 23 | Conflict: abstract 150–250 (template) vs 250–500 (website/CFP) | UNRESOLVED | 236-word abstract used |
| 24 | EasyChair submission / registration | NOT APPLICABLE | author action; not performed |
| 25 | CI | NOT APPLICABLE | no CI configured in repository |

Not claimed: Word-rendered equivalence; exact replication of the official model; public registration of the pre-registration.
