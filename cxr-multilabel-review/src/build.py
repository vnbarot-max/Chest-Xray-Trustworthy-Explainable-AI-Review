# -*- coding: utf-8 -*-
import os, re, html, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from docx import Document
from docx.shared import Pt, Cm, RGBColor, Emu
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING, WD_BREAK
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.section import WD_SECTION
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
from PIL import Image

from refs import REFS, METHOD_KEYS
import tables as T
import content1, content2, content3

BLOCKS = content1.BLOCKS + content2.BLOCKS + content3.BLOCKS
CIT = re.compile(r"\[\[([a-zA-Z0-9_,\s]+)\]\]")

# ---------------- citation numbering (document order) ----------------
order = []
def scan(text):
    for m in CIT.finditer(text):
        for k in m.group(1).split(","):
            k = k.strip()
            if k and k not in order:
                order.append(k)
for b in BLOCKS:
    if b[0] in ("p", "abstract", "fig"):
        scan(b[-1])
    elif b[0] == "table":
        t = T.TABLES[b[1]]
        scan(t["caption"])
        for row in t["rows"]:
            for cell in row:
                scan(cell)
num = {k: i + 1 for i, k in enumerate(order)}

missing = [k for k in order if k not in REFS]
if missing:
    raise SystemExit("Missing refs: %s" % missing)
uncited = [k for k in REFS if k not in num]
print("cited:", len(order), "uncited:", uncited)

def fmt_cites(text):
    def rep(m):
        ns = [num[k.strip()] for k in m.group(1).split(",") if k.strip()]
        # compress consecutive runs
        ns = sorted(set(ns))
        parts, i = [], 0
        while i < len(ns):
            j = i
            while j + 1 < len(ns) and ns[j + 1] == ns[j] + 1:
                j += 1
            if j - i >= 2:
                parts.append("[%d]&ndash;[%d]" % (ns[i], ns[j]))
            else:
                parts.extend("[%d]" % n for n in ns[i:j + 1])
            i = j + 1
        return ", ".join(parts)
    return CIT.sub(rep, text)

def unesc(s):
    return html.unescape(s)

TOKEN = re.compile(r"(<i>|</i>|<b>|</b>|<sup>|</sup>|<sub>|</sub>)")

def add_rich(par, text, size=None, color=None, italic_all=False, bold_all=False, font=None):
    text = fmt_cites(text)
    parts = TOKEN.split(text)
    it = bd = sup = sub = False
    for p in parts:
        if p == "<i>": it = True; continue
        if p == "</i>": it = False; continue
        if p == "<b>": bd = True; continue
        if p == "</b>": bd = False; continue
        if p == "<sup>": sup = True; continue
        if p == "</sup>": sup = False; continue
        if p == "<sub>": sub = True; continue
        if p == "</sub>": sub = False; continue
        if not p: continue
        r = par.add_run(unesc(p))
        r.italic = it or italic_all
        r.bold = bd or bold_all
        if sup: r.font.superscript = True
        if sub: r.font.subscript = True
        if size: r.font.size = Pt(size)
        if color: r.font.color.rgb = color
        if font:
            r.font.name = font
            r._element.rPr.rFonts.set(qn("w:eastAsia"), font)

def shade(cell, hexcolor):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear"); shd.set(qn("w:color"), "auto"); shd.set(qn("w:fill"), hexcolor)
    tcPr.append(shd)

def set_cell_margins(table, top=40, bottom=40, left=70, right=70):
    tblPr = table._tbl.tblPr
    mar = OxmlElement("w:tblCellMar")
    for side, val in (("top", top), ("left", left), ("bottom", bottom), ("right", right)):
        e = OxmlElement("w:" + side); e.set(qn("w:w"), str(val)); e.set(qn("w:type"), "dxa")
        mar.append(e)
    tblPr.append(mar)

def repeat_header(row):
    trPr = row._tr.get_or_add_trPr()
    e = OxmlElement("w:tblHeader"); e.set(qn("w:val"), "true")
    trPr.append(e)

def no_split(row):
    trPr = row._tr.get_or_add_trPr()
    e = OxmlElement("w:cantSplit"); e.set(qn("w:val"), "true")
    trPr.append(e)


def set_table_widths(table, widths):
    tbl = table._tbl
    tblPr = tbl.tblPr
    tblW = OxmlElement("w:tblW")
    tblW.set(qn("w:type"), "dxa"); tblW.set(qn("w:w"), str(int(sum(widths)*567)))
    tblPr.append(tblW)
    layout = OxmlElement("w:tblLayout"); layout.set(qn("w:type"), "fixed")
    tblPr.append(layout)
    grid = tbl.find(qn("w:tblGrid"))
    if grid is not None:
        for gc, w in zip(grid.findall(qn("w:gridCol")), widths):
            gc.set(qn("w:w"), str(int(w*567)))

def add_field(par, code):
    r = par.add_run()
    f1 = OxmlElement("w:fldChar"); f1.set(qn("w:fldCharType"), "begin")
    it = OxmlElement("w:instrText"); it.set(qn("xml:space"), "preserve"); it.text = code
    f2 = OxmlElement("w:fldChar"); f2.set(qn("w:fldCharType"), "end")
    r._r.append(f1); r._r.append(it); r._r.append(f2)

# ---------------- document ----------------
doc = Document()
doc.core_properties.title = "Multi-Label Classification of Chest X-Ray Findings: A Comprehensive Review of Image-Based, Text-Based and Multimodal Approaches"
doc.core_properties.author = "Vishakha Barot"
doc.core_properties.subject = "Review of multi-label chest radiograph classification"
sec = doc.sections[0]
sec.page_height, sec.page_width = Cm(29.7), Cm(21.0)
sec.top_margin = Cm(2.4); sec.bottom_margin = Cm(2.2)
sec.left_margin = Cm(2.3); sec.right_margin = Cm(2.3)
sec.header_distance = Cm(1.2); sec.footer_distance = Cm(1.1)

st = doc.styles["Normal"]
st.font.name = "Times New Roman"; st.font.size = Pt(10.5)
st.element.rPr.rFonts.set(qn("w:eastAsia"), "Times New Roman")
pf = st.paragraph_format
pf.line_spacing = 1.18; pf.space_after = Pt(5); pf.space_before = Pt(0)
pf.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

for lvl, size in ((1, 13), (2, 11.5), (3, 10.5)):
    hs = doc.styles["Heading %d" % lvl]
    hs.font.name = "Times New Roman"; hs.font.size = Pt(size); hs.font.bold = True
    hs.font.color.rgb = RGBColor(0x1F, 0x3B, 0x5C)
    hs.font.italic = (lvl == 3)
    hs.paragraph_format.space_before = Pt(11 if lvl == 1 else 8)
    hs.paragraph_format.space_after = Pt(4)
    hs.paragraph_format.keep_with_next = True
    hs.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.LEFT
    hs.element.rPr.rFonts.set(qn("w:eastAsia"), "Times New Roman")

# header / footer
sec.different_first_page_header_footer = True
hp = sec.header.paragraphs[0]
hp.text = "Multi-Label Classification of Chest X-Ray Findings: A Comprehensive Review"
hp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
for r in hp.runs:
    r.font.size = Pt(7.5); r.font.name = "Times New Roman"; r.font.color.rgb = RGBColor(0x70, 0x70, 0x70)
ffp = sec.first_page_footer.paragraphs[0]
ffp.alignment = WD_ALIGN_PARAGRAPH.CENTER
add_field(ffp, "PAGE")
for r in ffp.runs:
    r.font.size = Pt(9); r.font.name = "Times New Roman"

fp = sec.footer.paragraphs[0]
fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
add_field(fp, "PAGE")
for r in fp.runs:
    r.font.size = Pt(9); r.font.name = "Times New Roman"

# ---------------- title page ----------------
blank = doc.add_paragraph(); blank.paragraph_format.space_before = Pt(28)
p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run("REVIEW ARTICLE"); r.font.size = Pt(9.5); r.font.bold = True
r.font.color.rgb = RGBColor(0x2E, 0x6F, 0x9E)
r.font.name = "Times New Roman"
p.paragraph_format.space_after = Pt(14)

p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.line_spacing = 1.15; p.paragraph_format.space_after = Pt(14)
add_rich(p, BLOCKS[0][1], size=20, bold_all=True, color=RGBColor(0x1F, 0x3B, 0x5C), font="Times New Roman")
for r in p.runs:
    if r.font.superscript:
        r.font.size = Pt(12)

for a in BLOCKS[1][1]:
    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(1)
    r = p.add_run(a["name"]); r.font.size = Pt(12); r.font.bold = True; r.font.name = "Times New Roman"
    r = p.add_run(a["sup"]); r.font.size = Pt(9); r.font.superscript = True; r.font.name = "Times New Roman"
    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(1)
    r = p.add_run(a["role"]); r.font.size = Pt(9.5); r.italic = True; r.font.name = "Times New Roman"
    r.font.color.rgb = RGBColor(0x44, 0x44, 0x44)
    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(1)
    r = p.add_run(a["aff"]); r.font.size = Pt(9.5); r.font.name = "Times New Roman"
    r.font.color.rgb = RGBColor(0x44, 0x44, 0x44)
    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(10)
    r = p.add_run("E-mail: " + a["mail"]); r.font.size = Pt(9.5); r.font.name = "Times New Roman"

p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run("Corresponding author: Vishakha Barot")
r.font.size = Pt(9); r.font.italic = True; r.font.name = "Times New Roman"
r = p.add_run("1"); r.font.size = Pt(8); r.font.superscript = True; r.italic = True; r.font.name = "Times New Roman"

# rules
pr = p._p.get_or_add_pPr()
bdr = OxmlElement("w:pBdr"); top = OxmlElement("w:top")
top.set(qn("w:val"), "single"); top.set(qn("w:sz"), "6"); top.set(qn("w:space"), "6"); top.set(qn("w:color"), "1F3B5C")
bdr.append(top); pr.append(bdr)
p.paragraph_format.space_before = Pt(16)

# ---- abstract block on title page ----
p = doc.add_paragraph(); p.paragraph_format.space_before = Pt(14)
r = p.add_run("Abstract"); r.font.size = Pt(10.5); r.font.bold = True; r.font.name = "Times New Roman"

abs_text = [b for b in BLOCKS if b[0] == "abstract"][0][1]
p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
p.paragraph_format.left_indent = Cm(0.5); p.paragraph_format.right_indent = Cm(0.5)
p.paragraph_format.line_spacing = 1.1; p.paragraph_format.space_after = Pt(8)
p.paragraph_format.space_before = Pt(2)
add_rich(p, abs_text, size=9.5)

kw = [b for b in BLOCKS if b[0] == "keywords"][0][1]
p = doc.add_paragraph(); p.paragraph_format.left_indent = Cm(0.5); p.paragraph_format.right_indent = Cm(0.5)
p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
r = p.add_run("Keywords: "); r.font.bold = True; r.font.size = Pt(9.5); r.font.name = "Times New Roman"
add_rich(p, kw, size=9.5, italic_all=True)

doc.add_page_break()

# ---------------- body ----------------
skip = {"title", "authors", "abstract_head", "abstract", "keywords_head", "keywords"}
first_h1 = True
for b in BLOCKS:
    kind = b[0]
    if kind in skip:
        continue
    if kind == "h1":
        h = doc.add_heading(level=1)
        add_rich(h, b[1], size=13, bold_all=True, color=RGBColor(0x1F, 0x3B, 0x5C))
        for r in h.runs:
            r.font.name = "Times New Roman"
        h.paragraph_format.space_before = Pt(14 if not first_h1 else 0)
        first_h1 = False
    elif kind == "h2":
        h = doc.add_heading(level=2)
        add_rich(h, b[1], size=11.5, bold_all=True, color=RGBColor(0x1F, 0x3B, 0x5C))
        for r in h.runs:
            r.font.name = "Times New Roman"
    elif kind == "h3":
        h = doc.add_heading(level=3)
        add_rich(h, b[1], size=10.5, bold_all=True, italic_all=True, color=RGBColor(0x33, 0x33, 0x33))
        for r in h.runs:
            r.font.name = "Times New Roman"
    elif kind == "p":
        p = doc.add_paragraph()
        p.paragraph_format.first_line_indent = Cm(0.0)
        add_rich(p, b[1], size=10.5)
    elif kind == "code":
        p = doc.add_paragraph()
        p.paragraph_format.left_indent = Cm(0.6); p.paragraph_format.right_indent = Cm(0.6)
        p.paragraph_format.space_before = Pt(4); p.paragraph_format.space_after = Pt(8)
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p.paragraph_format.line_spacing = 1.0
        r = p.add_run(b[1]); r.font.name = "Consolas"; r.font.size = Pt(7.6)
        r._element.rPr.rFonts.set(qn("w:eastAsia"), "Consolas")
        pPr = p._p.get_or_add_pPr()
        shd = OxmlElement("w:shd"); shd.set(qn("w:val"), "clear"); shd.set(qn("w:fill"), "F2F4F6")
        pPr.append(shd)
    elif kind == "table":
        spec = T.TABLES[b[1]]
        cap = doc.add_paragraph()
        cap.paragraph_format.space_before = Pt(10); cap.paragraph_format.space_after = Pt(4)
        cap.paragraph_format.keep_with_next = True
        cap.alignment = WD_ALIGN_PARAGRAPH.LEFT
        add_rich(cap, spec["caption"], size=8.8, bold_all=False)
        for r in cap.runs:
            r.font.name = "Times New Roman"
        # bold the "Table n." prefix
        if cap.runs:
            cap.runs[0].bold = True

        ncol = len(spec["header"])
        table = doc.add_table(rows=1, cols=ncol)
        table.style = "Table Grid"
        table.alignment = WD_TABLE_ALIGNMENT.CENTER
        table.autofit = False
        widths = spec.get("widths")
        hdr = table.rows[0]
        repeat_header(hdr); no_split(hdr)
        for i, txt in enumerate(spec["header"]):
            c = hdr.cells[i]
            c.width = Cm(widths[i])
            c.paragraphs[0].text = ""
            pp = c.paragraphs[0]
            pp.paragraph_format.space_after = Pt(1); pp.paragraph_format.space_before = Pt(1)
            pp.alignment = WD_ALIGN_PARAGRAPH.LEFT
            r = pp.add_run(txt); r.bold = True; r.font.size = Pt(7.6); r.font.name = "Times New Roman"
            shade(c, "DCE8F2")
        rows = spec["rows"]
        if b[1] == "t1":
            rows = sorted(rows, key=lambda r: (int(r[1]), r[0]))
        keep_all = b[1] in ("t3", "t4")
        for ri, row in enumerate(rows):
            cells = table.add_row().cells
            no_split(table.rows[-1])
            for i, txt in enumerate(row):
                c = cells[i]; c.width = Cm(widths[i])
                pp = c.paragraphs[0]
                pp.paragraph_format.space_after = Pt(1); pp.paragraph_format.space_before = Pt(1)
                pp.paragraph_format.line_spacing = 1.0
                pp.alignment = WD_ALIGN_PARAGRAPH.LEFT
                add_rich(pp, txt, size=7.4)
                for r in pp.runs:
                    r.font.name = "Times New Roman"
                if keep_all and ri < len(rows) - 1:
                    pp.paragraph_format.keep_with_next = True
        set_cell_margins(table)
        set_table_widths(table, widths)
        sp = doc.add_paragraph(); sp.paragraph_format.space_after = Pt(2); sp.paragraph_format.space_before = Pt(0)
        for r in sp.runs: r.font.size = Pt(2)
    elif kind == "fig":
        path, caption = b[1], b[2]
        if not os.path.isabs(path):
            path = os.path.join(ROOT, path)
        p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(8); p.paragraph_format.space_after = Pt(3)
        p.paragraph_format.keep_with_next = True
        with Image.open(path) as im:
            w, h = im.size
        width = Cm(14.0)
        p.add_run().add_picture(path, width=width)
        cp = doc.add_paragraph()
        cp.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        cp.paragraph_format.space_after = Pt(10)
        cp.paragraph_format.line_spacing = 1.05
        add_rich(cp, caption, size=8.8)
        for r in cp.runs:
            r.font.name = "Times New Roman"
        if cp.runs:
            cp.runs[0].bold = True

# ---------------- references ----------------
h = doc.add_heading(level=1)
add_rich(h, "References", size=13, bold_all=True, color=RGBColor(0x1F, 0x3B, 0x5C))
h.paragraph_format.space_before = Pt(14)

for k in order:
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    pf = p.paragraph_format
    pf.left_indent = Cm(0.95); pf.first_line_indent = Cm(-0.95)
    pf.space_after = Pt(2.6); pf.line_spacing = 0.98
    r = p.add_run("[%d] " % num[k]); r.font.size = Pt(8.5); r.font.name = "Times New Roman"
    add_rich(p, REFS[k], size=8.5)

out = os.path.join(ROOT, "paper", "Multi-Label_CXR_Review.docx")
os.makedirs(os.path.dirname(out), exist_ok=True)
doc.save(out)
print("saved", out, "refs:", len(order))
