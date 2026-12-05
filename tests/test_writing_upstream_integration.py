from __future__ import annotations

import json
import re
import unittest
from pathlib import Path

try:
    import yaml
except ImportError:  # pragma: no cover - 缺依赖时跳过相关测试，而不是模块导入失败
    yaml = None

ROOT = Path(__file__).resolve().parents[1]
_REQUIRE_YAML = "需要 PyYAML：python3 -m pip install -r requirements-dev.txt"


class WritingUpstreamIntegrationTests(unittest.TestCase):
    @unittest.skipIf(yaml is None, _REQUIRE_YAML)
    def test_writing_skill_has_one_canonical_name(self) -> None:
        skill = ROOT / "law-paper-writing" / "SKILL.md"
        self.assertTrue(skill.is_file(), "renamed writing skill is not present")
        self.assertFalse((ROOT / "chinese-law-paper-writing").exists())
        metadata = yaml.safe_load(skill.read_text(encoding="utf-8").split("---", 2)[1])
        self.assertEqual(metadata["name"], "law-paper-writing")

    @unittest.skipIf(yaml is None, _REQUIRE_YAML)
    def test_three_skill_metadata_versions_share_date_release(self) -> None:
        bundle_version = json.loads(
            (ROOT / "bundle-release.json").read_text(encoding="utf-8")
        )["bundle_version"]
        for name in ("law-paper-writing", "legal-research-wiki", "legal-wiki-audit-repair"):
            with self.subTest(skill=name):
                text = (ROOT / name / "SKILL.md").read_text(encoding="utf-8")
                metadata = yaml.safe_load(text.split("---", 2)[1])
                self.assertEqual(metadata["metadata"]["version"], bundle_version)

    def test_new_citation_formats_are_routed_and_audited(self) -> None:
        writing = ROOT / "law-paper-writing"
        entry = (writing / "SKILL.md").read_text(encoding="utf-8")
        audit = (writing / "assets/templates/citation-audit.md").read_text(encoding="utf-8")
        for name in ("citation-format.md", "citation-format-foreign.md"):
            with self.subTest(file=name):
                self.assertTrue((writing / "references" / name).is_file())
                self.assertIn("references/" + name, entry)
        self.assertIn("适用引注体例", audit)
        self.assertIn("再次引用", audit)

    def test_review_and_abstract_rules_preserve_research_boundaries(self) -> None:
        writing = ROOT / "law-paper-writing"
        diagnostics = (writing / "references/argumentation-diagnostics.md").read_text(encoding="utf-8")
        citation = (writing / "references/citation-integrity.md").read_text(encoding="utf-8")
        journal = (writing / "references/journal-adaptation.md").read_text(encoding="utf-8")
        for section in ("研究现状与文献综述", "一致意见单列", "脚注内的批语", "方法或结果章节"):
            self.assertIn(section, diagnostics)
        self.assertIn("逐观点", citation)
        self.assertIn("程序研究", citation)
        self.assertIn("改判机制", citation)
        self.assertIn("### 内容要求", journal)
        self.assertNotIn("### 四个功能位", journal)
        self.assertIn("期刊风格观察卡", journal)
        self.assertIn("用户已确认", journal)
        self.assertTrue((writing / "assets/examples/abstract-examples.md").is_file())
        for name in ("citation-format-cases.md", "review-feedback-cases.md"):
            self.assertTrue((writing / "evals" / name).is_file())
        pressure = (writing / "evals/pressure-tests.md").read_text(encoding="utf-8")
        self.assertIn("citation-format-cases.md", pressure)
        self.assertIn("review-feedback-cases.md", pressure)
        # 用户扩展能力不是上游精简版的删除候选。
        for relative in ("references/docx-production.md", "references/empirical-case-research.md",
                         "references/multimodal-citation-format.md", "references/obsidian-knowledge-base.md"):
            self.assertTrue((writing / relative).is_file())
        requirement = (writing / "references/requirement-decomposition.md").read_text(encoding="utf-8")
        self.assertIn("期刊论文项目的展开提示", requirement)
        self.assertFalse((writing / "references/obsidian-hermes-workflow.md").exists())

    def test_citation_format_split_is_indexed(self) -> None:
        refs = ROOT / "law-paper-writing" / "references"
        volumes = [
            "citation-format.md",
            "citation-format-paper-items.md",
            "citation-format-chinese.md",
            "citation-format-legal.md",
            "citation-format-examples.md",
            "citation-format-foreign.md",
            "citation-format-foreign-other.md",
        ]
        for name in volumes:
            with self.subTest(file=name):
                self.assertTrue((refs / name).is_file(), name)
        index = (refs / "citation-format.md").read_text(encoding="utf-8")
        for name in volumes[1:]:
            self.assertIn(f"]({name})", index)
        self.assertLessEqual(len((refs / "citation-format.md").read_bytes()), 13_000)
        self.assertLessEqual(
            len((refs / "citation-format-foreign.md").read_bytes()), 11_000
        )
        # 手册第1—150条须在各分册 ##/### 标题中完整覆盖，无缺号。
        covered = set()
        for name in volumes:
            text = (refs / name).read_text(encoding="utf-8")
            for heading in re.findall(r"^#{2,3} .*$", text, re.M):
                for match in re.finditer(r"第(\d+)(?:—(\d+))?条", heading):
                    start = int(match.group(1))
                    end = int(match.group(2) or start)
                    covered.update(range(start, end + 1))
        self.assertEqual(covered, set(range(1, 151)))

    def test_v16_citation_fidelity_and_split_volume_links(self) -> None:
        writing = ROOT / "law-paper-writing"
        citation = (writing / "references/citation-integrity.md").read_text(encoding="utf-8")
        evidence = (writing / "references/evidence-and-legal-validity.md").read_text(encoding="utf-8")
        prose = (writing / "references/legal-prose.md").read_text(encoding="utf-8")
        obsidian = (writing / "references/obsidian-knowledge-base.md").read_text(encoding="utf-8")
        audit = (writing / "assets/templates/citation-audit.md").read_text(encoding="utf-8")
        pressure = (writing / "evals/pressure-tests.md").read_text(encoding="utf-8")
        fidelity_path = writing / "evals/citation-fidelity-cases.md"

        self.assertTrue(fidelity_path.is_file())
        fidelity = fidelity_path.read_text(encoding="utf-8")
        for idx in range(1, 13):
            self.assertIn(f"## C{idx} ", fidelity)
        self.assertIn("citation-fidelity-cases.md", pressure)
        self.assertIn("## 实质忠实度逆向核查", citation)
        self.assertIn("禁一注兜底无据推演", citation)
        self.assertIn("](citation-format-chinese.md)", evidence)
        self.assertIn("](citation-format-legal.md)", evidence)
        self.assertIn("合句不并款", prose)
        self.assertIn("同库异题隔离", obsidian)
        self.assertIn("## 二、正文—原文实质忠实度核查", audit)

    def test_v161_and_v17_integration_and_downstream_contracts(self) -> None:
        writing = ROOT / "law-paper-writing"
        skill_text = (writing / "SKILL.md").read_text(encoding="utf-8")
        diagnostics = (writing / "references/argumentation-diagnostics.md").read_text(encoding="utf-8")
        citation = (writing / "references/citation-integrity.md").read_text(encoding="utf-8")
        format_legal = (writing / "references/citation-format-legal.md").read_text(encoding="utf-8")
        evidence = (writing / "references/evidence-and-legal-validity.md").read_text(encoding="utf-8")
        prose = (writing / "references/legal-prose.md").read_text(encoding="utf-8")
        obsidian = (writing / "references/obsidian-knowledge-base.md").read_text(encoding="utf-8")
        workflow = (writing / "references/workflow.md").read_text(encoding="utf-8")
        empirical = (writing / "references/empirical-case-research.md").read_text(encoding="utf-8")
        docx_prod = (writing / "references/docx-production.md").read_text(encoding="utf-8")
        examples = (writing / "assets/examples/legal-prose-examples.md").read_text(encoding="utf-8")
        audit = (writing / "assets/templates/citation-audit.md").read_text(encoding="utf-8")
        checklist = (writing / "assets/templates/submission-checklist.md").read_text(encoding="utf-8")
        fidelity = (writing / "evals/citation-fidelity-cases.md").read_text(encoding="utf-8")
        pressure = (writing / "evals/pressure-tests.md").read_text(encoding="utf-8")
        trace_cases_path = writing / "evals/ai-writing-trace-cases.md"
        lint_script_path = writing / "scripts/ai_trace_lint.py"

        self.assertTrue(trace_cases_path.is_file())
        self.assertTrue(lint_script_path.is_file())
        trace_cases = trace_cases_path.read_text(encoding="utf-8")

        for idx in range(1, 17):
            self.assertIn(f"## C{idx} ", fidelity)
        for idx in range(1, 11):
            self.assertIn(f"## T{idx} ", trace_cases)
        self.assertIn("（C1—C16）", pressure)
        self.assertIn("ai-writing-trace-cases.md", pressure)
        self.assertIn("（T1—T10）", pressure)

        for marker in ("著作—案例—论文—法规与统计", "二级整理材料", "本文主张", "右边界", "ai_trace_lint.py"):
            self.assertIn(marker, skill_text)
        for marker in ("讲谱系与断裂点", "只提示方向而缺乏实质区分", "建议的落实形态按依据分三种", "方法或结果章节"):
            self.assertIn(marker, diagnostics)
        for marker in (
            "引注标号紧贴引用右边界",
            "严禁将原作者综述",
            "展开或核查“前注 n”",
            "](citation-format-chinese.md) 第48条",
            "](citation-format-legal.md) 第71条",
            "程序研究与改判机制例外",
        ):
            self.assertIn(marker, citation)
        self.assertIn("构成本文核心解释对象或关键推理依据的重要法条", format_legal)
        self.assertIn("法院实际适用的条文、裁判真正处理的争点", evidence)
        self.assertIn("来源真实可核（`VERIFIED`）不等于具有论证支撑力", evidence)
        for marker in ("删词检验法", "换词测试", "](citation-format-legal.md) 第70条", "用户已确认中文序数体例", "ai_trace_lint.py"):
            self.assertIn(marker, prose)
        self.assertIn("## 多份资料库与自建分析笔记", obsidian)
        self.assertIn("concepts/", obsidian)
        self.assertIn("## 任务路由与人机边界", workflow)
        self.assertIn("「三读—两步隔离—三查」", workflow)
        self.assertIn("规范条款对应与原件分层", empirical)
        self.assertIn("右边界", docx_prod)
        self.assertIn("## 例四：", examples)
        self.assertIn("## 例五：", examples)
        self.assertIn("引注符号紧贴所引法条或文献内容的右边界", audit)
        self.assertIn("适用引注体例", audit)
        self.assertIn("两步隔离及产出后三查", checklist)


if __name__ == "__main__":
    unittest.main()
