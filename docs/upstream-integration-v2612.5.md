# 写作技能同步上游 v1.6.1 与 v1.7（v2612.5）

## 固定来源与范围

- 上游目标版本：[VictorTran1023/law-paper-writing-skill v1.7](https://github.com/VictorTran1023/law-paper-writing-skill/tree/f725a1f2e36bcc514f31b4b4e7f567318a571ebb)，提交 `f725a1f2e36bcc514f31b4b4e7f567318a571ebb`；中间版本 [v1.6.1](https://github.com/VictorTran1023/law-paper-writing-skill/tree/15a5e1950a013e9b46bc616c7ea7f6c2e47b58fb)，提交 `15a5e1950a013e9b46bc616c7ea7f6c2e47b58fb`。
- 上游差异基线：`v1.6` 标签，提交 `9e6507aed1f55946e3186a172346f9bf45860fa6`。
- 本包基线：`4de3d389de9d0deb2910ff04f7a7a1a098e348e3`（v2611.27）。本次日期版本为 `v2612.5`，机器字段 `2612.5.0`，与上游语义版本分别编号。
- 本次对 `law-paper-writing/` 完整增量同步上游 `v1.6 → v1.6.1 → v1.7` 的多库资料清点、案例条款对应、“前注”与版权页核验、生成式写作痕迹清除、核心法条关键原文入正文拆解、引注右边界与二次转引归属核验、改稿「三读—两步隔离—三查」防错漏规程、只读初筛脚本 `scripts/ai_trace_lint.py`，以及 `C13—C16`、`T1—T10` 合成评估场景；`legal-research-wiki` 与 `legal-wiki-audit-repair` 不修改任何业务规则、模板或脚本，仅随包同步版本号与文件锁。保留 MIT 许可证与原作者署名。

## 文件处置

以下路径除特别注明外均相对 `law-paper-writing/`。

| 上游变化 | 本包落点与适配处理 |
|---|---|
| `SKILL.md`（v1.6.1 + v1.7） | 同步双语简介新增触发词、参考路由（补“引言、文献综述”及 `scripts/ai_trace_lint.py` 定量初筛入口）、报缺料前四类清点、双库独立与自建笔记禁引、二级案例整理材料边界、四类缺口状态细分、学理型审阅建议改写“本文主张”、核心争点法条关键原文入正文拆解、引注紧贴右边界与防二次转引错归、DOCX 底稿/模板版式沿用及全部新增易错点；保留 `law-paper-writing` 名称、`Use when` 首句契约、宿主预检与配套技能说明，`test_wiki12c_skill_slimming.py` 写作入口上限同步调至 15,000 字节以防压缩丢规矩 |
| `references/argumentation-diagnostics.md`（v1.6.1 + v1.7） | 同步四要素学术张力、具体学术增长点、综述“讲谱系与断裂点”、案例实际适用条款类型对应、重要法条关键原文入正文拆解、禁无出处“学界普遍认为”淡化争议、禁“只列考量因素缺具体区分规则”、防流行概念拼盘标题、审阅建议落实三分法与竞争解释同步处理；完整保留本包“各部分开头”末尾的方法/结果章节保护规则 |
| `references/citation-integrity.md`（v1.6.1 + v1.7） | 同步剔除不痛不痒凑数文献与外围法条、所引文献四类属性区分、引注标号紧贴引用右边界（保留“禁一注兜底无据推演”回归标识）、重要法条原文入正文规范分析、严禁将原作者综述/批评的他人观点错归于原作者本人、“前注 n”按实质内容匹配、原书版权页版次核验及逆向核查第5—6项；第48条与第71条链接分别适配指向本包分册 `citation-format-chinese.md` 与 `citation-format-legal.md`；完整保留“程序研究与改判机制例外” |
| 上游 `references/citation-format.md` 第71条补充（v1.7） | 落入本包已拆分的 `references/citation-format-legal.md` 第71条下（重要法条属“确有必要”，关键原文入正文逐层拆解，外围背景法条从简，链回 `citation-integrity.md`），不恢复旧大文件，保持 7 分册第1—150条标题覆盖与主分册体积上限不变 |
| `references/evidence-and-legal-validity.md`（v1.6.1 + v1.7） | 同步“来源 `VERIFIED` 不等于具有论证支撑力”及案例四项核清（实际适用条文、真实争点、能证明与不能证明的范围，防跨条款类型混借）；保留 `citation-format-chinese.md` 第50条与 `citation-format-legal.md` 第84条分册链接 |
| `references/legal-prose.md`（v1.7） | 同步删路标过渡句、9词“删词检验法”、拆整齐对称模具、段尾三选一新信息标准、清理立场稀释词与万金油“换词测试”、去防守型“本文……”自指、控制非引文区“仍/须/若/即”与四类高频标点、纯国内议题省冗余“中华人民共和国”国号、教义学“行话分寸”及清除自评创新词与6个空泛修饰词；条文序数句保留本包“目标期刊要求或用户已确认中文序数体例优先”及 `citation-format-legal.md` 第70条链接；脚本命令统一加 `-X utf8` |
| 上游 `references/obsidian-hermes-workflow.md`（v1.6.1） | 对应落入本包 `references/obsidian-knowledge-base.md`：新增“多份资料库与自建分析笔记”节，衔接独立原件目录与知识库内 `raw/` 目录并查、派生文件隔离及 `concepts/`、`queries/`、`comparisons/` 等自建分析笔记禁挂论文正式脚注 |
| `references/workflow.md`（v1.7） | 同步“任务路由与人机边界”、整理材料属性定位与少数派/边界留存、实质改稿「三读—两步隔离—三查」防错漏规程（脚本命令加 `-X utf8`）及第7节交付 DOCX 真实脚注与无旧模板残留核对 |
| 本包专属 `references/empirical-case-research.md`、`references/docx-production.md` | 轻量呼应上游 v1.6.1 与 v1.7：实证细则补案例适用条款对应与二级案例简表分层边界；DOCX 交付前检查补转换真实脚注前核对引注紧贴右边界（`scripts/md2docx_footnotes.py` 代码不变） |
| `scripts/ai_trace_lint.py`（v1.7 新增） | 引入纯标准库只读初筛脚本，并作向后兼容增强：除标准 `[^id]`、`[N]`、`①` 外，支持本包 `md2docx_footnotes.py` 的 `[脚注N]`/`〔注N〕` 正文标记，并自动跳过文末 `# 脚注` / `## 脚注` 区块下的 `[N]`/`[脚注N]` 注文定义行 |
| `assets/examples/legal-prose-examples.md`、`assets/templates/citation-audit.md`、`assets/templates/submission-checklist.md`（v1.7） | 补例四、例五；引注审核模板保留本包第1部分“适用引注体例/再次引用”三项定制表述，第2部分同步右边界、二次转引归属、文献属性与重要法条拆解4项；投稿检查清单同步引注右边界、两步隔离三查及去套话排查 |
| `evals/citation-fidelity-cases.md`（v1.6.1）、`evals/ai-writing-trace-cases.md`（v1.7 新增）、`evals/pressure-tests.md` | 增补 C13—C16（合计 C1—C16）与新增 T1—T10，更新压力测试路由；写作评估场景总数由 83 项增至 97 项 |
| 上游 `README.md`、`CHANGELOG.md`、`docs/releases/1.6.1.md`、`docs/releases/1.7.md` | 不整体覆盖；按本包日期版本融入根 `README.md`、`README.en.md`、`docs/README.md`、`docs/release-v2612.5.md` 及写作 `README.md` / `CHANGELOG.md` |

## 协调后的执行口径

1. 报“材料没有”前须按“著作—案例—论文—法规与统计”排查全部已授权资料范围（含 Vault 与独立原件目录或库内 `raw/`），区分四类缺口状态；`concepts/`、`queries/`、`comparisons/` 等自建梳理页仅用于内部组织与检索，严禁挂入论文正式脚注。
2. 援引案例前核清法院实际适用的条文与真实争点，禁止将适用法律拟制条款或特殊列举条款的裁判移作一般构成要件例证；二级案例整理页不替代生效裁判文书原文直引。审阅意见提出无直接现行条文的学理方案且经判断成立时，改写为“本文主张”、交代理由并处理既有竞争方案，不伪装成法条依据，也不写成“暂作待检验方案”退回。
3. 展开“前注 n”按被支持句实质内容匹配文献，图书版次与出版年份核对原书版权页；确属整书或整篇概括提及的，按 `citation-format-chinese.md` 第48条配合“参见”可不标页码并记明理由。
4. 清理立场稀释套话、无依据“学界普遍认为”与可迁移万金油套句，对模板连接词执行“删词检验法”，段尾收束须带新推论、新局限或新转折；控制非引文区“仍/须/若/即”与四类高频标点，纯国内议题省去全文反复出现的“中华人民共和国”冗余国号；法条文献直接引语原文、双边条约全称、涉外对举的“我国《××法》”以及目标期刊或用户已确认的中文条文序数体例予以保护。
5. 作为论证支点或核心争点的重要法条，必须将关键条文原文放入正文中逐层拆解分析，不得因顾虑复制比仅挂脚注或笼统转述；引注标号紧贴所引法条或文献右边界，作者评价与推演一律移至注号之后；严禁将原作者综述或批评的他人观点错归于原作者本人，并用引领词区分支持、反例与拓展阅读属性。
6. 实质改稿执行「动笔前三读（拆原子/核原件/定联动）—内容校准与去套话润色两步物理隔离—产出后三查」，支持 Python 时可配合只读脚本 `python3 -X utf8 scripts/ai_trace_lint.py <稿件.md>` 做定量初筛（兼容标准 Markdown 脚注与 `md2docx_footnotes.py` 文末脚注区块）。
7. 完整保留本包的 DOCX 真实脚注脚本、实证与群案细则、知识库 note-level 溯源、共享自动更新器、多宿主适配与引注 7 分册结构。另两技能业务规则与脚本零改动。

## 验证边界

- `law-paper-writing/SKILL.md` 保持双语简介与触发词契约，入口体积上限在 `test_wiki12c_skill_slimming.py` 调整为 `15,000` 字节以完整容纳 `v1.6.1 + v1.7` 入口纪律（实测约 14.3 KB，低于建库与审计技能上限）。
- 引注 7 分册第1—150条标题覆盖零缺号，主分册体积上限不变；全仓 Markdown 相对链接（剔除代码围栏与行内反引号代码）逐一解析零断链。
- 修改文件统一归一为 LF 换行后运行 `tools/bump_version.py 2612.5.0 --date 2026-12-05` 与 `tools/prepare_bundle_release.py --write`，通过 `prepare_bundle_release.py --check` 指纹一致性与 Git blob 哈希对账。
- `tests/test_writing_upstream_integration.py` 与 `tests/test_script_safety.py` 增补 `v1.6.1 + v1.7` 整合断言及 `ai_trace_lint.py` 只读零副作用、长引文掩码与 `md2docx` 脚注区块兼容测试并通过；新增公开内容经私人称谓、本地路径与项目专名扫描零命中。
- 两路独立只读子代理完成上游 `v1.6..v1.7` 逐块防漏对账复核与新增代表性场景（C13—C16、T1—T10）隔离盲测复核；在 Python 3.9.6 标准库环境下执行无需外部第三方包的单元测试集并如实记录因未装 `PyYAML` / `python-docx` 跳过的可选测试边界，不将未重跑的其余历史场景记作本轮模型实测。
