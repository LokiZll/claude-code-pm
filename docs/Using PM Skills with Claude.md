# 使用 PM 技能与 Claude

本仓库是一个专为 AI 代理设计的 PM 技能文件库。Claude Code（CLI）和 Claude Cowork（工作区）都可以读取这些文件，并将它们作为结构化指令应用。

在 Claude 中运行之前，您也可以使用 Streamlit（beta）游乐场进行本地快速实验：

```bash
pip install -r app/requirements.txt
streamlit run app/main.py
```

---

## 使用 Claude Code（CLI）

Claude Code 是 Anthropic 官方的命令行界面。它可以从本地文件系统读取文件，并直接应用技能。

### 快速开始

1. **将本仓库克隆到本地**：
   ```bash
   git clone https://github.com/deanpeters/Product-Manager-Skills.git
   cd product-manager-skills
   ```

2. **在终端中进入仓库目录**：
   ```bash
   cd product-manager-skills
   ```

3. **使用技能引用调用 Claude Code**：
   ```bash
   claude "Using the skill at skills/prd-development/SKILL.md, create a PRD for our mobile onboarding redesign"
   ```

### 如何应用技能

**组件技能**（模板/工件）：
```bash
claude "Using skills/user-story/SKILL.md, write user stories for a checkout flow"
```

**交互式技能**（引导式发现）：
```bash
claude "Use skills/prioritization-advisor/SKILL.md to help me choose a prioritization framework"
```
Claude 会提出 3-5 个适应性问题，然后提供编号建议。回复方式：
- 单个数字：`"2"`
- 多个选择：`"1 & 3"`
- 自定义输入：`"我想专注于留存指标"`

**工作流技能**（端到端流程）：
```bash
claude "Run skills/discovery-process/SKILL.md for our enterprise customer churn problem"
```
这些技能会协调多个阶段。Claude 会先概述流程，然后逐步执行。

### 使用多个技能

明确链接技能：
```bash
claude "First use skills/problem-framing-canvas/SKILL.md to define the problem. Then apply skills/opportunity-solution-tree/SKILL.md to map solutions."
```

### 全局安装技能（可选）

您可以将技能安装到 Claude 的全局技能目录中，以便从任何项目访问：

1. **将技能复制到 Claude 的目录**：
   ```bash
   mkdir -p ~/.claude/skills
   cp -r skills/* ~/.claude/skills/
   ```

2. **无需文件路径即可调用**：
   ```bash
   claude "Use the user-story skill to write stories for checkout"
   ```

Claude 会自动在 `~/.claude/skills/` 中查找技能。

### 通过 skills.sh 安装（可选）

如果您更喜欢市场风格的安装方式，可以在不克隆本仓库的情况下发现和安装技能。

1. **搜索市场**：
   ```bash
   npx skills find product management
   ```

2. **列出本仓库中的技能**：
   ```bash
   npx skills add deanpeters/Product-Manager-Skills --list
   ```

3. **直接为 Claude Code 安装**：
   ```bash
   npx skills add deanpeters/Product-Manager-Skills --skill user-story -a claude-code -g
   ```

4. **确认已为 Claude Code 安装的内容**：
   ```bash
   npx skills list -a claude-code
   ```

5. **在 Claude Code 中使用**：
   ```bash
   claude "Use the user-story skill to write stories for checkout"
   ```

如果您使用的是不支持 `--agent` 的旧版 CLI，请先安装，然后手动复制：

```bash
npx skills add deanpeters/Product-Manager-Skills@user-story
mkdir -p ~/.claude/skills
cp -R ~/.codex/skills/user-story ~/.claude/skills/
```

替代安装语法（也显示在 skills.sh 页面上）：
   ```bash
   npx skills add deanpeters/Product-Manager-Skills@user-story
   ```

<a id="github-zip-install"></a>
### 从 GitHub ZIP 安装（Claude Desktop 或 Claude Web）

自定义技能需要手动上传。Claude 不会从 GitHub 仓库 URL 持续同步技能。

Claude 技能 UI 期望每个上传的技能都包含一个 `Skill.md` 文件（区分大小写）。本仓库将源文件存储为 `SKILL.md`，因此需要先打包。

1. **从 GitHub 下载本仓库**（Code -> Download ZIP），然后解压。
2. **为您想要的技能构建可上传的 ZIP**：
   ```bash
   ./scripts/zip-a-skill.sh --skill user-story
   ```
   例如仅组件技能的一个完整类别：
   ```bash
   ./scripts/zip-a-skill.sh --type component --output dist/skill-zips
   ```
   对于精选的入门包：
   ```bash
   ./scripts/zip-a-skill.sh --preset core-pm --output dist/skill-zips
   ```
   对于所有技能一次打包：
   ```bash
   ./scripts/zip-a-skill.sh --all --output dist/skill-zips
   ```
3. **在 Claude Desktop 或 Claude Web 中**：
   - 进入 **Settings -> Capabilities -> Skills**
   - 点击 **Upload skill**
   - 从 `dist/skill-zips/` 中选择一个 ZIP 文件
4. **启用上传的技能**并运行快速冒烟测试提示。

`zip-a-skill.sh` 会在内部运行 `package-claude-skills.sh`，剥离不支持的上传 frontmatter 键（例如 `type`），然后将打包的文件夹打包成 ZIP 以供上传。

### 高级选项：MCP 集成

如果您想要更深入的工具/仓库集成（而不是 ZIP 上传工作流），请使用 MCP。这是与自定义技能上传不同的设置路径。

- Anthropic 帮助：[在 Claude 中使用技能](https://support.claude.com/en/articles/12512180-using-skills-in-claude)
- Anthropic 文档：[模型上下文协议 (MCP)](https://docs.anthropic.com/en/docs/mcp)

### Claude Code 使用技巧

- **提供具体的上下文**：提供目标、约束、目标用户和相关背景
- **明确引用文件路径**：当技能未全局安装时
- **使用多轮对话**：交互式技能在对话模式下效果最佳
- **组合技能**：工作流技能通常会自动引用组件和交互式技能

### 故障排除

**Claude 找不到文件**：
- 验证您是否在 `product-manager-skills` 目录中
- 检查文件路径是否正确（区分大小写）
- 使用 `ls skills/` 确认技能名称

**输出过于笼统**：
- 提供更具体的约束和示例
- 让 Claude 先提出澄清问题
- 明确引用技能的"示例"部分

**Claude 不遵循技能格式**：
- 提醒它："遵循技能结构：目的、关键概念、应用、示例、常见陷阱、参考"

---

## 使用 Claude Cowork（工作区）

Claude Cowork 是 Anthropic 的工作区集成（类似于 Cursor、Windsurf 等）。它可以将技能加载为持久知识模块。

### 快速开始

1. **在 Cowork 中打开仓库**：
   - File → Open Workspace
   - 选择 `product-manager-skills` 文件夹

2. **自然引用技能**：
   ```
   Using the PRD Development skill, create a PRD for our mobile feature
   ```

3. **Cowork 会自动找到** `skills/prd-development/SKILL.md` 并应用它。

### 技能在 Cowork 中的工作方式

**组件技能** — 请求特定工件：
```
Use the positioning-statement skill to define our positioning for enterprise customers
```

**交互式技能** — 对话流程：
```
Run the prioritization-advisor skill. I need help choosing a framework.
```
Cowork 会在对话中提出适应性问题，提供编号选项。在聊天中回复：
- `2`（选择选项 2）
- `1 & 4`（选择多个）
- `Tell me more about option 3`（请求详情）

**工作流技能** — 多阶段流程：
```
Start the discovery-process workflow for our B2B customer retention problem
```
Cowork 会概述阶段并逐步执行，在决策点提示输入。

### 将技能加载为知识模块

要跨会话持久访问：

1. **将技能添加到 Cowork 的知识库**：
   - Settings → Knowledge Modules
   - Add Folder: `product-manager-skills/skills`

2. **技能变得全局可用**：
   ```
   Use the epic-breakdown-advisor skill
   ```
   无需指定文件路径。

### 使用多个技能

Cowork 理解技能依赖关系。当您调用工作流技能时，它会自动引用相关的组件和交互式技能：

```
Run the product-strategy-session workflow
```

Cowork 将：
1. 使用 `positioning-workshop`（交互式）
2. 应用 `problem-statement`（组件）
3. 参考 `jobs-to-be-done`（组件）
4. 协调 `roadmap-planning`（工作流）

### Cowork 使用技巧

- **技能跨会话持久化**：加载后，Cowork 会记住技能格式
- **按名称引用**：只需说"使用 [技能名称] 技能"——Cowork 会找到文件
- **自然语言有效**：不需要精确的文件路径
- **隐式组合技能**：工作流技能会自动协调相关技能
- **请求示例**：先说"先给我展示一个技能中的示例"

### 故障排除

**Cowork 无法识别技能**：
- 验证工作区包含 `product-manager-skills` 文件夹
- 检查 Settings → Knowledge Modules 确认技能已加载
- 尝试使用完整路径：`skills/user-story/SKILL.md`

**输出不符合技能格式**：
- 说："精确遵循 [技能名称] 技能结构"
- 引用具体部分："使用技能中的应用部分"

**交互式技能跳过问题**：
- 明确请求："先一个一个地问我发现式问题"

---

## 对比：Claude Code 与 Cowork

| 功能 | Claude Code（CLI） | Claude Cowork（工作区） |
|---------|------------------|---------------------------|
| **访问方式** | 命令行终端 | IDE/编辑器集成 |
| **技能加载** | 显式文件路径或全局安装 | 自动工作区扫描 |
| **多轮对话** | 终端中的对话 | 内联聊天带代码上下文 |
| **最适用于** | 独立 PM 工作、快速工件 | 集成开发、上下文感知工作 |
| **技能链接** | 显式（先 X 后 Y） | 隐式（工作流自动协调） |

---

## 通用最佳实践（两种工具）

### 1. 从上下文开始
在调用技能之前，提供：
- 目标：您要完成什么
- 约束：时间、资源、数据可用性
- 受众：谁将使用输出
- 背景：相关产品/用户上下文

示例：
```
Context: We're a B2B SaaS product with 50 enterprise customers. Churn is 15% annually.
I need to run discovery interviews to understand why.

Use the discovery-interview-prep skill to plan 5 customer interviews over 2 weeks.
```

### 2. 了解您的技能类型
- **组件**（10-30 分钟）：单个工件（用户故事、定位声明、史诗）
- **交互式**（30-90 分钟）：带适应性问题的引导式发现
- **工作流**（数天/数周）：端到端流程（发现周期、PRD 开发、路线图规划）

### 3. 让交互式技能驱动
不要跳过问题。交互式技能会提出 3-5 个问题来收集上下文，然后提供智能建议。诚实地回答——建议的质量取决于准确的输入。

### 4. 明确链接技能（或让工作流处理）
对于自定义流程：
```
First use problem-framing-canvas, then opportunity-solution-tree, then pol-probe-advisor
```

对于标准流程：
```
Run the discovery-process workflow
```
（它会自动处理链接。）

### 5. 迭代输出
技能产生草稿。优化它们：
```
This positioning statement is close, but too feature-focused. Rewrite emphasizing business outcomes.
```

### 6. 参考示例
每个技能都包含真实世界的示例。请求查看：
```
Show me the "good" and "bad" examples from the user-story skill before we start
```

---

## 技能类别快速参考

### 组件技能（16 个）
特定交付物的模板。在需要标准工件时使用。

**示例**：`user-story`、`positioning-statement`、`epic-hypothesis`、`problem-statement`、`pol-probe`

### 交互式技能（14 个）
引导式发现流程。在需要帮助决定方法或收集上下文时使用。

**示例**：`prioritization-advisor`、`epic-breakdown-advisor`、`context-engineering-advisor`、`pol-probe-advisor`、`agent-orchestration-advisor`

### 工作流技能（4 个）
端到端流程。在运行完整 PM 周期时使用。

**示例**：`discovery-process`、`prd-development`、`roadmap-planning`、`product-strategy-session`

---

## 需要帮助？

- **自述文件**：请参阅主 [README.md](../README.md) 获取完整技能目录
- **技能结构**：每个技能都有目的、关键概念、应用、示例、常见陷阱、参考
- **CLAUDE.md**：请参阅 [CLAUDE.md](../CLAUDE.md) 了解技能设计理念
- **问题**：在 [GitHub Issues](https://github.com/deanpeters/Product-Manager-Skills/issues) 报告问题

---

**准备好使用 Claude 与 PM 技能了吗？** 从目录中选择一个技能，从明确的目标和上下文开始。Claude 会引导您完成其余步骤。
