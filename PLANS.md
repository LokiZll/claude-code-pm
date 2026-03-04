# 产品经理技能 — 开发路线图

**最后更新：** 2026-02-10
**状态：** 阶段 1 已完成 ✅ | 阶段 2 已完成 ✅ | 阶段 3 已完成 ✅ | 阶段 4 已完成 ✅ | 阶段 5 已完成 ✅ | 阶段 6 已完成 ✅ | 阶段 7 已完成 ✅ | 阶段 8 进行中 🚧
**版本：** v0.4（2026年2月10日发布）

---

## 🎉 v0.4 发布

当前状态：42 项技能，在交互式和引导式工作流使用中具有标准化的引导行为。

**v0.4 更新：**
- 修复了一个引导回归问题，即以简洁为重的重写可能会移除预期的逐个问题式引导行为
- 确立 `skills/workshop-facilitation/SKILL.md` 为引导的权威来源
- 添加了协议功能：开场提示、上下文转储绕过模式、最佳猜测模式、进度标签和中断处理
- 将权威引导指南链接到所有交互式技能和引导密集型工作流技能
- Codex 诊断并实现了跨仓库协议修复

---

## 🎉 v0.3 发布

当前状态：42 项技能，具有严格的合规性检查和扩展的入门文档。

**v0.3 新增：**
- 添加了 `skill-authoring-workflow`（构建/添加/验证/文档更新流程的元技能）
- 添加了运营入门文档：
  - `docs/Using PM Skills with ChatGPT.md`
  - `docs/PM Skills Rule-of-Thumb Guide.md`
  - `docs/PM Tooling Operations Charter.md`
- 添加了更清晰的 GitHub ZIP 安装指南（适用于 Claude Desktop/Web）

**基础新增（2026年2月8日）：**
- 阶段 7 财务套件（7 项新技能）
- 自动化工具扩展：`add-a-skill`、`build-a-skill`、`find-a-skill`、`test-a-skill`
- 更严格的元数据和结构合规性 enforcement

> 注意：下面的详细阶段表格保留自早期规划快照，可能引用历史文件命名约定。

**最新新增（2026年2月5日）：**
- `pol-probe`（组件）— 定义生命周期验证实验的模板
- `pol-probe-advisor`（交互式）— 选择 5 种原型类型的决策框架
- `ai-shaped-readiness-advisor`（交互式）— 评估 5 个能力维度的 AI 成熟度（上下文设计、代理编排、成果加速、团队 AI 引导、战略差异化）
- `context-engineering-advisor`（交互式）— 诊断上下文填充与工程；指导记忆架构、检索策略和研究→计划→重置→实施循环

基于 Dean Peters 的 Substack 文章：
- [*先有感觉，快速验证，验证契合度*](https://deanpeters.substack.com/p/vibe-first-validate-fast-verify-fit)
- [*AI 优先很可爱。AI 形态是生存之道。*](https://deanpeters.substack.com/p/ai-first-is-cute-ai-shaped-is-survival)
- [*上下文填充不是上下文工程*](https://deanpeters.substack.com/p/context-stuffing-is-not-context-engineering)

**重大结构变更（2026年2月5日）：**
- 从基于 TYPE 的目录重构为扁平的技能名称目录
- 所有技能文件从 `name.md` 重命名为 `SKILL.md`
- 为每个技能添加 YAML 前言（name、description、type）
- 更新所有文档以反映新结构

**旧结构：**
```
skills/
├── components/user-story.md
├── interactive/positioning-workshop.md
└── workflows/product-strategy-session.md
```

**新结构（符合 Anthropic 规范）：**
```
skills/
├── user-story/SKILL.md
├── positioning-workshop/SKILL.md
└── product-strategy-session/SKILL.md
```

**每个 SKILL.md 包含：**
```yaml
---
name: skill-name
description: 简要描述
type: component|interactive|workflow
---
```

这实现了与 `~/.claude/skills/` 目录和标准 Anthropic 技能工具的兼容性。

---

<a id="future-skill-candidates"></a>
## 🔮 未来技能候选（详细）

对 [`README.md`](README.md#future-skills) 中简短列表的详细扩展。

### 产品管理的危险动物
**类型：** 工作流技能

特征人质谈判和利益相关者穿梭外交。诊断你遇到的是哪种动物（HiPPO、RHiNO、WoLF，等等！），然后应用战术模式进行控制、重定向或战略性撤退。产品管理最难的部分有时候不是构建产品本身；而是在每个人都想要不同东西的会议上生存下来。

### 产品经理的定价
**类型：** 交互式顾问

在决策定价时避免恐慌螺旋和失败出汗。涵盖价值定价、包装策略、定价页面心理学、祖父条款谈判，以及如何在不引发大规模流失的情况下提价。没有什么比"我们应该对此收取多少费用？"更能让产品经理恐慌的了。

### 经典商业战略框架
**类型：** 组件技能套件

让旧但不过时的战略工具为代理准备好形式：安索夫矩阵（增长战略）、BCG 矩阵（投资组合优先级排序）、波特五力分析（竞争分析）、蓝海战略（无竞争市场空间），以及正确执行的 SWOT。你的 MBA 朋友们整天挂在嘴边的框架，现在设计用于驱动决策而不是装饰幻灯片。

### 产品经理的讲故事
**类型：** 交互式工作坊

教产品经理如何带来戏剧性而不是制造麻烦。涵盖路线图演示的叙事弧线、利益相关者讲故事模式、演示编排、投资者推介结构、让他们感受客户痛苦的技术，以及哈卡瓦蒂风格的演说。建立在职业歌剧演员的经验教训之上：掌控房间、唱出高音，让他们期待返场。

### 产品经理的提示构建
**类型：** 组件技能套件

工业级提示工程。构建设置上下文和护栏的团队会议启动器、分步指导复杂流程的多轮工作流向导，以及从混乱输入重建工件（如 PRD）的逆向工程模板。因为一次性提示是给业余爱好者的；可重复的提示系统是给专业人士的。

### 产品管理的噩梦
**类型：** 交互式诊断

当事情不如预期时使用。检测早期警告信号的遥测、严重程度评估的分流协议，以及控制和恢复的战术 playbook。涵盖经典案例：采用秀场、功能墓地、指标操纵、发布遗忘症和技术债务野火。加上预防策略，这样你就不会成为下季度恐怖故事的主角。

---

## 概述

本仓库包含从 Dean Peters 的 `product-manager-prompts` 仓库中提炼的产品经理技能。技能分为三种类型，形成三层架构：

```
┌─────────────────────────────────────────┐
│   工作流技能                             │
│   （编排多个技能）                       │
│   例如："product-strategy-session.md"   │
└─────────────────────────────────────────┘
              ↓ 引用
┌─────────────────────────────────────────┐
│   交互式技能                             │
│   （多轮问答流程）                       │
│   例如："positioning-workshop.md"       │
└─────────────────────────────────────────┘
              ↓ 使用
┌─────────────────────────────────────────┐
│   组件技能                               │
│   （模板/工件）                          │
│   例如："positioning-statement.md"      │
└─────────────────────────────────────────┘
```

---

## 技能类型说明

### 组件技能
**是什么：** 单个可交付成果或工件（用户故事、史诗、定位声明、PRD 章节、OKR 等）

**特点：**
- 自包含、可复用的构建块
- 专注于"如何很好地创建 X"
- 模板 + 质量标准 + 示例 + 陷阱
- 被工作流和交互式技能引用

**示例：** `user-story.md` — 如何编写带有验收标准的正确用户故事

---

### 交互式技能
**是什么：** 多轮对话流程，通过顺序提问收集上下文，并提供智能的下一步建议。

**特点：**
- 一次问一个问题（或小批量）
- 最多限制在 3-5 个问题
- 用答案告知后续问题
- 提供**枚举的、上下文感知 的建议**（3-5 个编号选项）
- 允许用户按数字选择（"1"、"2 & 4"）或提供自定义输入
- 根据用户选择进行调整
- 在最后应用组件技能

**示例：** `positioning-workshop.md` — 引导用户完成发现问答，然后使用 `positioning-statement.md` 组件生成定位声明

---

### 工作流技能
**是什么：** 多步骤流程或框架（发现访谈、路线图规划、利益相关者分析等）

**特点：**
- 编排多个活动
- 引用组件技能和交互式技能
- 包含决策点和分支逻辑
- 专注于"如何完成流程 Y"

**示例：** `product-strategy-session.md` — 引导完成定位→问题陈述→待完成工作→路线图（编排多个组件和交互式技能）

---

## 阶段 1：核心组件技能（进行中）

**目标：** 构建所有其他技能引用的原子构建块。

**状态：** ✅ = 完成 | 🚧 = 进行中 | ⏳ = 已规划

| # | 技能 | 源提示 | 状态 |
|---|------|--------|------|
| 1 | `positioning-statement.md` | `positioning-statement.md` | ✅ |
| 2 | `problem-statement.md` | `framing-the-problem-statement.md` | ✅ |
| 3 | `user-story.md` | `user-story-prompt-template.md` | ✅ |
| 4 | `jobs-to-be-done.md` | `jobs-to-be-done.md` | ✅ |
| 5 | `proto-persona.md` | `proto-persona-profile.md` | ✅ |
| 6 | `epic-hypothesis.md` | `backlog-epic-hypothesis.md` | ✅ |

**理由：** 这六项技能是基础。它们被广泛使用，容易理解，并被大多数其他产品经理工件引用。

---

## 阶段 2：扩展组件技能（已规划）

**目标：** 构建扩展工具包的支持性工件。

| # | 技能 | 源提示 | 状态 |
|---|------|--------|------|
| 7 | `press-release.md` | `visionary-press-release.md` | ✅ |
| 8 | `user-story-splitting.md` | `user-story-splitting-prompt-template.md` | ✅ |
| 9 | `user-story-mapping.md` | `user-story-mapping.md` | ✅ |
| 10 | `recommendation-canvas.md` | `recommendation-canvas-template.md` | ✅ |
| 11 | `storyboard.md` | `storyboard-storytelling-prompt.md` | ✅ |
| 12 | `eol-message.md` | `eol-for-a-product-message.md` | ✅ |

---

## 阶段 3：研究与分析组件技能（已规划）

**目标：** 构建专门的、不太常用的工件。

| # | 技能 | 源提示 | 状态 |
|---|------|--------|------|
| 13 | `customer-journey-map.md` | `customer-journey-mapping-prompt-template.md` | ✅ |
| 14 | `pestel-analysis.md` | `pestel-analysis-prompt-template.md` | ✅ |
| 15 | `company-research.md` | `company-profile-executive-insights-research.md` | ✅ |

---

## 阶段 4：交互式技能（已规划）

**目标：** 构建多轮发现流程，收集上下文并应用组件技能。

| # | 技能 | 目的 | 状态 |
|---|------|------|------|
| 16 | `positioning-workshop.md` | 多轮流程发现定位上下文 | ✅ |
| 17 | `discovery-interview-prep.md` | 指导客户发现访谈准备 | ✅ |
| 18 | `prioritization-advisor.md` | 帮助根据上下文选择优先级框架 | ✅ |
| 19 | `tam-sam-som-calculator.md` | 带引用的自适应 TAM/SAM/SOM 预测 | ✅ |
| 20 | `epic-breakdown-advisor.md` | 指导史诗拆分和故事创建 | ✅ |
| 21 | `opportunity-solution-tree.md` | 生成 OST，包含机会/解决方案映射和概念验证选择 | ✅ |
| 22 | `user-story-mapping-workshop.md` | 创建故事地图的引导流程，包含骨架和发布切片 | ✅ |
| 23 | `customer-journey-mapping-workshop.md` | 绘制客户旅程的引导流程，包含痛点和机会 | ✅ |
| 24 | `problem-framing-canvas.md` | MITRE 问题框架画布（向内看/向外看/重构） | ✅ |
| 25 | `lean-ux-canvas.md` | Jeff Gothelf Lean UX Canvas v2（假设驱动规划） | ✅ |

**注意：** 交互式技能应该：
- 最多限制在 3-5 个问题
- 每个决策点提供 3-5 个枚举选项
- 允许数字选择或自定义输入
- 为数据驱动的技能提供真实世界引用

---

## 阶段 5：工作流技能（已完成）

**目标：** 将组件 + 交互式技能编排成端到端流程。

| # | 技能 | 目的 | 编排内容 | 状态 |
|---|------|------|----------|------|
| 26 | `product-strategy-session.md` | 端到端产品定位到路线图 | 多个组件 + 交互式技能 | ✅ |
| 27 | `discovery-process.md` | 完整发现周期，从问题到验证 | 发现、访谈、综合 | ✅ |
| 28 | `roadmap-planning.md` | 战略性路线图开发 | 史诗、OKR、利益相关者映射 | ✅ |
| 29 | `prd-development.md` | 结构化 PRD 创建流程 | 问题、人物画像、故事、验收标准 | ✅ |

---

## 不转换（已搁置）

来自 `product-manager-prompts` 的这些提示**不会**被转换为技能：

- `a-generative-AI-prompt-builder-for-product-professionals.md`（元提示）
- `Dangerous Animals of Product Management Beast Generator.md`（传统创意生成器；已被上述结构化工作流候选取代）
- `Nightmares of Product Management Movie Title Generator Prompt.md`（有趣/创意）
- `futuristic-product-faq.md`（高度专业化）
- `strategic-scrum-team-session-kickoff.md`（工作流 — 可能在阶段 5 重新考虑）
- `reverse-engineer-IEEE830srs-to-PRD-prompt-template.md`（小众）
- `reverse-engineer-ISO29148-to-PRD-prompt-template.md`（小众）

---

## 技能依赖关系图（初步）

```
positioning-statement.md
├─ 引用: problem-statement.md
├─ 引用: jobs-to-be-done.md
└─ 引用: proto-persona.md

user-story.md
├─ 引用: proto-persona.md
└─ 引用: problem-statement.md

epic-hypothesis.md
├─ 引用: jobs-to-be-done.md
└─ 引用: proto-persona.md

user-story-splitting.md
└─ 引用: user-story.md

positioning-workshop.md (交互式)
├─ 使用: positioning-statement.md
├─ 使用: proto-persona.md
└─ 使用: jobs-to-be-done.md

opportunity-solution-tree.md (交互式)
├─ 使用: problem-statement.md
├─ 使用: jobs-to-be-done.md
├─ 使用: epic-hypothesis.md
└─ 使用: user-story.md

product-strategy-session.md (工作流)
├─ 使用: positioning-workshop.md
├─ 使用: problem-statement.md
├─ 使用: jobs-to-be-done.md
└─ 使用: roadmap-planning.md
```

---

## 成功标准

### 阶段 1 完成条件：
- [ ] 所有 6 项核心组件技能已起草
- [ ] 技能遵循 CLAUDE.md 结构（目的、关键概念、应用、示例、陷阱、参考）
- [ ] 添加了相关技能之间的交叉引用
- [ ] Dean 批准质量和深度

### 阶段 2 完成条件：
- [ ] 扩展组件技能已起草
- [ ] 技能与阶段 1 组件集成
- [ ] 故事拆分技能适用于故事和史诗

### 阶段 4 完成条件：
- [ ] 交互式技能使用有限的多轮流程（3-5 个问题）
- [ ] 枚举选项（每个问题 3-5 个）
- [ ] 优雅处理数字选择、多选、自定义输入
- [ ] 在发现流程结束时应用组件技能

### 阶段 5 完成条件：
- [ ] 工作流技能编排组件 + 交互式技能
- [ ] 记录决策点和分支逻辑
- [ ] 使用真实产品经理场景测试端到端流程

---

## 未来开发注意事项

### 技能组合模式
- **组件技能**永远不应该引用工作流或交互式技能（单向依赖）
- **交互式技能**可以引用组件技能但不能引用工作流
- **工作流技能**可以同时引用组件和交互式技能

### 质量标准
- 所有技能必须通过 CLAUDE.md 的质量检查清单：
  - 代理就绪（无需澄清问题）
  - 自包含（定义自己的术语）
  - 实用（至少有一个具体示例）
  - 有观点（采取立场）
  - 可略读（标题 + 要点传达 80% 的价值）
  - 零废话（每个词都要物有所值）

### 要跟踪的元数据
- 源提示文件名
- 创建日期
- 最后更新
- 相关技能（引用、被引用）
- 引用的外部框架

---

## 时间表（预期）

- **阶段 1：** 2026 年 2 月（6 项技能）✅
- **阶段 2：** 2026 年 3 月（6 项技能）✅
- **阶段 3：** 2026 年 4 月（3 项技能）✅
- **阶段 4：** 2026 年 5 月（10 项交互式技能）✅
- **阶段 5：** 2026 年 6 月起（4 项工作流技能）✅
- **阶段 6：** 未来（AI 产品经理编排技能）📋

---

## 阶段 6：AI 产品经理编排技能（未来）

**目标：** 为 Teresa Torres 框架和"面向产品经理的上下文工程"研究中识别的剩余 AI 产品经理学科构建技能。

**状态：** 📋 已规划（尚未开始）

**背景：** 综合研究文档识别的 **5 个必要的 AI 产品经理学科**：
1. ✅ **上下文工程** — 已完成（`context-engineering-advisor`）
2. 📋 **编排** — 将复杂目标分解为代理工作流
3. 📋 **可观测性** — 跟踪和日志记录以调试 AI 推理
4. 📋 **评估** — AI 输出的自动化质量测试
5. 📋 **维护** — 随着模型漂移的持续更新

### 已规划的技能（优先级顺序）

| # | 技能 | 类型 | 目的 | 优先级 |
|---|------|------|------|--------|
| 34 | `agent-orchestration-advisor` | 交互式 | 指导产品经理将复杂任务分解为多步代理工作流（研究→综合→批评→决策） | 高 |
| 35 | `ai-product-evals` | 组件 | 设计评估框架的模板（黄金数据集、代码断言、LLM 即裁判、人工评估） | 高 |
| 36 | `ai-observability-framework` | 组件 | 在 AI 产品中实现跟踪、日志和错误分析的指南 | 中 |
| 37 | `ai-maintenance-planning` | 组件 | 随着模型漂移或用户数据变化规划持续更新的模板 | 中 |
| 38 | `ai-product-orchestrator` | 工作流 | 完整端到端流程：发现→上下文设计→编排→评估→维护（2-4 周） | 低 |

### 优先级理由

**高优先级（编排 + 评估）：**
- **编排**补充上下文工程（如何构建多步 AI 工作流）
- **评估**对生产 AI 产品至关重要（质量衡量）
- 两者都是产品经理构建 AI 功能的直接需求

**中优先级（可观测性 + 维护）：**
- **可观测性**更具技术性但帮助产品经理调试 AI 系统
- **维护**是长期关注点（解决数月的模型漂移问题）
- 两者都支持发布后的运营卓越

**低优先级（工作流）：**
- **AI 产品编排器**工作流应等待组件/交互式技能经过实战检验
- 将所有 5 个学科编排成完整流程

### 依赖关系

```
context-engineering-advisor (✅ 已完成)
    ↓ 启用
agent-orchestration-advisor (📋 已规划)
    ↓ 需要
ai-product-evals (📋 已规划)
    ↓ 支持
ai-observability-framework (📋 已规划)
    ↓ 维护
ai-maintenance-planning (📋 已规划)
    ↓ 全部由
ai-product-orchestrator (📋 已规划，工作流)
```

### 源材料

所有阶段 6 技能将来自：
- **研究文档：** `/research/Context Engineering for Product Managers.md`
- **Teresa Torres：** *Continuous Discovery Habits*（5 个 AI 产品经理学科）
- **Marty Cagan：** *Empowered*（AI 时代的 4 大风险）
- **Google/Anthropic：** 上下文工程、RAG、记忆系统的技术白皮书

### 注意事项

- **代理编排**与 `ai-shaped-readiness-advisor` 能力 #2（代理编排成熟度级别）密切相关
- **评估**框架连接到 `pol-probe-advisor`（验证实验）和 `discovery-process`（质量衡量）
- **可观测性**和**维护**更具技术性，但对生产 AI 产品至关重要

---

**准备提炼。** 🚀
