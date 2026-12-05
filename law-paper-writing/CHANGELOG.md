# 更新记录

本文件记录本技能的版本与变更。自 v2610.9 起，公开版本按日期 `vYYMM.D` 编号，同日迭代加尾部序号；三技能与 Bundle 机器字段同步为 `YYMM.D.N`。历史能力代际编号原样保留，论文稿件版本不受此规则约束。变更同时更新 `SKILL.md`、锁、清单与当前 README。

## v2612.5（2026-12-05；机器字段 2612.5.0）

- 连续增量同步 [VictorTran1023/law-paper-writing-skill](https://github.com/VictorTran1023/law-paper-writing-skill) **v1.6.1**（`15a5e1950a013e9b46bc616c7ea7f6c2e47b58fb`）与 **v1.7**（`f725a1f2e36bcc514f31b4b4e7f567318a571ebb`）；另两技能业务规则与脚本不变，仅随包同步版本号与文件锁。
- 表达质感与去生成式痕迹（v1.7）：`legal-prose.md` 新增立场稀释词清理与万金油空心句“换词测试”、9 个高频模板连接词“删词检验法”、删纯路标过渡句与整齐对称模具、段尾收束“推论/局限/转折”三选一新信息标准、控制非引文区“仍/须/若/即”与四类高频标点密度、纯国内议题省去冗余“中华人民共和国”国号、清理防守型“本文……”自指与自评创新/6 个空泛修饰词（保留本包中文条文序数体例优先及 `citation-format-legal.md` 第70条链接）；`legal-prose-examples.md` 新增例四、例五。
- 问题意识、规范原文拆解与引注右边界（v1.7）：`argumentation-diagnostics.md`、`citation-integrity.md`、`evidence-and-legal-validity.md`、`citation-format-legal.md`（第71条）与 `citation-audit.md` 强化四要素学术张力、综述“讲谱系与断裂点”、拦截“只列考量因素缺具体区分规则”与流行概念拼盘标题、明确重要法条须将关键原文放入正文细致拆解（不因顾虑复制比仅挂脚注或笼统转述）、规定引注标号紧贴所引法条或文献右边界（作者评价与推演移至注号之后）、严禁二次转引错归原作者、区分文献四类属性并剔除凑数文献（同步 `docx-production.md` 交付前检查，保留方法/结果章节保护与程序研究例外）。
- 多库清点、案例条款对应与前注/版权页核验（v1.6.1）：`SKILL.md`、`obsidian-knowledge-base.md`、`argumentation-diagnostics.md`、`evidence-and-legal-validity.md`、`citation-integrity.md` 与 `empirical-case-research.md` 补齐报缺料前四类清点、双库独立检索与 `concepts/`/`queries/`/`comparisons/` 自建笔记禁挂正式脚注、四类缺口状态细分、案例实际适用条文核清（防法律拟制/特殊列举条款混借）与二级案例简表分层、学理型审阅建议改写“本文主张”及竞争解释处理、“前注 n”按实质内容展开、原书版权页版次核验（第48条链接指向 `citation-format-chinese.md`）及 DOCX 底稿版式沿用。
- 改稿防漏规程、初筛脚本与评估场景：`workflow.md` 与 `submission-checklist.md` 固化实质改稿「三读—两步隔离—三查」；新增纯标准库只读初筛脚本 `scripts/ai_trace_lint.py`（兼容标准 Markdown 脚注及 `md2docx_footnotes.py` 的 `[脚注N]` 与文末 `## 脚注` 区块）；增补 `C13—C16` 并新增 `evals/ai-writing-trace-cases.md`（`T1—T10`，场景总数 83→97）。逐文件处置与验证边界见 [整合说明](../docs/upstream-integration-v2612.5.md)。

## v2611.27（2026-11-27；机器字段 2611.27.0）

- 增量同步 [VictorTran1023/law-paper-writing-skill v1.6](https://github.com/VictorTran1023/law-paper-writing-skill/tree/9e6507aed1f55946e3186a172346f9bf45860fa6)，强化正文—原文实质忠实度逆向核验与改稿压缩防失真；另两技能业务规则与脚本不变，仅随包同步版本号与文件锁。
- 引注核验：`citation-integrity.md` 新增“实质忠实度逆向核查”（脱离起草记忆回翻原件、长文大改建议独立只读复核、局部修改仅查受影响引注），补“禁一注兜底无据推演”与事实通报/学理观点分注；`citation-audit.md` 拆为形式链路与实质忠实度两栏，`workflow.md` 增设第4轮“引注回原核验轮”，`claim-evidence-matrix.md` 提示附关键限定短摘录。
- 法律、案例与样本边界：`evidence-and-legal-validity.md` 增补按材料触发的法条与条约实质四查（方向与编章、分款与但书前提、禁常识外延与未见全文推定常见条款、排查外文法典 `Draft`/非官方译本偏移，链接适配本包 `citation-format-chinese.md` 与 `citation-format-legal.md` 分册）、典型案例“裁判结果”与“典型意义”区分、会晤报道禁拔高为“达成共识”、转引多组统计样本分母隔离（同步 `empirical-case-research.md`）及检索摘要归入 `LEAD_ONLY` 与纸媒优先；保留规范参照论证与已核准外国法引注保护。
- 表达润色、DOCX 与知识库协作：`legal-prose.md` 补结构性 AI 套话识别与改稿压缩四禁（合句不并款、缩句不混样本、对仗不添事实、拆句重对注位，保留有出处专有提法）；`docx-production.md`、`argumentation-diagnostics.md`、`workflow.md` 与 `submission-checklist.md` 补旧样稿页眉核对、对外修改说明与正文同步条号数据及内部工具话术脱敏；`obsidian-knowledge-base.md` 补多课题同库异题隔离及库内文件版本再核验。
- 新增 `evals/citation-fidelity-cases.md`（C1—C12）并更新 `pressure-tests.md`；逐文件处置与验证边界见 [整合说明](../docs/upstream-integration-v2611.27.md)。

## v2611.13（2026-11-13；机器字段 2611.13.0）

- 停止维护 Claude Code 专用适配：移除仓库插件清单、安装/更新命令、宿主映射和支持标记；保留历史版本记录。
- 保留 Codex、Hermes、Devin、Google Antigravity、DeepSeek Harness 与标准技能目录分发；通用插件目录仍禁止更新器直接覆盖。
- 更新器同时检查安装根目录与解析后的实际技能目录，防止借上一级目录绕过插件拒写；混合普通/插件安装在写入前整体拒绝。
- 三技能版本、发布清单与文件锁同步，完整技能目录作为正式 Release 附件提供。
- 写作继续采用上游 v1.5；本次只调整宿主、安装说明、共享更新器和发布元数据，正式写作规则与评估场景不变。

## v2611.11（2026-11-11；机器字段 2611.11.0）

- 增量同步 [VictorTran1023/law-paper-writing-skill v1.5](https://github.com/VictorTran1023/law-paper-writing-skill/tree/0454eea1d6ee8955199d9c4c2af7e4c3e9d10c73)，覆盖 v1.4.1、v1.4.2 与 v1.5；历史整合记录原样保留。
- 摘要改用内容要求，取消固定四功能位；无期刊及其他用户要求时以 350～400 字为起草目标，保留必要背景与限定，不把字数当作合格门槛；手册来源建议与技能预算分别说明。
- 补研究不足与本文推进的对应、框架理由、帽段与正文分工，以及按内容触发的比较法、法定要件、证明责任和实体程序衔接检查；不强制每篇论文增加专项内容。
- 完善结语、不同任务下的案例复用、直接引语与重复引用页码核对、待核脚注标记与定义成对保留。
- 同步 A13—A24、H19—H24 与既有场景修订、投稿检查清单及中文简介；保留本包的程序研究例外、样稿优先、DOCX、实证、溯源、宿主适配和引注分册结构。
- 本轮来源、逐文件处置和验证边界见 [整合说明](../docs/upstream-integration-v2611.11.md)。

## v2610.18（2026-10-18；机器字段 2610.18.0）

- 适配 DeepSeek Harness（DSH）：`references/host-adapters.md` 新增 DSH 节，说明 `~/.dsh/skills/` 与项目级技能路径、`/law-paper-writing` 等斜杠调用、`ask_user_question`／`read_image`／`subagent`／`workflow`／`todo_write` 工具映射，以及 `workspace-write` 沙盒下的预检降级与更新方式。
- README 增加 DSH 宿主徽章、安装目标 `~/.dsh/skills/`、调用示例与安装验证说明。
- 锁与发布清单随技能包统一升级至 2610.18.0。

## v2610.17（2026-10-17；机器字段 2610.17.0）

- 适配 Devin（CLI / Desktop）：新增 Devin 原生能力映射（`ask_user_question`、`read`、`subagent_explore`、`todo_write`），说明 Devin 全局与项目技能路径及其自动读取 `~/.claude/skills` 带来的重复安装风险。
- 预检与脚本在 Devin 下按技能 `Base directory` 拼绝对路径运行，同一会话只预检一次。
- SKILL.md 精简（写作 −36%／建库 −16%／审计 −20%），宿主专属说明移入 references/host-adapters.md。
- 预检对所有宿主改为同一会话只运行一次；check --json 不再输出完整清单与历史（约 28 KB → 不足 1 KB）。
- 移除 v2610.9 上游并入说明（移至仓库 docs/upstream-integration-v2610.9.md），引注格式样例不等于来源的规则并入 SKILL.md“材料边界”。
- 引注格式参考按文献类型拆分：citation-format.md 只留原则、基本体例与分文件索引（49 KB → 约 11 KB），外文英文与其他语种分开。
- 新增 tools/bump_version.py，版本号以 bundle-release.json 为单一来源，测试不再硬编码版本。
- README 安装与宿主说明改为全平台口径（Claude Code、Codex、Hermes、Devin、Google Antigravity 等）。
- 锁与发布清单随技能包统一升级至 2610.17.0。

## v2610.16（2026-10-16；机器字段 2610.16.0）

- 适配 Google Antigravity 原生环境：原生支持 `view_file`、`ask_question`、`invoke_subagent` 工具映射；识别 Antigravity 全局与工作区技能路径。
- 修复更新预检在沙盒无写入/外网权限时抛出 `PermissionError` 的问题，优雅降级为离线安全检查。
- 锁与发布清单随技能包统一升级至 2610.16.0。

## v2610.14（2026-10-14；机器字段 2610.14.0）

- 随技能包批量优化同步：引注格式参考 `multimodal-citation-format.md` 中文化与用语修订（压缩约 40 行，规则不变）。
- `SKILL.md`「配套技能」引言修正：不再把本技能列入自己的配套技能清单。
- “更新记录”对历史来源的表述中性化；锁与发布文件随包刷新。
- 写作方法、DOCX 真实脚注、实证统计、note-level 溯源与稿件管理能力不变；无破坏性变更。

## v2610.9（2026-10-09；机器字段 2610.9.0）

- 正式名称由 `chinese-law-paper-writing` 改为 `law-paper-writing`，显示名 Law Paper Writing；另两技能保持名称，三个技能一起按日期发布。
- 增量并入上游 v1.4.0（提交 `7a9ad004`，涵盖其 v1.2.0/v1.3.0/v1.4.0 改进）：中文与六语种外文引注体例、逐观点引注、文献综述、概念与常识处理、多轮多方反馈、摘要四功能位与自查。
- 新增 F1—F8 引注、H1—H18 反馈/摘要场景及合成摘要例；已有 A/G/压力与写作评测材料完整保留。场景材料不等于实际运行记录。
- 保留用户独有 DOCX 真实脚注、实证/统计、note-level 溯源、宿主接口、更新器、稿件管理、五问展开与期刊风格观察。
- 边界适配：例证引用从简不限制程序/改判/群案比较；方法和结果章节不强塞理论；期刊正式要求、用户已确认参数与获准样稿优先于临时摘要/页面参数。
- 衔接标准 Markdown 脚注与显式外文斜体的 DOCX 输出；实际执行证据与能力边界随候选包验收记录交付。
- 同步三份更新器、插件、安装入口与发布校验；旧名迁移需要从新版候选调用更新器，不能承诺旧脚本透明自动升级。
- 完整来源与处置表见 `../docs/upstream-integration-v2610.9.md`。

## 6.0.1（2026-09-28）

- 仓库更名为 `shawndeng321/legal-academic-research-skills`：更新器的清单地址与 README 中的安装命令随之更新。旧地址由 GitHub 自动跳转，已安装的用户不受影响。

## 6.0.0（2026-09-25，技能包版本线）

本技能包内的写作技能曾有两条版本线：技能包内的 5.x（在 Hermes 中由一项法学实证研究项目长期迭代而来）与 [VictorTran1023/law-paper-writing-skill](https://github.com/VictorTran1023/law-paper-writing-skill) 的 1.x（通用单技能版）。6.0.0 以 1.2.0-rc.1 的正文与参考文件为主体合并两条线，此后版本号沿用本技能包的 6.x。

- 采用 1.2.0-rc.1 的全部改进：按命题类型检查理由、正文表达与作者声音（`legal-prose.md`）、需求拆解（`requirement-decomposition.md`）、论证诊断与反馈落实、反馈落实表、合成正文对照示例及评估场景。
- 保留 5.x 中仍然通用的能力：投稿 DOCX 真实脚注与修改标注版（`docx-production.md`、`scripts/md2docx_footnotes.py`）、note-level 溯源格式（`multimodal-citation-format.md`）、技能包自动更新与 `agents/openai.yaml`。
- 移除项目专属规则：原项目特有的群案三维分析框架、特定样本数量、特定期刊格式实测值、“反说纪律”的策略性表述、作为硬规则的破折号禁令；可复用的部分改写为通用细则：
  - `argumentation-details.md` → `empirical-case-research.md`（素材库定位、竞争解释、统计口径、样本限制、统计落地同步）；
  - `five-questions-framework.md` 并入 `requirement-decomposition.md`（五问展开提示）；
  - 期刊风格分析改为 `journal-adaptation.md` 中可选的“期刊风格观察卡”。
- `obsidian-hermes-workflow.md` 更名为 `obsidian-knowledge-base.md`；全部表述改为宿主中立，Hermes、Claude Code、Codex 通用。
- `md2docx_footnotes.py`：字体集中到 `FONTS` 配置；模板缺少自定义样式时回退到 Word 内置样式；正确识别 `#` 标题层级。
- 预检、DOCX 脚本等命令改为 `python3`（Windows 用 `py`）；macOS 默认没有 `python` 命令。
- 兼容性：`description` 改为“英文开头句 + 中文触发词”（约 200—240 字符，Codex 与 Hermes 上限均为 1024）。开头一句不超过 57 字符，因为 Hermes 在系统提示的技能目录中只显示前 57 个字符；后半部分的中文触发词供 Claude Code、Codex 自动选用；Claude Code 插件安装时跳过更新预检，不再每次加载都弹出命令权限确认。
- “稿件版本”一节补充旧稿保留窗口由用户决定、超出窗口先归档再移除（找回自本机 5.4.0 的用户决定并通用化），并指向研究库中的草稿版本同步流程。
- 新增“配套技能”一节：写明用到其他两个技能的哪些内容，以及未安装时如何处理；跨技能引用改为按技能名查找，不再使用 `../../其他技能/` 相对链接（Hermes 等宿主可能把技能分放在不同子目录，相对链接会失效）。
- 技能包更新器支持分目录安装：按技能名在技能根目录或一层分类子目录（如 Hermes 的 `research/`）中定位各技能，原地备份、更新与回滚；同一技能装了两份时停止并报告。

## 1.2.0-rc.1（2026-09-18，分支候选版）

- 将统一的归纳顺序改为按命题类型检查理由，允许先提出判断再证明；区分现行法解释、制度评价、制度建议与概念分析。
- OUTLINE / DRAFT / 实质改稿明确读取适用的论证指引；新增正文表达参考和合成对照示例。
- 论点表补充推论理由与必要前提；原稿修订检查立场强弱、研究边界和有效表达。
- 同步 G1 观察标准，新增独立写作输入、评阅方法与实际运行记录，区分静态检查、试写和待开展的完整论文评测。
- 保留来源真实性、法律有效性、引注、期刊适配与资料权限规则；本候选版不自动更新任何已安装副本。

## 1.1.0（2026-09-15）

新增通用工作纪律（均为通用表述，不绑定特定项目）：

- 需求拆解：需求模糊或新项目启动时先用五问澄清（新增 `references/requirement-decomposition.md` 与 `evals/generic-fusion-cases.md`，G1—G6）。
- 材料边界与查询纪律：写作用料限于已提供或已核验登记的来源；联网检索属于材料获取与核验环节；新标记 `[来源不明：现有材料未覆盖]` 并登记进工作稿标记清单。
- 推理链呈现：核心结论须呈现完整推理链（证据→归纳→排除竞争解释→反例→结论），不以断言出现。
- 版本管理：新稿件版本递增版本号并保留旧版，改动点记入修改记录。

本轮修复与打磨：

- `SKILL.md` 增加 `metadata.version`，description 补入新能力触发词。
- 术语统一为"来源登记"（SKILL.md、evidence-and-legal-validity.md、citation-integrity.md）。
- 论文项目卡增加"读者与用途"字段，承接五问第二问。
- README：去除"材料边界"重复条目；仓库结构树补 `docs/` 与 `CHANGELOG.md`；检验段区分两轮检验并给出场景总数（27）；使用指南衔接五问与版本管理。
- `evals/pressure-tests.md` 末尾指引补指向通用规则融合场景。
- README 图片由 PNG 转为 JPG（横幅 2172×724→1600×533、2.17MB→126KB；插图 1672×941→1600×900、2.07MB→190KB）。

## 1.0.0（2026-07-29）

首个公开版本：任务路由与七项任务模式、五项硬门禁、论证诊断、证据与法律核验、引注完整性、目标期刊适配、Obsidian 协作边界，以及项目卡、来源登记、论点—证据—引注表、反馈落实表等配套模板。
