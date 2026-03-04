<a id="pmskills"></a>
# 产品经理技能

```text
╔════════════════════════════════════════════════════════════════════╗
║                                                                    ║
║   ██████╗ ███╗   ███╗    ███████╗██╗  ██╗██╗██╗     ██╗     ███████╗
║   ██╔══██╗████╗ ████║    ██╔════╝██║ ██╔╝██║██║     ██║     ██╔════╝
║   ██████╔╝██╔████╔██║    ███████╗█████╔╝ ██║██║     ██║     ███████╗
║   ██╔═══╝ ██║╚██╔╝██║    ╚════██║██╔═██╗ ██║██║     ██║     ╚════██║
║   ██║     ██║ ╚═╝ ██║    ███████║██║  ██╗██║███████╗███████╗███████║
║   ╚═╝     ╚═╝     ╚═╝    ╚══════╝╚═╝  ╚═╝╚═╝╚══════╝╚══════╝╚══════╝
║                                                                    ║
║   46 个经过实战检验的 AI Agent 框架                                   ║
║   Claude Code • Cowork • Codex • ChatGPT • Gemini                  ║
║                                                                    ║
║   v0.5 • 2026年2月27日 • CC BY-NC-SA 4.0                           ║
╚════════════════════════════════════════════════════════════════════╝
```

**训练 AI Agent 像专业人士一样完成产品管理工作。**

梳理问题、寻找机会、搭建验证实验、快速终止不良决策。使用了来自 Teresa Torres、Geoffrey Moore、Amazon、MITRE 等产品管理领域的经典框架。

---

## 公告与更新

### 2026年2月27日 — v0.5 Streamlit (beta)  Playground

我们推出了一个新的 **Streamlit (beta)** 界面，用于本地技能测试。

更新内容：
- 本地体验场所在 `app/main.py`，包含引导式浏览和会话流程
- 多供应商支持（Anthropic、OpenAI、Ollama），提供供应商/模型选择器
- 仅使用环境变量的 API 处理（`app/.env.example`），更安全
- 工作流 UX 升级（阶段检测修复、每个阶段的输出持久化、运行所有阶段控制）
- 长工作流（尤其是 PRD 风格运行）的快速模型质量警告

文档：
- [`app/STREAMLIT_INTERFACE.md`](app/STREAMLIT_INTERFACE.md)
- [`app/.env.example`](app/.env.example)

欢迎反馈：
- [GitHub Issues](https://github.com/deanpeters/Product-Manager-Skills/issues)
- [LinkedIn 上的 Dean](https://linkedin.com/in/deanpeters)

---

<a id="leaderskills"></a>
### 2026年2月27日 — v0.5 职业与领导力技能套件

新增四个技能，涵盖完整的产品领导力职业发展路径——从 PM 到总监再到 VP/CPO——提炼自 [The Product Porch](https://the-product-porch-43ca35c0.simplecast.com) 播客的两集内容。

**基于第42集 — [从 PM 到总监：如何实现转型（上）](https://the-product-porch-43ca35c0.simplecast.com/episodes/from-product-manager-to-director-how-to-make-the-shift-part-1)：**
- [`altitude-horizon-framework`](skills/altitude-horizon-framework/SKILL.md)（组件）—— 核心心智模型：高度（范围）和视野（时间），从服务员到运营者的转变，四个过渡区，命名失败模式，以及级联上下文图
- [`director-readiness-advisor`](skills/director-readiness-advisor/SKILL.md)（交互式）—— 在四种情况下指导 PM 和新晋总监：准备阶段、面试阶段、新入职阶段和重新调整阶段

**基于第43集 — [成为 VP 和 CPO：在执行层面领导产品（下）](https://the-product-porch-43ca35c0.simplecast.com/episodes/becoming-a-vp-cpo-leading-product-at-the-executive-level-part-2)：**
- [`executive-onboarding-playbook`](skills/executive-onboarding-playbook/SKILL.md)（工作流）—— VP/CPO 过渡的 30-60-90 天诊断手册：先诊断再行动、揭示未成文战略、评估人员、用证据行动
- [`vp-cpo-readiness-advisor`](skills/vp-cpo-readiness-advisor/SKILL.md)（交互式）—— 指导总监和高管完成 VP/CPO 转型，包括评估职位前使用的 CEO 面试框架

---

### 2026年2月10日 — v0.4 引导协议修复

我们发现并修复了交互流程中的引导回归问题。

问题原因：
- 我们期望的是逐步引导、分层上下文处理的引导方式。
- 实际上，一个以简洁为优先的重写路径删除了部分原始引导模式（特别是"逐步提问"的行为）。

v0.4 的修改：
- 在 [`skills/workshop-facilitation/SKILL.md`](skills/workshop-facilitation/SKILL.md) 中标准化了规范的引导协议。
- 将这一权威来源的链接应用到所有交互式技能和引导密集型工作流技能。
- 添加了强制性的会话开头提示、`Context dump` 绕过和`Best guess` 模式。
- 添加了更强的进度标签、中断处理和决策点推荐规则。

致谢：
- Codex 识别出了协议不匹配问题，并在整个代码库中实现了修复。

公告草稿：[`docs/announcements/2026-02-10-v0-4-facilitation-fix.md`](docs/announcements/2026-02-10-v0-4-facilitation-fix.md)

---

### 2026年2月8日 — LinkedIn 发布

**帖子标题：** 给你的 Agent 使用的产品管理技能
**副标题：** 因为"只是更好的提示"不是策略。

还在重写 PM 提示词却得到generic的 AI 输出吗？我构建了一个可重用的 PM 技能库，帮助你更快地做出更明智的决策、文档和成果。

- 完整公告草稿：[`docs/announcements/2026-02-08-linkedin-launch.md`](docs/announcements/2026-02-08-linkedin-launch.md)
- Substack 文章草稿：[`docs/announcements/2026-02-08-substack-savage-launch.md`](docs/announcements/2026-02-08-substack-savage-launch.md)
- 公告索引：[`docs/announcements/README.md`](docs/announcements/README.md)
- 技能库：[Product Manager Skills](https://github.com/deanpeters/Product-Manager-Skills)
- 之前的提示词库：[Product Manager Prompts](https://github.com/deanpeters/product-manager-prompts)

---

## 这是什么

**46 个可直接使用的 PM 框架**，教授 AI Agent 如何专业地完成产品管理工作——无需每次都解释你的流程。

与其说"写一个 PRD"并期望得到最好的结果，Agent 本身就知道：
- ✅ 如何组织 PRD 结构
- ✅ 应该向利益相关者问什么问题
- ✅ 使用哪个优先级框架（以及何时使用）
- ✅ 如何进行客户发现访谈
- ✅ 如何使用经过验证的模式拆分史诗

**结果：** 你工作更快、更一致、战略层次更高。

**支持：** Claude Code、Cowork、OpenAI Codex、ChatGPT、 Gemini，以及任何可以读取结构化知识的 AI Agent。

---

## Streamlit (beta)

想在将技能用于 Agent 工作流之前快速本地测试一下？

```bash
pip install -r app/requirements.txt
streamlit run app/main.py
```

这个 beta 界面是一个开发中的功能。欢迎通过 [GitHub Issues](https://github.com/deanpeters/Product-Manager-Skills/issues) 或 [LinkedIn](https://linkedin.com/in/deanpeters) 反馈。

---

## 安全与评估

在使用任何技能之前：
- 审阅技能文件和任何关联资源。如果包含 `scripts/`，请在运行前阅读。
- 遵循最小权限原则。技能不应要求密钥或网络访问，除非有明确文档说明。
- 使用真实提示快速试运行，然后优化 `name` 和 `description` 以提高可发现性。

---

## 可选脚本（确定性辅助工具）

某些技能包含 `scripts/` 文件夹，其中包含用于计算或格式化的确定性辅助工具。这些是可选的，应在运行前进行审计，应避免网络调用或外部依赖。

**示例：**
- `skills/tam-sam-som-calculator/scripts/market-sizing.py`
- `skills/user-story/scripts/user-story-template.py`

---

## 技能创建工具

**想创建自己的技能？** 选择以下工具之一：

- `scripts/add-a-skill.sh` - 内容优先，从笔记/框架 AI 辅助生成。
- `scripts/build-a-skill.sh` - 引导式"建造玩具熊"向导，逐部分提示。
- `scripts/find-a-skill.sh` - 按名称/类型/关键词搜索技能，返回排名结果。
- `scripts/test-a-skill.sh` - 运行严格的合规检查和可选的冒烟测试。
- `scripts/zip-a-skill.sh` - 构建可上传的 `.zip` 文件，按技能、类型或所有技能。

**功能：**
1. 分析内容并建议技能类型
2. 生成包含示例的完整技能文件
3. 验证元数据以符合市场要求
4. 自动更新文档

**用法：**
```bash
# 从文件
./scripts/add-a-skill.sh research/your-framework.md

# 引导式向导
./scripts/build-a-skill.sh

# 查找技能
./scripts/find-a-skill.sh --keyword pricing --type interactive

# 测试一个技能
./scripts/test-a-skill.sh --skill finance-based-pricing-advisor --smoke

# 为一个技能构建 Claude 上传 zip
./scripts/zip-a-skill.sh --skill finance-based-pricing-advisor

# 为所有技能构建 Claude 上传 zip
./scripts/zip-a-skill.sh --all --output dist/skill-zips

# 为一个类别构建 Claude 上传 zip（component|interactive|workflow）
./scripts/zip-a-skill.sh --type component --output dist/skill-zips

# 构建精选入门包
./scripts/zip-a-skill.sh --preset core-pm --output dist/skill-zips

# 显示可用的精选预设
./scripts/zip-a-skill.sh --list-presets

# 从剪贴板
pbpaste | ./scripts/add-a-skill.sh

# 检查可用的适配器
./scripts/add-a-skill.sh --list-agents
```

**Agent 支持：** Claude Code、手动模式（适用于任何 CLI），以及通过 `scripts/adapters/ADAPTER_TEMPLATE.sh` 的自定义适配器

**了解更多：** 参见 [`docs/Add-a-Skill Utility Guide.md`](docs/Add-a-Skill%20Utility%20Guide.md) 完整指南
**本地克隆？** 从 [`docs/Building PM Skills.md#local-clone-quickstart`](docs/Building%20PM%20Skills.md#local-clone-quickstart) 开始

---

## Claude 网页上传检查清单

- 保持 frontmatter `name` <= 64 字符，`description` <= 200 字符。
- 确保技能文件夹名称与 `name` 值匹配。
- 使用 `scripts/zip-a-skill.sh --skill <skill-name>`（或 `--type component`、`--preset core-pm`）生成可上传的 ZIP。
-（高级）如果需要未打包的可上传文件夹，使用 `scripts/package-claude-skills.sh`。
- 使用 `scripts/check-skill-metadata.py` 验证元数据。
- 有关 GitHub ZIP 上传流程，参见 [`docs/Using PM Skills with Claude.md`](docs/Using%20PM%20Skills%20with%20Claude.md#github-zip-install)。

---

## 三层架构（技能如何协同工作）

这 46 个技能分为**三种类型**，相互构建：

```text
┌───────────────────────────────────────────────────────────┐
│  工作流技能 (6)                                           │
│  完整的端到端 PM 流程                                      │
│  示例："运行产品战略会议"                                   │
│  时间线：2-4 周                                            │
└───────────────────────────────────────────────────────────┘
                         ↓ 编排
┌───────────────────────────────────────────────────────────┐
│  交互式技能 (20)                                          │
│  带适应性问题的引导式发现                                   │
│  示例："我应该使用哪个优先级框架？"                         │
│  时间线：30-90 分钟                                        │
└───────────────────────────────────────────────────────────┘
                         ↓ 使用
┌───────────────────────────────────────────────────────────┐
│  组件技能 (20)                                            │
│  特定 PM 交付物的模板                                       │
│  示例："写一个用户故事"                                    │
│  时间线：10-30 分钟                                        │
└───────────────────────────────────────────────────────────┘
```

### 组件技能 (20) — 模板与制品
**内容：** 用于创建特定 PM 交付物（用户故事、定位陈述、史诗、人物画像、PRD 等）的可重用模板。

**何时使用：** 你需要一个特定交付物的标准模板或格式。

**示例：** "写一个带验收标准的用户故事" → 使用 [`user-story.md`](skills/user-story/SKILL.md)

---

### 交互式技能 (20) — 引导式发现
**内容：** 多轮对话流程，AI 问你 3-5 个适应性问题，然后根据你的上下文提供智能推荐。

**何时使用：** 你需要帮助决定采取哪种方法或在执行前收集上下文。

**示例：** "我应该使用哪个优先级框架？" → 运行 [`prioritization-advisor.md`](skills/prioritization-advisor/SKILL.md)，它会询问你的产品阶段、团队规模、数据可用性，然后推荐 RICE、ICE、Kano 或其他框架。

**工作原理：**
1. AI 询问关于你上下文的 3-5 个问题
2. 你回答（或从编号选项中选择）
3. AI 提供 3-5 个定制推荐
4. 你选择一个（或组合方法）
5. AI 使用正确的组件技能执行

---

### 工作流技能 (6) — 端到端流程
**内容：** 完整的 PM 流程，编排多个组件和交互式技能，持续数天/数周。

**何时使用：** 你需要从头到尾运行完整 PM 工作流（战略会议、发现周期、路线图规划、PRD 创建）。

**示例：** "与利益相关者在产品战略上达成一致" → 运行 [`product-strategy-session.md`](skills/product-strategy-session/SKILL.md)，它在 2-4 周内引导你完成定位 → 问题定义 → 解决方案探索 → 路线图规划。

---

## 全部 46 个技能（可点击）

既然你了解了这三种类型，以下是完整目录：

### 组件技能 (20)

| 技能 | 当你需要... |
|-------|-------------------------|
| **[altitude-horizon-framework](skills/altitude-horizon-framework/SKILL.md)** | 理解 PM→总监的心态转变：高度（范围）、视野（时间）、四个过渡区、失败模式，以及级联上下文图。基于 [The Product Porch E42](https://the-product-porch-43ca35c0.simplecast.com/episodes/from-product-manager-to-director-how-to-make-the-shift-part-1) |
| **[company-research](skills/company-research/SKILL.md)** | 深入竞争对手或公司分析 |
| **[customer-journey-map](skills/customer-journey-map/SKILL.md)** | 绘制所有触点的客户体验地图（NNGroup 框架）|
| **[eol-message](skills/eol-message/SKILL.md)** | 优雅地传达产品/功能停用信息 |
| **[epic-hypothesis](skills/epic-hypothesis/SKILL.md)** | 将模糊的举措转化为可验证的假设和成功指标 |
| **[finance-metrics-quickref](skills/finance-metrics-quickref/SKILL.md)** | 32+ SaaS 财务指标快速查找表，包含公式、基准和使用时机 |
| **[jobs-to-be-done](skills/jobs-to-be-done/SKILL.md)** | 理解客户试图完成什么（JTBD 框架）|
| **[pestel-analysis](skills/pestel-analysis/SKILL.md)** | 分析外部因素（政治、经济、社会、技术、环境、法律）|
| **[pol-probe](skills/pol-probe/SKILL.md)** | 定义轻量级、可丢弃的验证实验，在构建前测试假设（Dean Peters PoL 框架）|
| **[positioning-statement](skills/positioning-statement/SKILL.md)** | 定义你服务谁、解决什么问题、以及你如何不同（Geoffrey Moore 框架）|
| **[press-release](skills/press-release/SKILL.md)** | 写一份未来的新闻稿以明确产品愿景（Amazon 逆向工作法）|
| **[problem-statement](skills/problem-statement/SKILL.md)** | 用证据描述客户问题，然后再跳到解决方案 |
| **[proto-persona](skills/proto-persona/SKILL.md)** | 在进行完整研究前创建基于假设的人物画像 |
| **[recommendation-canvas](skills/recommendation-canvas/SKILL.md)** | 记录 AI 驱动的产品推荐 |
| **[saas-economics-efficiency-metrics](skills/saas-economics-efficiency-metrics/SKILL.md)** | 评估单位经济学和资本效率（CAC、LTV、回本周期、利润率、燃烧率、40 法则、魔法数字）|
| **[saas-revenue-growth-metrics](skills/saas-revenue-growth-metrics/SKILL.md)** | 计算和解读收入、留存和增长指标（收入、ARPU、MRR/ARR、流失率、NRR、扩展）|
| **[storyboard](skills/storyboard/SKILL.md)** | 用六帧叙事故事板可视化用户旅程 |
| **[user-story](skills/user-story/SKILL.md)** | 编写带有适当验收标准的用户故事（Mike Cohn + Gherkin）|
| **[user-story-mapping](skills/user-story-mapping/SKILL.md)** | 按用户工作流组织故事（Jeff Patton 框架）|
| **[user-story-splitting](skills/user-story-splitting/SKILL.md)** | 使用 8 种经过验证的模式拆分大型故事 |

---

### 交互式技能 (20)

| 技能 | 功能 |
|-------|--------------|
| **[acquisition-channel-advisor](skills/acquisition-channel-advisor/SKILL.md)** | 使用单位经济学、客户质量和可扩展性评估获客渠道。推荐扩展/测试/终止决策 |
| **[ai-shaped-readiness-advisor](skills/ai-shaped-readiness-advisor/SKILL.md)** | 评估你是"AI 优先"（自动化任务）还是"AI 塑造"（重新设计工作方式）。评估 5 个能力并推荐首先培养哪些 |
| **[business-health-diagnostic](skills/business-health-diagnostic/SKILL.md)** | 使用关键指标诊断 SaaS 业务健康状况，识别危险信号，并优先安排行动。分析增长、留存、效率和资本健康 |
| **[context-engineering-advisor](skills/context-engineering-advisor/SKILL.md)** | 诊断上下文填充（无意图的堆量）vs 上下文工程（为注意力构建结构）。指导记忆架构、检索策略和研究→计划→重置→实施循环 |
| **[customer-journey-mapping-workshop](skills/customer-journey-mapping-workshop/SKILL.md)** | 引导旅程地图绘制并识别痛点 |
| **[director-readiness-advisor](skills/director-readiness-advisor/SKILL.md)** | 在四种情况下指导 PM 和新晋总监完成转型：准备阶段、面试阶段、新入职阶段、重新调整阶段。基于 [The Product Porch E42](https://the-product-porch-43ca35c0.simplecast.com/episodes/from-product-manager-to-director-how-to-make-the-shift-part-1) |
| **[discovery-interview-prep](skills/discovery-interview-prep/SKILL.md)** | 根据你的研究目标规划客户访谈（Mom Test 风格）|
| **[epic-breakdown-advisor](skills/epic-breakdown-advisor/SKILL.md)** | 使用 Richard Lawrence 的 9 种模式将史诗拆分为用户故事 |
| **[feature-investment-advisor](skills/feature-investment-advisor/SKILL.md)** | 使用收入影响、成本结构、ROI 和战略价值评估功能投资。提供构建/不构建推荐 |
| **[finance-based-pricing-advisor](skills/finance-based-pricing-advisor/SKILL.md)** | 使用财务影响分析（ARPU/ARPA、转化率、流失风险、NRR、回本周期）评估价格变动 |
| **[lean-ux-canvas](skills/lean-ux-canvas/SKILL.md)** | 设置假设驱动的规划（Jeff Gothelf Lean UX Canvas v2）|
| **[opportunity-solution-tree](skills/opportunity-solution-tree/SKILL.md)** | 生成机会和解决方案，推荐最佳概念验证进行测试 |
| **[pol-probe-advisor](skills/pol-probe-advisor/SKILL.md)** | 根据你的假设和风险推荐使用 5 种原型类型中的哪一种（可行性、任务导向、叙事、综合数据、氛围编码）|
| **[positioning-workshop](skills/positioning-workshop/SKILL.md)** | 通过适应性问题引导你完成定位定义 |
| **[prioritization-advisor](skills/prioritization-advisor/SKILL.md)** | 为你的情况推荐正确的优先级框架（RICE、ICE、Kano 等）|
| **[problem-framing-canvas](skills/problem-framing-canvas/SKILL.md)** | 引导你完成 MITRE 问题定义（向内看/向外看/重新定义）|
| **[tam-sam-som-calculator](skills/tam-sam-som-calculator/SKILL.md)** | 使用真实世界数据和引用预测市场规模（TAM/SAM/SOM）|
| **[user-story-mapping-workshop](skills/user-story-mapping-workshop/SKILL.md)** | 引导你创建带有骨架和发布切片的故事地图 |
| **[vp-cpo-readiness-advisor](skills/vp-cpo-readiness-advisor/SKILL.md)** | 指导总监和高管完成 VP/CPO 转型——包括在接受职位前评估角色的 CEO 面试框架。基于 [The Product Porch E43](https://the-product-porch-43ca35c0.simplecast.com/episodes/becoming-a-vp-cpo-leading-product-at-the-executive-level-part-2) |
| **[workshop-facilitation](skills/workshop-facilitation/SKILL.md)** | 为工作流技能添加逐步引导和编号推荐 |

---

### 工作流技能 (6)

| 技能 | 功能 | 时间线 |
|-------|--------------|----------|
| **[discovery-process](skills/discovery-process/SKILL.md)** | 完整发现周期：定义问题 → 研究 → 整合 → 验证解决方案 | 3-4 周 |
| **[executive-onboarding-playbook](skills/executive-onboarding-playbook/SKILL.md)** | VP/CPO 过渡的 30-60-90 天诊断手册：先诊断再行动、揭示未成文战略、评估人员、用证据行动。基于 [The Product Porch E43](https://the-product-porch-43ca35c0.simplecast.com/episodes/becoming-a-vp-cpo-leading-product-at-the-executive-level-part-2) | 90 天 |
| **[prd-development](skills/prd-development/SKILL.md)** | 结构化 PRD：问题陈述 → 人物画像 → 解决方案 → 指标 → 用户故事 | 2-4 天 |
| **[product-strategy-session](skills/product-strategy-session/SKILL.md)** | 完整战略：定位 → 问题定义 → 解决方案探索 → 路线图 | 2-4 周 |
| **[roadmap-planning](skills/roadmap-planning/SKILL.md)** | 战略路线图：收集输入 → 定义史诗 → 优先级排序 → 排序 → 沟通 | 1-2 周 |
| **[skill-authoring-workflow](skills/skill-authoring-workflow/SKILL.md)** | 元工作流：选择添加/构建路径 → 验证合规 → 更新文档 → 打包/发布 | 30-90 分钟 |

<a id="future-skills"></a>
### 未来的 Agent 技能

**_可能正在开发的技能：_**

- **产品管理的危险动物** - 当你面对 HiPPO、RhINO 和 WoLF 时的功能人质谈判和利益相关者穿梭外交（我的天啊！）。
- **产品经理的定价** - 基于价值的定价、包装策略、涨价和祖父条款谈判，没有恐慌螺旋和失败出汗。
- **经典商业战略框架** - Ansoff、BCG、波特五力、蓝海和 SWOT，采用 Agent -ready 格式，帮助你做决定，而不是装饰幻灯片。
- **产品经理的故事讲述** - 叙事弧线、演示编排和基于歌剧教训和 Hakawati 演讲的房间指挥结构。
- **产品经理的提示工程** - 工业级提示工程：团队会议启动器、多轮工作流向导和 PRDs 等制品的反向工程模板。
- **产品管理的噩梦** -  telemetry、分流和策略，当事情不按计划进行时：采用剧场、功能墓地、指标操纵、发布遗忘、技术债务野火。以及预防策略。

详细概念笔记在 [`PLANS.md`](PLANS.md#future-skill-candidates) 中。

---

## 如何使用

**被设置选项弄混了？** 从这里开始：[PM Skills 经验法则指南](docs/PM%20Skills%20Rule-of-Thumb%20Guide.md)。

### 使用 Claude Desktop 或 Claude.ai

1. 打开与 Claude 的对话
2. 分享技能文件："Read user-story.md"
3. 让 Claude 应用它："Using the User Story skill, write stories for our checkout flow"

### 使用 Claude Code (CLI)

```bash
cd product-manager-skills
claude "Using the PRD Development workflow, create a PRD for our mobile feature"
```

你可以通过 `npx skills find <query>` 和 `npx skills add deanpeters/Product-Manager-Skills --list` 发现，然后为 Claude Code 安装。参见 [在 Claude 中使用 PM Skills](docs/Using%20PM%20Skills%20with%20Claude.md)。

### 使用 OpenAI Codex

使用本地工作区路径、GitHub 连接的 Codex on ChatGPT，或通过 `npx skills` 直接发现/安装。参见 [在 Codex 中使用 PM Skills](docs/Using%20PM%20Skills%20with%20Codex.md)。

### 使用 ChatGPT

使用 GitHub 应用连接（以前的连接器）、Custom GPT Knowledge 上传或 Project 文件。参见 [在 ChatGPT 中使用 PM Skills](docs/Using%20PM%20Skills%20with%20ChatGPT.md)。

### 使用 Cowork 或其他 Agent

**Cowork：** 将技能作为知识模块导入，通过自然语言调用。
**其他 Agent：** 按照你的 Agent 文档加载自定义知识。

---

## 文档

- **[在 Claude 中使用 PM Skills](docs/Using%20PM%20Skills%20with%20Claude.md)** — Claude Code 使用方法以及 Claude Desktop/Web 的 GitHub ZIP 上传步骤。
- **[在 Codex 中使用 PM Skills](docs/Using%20PM%20Skills%20with%20Codex.md)** — 本地工作区使用以及 GitHub 连接的 Codex on ChatGPT。
- **[在 ChatGPT 中使用 PM Skills](docs/Using%20PM%20Skills%20with%20ChatGPT.md)** — GitHub 应用连接、Custom GPT Knowledge 设置和基于 Project 的使用。
- **[PM Skills 经验法则指南](docs/PM%20Skills%20Rule-of-Thumb%20Guide.md)** — 非技术设置选项（本地仓库 vs ZIP vs 应用连接）的通俗易懂解释。
- **[市场策略](MARKETPLACE_STRATEGY.md)** — 在市场中分发技能的 PM 友好策略。
- **[市场提交操作手册](docs/Marketplace%20Submission%20Runbook.md)** — 非技术团队的分步提交流程。
- **[市场问题模板](docs/Marketplace%20Issue%20Templates.md)** — 市场执行和跟踪的可重用问题模板。
- **[PM 工具运营章程](docs/PM%20Tooling%20Operations%20Charter.md)** — 跨 M365 Copilot、Codex、ChatGPT、VS Code/Copilot、Cursor、n8n 和 Lovable 的教学操作栈。
- **[Add-a-Skill 工具指南](docs/Add-a-Skill%20Utility%20Guide.md)** — 生成和验证新技能的端到端自动化指南。
- **[构建 PM Skills](docs/Building%20PM%20Skills.md)** — 我们如何将来源提炼为 Agent-ready 的 PM 技能。

---

## 真实用例

### "我需要在产品战略上与利益相关者达成一致"
→ **工作流：** [`product-strategy-session`](skills/product-strategy-session/SKILL.md)（2-4 周，编排定位 → 路线图）

### "我需要在构建前验证客户问题"
→ **工作流：** [`discovery-process`](skills/discovery-process/SKILL.md)（3-4 周，访谈 → 整合 → 验证）

### "我需要快速测试一个假设，然后再投入开发"
→ **交互式：** [`pol-probe-advisor`](skills/pol-probe-advisor/SKILL.md)（推荐原型类型：可行性、任务导向、叙事、综合数据或氛围编码）
→ **组件：** [`pol-probe`](skills/pol-probe/SKILL.md)（记录验证实验的模板）

### "我想知道我是战略性地使用 AI 还是只为提高效率"
→ **交互式：** [`ai-shaped-readiness-advisor`](skills/ai-shaped-readiness-advisor/SKILL.md)（评估 5 个能力：上下文设计、Agent 编排、成果加速、团队 AI 指导、战略差异化）

### "我把整个文档粘贴到 AI 却得到模糊的回应"
→ **交互式：** [`context-engineering-advisor`](skills/context-engineering-advisor/SKILL.md)（诊断上下文填充 vs 工程，定义边界，实现研究→计划→重置→实施循环）

### "我需要为一个新功能写 PRD"
→ **工作流：** [`prd-development`](skills/prd-development/SKILL.md)（2-4 天，问题 → 解决方案 → 故事）

### "我需要创建 Q2 路线图"
→ **工作流：** [`roadmap-planning`](skills/roadmap-planning/SKILL.md)（1-2 周，史诗 → 优先级排序 → 排序）

### "我需要选择优先级框架"
→ **交互式：** [`prioritization-advisor`](skills/prioritization-advisor/SKILL.md)（提问，推荐 RICE/ICE/Kano）

### "我需要拆分一个大型史诗"
→ **交互式：** [`epic-breakdown-advisor`](skills/epic-breakdown-advisor/SKILL.md)（Richard Lawrence 的 9 种模式）

### "我需要写一个用户故事"
→ **组件：** [`user-story`](skills/user-story/SKILL.md)（模板 + 示例）

---

## 为什么技能比提示更好

| 提示 | 技能 |
|---------|--------|
| 每个任务的一次性指令 | 可重用框架，一次学习 |
| "为 X 写 PRD" | Agent 知道 PRD 结构，会问明智的问题，处理边缘情况 |
| 你不断重复自己 | Agent 记住最佳实践 |
| 不一致的输出 | 一致、专业的成果 |

**技能 = 少解释，多战略性工作。**

---

## 这些技能的不同之处

### 经过实战检验的框架
基于 Geoffrey Moore、Jeff Patton、Teresa Torres、Amazon、Richard Lawrence、MITRE 等的经过验证的方法。

### 真实客户工作
基于数十年在医疗保健、金融、制造和科技领域的 PM 咨询经验。

### Agent-ready 格式
针对 AI 理解优化——不是博客文章，不是书籍，不是课程。**可执行的框架。**

### 零废话
每个词都物有所值。无填充词，无流行术语，无通用建议。

### 丰富的示例
同时展示"好"和"坏"示例，让你知道什么有效、什么要避免。

---

## 技能结构（每个文件里有什么）

每个技能遵循相同的格式：

```
## 目的
这个技能做什么以及何时使用。

## 关键概念
核心框架、定义、反模式。

## 应用
分步说明（带示例）。

## 示例
真实案例（好的和坏的）。

## 常见陷阱
要避免什么以及为什么。

## 参考资料
相关技能和外部框架。
```

**简洁、实用、零废话。**

---

## 贡献

发现缺口？有你希望看到的 PM 框架？

**贡献方式：**
- 提交 issue 提出你的建议
- 提交 pull request（我们会帮助你格式化）
- 分享关于什么有效或缺少什么的反馈

参见 [CONTRIBUTING.md](CONTRIBUTING.md) 详细指南。

---

## 理念

**原则：**
- **结果驱动** 优于 输出驱动（解决问题，而不仅仅是交付功能）
- **证据** 优于 感觉（用数据验证，而非观点）
- **清晰** 优于 完整（简单可用优于全面但混乱）
- **示例** 优于 解释（展示，而不仅仅是讲述）

**无炒作。无流行术语。只有有效的框架。**

---

## 相关资源

- **[Product Manager Prompts](https://github.com/deanpeters/product-manager-prompts)** — 针对 ChatGPT、Claude、Gemini 的任务特定提示
- **[Productside](https://productside.com)** — AI 驱动的产品管理培训和咨询
- **[Dean's LinkedIn](https://linkedin.com/in/deanpeters)** — 关于 AI 放大产品工作的文章

---

## 许可证

CC BY-NC-SA 4.0 — 非商业用途，相同方式共享。

参见 [LICENSE](LICENSE) 完整详情。

---

## 问题？

- **GitHub Issues：** [报告错误或建议功能](https://github.com/deanpeters/Product-Manager-Skills/issues)
- **LinkedIn：** [与 Dean Peters 连接](https://linkedin.com/in/deanpeters)
- **Productside：** [了解更多 AI PM 咨询](https://productside.com)

---

**v0.5 — 2026年2月27日**

本版本亮点：
- 新增 4 个来自 The Product Porch 播客关于 PM→总监和总监→VP/CPO 转型集的职业技能与领导力技能
- 在 `app/` 推出 Streamlit (beta) 本地体验场，支持多供应商/模型选择
- 改进 beta 应用的工作流 UX：阶段检测、明确的运行控制和每阶段输出跟踪

**v0.4 — 2026年2月10日**

本版本亮点：
- 修复了引导协议回归问题，其中以简洁为优先的重写可能删除了预期的引导式提问行为
- 将 `workshop-facilitation` 提升为交互式引导的权威来源
- 添加了一致的开头提示、context-dump 绕过路径和 best-guess 模式
- 在交互式技能和引导密集型工作流技能中应用协议链接

**v0.3 — 2026年2月9日**

本版本亮点：
- 共 42 个技能，包括第 7 阶段财务技能和新的 `skill-authoring-workflow`
- 新技能工具：`add-a-skill`、`build-a-skill`、`find-a-skill`、`test-a-skill`、`zip-a-skill`
- 新增面向 Claude、Codex、ChatGPT 和非技术"经验法则"设置的入门文档

由 Dean Peters（Productside.com 首席顾问和培训师）使用 Anthropic Claude 和 OpenAI Codex 构建。

*帮助产品经理用 AI 更聪明地工作。*
