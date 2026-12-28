#!/usr/bin/env python3
"""Build the IAMOT 2027 author and blind manuscripts (DOCX) from the manuscript
body source and the official IAMOT 2027 Word template.

Usage: build_iamot_docx.py --template T.docx --body body.tex --abstract abs.txt \
         --figdir figures/ --outdir OUT/

Pipeline: LaTeX body -> pandoc JSON AST -> python-docx paragraphs that use the
template's own styles (papertitle, author, address, abstract, keywords,
heading1, heading2, p1a, tablecaption, figurecaption, referenceitem).
"""
import argparse, copy, json, os, re, subprocess, sys, datetime
from docx import Document
from docx.shared import Pt, Cm, Emu
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.enum.text import WD_ALIGN_PARAGRAPH

TITLE = ("Targeted Human Review of Automated Property Assessments: "
         "A Pre-Registered Test of Review-Allocation Strategies "
         "for Cook County's 2026 Residential Model")
KEYWORDS = ("algorithmic governance, human-in-the-loop review, automated valuation, "
            "property assessment, vertical equity")

AUTHOR_NAME = "Gagan Athresh Kalavathi Nanjunda Jetty"
AUTHOR_ADDR = ("M.S. in Management of Technology, Arizona State University, "
               "Tempe, Arizona, USA")
AUTHOR_EMAIL = "gaganathresh07@gmail.com"
CODE_URL = "https://github.com/Gagan71-71/iamot_2027"


HEADFIX = {
    "Background and Conceptual Framework": "Background and conceptual framework",
    "Automated Valuation and Its Evaluation": "Automated valuation and its evaluation",
    "Human Review and appeals": "Human review and appeals",
    "Allocating Human attention": "Allocating human attention",
    "Temporal Design and pre-registration": "Temporal design and pre-registration",
    "Risk Identification (RQ1)": "Risk identification (RQ1)",
    "The Value Benchmark (RQ2)": "The value benchmark (RQ2)",
    "Dollars and Township Allocation (RQ3)": "Dollars and township allocation (RQ3)",
    "Why the Value Benchmark Wins (exploratory)": "Why the value benchmark wins (exploratory)",
    "Assessment Accuracy (Outcome 2)": "Assessment accuracy (Outcome 2)",
    "What the Evidence establishes": "What the evidence establishes",
    "What It Contradicts and What It Fails To establish": "What it contradicts and what it fails to establish",
    "Implications for Review Allocation and Algorithmic governance": "Implications for review allocation and algorithmic governance",
    "What Would Identify the Effect of review": "What would identify the effect of review",
}

# ---------------------------------------------------------------- AST helpers
def pandoc_ast(tex_path):
    t = open(tex_path, encoding="utf8").read()

    def fix(m):
        return r"\begin{longtable}{" + "l" * len(re.findall(r"\\real\{", m.group(0))) + "}"
    t = re.sub(r"\\begin\{longtable\}\[\]\{@\{\}.*?@\{\}\}", fix, t, flags=re.S)
    t = re.sub(r"\\begin\{minipage\}\[b\]\{\\linewidth\}\\raggedright\s*", "", t)
    t = t.replace(r"\end{minipage}", "").replace(r"\noalign{}", "")
    t = re.sub(r"Figures?~?\s?(\d)", lambda m: "Fig.~" + m.group(1), t)
    tmp = tex_path + ".tmp.tex"
    open(tmp, "w", encoding="utf8").write(t)
    out = subprocess.run(["pandoc", "-f", "latex", "-t", "json", tmp],
                         capture_output=True, check=True).stdout
    os.remove(tmp)
    return json.loads(out)["blocks"]


def plain(n):
    out = []

    def w(x):
        if isinstance(x, dict):
            t = x.get("t")
            if t == "Str":
                out.append(x["c"])
            elif t in ("Space", "SoftBreak", "LineBreak"):
                out.append(" ")
            elif t == "Quoted":
                q = "\u201c\u201d" if x["c"][0]["t"] == "DoubleQuote" else "\u2018\u2019"
                out.append(q[0]); w(x["c"][1]); out.append(q[1])
            elif t == "Math":
                out.append(math_text(x["c"][1]))
            elif "c" in x:
                w(x["c"])
        elif isinstance(x, list):
            for v in x:
                w(v)
    w(n)
    return "".join(out)


def math_text(s):
    return s.replace("\\pm", "\u00b1").replace("\\times", "\u00d7").replace("\\%", "%")


# ------------------------------------------------------------- docx helpers
def set_rpr(run, bold=False, italic=False, code=False, sup=False, size=None):
    if bold: run.bold = True
    if italic: run.italic = True
    if sup: run.font.superscript = True
    if code:
        run.font.name = "Courier New"
        rpr = run._r.get_or_add_rPr()
        rf = rpr.find(qn("w:rFonts"))
        rf.set(qn("w:hAnsi"), "Courier New"); rf.set(qn("w:cs"), "Courier New")
        run.font.size = Pt(size or 9)
    elif size:
        run.font.size = Pt(size)


def add_inlines(par, inl, bold=False, italic=False, size=None):
    for x in inl:
        t = x["t"]
        if t == "Str":
            r = par.add_run(x["c"]); set_rpr(r, bold, italic, size=size)
        elif t in ("Space", "SoftBreak"):
            r = par.add_run(" "); set_rpr(r, bold, italic, size=size)
        elif t == "LineBreak":
            r = par.add_run(); r.add_break()
        elif t == "Strong":
            add_inlines(par, x["c"], True, italic, size)
        elif t == "Emph":
            add_inlines(par, x["c"], bold, True, size)
        elif t == "Code":
            r = par.add_run(x["c"][1]); set_rpr(r, bold, italic, code=True, size=(size or 10) - 1)
        elif t == "Quoted":
            q = "\u201c\u201d" if x["c"][0]["t"] == "DoubleQuote" else "\u2018\u2019"
            r = par.add_run(q[0]); set_rpr(r, bold, italic, size=size)
            add_inlines(par, x["c"][1], bold, italic, size)
            r = par.add_run(q[1]); set_rpr(r, bold, italic, size=size)
        elif t == "Math":
            r = par.add_run(math_text(x["c"][1])); set_rpr(r, bold, italic, size=size)
        elif t in ("Link", "Span"):
            inner = x["c"][1]
            add_inlines(par, inner, bold, italic, size)
        elif t == "Superscript":
            for y in x["c"]:
                r = par.add_run(plain(y) if False else plain([y])); set_rpr(r, bold, italic, sup=True, size=size)
        elif t == "Note":
            pass
        else:
            r = par.add_run(plain([x])); set_rpr(r, bold, italic, size=size)


def new_par(doc, style, text=None):
    p = doc.add_paragraph(style=style)
    if text:
        p.add_run(text)
    return p


def set_ind(p, left=None, first=None, hanging=None):
    pf = p.paragraph_format
    if left is not None: pf.left_indent = Emu(int(left * 635))
    if first is not None: pf.first_line_indent = Emu(int(first * 635))
    if hanging is not None: pf.first_line_indent = Emu(-int(hanging * 635))


def cell_borders(cell, top=None, bottom=None):
    tcPr = cell._tc.get_or_add_tcPr()
    b = OxmlElement("w:tcBorders")
    for edge, sz in (("top", top), ("bottom", bottom)):
        if sz:
            e = OxmlElement(f"w:{edge}")
            e.set(qn("w:val"), "single"); e.set(qn("w:sz"), str(sz))
            e.set(qn("w:space"), "0"); e.set(qn("w:color"), "000000")
            b.append(e)
    tcPr.append(b)


class Builder:
    def __init__(self, template, mode, figdir):
        self.doc = Document(template)
        self.mode = mode
        self.figdir = figdir
        self.fig_n = 0
        body = self.doc.element.body
        for el in list(body):
            if el.tag != qn("w:sectPr"):
                body.remove(el)
        # drop template sample chart + external links from the package
        for rid, rel in list(self.doc.part.rels.items()):
            if rel.reltype.endswith("/chart") or rel.reltype.endswith("/hyperlink"):
                self.doc.part.drop_rel(rid)
        self.after_special = True  # next paragraph is a first paragraph
        self.sources = None

    # -- front matter
    def front(self, abstract):
        d = self.doc
        new_par(d, "papertitle", TITLE)
        if self.mode == "author":
            p = new_par(d, "author", AUTHOR_NAME)
            r = p.add_run("1"); r.font.superscript = True
            p = new_par(d, "address")
            r = p.add_run("1"); r.font.superscript = True
            p.add_run(" " + AUTHOR_ADDR)
            p.add_run().add_break()
            p.add_run(AUTHOR_EMAIL)
        p = new_par(d, "abstract")
        p.paragraph_format.space_after = Pt(0); p.paragraph_format.first_line_indent = Emu(0)
        r = p.add_run("Abstract. "); r.bold = True
        p.add_run(abstract)
        p = new_par(d, "keywords")
        r = p.add_run("Keywords: "); r.bold = True
        p.add_run(KEYWORDS)
        self.after_special = True

    # -- blocks
    def para_style(self):
        return "p1a" if self.after_special else "Normal"

    def block(self, b, nxt=None):
        t = b["t"]
        if t == "Header":
            lvl = b["c"][0]
            p = new_par(self.doc, "heading1" if lvl == 1 else "heading2")
            ht = HEADFIX.get(plain(b["c"][2]), plain(b["c"][2]))
            p.add_run(ht)
            self.after_special = True
        elif t == "Para" or t == "Plain":
            inl = b["c"]
            txt = plain(inl)
            m = re.match(r"Table (\d+)\. ", txt)
            if m and nxt is not None and nxt["t"] == "Table":
                p = new_par(self.doc, "tablecaption")
                label = m.group(0)
                r = p.add_run(label); r.bold = True
                rest = []
                # strip the bold label inlines, keep the remainder as plain caption text
                s = plain(inl)[len(label):]
                s = re.sub(r"^\s*", "", s)
                p.add_run(s.rstrip())
                return
            p = new_par(self.doc, self.para_style())
            add_inlines(p, inl)
            self.after_special = False
        elif t == "BulletList":
            for item in b["c"]:
                p = new_par(self.doc, "Normal")
                p.paragraph_format.first_line_indent = Emu(-int(227 * 635))
                p.paragraph_format.left_indent = Emu(int(454 * 635))
                p.add_run("\u2022\u2002")
                self.item(p, item)
            self.after_special = True
        elif t == "OrderedList":
            for k, item in enumerate(b["c"][1], 1):
                p = new_par(self.doc, "Normal")
                p.paragraph_format.first_line_indent = Emu(-int(284 * 635))
                p.paragraph_format.left_indent = Emu(int(511 * 635))
                p.add_run(f"{k}.\u2002")
                self.item(p, item)
            self.after_special = True
        elif t == "Table":
            self.table(b)
            self.after_special = True
        elif t == "Figure":
            self.figure(b)
            self.after_special = True
        else:
            raise ValueError("unhandled block " + t)

    def item(self, p, blocks):
        first = True
        for bl in blocks:
            if bl["t"] in ("Para", "Plain"):
                if not first:
                    p.add_run().add_break()
                add_inlines(p, bl["c"])
            first = False

    def figure(self, b):
        self.fig_n += 1
        cap_blocks = b["c"][1][1]
        cap = plain(cap_blocks)
        img = None

        def f(x):
            nonlocal img
            if isinstance(x, dict):
                if x.get("t") == "Image": img = x["c"][2][0]
                for v in x.values(): f(v)
            elif isinstance(x, list):
                for v in x: f(v)
        f(b["c"][2])
        png = os.path.join(self.figdir, os.path.basename(img).replace(".pdf", ".png"))
        p = new_par(self.doc, "Normal")
        pf = p.paragraph_format
        pf.first_line_indent = Emu(0); pf.alignment = WD_ALIGN_PARAGRAPH.CENTER
        pf.keep_with_next = True; pf.space_before = Pt(6)
        pic = p.add_run().add_picture(png, width=Cm(10.4))
        docpr = pic._inline.find(qn("wp:docPr"))
        docpr.set("descr", cap[:240]); docpr.set("title", f"Figure {self.fig_n}")
        cp = new_par(self.doc, "figurecaption")
        r = cp.add_run(f"Fig. {self.fig_n}. "); r.bold = True
        cp.add_run(cap)
        # long captions are justified, short centred (template instruction)
        if len(cap) > 120:
            cp.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

    def table(self, b):
        head = b["c"][3][1]
        bodies = b["c"][4]
        rows = [[ [c for c in cell[4]] for cell in r[1]] for r in head]
        for bd in bodies:
            for r in bd[3]:
                rows.append([[c for c in cell[4]] for cell in r[1]])
        ncol = len(rows[0])
        texts = [[plain(c) for c in r] for r in rows]
        # column widths proportional to sqrt of longest cell, within text width
        total = 6918
        w = [max(len(t[i]) for t in texts) for i in range(ncol)]
        w = [min(max(x, 6), 80) ** 0.8 for x in w]
        widths = [int(total * x / sum(w)) for x in w]
        tbl = self.doc.add_table(rows=len(rows), cols=ncol)
        tbl.alignment = 1
        tblPr = tbl._tbl.tblPr
        lay = OxmlElement("w:tblLayout"); lay.set(qn("w:type"), "fixed"); tblPr.append(lay)
        mar = OxmlElement("w:tblCellMar")
        for side in ("left", "right"):
            e = OxmlElement(f"w:{side}"); e.set(qn("w:w"), "70"); e.set(qn("w:type"), "dxa"); mar.append(e)
        tblPr.append(mar)
        grid = tbl._tbl.tblGrid
        for gc, wd in zip(grid.findall(qn("w:gridCol")), widths):
            gc.set(qn("w:w"), str(wd))
        for i, r in enumerate(rows):
            trPr = tbl.rows[i]._tr.get_or_add_trPr()
            cs = OxmlElement("w:cantSplit"); trPr.append(cs)
            if i == 0 and len(rows) > 5:
                th = OxmlElement("w:tblHeader"); trPr.append(th)
            for j, cell in enumerate(r):
                c = tbl.cell(i, j)
                c.width = Emu(widths[j] * 635)
                p = c.paragraphs[0]
                p.style = self.doc.styles["Normal"]
                p.paragraph_format.first_line_indent = Emu(0)
                p.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.LEFT
                p.paragraph_format.keep_with_next = (i < min(2, len(rows) - 1)) if len(rows) > 5 else (i < len(rows) - 1)
                for k, bl in enumerate(cell):
                    if k:
                        p.add_run().add_break()
                    add_inlines(p, bl["c"], bold=(i == 0), size=9)
                if i == 0:
                    cell_borders(c, top=12, bottom=6)
                if i == len(rows) - 1:
                    cell_borders(c, bottom=12) if i else None
        # blank spacer paragraph keeps the next paragraph from touching the rule
        sp = new_par(self.doc, "Normal")
        sp.paragraph_format.space_after = Pt(2)
        sp.paragraph_format.first_line_indent = Emu(0)
        for r_ in sp.runs: pass
        sp.paragraph_format.line_spacing = Pt(4)

    # -- back matter
    def declarations(self, decl, refs):
        for lab, txt in decl:
            p = new_par(self.doc, "p1a")
            p.paragraph_format.space_before = Pt(3)
            r = p.add_run(lab + " "); r.bold = True
            if isinstance(txt, list):
                add_inlines(p, txt)
            else:
                p.add_run(txt)
        p = new_par(self.doc, "heading1")
        # References: unnumbered
        p.text = "References"
        numpr = OxmlElement("w:numPr"); nid = OxmlElement("w:numId"); nid.set(qn("w:val"), "0"); numpr.append(nid)
        p._p.get_or_add_pPr().append(numpr)
        p.paragraph_format.left_indent = Emu(0); p.paragraph_format.first_line_indent = Emu(0)
        for ref in refs:
            q = new_par(self.doc, "referenceitem")
            numpr = OxmlElement("w:numPr"); nid = OxmlElement("w:numId"); nid.set(qn("w:val"), "0"); numpr.append(nid)
            q._p.get_or_add_pPr().append(numpr)
            q.paragraph_format.left_indent = Emu(int(227 * 635)); q.paragraph_format.first_line_indent = Emu(-int(227 * 635))
            add_inlines(q, ref)
        if self.sources is not None:
            q = new_par(self.doc, "referenceitem")
            numpr = OxmlElement("w:numPr"); nid = OxmlElement("w:numId"); nid.set(qn("w:val"), "0"); numpr.append(nid)
            q._p.get_or_add_pPr().append(numpr)
            q.paragraph_format.space_before = Pt(4)
            add_inlines(q, self.sources)

    def core(self, author):
        cp = self.doc.core_properties
        cp.author = author; cp.last_modified_by = author
        cp.title = TITLE
        cp.subject = ""; cp.keywords = ""; cp.comments = ""; cp.category = ""
        now = datetime.datetime.now(datetime.timezone.utc).replace(microsecond=0, tzinfo=None)
        cp.created = now; cp.modified = now; cp.revision = 1
        # app.xml: remove template company/manager strings if present
        return


def split_back(src_tex):
    """Return (declaration paragraphs as pandoc inlines keyed by label, reference inlines)."""
    return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--template", required=True)
    ap.add_argument("--body", required=True)
    ap.add_argument("--back", required=True, help="declarations+references tex")
    ap.add_argument("--abstract", required=True)
    ap.add_argument("--figdir", required=True)
    ap.add_argument("--outdir", required=True)
    a = ap.parse_args()
    os.makedirs(a.outdir, exist_ok=True)
    blocks = pandoc_ast(a.body)
    back = pandoc_ast(a.back)
    abstract = open(a.abstract, encoding="utf8").read().strip()

    # back matter: paragraphs starting with a bold label are declarations;
    # remaining paragraphs are references
    decl, refs = [], []
    for b in back:
        if b["t"] != "Para":
            continue
        inl = b["c"]
        if inl and inl[0]["t"] == "Strong":
            lab = plain(inl[0]["c"]).strip()
            rest = inl[1:]
            while rest and rest[0]["t"] == "Space":
                rest = rest[1:]
            decl.append((lab, rest))
        else:
            refs.append(inl)

    for mode in ("author", "blind"):
        bu = Builder(a.template, mode, a.figdir)
        bu.front(abstract)
        for i, b in enumerate(blocks):
            nxt = blocks[i + 1] if i + 1 < len(blocks) else None
            bu.block(b, nxt)
        dd = {lab.rstrip("."): rest for lab, rest in decl}
        d = []
        d.append(("Data availability.", dd["Data availability"]))
        d.append(("Code availability.",
                  "Code and figure-generation scripts are available at " + CODE_URL + "."
                  if mode == "author" else "Code and figure-generation scripts are held in a replication package that is not linked in this review version."))
        d.append(("Ethics and privacy.", dd["Ethics and privacy"]))
        d.append(("Author contributions.",
                  "Sole author. Conceptualisation, data curation, formal analysis, investigation, "
                  "methodology, pre-registration, software, validation, visualisation, writing "
                  "\u2013 original draft, writing \u2013 review and editing: G. A. K. N. Jetty."
                  if mode == "author" else
                  "Sole author; the author performed all contributor roles."))
        ack = ("Funding: " + plain(dd["Funding"]) + " Use of generative AI: " + plain(dd["Use of AI tools"]))
        d.append(("Acknowledgments." if mode == "author" else "Funding and use of generative AI.", ack))
        d.append(("Disclosure of Interests.", plain(dd["Competing interests"])))
        bu.sources = [x for (l, x) in decl if l.startswith("Data and software sources")]
        bu.sources = ([{"t": "Strong", "c": [{"t": "Str", "c": "Data and software sources (not academic references)."}]},
                       {"t": "Space"}] + bu.sources[0]) if bu.sources else None
        bu.declarations(d, refs)
        bu.core(AUTHOR_NAME if mode == "author" else "")
        name = "IAMOT2027_AUTHOR_MANUSCRIPT.docx" if mode == "author" else "IAMOT2027_BLIND_MANUSCRIPT.docx"
        bu.doc.save(os.path.join(a.outdir, name))
        print("wrote", name, file=sys.stderr)


if __name__ == "__main__":
    main()
