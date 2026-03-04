# 使用 PM 技能与 Codex

Codex 可以直接从您的仓库文件中应用这些技能。有两条实用路径：
- 本地工作区（Codex 在您的编码环境中）
- ChatGPT 上的 Codex（`chatgpt.com/codex`）已连接 GitHub
- 通过 `npx skills` 从技能市场安装

如果您想在直接使用 Codex 之前进行本地快速演练，请尝试 Streamlit（beta）游乐场：

```bash
pip install -r app/requirements.txt
streamlit run app/main.py
```

---

## 选项 1：本地工作区（最快）

1. 在您的 Codex 工作区中打开本仓库。
2. 在 `skills/<skill-name>/SKILL.md` 选择一个技能文件。
3. 使用显式文件路径提示 Codex。

示例：

```text
Using the skill at skills/prd-development/SKILL.md, create a PRD for a mobile onboarding redesign. Ask up to 3 clarifying questions first, then proceed.
```

### 如何应用技能类型

- **组件技能**：请求特定工件（例如用户故事、定位声明、史诗假设）。
- **交互式技能**：期望 3-5 个适应性问题，然后是编号建议。
- **工作流技能**：请 Codex 概述阶段，然后一次执行一个阶段。

### 链接多个技能

```text
First use skills/problem-framing-canvas/SKILL.md to define the problem. Then apply skills/user-story/SKILL.md to write stories for the chosen solution.
```

---

## 选项 2：ChatGPT 上的 Codex（已连接 GitHub）

ChatGPT 上的 Codex 可对已连接的仓库运行。不需要 ZIP 上传流程。
可用性可能因计划和销售地区而异。

1. 打开 [Codex](https://chatgpt.com/codex)。
2. 出现提示时连接 GitHub（或通过 ChatGPT 设置）。
3. 选择本仓库和分支。
4. 提示 Codex 使用特定的技能路径，例如：

```text
Use skills/finance-based-pricing-advisor/SKILL.md to evaluate whether we should test a 10% price increase. Show assumptions and risks.
```

### 实用提示模式

使用此结构保持输出一致：

```text
Using skills/<skill-name>/SKILL.md:
1) Ask up to 3 clarifying questions.
2) Follow the skill sections exactly.
3) Show output in markdown.
4) End with risks, assumptions, and next steps.
```

---

## 选项 3：从 skills.sh 安装（无需本地克隆）

如果您喜欢市场风格的安装，请使用 Skills CLI。

首先发现：

```bash
npx skills find product management
npx skills add deanpeters/Product-Manager-Skills --list
```

为 Codex 安装：

```bash
npx skills add deanpeters/Product-Manager-Skills --skill <skill-name> -a codex -g
```

示例：

```bash
npx skills add deanpeters/Product-Manager-Skills --skill user-story -a codex -g
npx skills add deanpeters/Product-Manager-Skills --skill prd-development -a codex -g
npx skills add deanpeters/Product-Manager-Skills --skill finance-based-pricing-advisor -a codex -g
```

等效的 GitHub URL 形式（也在 skills.sh 页面上支持）：

```bash
npx skills add https://github.com/deanpeters/Product-Manager-Skills --skill <skill-name>
```

显示为 Codex 安装的技能：

```bash
npx skills list -a codex
```

### 与仓库工具配对（推荐）

如果您在本地有仓库，请先使用内置的发现工具，然后使用 `npx skills` 安装：

```bash
./scripts/find-a-skill.sh --keyword pricing --type interactive
npx skills add deanpeters/Product-Manager-Skills --skill finance-based-pricing-advisor -a codex -g
```

这可以在安装前提供更好的本地过滤。

### 无需克隆即可发现技能

如果您不想克隆本仓库：

1. 搜索市场技能：
   ```bash
   npx skills find pricing
   ```
2. 列出本仓库中的可用技能：
   ```bash
   npx skills add deanpeters/Product-Manager-Skills --list
   ```
3. 安装您想要的：
   ```bash
   npx skills add deanpeters/Product-Manager-Skills --skill <skill-name> -a codex -g
   ```

您也可以在 [skills.sh](https://skills.sh/) 上浏览并从每个技能页面复制命令。

---

## 故障排除

- **Codex 找不到文件**：确认仓库/分支选择和精确的区分大小写的路径。
- **输出过于笼统**：提供真实约束（阶段、KPI 目标、客户群、时间线）。
- **格式漂移**：明确指示 Codex 遵循"目的、关键概念、应用、示例、常见陷阱、参考"。

---

## 官方参考

- [ChatGPT 上的 Codex](https://openai.com/index/introducing-codex/)
- [Codex 入门指南](https://help.openai.com/en/articles/11096431-getting-started-with-codex)
- [ChatGPT 应用（GitHub 连接）](https://help.openai.com/en/articles/11487775-connectors-in-chatgpt/)
- [技能首页](https://skills.sh/)
- [Skills CLI 文档](https://skills.sh/docs/cli)
