# /// script
# dependencies = ["python-docx"]
# ///
"""Give a pandoc-converted cover letter the same page layout as cover.pdf.

pandoc keeps the text but uses Word's default styles (larger spacing,
1-inch margins), which pushes the letter onto two pages. This sets the
margins, font and paragraph spacing to roughly match cover.tex.

Usage: uv run docx_layout.py cover.docx
"""
import sys

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.oxml.ns import qn
from docx.shared import Cm, Pt

FONT = "Times New Roman"

doc = Document(sys.argv[1])

# cover.tex: fullpage (1in) minus 0.45in at the sides and 0.7in at the top.
for section in doc.sections:
    section.left_margin = section.right_margin = Cm(1.4)
    section.top_margin = section.bottom_margin = Cm(1.2)

# cover.tex: 11pt, no indent, \parskip 4pt.
for name in ("Normal", "Body Text", "First Paragraph"):
    style = doc.styles[name]
    style.font.name = FONT
    style.font.size = Pt(11)
    style.element.rPr.rFonts.set(qn("w:eastAsia"), FONT)
    fmt = style.paragraph_format
    fmt.space_before = Pt(0)
    fmt.space_after = Pt(4)
    fmt.first_line_indent = Pt(0)
    fmt.line_spacing_rule = WD_LINE_SPACING.SINGLE

paragraphs = doc.paragraphs
# cover.tex: \hfill pushes the date to the right.
paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.RIGHT
# cover.tex: \vspace{12pt} before the signature.
paragraphs[-1].paragraph_format.space_before = Pt(12)

doc.save(sys.argv[1])
