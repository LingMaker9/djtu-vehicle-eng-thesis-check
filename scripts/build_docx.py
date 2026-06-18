#!/usr/bin/env python3
"""
Converts a validated Markdown thesis draft to a DJTU-formatted .docx.

Usage:
    python build_docx.py <path/to/draft.md> <path/to/output.docx>

All style values are hardcoded from references/formatting-spec.md.
"""

import sys
from pathlib import Path

try:
    import pypandoc
    from docx import Document
    from docx.shared import Pt, Cm, RGBColor
    from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
    from docx.oxml.ns import qn
    from docx.oxml import OxmlElement
except ImportError:
    print("[ERROR] Missing Python packages. Run: bash scripts/check_env.sh")
    sys.exit(1)

# ── DJTU spec constants (source: references/formatting-spec.md) ───────────────

MARGIN_TOP_CM    = 2.5   # 上边距
MARGIN_BOTTOM_CM = 2.0   # 下边距
MARGIN_LEFT_CM   = 2.0   # 左边距
MARGIN_RIGHT_CM  = 2.0   # 右边距

FONT_LATIN_BODY    = "Times New Roman"
FONT_CJK_BODY      = "SimSun"    # 宋体
FONT_LATIN_HEADING = "Times New Roman"
FONT_CJK_HEADING   = "SimHei"    # 黑体

SIZE_BODY_PT = 12    # 小四号
SIZE_H1_PT   = 15    # 小三号
SIZE_H2_PT   = 14    # 四号
SIZE_H3_PT   = 12    # 小四号

INDENT_BODY_PT   = 24   # 首行缩进2字符 = 2×12pt
SPACING_BODY     = 1.25  # 多倍行距1.25（正文）
SPACING_HEADING  = 1.5   # 1.5倍行距（标题）
H_SPACE_AFTER_PT = 11    # 段后11磅


# ── XML helpers for CJK font (python-docx has no direct API for w:eastAsia) ──

def _set_cjk_font_on_style(style, cjk_font: str):
    """Set w:eastAsia on a style element's w:rPr/w:rFonts."""
    rPr = style.element.find(qn('w:rPr'))
    if rPr is None:
        rPr = OxmlElement('w:rPr')
        style.element.append(rPr)
    rFonts = rPr.find(qn('w:rFonts'))
    if rFonts is None:
        rFonts = OxmlElement('w:rFonts')
        rPr.insert(0, rFonts)
    rFonts.set(qn('w:eastAsia'), cjk_font)
    rFonts.set(qn('w:cs'),       cjk_font)


def _set_cjk_font_on_run(run, cjk_font: str):
    """Set w:eastAsia on a run's w:rPr/w:rFonts."""
    rPr = run._r.find(qn('w:rPr'))
    if rPr is None:
        rPr = OxmlElement('w:rPr')
        run._r.insert(0, rPr)
    rFonts = rPr.find(qn('w:rFonts'))
    if rFonts is None:
        rFonts = OxmlElement('w:rFonts')
        rPr.insert(0, rFonts)
    rFonts.set(qn('w:eastAsia'), cjk_font)
    rFonts.set(qn('w:cs'),       cjk_font)


def _set_line_spacing(pf, multiple: float):
    pf.line_spacing_rule = WD_LINE_SPACING.MULTIPLE
    pf.line_spacing      = multiple


# ── Style application ─────────────────────────────────────────────────────────

def apply_styles(doc: Document):

    # 1. Page margins
    for section in doc.sections:
        section.top_margin    = Cm(MARGIN_TOP_CM)
        section.bottom_margin = Cm(MARGIN_BOTTOM_CM)
        section.left_margin   = Cm(MARGIN_LEFT_CM)
        section.right_margin  = Cm(MARGIN_RIGHT_CM)

    # 2. Named style overrides (latin font + size + bold + CJK font)
    style_map = {
        #  name          size_pt          latin               cjk               bold
        "Normal":    (SIZE_BODY_PT, FONT_LATIN_BODY,    FONT_CJK_BODY,    False),
        "Heading 1": (SIZE_H1_PT,   FONT_LATIN_HEADING, FONT_CJK_HEADING, True),
        "Heading 2": (SIZE_H2_PT,   FONT_LATIN_HEADING, FONT_CJK_HEADING, True),
        "Heading 3": (SIZE_H3_PT,   FONT_LATIN_HEADING, FONT_CJK_HEADING, True),
    }
    styles_by_name = {s.name: s for s in doc.styles}
    for name, (size, latin, cjk, bold) in style_map.items():
        st = styles_by_name.get(name)
        if st is None:
            continue
        st.font.name      = latin
        st.font.size      = Pt(size)
        st.font.bold      = bold
        st.font.color.rgb = RGBColor(0, 0, 0)
        _set_cjk_font_on_style(st, cjk)

    # 3. Paragraph-level pass: alignment, indent, spacing, page-break, run fonts
    for para in doc.paragraphs:
        sname = para.style.name if para.style else ""
        pf    = para.paragraph_format

        if sname == "Heading 1":
            pf.alignment         = WD_ALIGN_PARAGRAPH.CENTER
            pf.first_line_indent = Pt(0)
            pf.left_indent       = Pt(0)
            pf.space_before      = Pt(0)
            pf.space_after       = Pt(H_SPACE_AFTER_PT)
            pf.page_break_before = True        # 另起一页
            _set_line_spacing(pf, SPACING_HEADING)
            for run in para.runs:
                run.font.size = Pt(SIZE_H1_PT)
                run.bold      = True
                _set_cjk_font_on_run(run, FONT_CJK_HEADING)

        elif sname == "Heading 2":
            pf.alignment         = WD_ALIGN_PARAGRAPH.JUSTIFY
            pf.first_line_indent = Pt(0)
            pf.left_indent       = Pt(0)
            pf.space_before      = Pt(6)       # 段前0.5行 ≈ 6pt
            pf.space_after       = Pt(0)
            pf.page_break_before = False
            _set_line_spacing(pf, SPACING_HEADING)
            for run in para.runs:
                run.font.size = Pt(SIZE_H2_PT)
                run.bold      = True
                _set_cjk_font_on_run(run, FONT_CJK_HEADING)

        elif sname == "Heading 3":
            pf.alignment         = WD_ALIGN_PARAGRAPH.JUSTIFY
            pf.first_line_indent = Pt(0)
            pf.left_indent       = Pt(0)
            pf.space_before      = Pt(6)
            pf.space_after       = Pt(0)
            pf.page_break_before = False
            _set_line_spacing(pf, SPACING_HEADING)
            for run in para.runs:
                run.font.size = Pt(SIZE_H3_PT)
                run.bold      = True
                _set_cjk_font_on_run(run, FONT_CJK_HEADING)

        else:
            if not para.text.strip():
                continue
            pf.alignment         = WD_ALIGN_PARAGRAPH.JUSTIFY
            pf.first_line_indent = Pt(INDENT_BODY_PT)  # 首行缩进2字符
            pf.left_indent       = Pt(0)
            pf.right_indent      = Pt(0)
            pf.space_before      = Pt(0)
            pf.space_after       = Pt(0)
            _set_line_spacing(pf, SPACING_BODY)
            for run in para.runs:
                run.font.name = FONT_LATIN_BODY
                run.font.size = Pt(SIZE_BODY_PT)
                _set_cjk_font_on_run(run, FONT_CJK_BODY)


# ── Build ─────────────────────────────────────────────────────────────────────

def build(draft_path: Path, output_path: Path):
    print(f"Building: {draft_path.name} → {output_path}")
    print(f"  Body    : {FONT_CJK_BODY}/{FONT_LATIN_BODY}  {SIZE_BODY_PT}pt  {SPACING_BODY}× spacing  indent {INDENT_BODY_PT}pt")
    print(f"  H1      : {FONT_CJK_HEADING}/{FONT_LATIN_HEADING}  {SIZE_H1_PT}pt  {SPACING_HEADING}× spacing  page-break=True")
    print(f"  H2/H3   : {SIZE_H2_PT}pt / {SIZE_H3_PT}pt")
    print(f"  Margins : T{MARGIN_TOP_CM} B{MARGIN_BOTTOM_CM} L{MARGIN_LEFT_CM} R{MARGIN_RIGHT_CM} cm")

    tmp_docx = output_path.with_suffix(".tmp.docx")
    try:
        pypandoc.convert_file(
            str(draft_path),
            "docx",
            outputfile=str(tmp_docx),
            extra_args=[
                "--toc",
                "--toc-depth=3",
                f"--resource-path={draft_path.parent}",
            ],
        )
    except Exception as e:
        print(f"[ERROR] pandoc conversion failed: {e}")
        sys.exit(1)

    doc = Document(str(tmp_docx))
    apply_styles(doc)
    doc.save(str(output_path))
    tmp_docx.unlink(missing_ok=True)

    print(f"\n[OK] Document saved: {output_path}")
    print(f"     Size: {output_path.stat().st_size // 1024} KB")


def main():
    if len(sys.argv) < 3:
        print("Usage: python build_docx.py <draft.md> <output.docx>")
        sys.exit(1)
    draft_path  = Path(sys.argv[1])
    output_path = Path(sys.argv[2])
    if not draft_path.exists():
        print(f"[ERROR] Draft not found: {draft_path}")
        sys.exit(1)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    build(draft_path, output_path)

if __name__ == "__main__":
    main()
