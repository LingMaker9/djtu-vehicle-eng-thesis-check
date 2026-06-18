#!/usr/bin/env python3
"""
Validates a Markdown thesis draft against DJTU formatting rules.

Usage:
    python validate.py <path/to/draft.md>

SECURITY: Warning messages report line numbers only.
          No content from the draft file is echoed into output.
"""

import sys
import re
from pathlib import Path

SCRIPT_DIR = Path(__file__).parent
GLOSS_FILE = SCRIPT_DIR / "../references/glossary.md"

ERRORS: list[str] = []
WARNS:  list[str] = []

def error(msg: str): ERRORS.append(f"[ERROR] {msg}")
def warn(msg:  str): WARNS.append( f"[WARN]  {msg}")


# ── Required H1 sections in order ─────────────────────────────────────────────

REQUIRED_H1 = [
    ("摘要",     "abstract"),
    ("绪论",     "introduction"),
    ("结论",     "conclusion"),
    ("参考文献", "references"),
    ("致谢",     "acknowledgements"),
]


def _norm_heading(line: str) -> str:
    """Strip # markers, leading chapter numbers, spaces. Return lowercase."""
    text = re.sub(r'^#+\s*', '', line).strip()
    text = re.sub(r'^\d+[\.\s]*', '', text)
    return text.lower().replace(" ", "").replace("　", "")


# ── Load glossary ──────────────────────────────────────────────────────────────

def load_glossary_terms(gloss_path: Path) -> list[str]:
    terms = []
    if not gloss_path.exists():
        warn(f"Glossary not found: {gloss_path}. Skipping term check.")
        return terms
    for line in gloss_path.read_text(encoding="utf-8").splitlines():
        m = re.match(r"^\|\s+\*\*(.+?)\*\*", line)
        if m:
            terms.append(m.group(1))
    return terms


# ── Checks ────────────────────────────────────────────────────────────────────

def check_title_block(lines: list[str]):
    required_fields = ["学生姓名", "导师", "专业名称", "学号"]
    meta_text = "\n".join(lines[:50])
    for field in required_fields:
        if field not in meta_text:
            warn(f"Cover field '{field}' not found in first 50 lines.")


def check_section_order(lines: list[str]):
    found: list[int] = []

    for line in lines:
        if not line.startswith("# "):
            continue
        key = _norm_heading(line)
        for idx, (cn, en) in enumerate(REQUIRED_H1):
            if idx in found:
                continue
            if cn in key or en in key:
                found.append(idx)

    for i in range(1, len(found)):
        if found[i] < found[i - 1]:
            cn, _ = REQUIRED_H1[found[i]]
            error(f"Section '{cn}' is out of order.")

    for idx, (cn, en) in enumerate(REQUIRED_H1):
        if idx not in found:
            warn(f"Required section '{cn}' (or '{en}') not found.")


def check_heading_hierarchy(lines: list[str]):
    has_h2 = False
    for i, line in enumerate(lines, 1):
        if line.startswith("## "):
            has_h2 = True
        if line.startswith("### ") and not has_h2:
            error(f"Line {i}: H3 heading appears before any H2 heading.")
        if re.match(r"^#{4,}\s", line):
            warn(f"Line {i}: Heading depth > H3 is not permitted by DJTU spec.")


def check_figure_captions(lines: list[str]):
    fig_pat = re.compile(r'^图\s*\d+\.\d+\s+\S')
    for i, line in enumerate(lines, 1):
        if not line.strip().startswith("!["):
            continue
        for j in range(i, min(i + 4, len(lines))):
            nxt = lines[j].strip()
            if nxt:
                if not fig_pat.match(nxt):
                    # Report line number only — do NOT echo draft content
                    warn(f"Line {i}: Image not followed by '图X.X 图名' caption "
                         f"(caption check at line {j + 1}).")
                break


def check_table_captions(lines: list[str]):
    tab_pat = re.compile(r'^表\s*\d+\.\d+\s+\S')
    for i, line in enumerate(lines, 1):
        if not re.match(r'^\|[^-|]', line):
            continue
        found_caption = False
        for j in range(i - 2, max(i - 7, -1), -1):
            if j < 0:
                break
            prev = lines[j].strip()
            if not prev:
                continue
            if prev.startswith("|"):
                break
            if tab_pat.match(prev) or re.match(r'^Tab\.', prev):
                found_caption = True
            break
        if not found_caption:
            warn(f"Line {i}: Table row not preceded by '表X.X 表名' caption.")


def check_citations(lines: list[str]):
    for i, line in enumerate(lines, 1):
        bad = re.findall(r'\([A-Za-z][A-Za-z\s,\.]+\d{4}\)', line)
        if bad:
            warn(f"Line {i}: {len(bad)} possible author-year citation(s) found. "
                 "DJTU requires [n] superscript format.")


def check_references_section(lines: list[str]):
    in_refs = False
    found   = False
    for i, line in enumerate(lines, 1):
        if line.startswith("#"):
            key = _norm_heading(line)
            if "参考文献" in key or "references" in key:
                in_refs = True
                found   = True
                continue
            else:
                in_refs = False
        if in_refs and line.strip().startswith("["):
            if not re.match(r'^\[\d+\]', line.strip()):
                warn(f"Line {i}: Reference entry does not start with '[n]' numbering.")
    if not found:
        error("No references section found ('# 参 考 文 献' heading required).")


def check_word_counts(text: str, lines: list[str]):
    abstract_lines: list[str] = []
    in_abstract = False
    for line in lines:
        if line.startswith("# "):
            key = _norm_heading(line)
            if "摘要" in key:
                in_abstract = True
                continue
            elif in_abstract:
                break
        if in_abstract:
            abstract_lines.append(line)

    cn_abstract = len(re.sub(r'[^一-鿿]', '', "\n".join(abstract_lines)))
    if cn_abstract > 0 and not (500 <= cn_abstract <= 800):
        warn(f"Chinese abstract: {cn_abstract} CJK chars. Spec requires 500–800.")

    total_cn = len(re.sub(r'[^一-鿿]', '', text))
    if 0 < total_cn < 10000:
        warn(f"Total CJK characters: ~{total_cn}. "
             "A complete thesis should contain ~30 000–50 000 characters.")


def check_glossary_consistency(text: str, terms: list[str]):
    for term in terms:
        if term.lower() not in text.lower():
            continue
        if not re.search(rf"{re.escape(term)}\s*[（(]", text, re.IGNORECASE):
            warn(f"Term '{term}' used but may not be introduced with its abbreviation on first use.")


# ── Main ──────────────────────────────────────────────────────────────────────

def main():
    if len(sys.argv) < 2:
        print("Usage: python validate.py <draft.md>")
        sys.exit(1)

    draft_path = Path(sys.argv[1]).resolve()
    if not draft_path.exists():
        print(f"[ERROR] File not found: {draft_path}")
        sys.exit(1)

    # Only read .md files — reject other extensions as a basic sanity check
    if draft_path.suffix.lower() != ".md":
        print(f"[ERROR] Expected a .md file, got: {draft_path.suffix}")
        sys.exit(1)

    text  = draft_path.read_text(encoding="utf-8")
    lines = text.splitlines()

    cn_total = len(re.sub(r'[^一-鿿]', '', text))
    print(f"Validating : {draft_path.name}")
    print(f"  Lines    : {len(lines)}")
    print(f"  CJK chars: ~{cn_total}")
    print("")

    glossary_terms = load_glossary_terms(GLOSS_FILE)

    check_title_block(lines)
    check_section_order(lines)
    check_heading_hierarchy(lines)
    check_figure_captions(lines)
    check_table_captions(lines)
    check_citations(lines)
    check_references_section(lines)
    check_word_counts(text, lines)
    check_glossary_consistency(text, glossary_terms)

    if ERRORS:
        print("\n".join(ERRORS))
        print()
    if WARNS:
        print("\n".join(WARNS))
        print()

    if not ERRORS and not WARNS:
        print("[PASS] No issues found. Run build_docx.py to generate the document.")
    elif not ERRORS:
        print(f"[PASS with warnings] 0 errors, {len(WARNS)} warning(s).")
    else:
        print(f"[FAIL] {len(ERRORS)} error(s), {len(WARNS)} warning(s). Fix errors before building.")
        sys.exit(1)

if __name__ == "__main__":
    main()
