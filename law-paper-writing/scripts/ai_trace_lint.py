#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Read-only diagnostic linter for AI writing traces and citation-boundary drift in Chinese legal drafts.

Usage:
    python3 -X utf8 scripts/ai_trace_lint.py <draft.md> [--json]

Strictly read-only: never modifies input files or writes side-effect files.
Requires only Python 3 standard library. Supports both standard Markdown footnotes
(`[^id]` / `[^id]: ...`) and `md2docx_footnotes.py` footnote blocks (`[N]` / `[脚注N]`
with trailing `# 脚注` or `## 脚注` sections).
"""
import argparse
import json
import pathlib
import re
import sys


STANCE_DILUTERS = ("值得注意的是", "既有研究表明", "学界普遍认为", "通说普遍认为")
TEMPLATE_CONNECTORS = (
    "首先", "其次", "再次", "最后", "综上所述", "不难发现", "由此可见", "总而言之",
)
EMPTY_MODIFIERS = (
    "填补空白", "首次系统考察", "首次系统梳理", "首次系统构建",
    "具有重要意义", "日益凸显", "广泛关注", "深入研究", "全面发展", "深刻影响",
)

_FN_TOKEN = r"(?:\[\^[^\]]+\]|\[(?:脚注)?[0-9]{1,3}\]|〔注[0-9]{1,3}〕|[①②③④⑤⑥⑦⑧⑨⑩⑪⑫⑬⑭⑮⑯⑰⑱⑲⑳])"

RE_FRONTMATTER = re.compile(r"\A---\r?\n.*?\r?\n---\r?\n", re.S)
RE_FENCE = re.compile(r"```.*?```", re.S)
RE_FOOTNOTE_DEF = re.compile(r"^\s*\[\^[^\]]+\]:.*$")
RE_DOCX_FN_HEADING = re.compile(r"^\s*#{1,6}\s*脚注\s*$")
RE_DOCX_FN_ENTRY = re.compile(r"^\s*\[(?:脚注)?[0-9]{1,3}\][ \t]*\S.*$")
RE_HEADING = re.compile(r"^\s*#{1,6}\s+")
RE_BLOCKQUOTE = re.compile(r"^\s*>")
RE_LONG_QUOTE = re.compile(r"“[^”\n]{7,}”")
RE_SHORT_QUOTE = re.compile(r"“[^”\n]{1,6}”")
RE_LEGAL_ABBR_PAREN = re.compile(r"（(?:以下简称|下称|简称)[^）\n]+）")
RE_DOC_NO_PAREN = re.compile(r"（[^）\n]*〔\d{2,4}〕[^）\n]*）")
RE_ANY_PAREN = re.compile(r"（[^）\n]+）")
RE_SIGNPOST = re.compile(
    r"在(?:上述|前文|厘清|明确|梳理)[^。；\n]{0,24}(?:基础上|之后|前提下)，(?:下文|本文|本节)(?:将|拟|进一步)"
)
RE_SYMMETRIC = re.compile(
    r"(?:既[^。；\n]{1,35}也[^。；\n]{1,35}更|(?:不是|并非)[^。；\n]{1,40}而是)"
)
RE_STIFF_CHARS = re.compile(r"[仍须若即]")
RE_STATE_LAW = re.compile(r"《中华人民共和国[^》\n]{2,}》")
RE_SELF_REF = re.compile(r"本文(?:认为|主张|拟|试图|旨在|并非|仅|在此|将|始终|聚焦|围绕|重点|无意|不拟|首次)")
RE_FACTOR_PROMPT = re.compile(
    r"(?:结合|综合考量|统筹考虑)[^。；\n]{1,32}(?:因素|维度|情形)[^。；\n]{0,20}(?:区分|界定|判断|划定)"
)
RE_NORM_NAME = re.compile(r"《[^》\n]+(?:法|法典|条例|规定|办法|解释|意见|决定|通知|批复|规章)》")
RE_FN_MARK = re.compile(_FN_TOKEN)
RE_SENT_TAIL_FN = re.compile(rf"^(\s*(?:”|’)?\s*{_FN_TOKEN}+)")
RE_CJK = re.compile(r"[\u4e00-\u9fff]")


def split_sentences(paragraph: str):
    parts = re.split(r"([。！？])", paragraph)
    sents = []
    i = 0
    while i < len(parts):
        chunk = parts[i]
        delim = parts[i + 1] if i + 1 < len(parts) else ""
        j = i + 2
        # Absorb trailing footnote marker or closing quote right after sentence punctuation
        tail = ""
        if j < len(parts):
            m = RE_SENT_TAIL_FN.match(parts[j])
            if m:
                tail = m.group(1)
                parts[j] = parts[j][len(tail):]
        sent = (chunk + delim + tail).strip()
        if sent:
            sents.append(sent)
        i += 2
    return sents


def _preserve_newlines(match: re.Match) -> str:
    return "\n" * match.group(0).count("\n")


def analyze_text(raw_text: str):
    text = RE_FRONTMATTER.sub(_preserve_newlines, raw_text)
    text = RE_FENCE.sub(_preserve_newlines, text)

    body_lines = []
    in_docx_fn_section = False
    for lineno, line in enumerate(text.splitlines(), 1):
        if RE_DOCX_FN_HEADING.match(line):
            in_docx_fn_section = True
            continue
        if in_docx_fn_section and RE_HEADING.match(line):
            in_docx_fn_section = False
        if in_docx_fn_section and (not line.strip() or RE_DOCX_FN_ENTRY.match(line)):
            continue
        if RE_FOOTNOTE_DEF.match(line) or RE_BLOCKQUOTE.match(line):
            continue
        body_lines.append((lineno, line))

    cjk_count = sum(len(RE_CJK.findall(line)) for _, line in body_lines)
    k_factor = max(cjk_count / 1000.0, 0.1)

    hits = {
        "stance_diluters": [],
        "template_connectors": [],
        "signpost_transitions": [],
        "symmetric_frames": [],
        "dense_stiff_sentences": [],
        "redundant_state_laws": [],
        "defensive_self_refs": [],
        "factor_prompts_without_rule": [],
        "empty_modifiers": [],
        "citation_boundary_warnings": [],
    }

    stiff_total = 0
    short_quote_total = 0
    explanatory_paren_total = 0
    colon_total = 0
    semicolon_total = 0

    for lineno, line in body_lines:
        stripped = line.strip()
        if not stripped or RE_HEADING.match(stripped):
            continue

        # Mask long direct quotes (>=7 chars inside “...”) when checking prose habits
        unquoted = RE_LONG_QUOTE.sub("“……”", stripped)

        for phrase in STANCE_DILUTERS:
            if phrase in unquoted:
                hits["stance_diluters"].append({"line": lineno, "phrase": phrase, "snippet": stripped[:90]})

        for conn in TEMPLATE_CONNECTORS:
            if conn in unquoted:
                hits["template_connectors"].append({"line": lineno, "phrase": conn, "snippet": stripped[:90]})

        for m in RE_SIGNPOST.finditer(unquoted):
            hits["signpost_transitions"].append({"line": lineno, "match": m.group(0), "snippet": stripped[:90]})

        for m in RE_SYMMETRIC.finditer(unquoted):
            hits["symmetric_frames"].append({"line": lineno, "match": m.group(0), "snippet": stripped[:90]})

        for mod in EMPTY_MODIFIERS:
            if mod in unquoted:
                hits["empty_modifiers"].append({"line": lineno, "phrase": mod, "snippet": stripped[:90]})

        for m in RE_STATE_LAW.finditer(unquoted):
            hits["redundant_state_laws"].append({"line": lineno, "law": m.group(0)})

        for m in RE_SELF_REF.finditer(unquoted):
            hits["defensive_self_refs"].append({"line": lineno, "match": m.group(0), "snippet": stripped[:90]})

        for m in RE_FACTOR_PROMPT.finditer(unquoted):
            hits["factor_prompts_without_rule"].append({"line": lineno, "match": m.group(0), "snippet": stripped[:90]})

        # Counts for density metrics
        stiff_total += len(RE_STIFF_CHARS.findall(unquoted))
        short_quote_total += len(RE_SHORT_QUOTE.findall(stripped))
        cleaned_paren = RE_DOC_NO_PAREN.sub("", RE_LEGAL_ABBR_PAREN.sub("", unquoted))
        explanatory_paren_total += len(RE_ANY_PAREN.findall(cleaned_paren))
        colon_total += unquoted.count("：")
        semicolon_total += unquoted.count("；")

        # Check sentence-level stiff-character clusters & paragraph footnote boundary drift
        sents = split_sentences(stripped)
        for s in sents:
            s_unq = RE_LONG_QUOTE.sub("“……”", s)
            stiff_in_s = RE_STIFF_CHARS.findall(s_unq)
            if len(stiff_in_s) >= 3:
                hits["dense_stiff_sentences"].append({
                    "line": lineno,
                    "count": len(stiff_in_s),
                    "chars": "".join(stiff_in_s),
                    "sentence": s[:100],
                })

        if len(sents) >= 2:
            fn_positions = [idx for idx, s in enumerate(sents) if RE_FN_MARK.search(s)]
            norm_positions = [idx for idx, s in enumerate(sents) if RE_NORM_NAME.search(s)]
            # Pattern A: earlier sentence names a legal norm without footnote, while footnote sits on a later sentence
            if norm_positions and fn_positions:
                first_norm = norm_positions[0]
                if first_norm not in fn_positions and any(fp > first_norm for fp in fn_positions):
                    hits["citation_boundary_warnings"].append({
                        "line": lineno,
                        "kind": "norm_cited_early_footnote_delayed",
                        "detail": "前句出现法律规范名称而未设注，脚注滞后挂在后续评述句末（高风险夹杂作者自评）",
                        "snippet": stripped[:110],
                    })
            # Pattern B: >=3 sentences in paragraph, only the very last sentence carries a footnote
            if len(sents) >= 3 and fn_positions == [len(sents) - 1]:
                hits["citation_boundary_warnings"].append({
                    "line": lineno,
                    "kind": "multi_sentence_paragraph_end_only_footnote",
                    "detail": f"全段共{len(sents)}句仅在段末挂注，请核查注号前是否穿插了作者推演或堆叠多观点",
                    "snippet": stripped[:110],
                })

    summary = {
        "cjk_chars": cjk_count,
        "density_per_1k_cjk": {
            "stiff_chars_仍须若即": round(stiff_total / k_factor, 2),
            "short_quotes": round(short_quote_total / k_factor, 2),
            "explanatory_parens": round(explanatory_paren_total / k_factor, 2),
            "colons": round(colon_total / k_factor, 2),
            "semicolons": round(semicolon_total / k_factor, 2),
        },
        "raw_counts": {
            "stiff_chars_仍须若即": stiff_total,
            "short_quotes": short_quote_total,
            "explanatory_parens": explanatory_paren_total,
            "colons": colon_total,
            "semicolons": semicolon_total,
            "state_prefix_laws": len(hits["redundant_state_laws"]),
            "defensive_self_refs": len(hits["defensive_self_refs"]),
        },
        "hits": hits,
    }
    return summary


def format_markdown_report(path_str: str, result: dict) -> str:
    d = result["density_per_1k_cjk"]
    c = result["raw_counts"]
    h = result["hits"]
    lines = [
        f"# AI写作痕迹与引注右边界只读体检：{path_str}",
        "",
        f"- 正文汉字数（不含代码块与脚注定义）：**{result['cjk_chars']}**",
        f"- 生硬单字（仍/须/若/即）：**{c['stiff_chars_仍须若即']}** 次（{d['stiff_chars_仍须若即']}/千字，密集句 {len(h['dense_stiff_sentences'])} 处）",
        f"- 短词双引号：**{c['short_quotes']}** 处（{d['short_quotes']}/千字）｜非简称/文号圆括号：**{c['explanatory_parens']}** 处（{d['explanatory_parens']}/千字）",
        f"- 冒号：**{c['colons']}** 处（{d['colons']}/千字）｜分号：**{c['semicolons']}** 处（{d['semicolons']}/千字）",
        f"- 含“中华人民共和国”全称法名：**{c['state_prefix_laws']}** 处（纯国内法议题建议省去冗余国号，涉外议题按需保留）",
        f"- “本文……”表态/自指：**{c['defensive_self_refs']}** 处",
        "",
        "## 重点复核项",
    ]
    sections = [
        ("引注右边界偏离/段末包揽预警", "citation_boundary_warnings", lambda x: f"L{x['line']} [{x['detail']}]：{x['snippet']}"),
        ("立场稀释与伪共识套话", "stance_diluters", lambda x: f"L{x['line']} `{x['phrase']}`：{x['snippet']}"),
        ("模板连接词", "template_connectors", lambda x: f"L{x['line']} `{x['phrase']}`（执行删词检验法）：{x['snippet']}"),
        ("无增量路标过渡句", "signpost_transitions", lambda x: f"L{x['line']} `{x['match']}`：{x['snippet']}"),
        ("整齐对称句式", "symmetric_frames", lambda x: f"L{x['line']} `{x['match']}`：{x['snippet']}"),
        ("单句密集生硬单字（≥3）", "dense_stiff_sentences", lambda x: f"L{x['line']}（含 `{x['chars']}`）：{x['sentence']}"),
        ("只列考量因素预警（核查下文有无具体区分标准）", "factor_prompts_without_rule", lambda x: f"L{x['line']} `{x['match']}`：{x['snippet']}"),
        ("空泛修饰与自评创新词", "empty_modifiers", lambda x: f"L{x['line']} `{x['phrase']}`：{x['snippet']}"),
    ]
    any_issue = False
    for title, key, fmt in sections:
        items = h[key]
        if items:
            any_issue = True
            lines.append(f"\n### {title}（{len(items)} 处）")
            for item in items[:20]:
                lines.append(f"- {fmt(item)}")
            if len(items) > 20:
                lines.append(f"- ……其余 {len(items) - 20} 处略")
    if not any_issue:
        lines.append("\n- 未检出显性高危模板套话或滞后挂注结构（仍须结合原文完成实质论证与引注核查）。")
    return "\n".join(lines)


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description="Read-only linter for AI writing traces and citation boundary drift.")
    parser.add_argument("path", help="Path to Markdown or plain-text draft file (read-only).")
    parser.add_argument("--json", action="store_true", help="Output structured JSON instead of Markdown.")
    args = parser.parse_args()

    target = pathlib.Path(args.path)
    if not target.is_file():
        print(f"Error: file not found: {target}", file=sys.stderr)
        sys.exit(2)

    raw_text = target.read_text(encoding="utf-8")
    result = analyze_text(raw_text)
    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print(format_markdown_report(str(target), result))


if __name__ == "__main__":
    main()
