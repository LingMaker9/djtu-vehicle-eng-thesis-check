# DJTU Master's Thesis Formatting Specification

> Extracted directly from the official DJTU thesis template (模板.docx) comments — Author: HY.
> All values below are authoritative. `scripts/validate.py` and `scripts/build_docx.py` parse this file.

---

## 1. Page Layout

- Paper size: A4 (297 mm × 210 mm)
- Top margin: `2.5 cm`
- Bottom margin: `2.0 cm`
- Left margin: `2.0 cm`
- Right margin: `2.0 cm`
- Header distance from edge: `1.6 cm`
- Footer distance from edge: `1.5 cm`

### Header

- Front matter (Abstract → TOC): header shows current chapter title
- Main body odd pages: current chapter title
- Main body even pages: `大连交通大学学术学位硕士学位论文`
- Font: SimSun (CJK) / Times New Roman (Latin), 小五号 (9pt), centered
- Header underline: bold double-line (thick on top, 1.5pt)

### Page Numbers

- Front matter (Abstract → TOC): uppercase Roman numerals — I, II, III …
- Main body (from Chapter 1 onward): Arabic numerals starting from 1, continuous to end
- Position: bottom center; font: Times New Roman, 小五号 (9pt)
- No decorative lines (e.g., `－`) around the page number

---

## 2. Cover Page

### Classification & School Code Line

- Font: SimSun (CJK) / Times New Roman (Latin), 四号 (14pt)
- Alignment: justified; left indent: 0.56 cm; line spacing: 1.25×
- Student ID: **required**; Classification number per 《中国图书资料分类法》

### "硕士学位论文" Title Text

- Font: SimSun, 小初 (36pt)
- Alignment: distributed; first-line indent: 1.84 cm; right indent: 1.97 cm
- Line spacing: single
- Thesis length: 30 000 – 50 000 Chinese characters

### Chinese Thesis Title

- Font: SimSun, 二号 (22pt), **bold**
- Alignment: centered; line spacing: 1.25×; spacing before/after: 0
- Disable "snap to grid"
- Max 25 Chinese characters; no subtitles

### English Thesis Title

- Font: Times New Roman, 二号 (22pt), **bold**
- Alignment: centered; line spacing: 1.25×; spacing before/after: 0
- Disable "snap to grid"

### Info Table (Student Name, Supervisor, etc.)

- Label cells: SimHei (黑体), 四号 (14pt), distributed alignment; line spacing: fixed 28pt
- Content cells: SimSun, 四号 (14pt), centered alignment; line spacing: fixed 28pt

---

## 3. Abstract

### Chinese Abstract Heading (摘  要)

- New page; font: SimHei / Times New Roman, 小三号 (15pt)
- Alignment: centered; outline level: Heading 1; no indent
- Spacing after: 11pt; line spacing: 1.5×
- Two spaces between the two characters (摘  要)

### Chinese Abstract Body

- Font: SimSun / Times New Roman, 小四号 (12pt)
- Alignment: justified; first-line indent: 2 characters; left/right indent: 0
- Spacing before/after: 0; line spacing: 1.25×
- Disable "snap to grid"
- Length: 500 – 800 Chinese characters

### Chinese Keywords (关键词)

- Label "关键词：": SimHei, 小四号 (12pt), **bold**
- Keyword text: SimHei / Times New Roman, 小四号 (12pt)
- Alignment: justified; no indent; spacing before/after: 0; line spacing: 1.25×
- Separator: Chinese semicolon `；`; no punctuation after last keyword
- Count: 3 – 5 keywords
- One blank line above the keyword line

### English Abstract Heading (ABSTRACT)

- New page; font: Times New Roman, 小三号 (15pt)
- Alignment: centered; outline level: Heading 1; no indent
- Spacing after: 11pt; line spacing: 1.5×

### English Abstract Body

- Font: SimSun (CJK) / Times New Roman (Latin), 小四号 (12pt)
- Alignment: justified; first-line indent: 2 characters
- Spacing before/after: 0; line spacing: 1.25×
- One half-width space after each English punctuation mark within a sentence

### English Keywords (Key Words)

- Label "Key Words:": Times New Roman, 小四号 (12pt), **bold**
- Keyword text: Times New Roman, 小四号 (12pt), **bold**
- Alignment: justified; no indent; line spacing: 1.25×
- Separator: English semicolon `;`; no punctuation after last keyword
- One blank line above the keyword line

---

## 4. Table of Contents (目  录)

- New page; heading font: SimHei, 小三号 (15pt), centered; outline level: body text
- Spacing after: 11pt; line spacing: 1.25×; two spaces between characters
- TOC depth: **3 levels**
- Level 1 entry: SimSun / TNR, 小四号, justified, no first-line indent, line spacing 1.25×
- Level 2 entry: SimSun / TNR, 小四号, justified, left indent 2 chars, line spacing 1.25×
- Level 3 entry: SimSun / TNR, 小四号, justified, left indent 4 chars, line spacing 1.25×
- Page numbers: right-aligned with leader dots
- Update TOC after any content changes

---

## 5. Body Text

### Chapter Heading — H1

- New page; font: SimHei / Times New Roman, 小三号 (15pt)
- Alignment: centered; outline level: Heading 1; no indent
- Spacing after: 11pt; line spacing: 1.5×
- One space between number and title (e.g., `1 绪论`)
- Total thesis: 30 000 – 50 000 characters

### Section Heading — H2

- Font: SimHei / Times New Roman, 四号 (14pt)
- Outline level: Heading 2; alignment: justified; no indent
- Spacing before: 0.5 line; spacing after: 0; line spacing: 1.5×
- One space between number and title (e.g., `1.1 标题`)

### Subsection Heading — H3

- Font: SimHei / Times New Roman, 小四号 (12pt)
- Outline level: Heading 3; alignment: justified; no indent
- Spacing before: 0.5 line; spacing after: 0; line spacing: 1.5×
- One space between number and title (e.g., `1.1.1 标题`)
- **Maximum heading depth is H3. H4 and deeper are not permitted.**

### Body Paragraph

- Font: SimSun / Times New Roman, 小四号 (12pt)
- Alignment: justified; first-line indent: 2 characters; left/right indent: 0
- Spacing before/after: 0; line spacing: 1.25×

### Footnotes

- Font: SimSun / Times New Roman, 小五号 (9pt)
- Alignment: left; no first-line indent; line spacing: single
- Numbering style: ①②③…, restarted on each page

### Units, Symbols, and Variables

- Variables: italic; constants and units: upright (roman)
- Space between value and unit symbol: required — e.g., `10 kg`, `10 ℃`, `10 h`
- Exception: degree/minute/second — no space — e.g., `22°36′48″N`

---

## 6. Figures

- Inserted as inline (not floating); alignment: centered
- Caption position: **below** the figure, centered
- Caption font: SimSun / Times New Roman, 五号 (10.5pt)
- Alignment: centered; no first-line indent; line spacing: 1.25×
- Numbering: chapter-based — Figure 1.1, Figure 1.2, Figure 2.1 …
- Caption format: `图X.X 图名` (one space between number and name)
- No punctuation within the figure name; no punctuation at end
- One blank line between figure and text above; one blank line between caption and text below

### Sub-figures

- Each sub-figure labeled: `a）`, `b）`, `c）` … (Chinese full-width parenthesis)
- Label placed at top-left of each sub-figure
- Sub-figure names follow the main caption after a colon, separated by commas

### Figure Notes / Source

- Font: SimSun / Times New Roman, 五号 (10.5pt)
- Alignment: justified; first-line indent: 2 characters; line spacing: single

---

## 7. Tables

- Table style: **three-line table** (top border, header bottom border, bottom border)
- Table alignment: centered on page; table text: generally centered
- Caption position: **above** the table, centered
- Caption font: SimSun / Times New Roman (Roma), 五号 (10.5pt)
- Alignment: centered; no first-line indent; line spacing: 1.25×
- Numbering: chapter-based — Table 1.1, Table 2.1 …
- Caption format: `表X.X 表名` (one space between number and name)
- No punctuation within the table name; no punctuation at end
- One blank line between caption and text above; one blank line between table and text below
- Avoid large blank spaces at the bottom of a page

### Continued Tables

- When a table spans pages, repeat the table number and header on each page
- Continued caption format: `续表X.X 表名`

### Table Notes / Source

- Font: SimSun / Times New Roman, 五号 (10.5pt)
- Alignment: justified; first-line indent: 2 characters; line spacing: single

---

## 8. Equations

- Equations are numbered per chapter: `（1.1）`, `（2.3）` — Chinese full-width parentheses
- Equation number: **right-aligned** on the same line as the equation
- Paragraph spacing for equation lines: spacing before/after 6pt; line spacing: 1.5×

---

## 9. In-text Citations

- Format: Arabic numerals in square brackets — `[1]`, `[2,3]`, `[4-7]`
- Font: Times New Roman, 小五号 (9pt), **superscript**
- Author-year format (e.g., Smith 2020) is **not acceptable**

---

## 10. References Section

### Heading

- New page; font: SimHei / Times New Roman, 小三号 (15pt)
- Centered; outline level: Heading 1; no indent; spacing after: 11pt; line spacing: 1.5×
- One space between each character: `参 考 文 献`
- Disable "snap to grid"

### Reference Entries

- Font: SimSun / Times New Roman, 五号 (10.5pt)
- Alignment: justified; no indent; spacing before/after: 0; line spacing: 1.25×
- One space between number and content
- All punctuation: half-width followed by a space
- Standard: **GB/T 7714-2015**
- Minimum: **30 references**, must include a certain number of foreign-language journal articles

---

## 11. Required Section Order

Sections must appear in this order. `validate.py` checks headings against this list.

- `摘要` / `abstract`
- `关键词` / `key words`
- `目录` / `table of contents`
- `绪论` / `introduction` (Chapter 1)
- *(body chapters)*
- `结论` / `conclusion`
- `参考文献` / `references`
- `附录` / `appendix` *(optional)*
- `攻读硕士学位期间的科研成果` / `research achievements`
- `致谢` / `acknowledgements`

---

## 12. Back Matter

### Conclusion (结  论)

- New page; SimHei / TNR, 小三号, centered, H1 level
- Spacing after: 11pt; line spacing: 1.5×; two spaces between characters

### Appendix (附录A 标题)

- Heading: SimHei / TNR, 小三号, centered, H1 level; spacing after: 11pt; 1.5× spacing
- Disable "snap to grid"
- Body: SimSun / TNR, 小四号, justified, first-line indent 2 chars, 1.25× spacing

### Research Achievements (攻读硕士学位期间的科研成果)

- Heading: SimHei / TNR, 小三号, centered, H1 level; spacing after: 11pt; 1.5× spacing
- Body: SimSun / TNR, 小四号, justified, first-line indent 2 chars, 1.25× spacing

### Acknowledgements (致  谢)

- New page; SimHei / TNR, 小三号, centered, H1 level
- Spacing after: 11pt; line spacing: 1.5×; two spaces between characters
- Body: SimSun / TNR, 小四号, justified, first-line indent 2 chars, 1.25× spacing
