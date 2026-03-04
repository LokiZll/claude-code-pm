# PM 工具运营章程

**最后更新：** 2026-02-09
**目的：** 为构建、测试和分发 PM 技能定义一套务实、教学导向的工具栈。

---

## 为什么需要这份文档

我们通过展示可运行的系统来教学，而不仅仅是观点。
本章程定义了我们使用哪些工具、每个工具最擅长什么工作，以及每个工具可能带来的风险或干扰。

---

## 核心工具栈（推荐）

### 1) VS Code（+ GitHub Copilot）

**最适合：** 团队标准化编辑、指令文件、可复用提示文件，以及企业级部署。
**使用场景：** 需要在贡献者和仓库之间保持一致行为时。

核心能力：
- 工作区级别的指令（`.github/copilot-instructions.md`、`.instructions.md` 和 `AGENTS.md`）用于强制执行共享约定。

### 2) Cursor

**最适合：** 快速多文件智能编辑和仓库感知重构。
**使用场景：** 需要高速起草和重构，并配合严格的人工审查时。

核心能力：
- `.cursor/rules` 中的项目规则，用于可重复的智能体行为。

### 3) OpenAI Codex + ChatGPT

**最适合：** 本地编码辅助，以及针对已连接仓库的云端委托编码任务。
**使用场景：** 需要深度实现速度、测试执行循环和云端交接选项时。

核心能力：
- Codex 网页版需要在 ChatGPT 中连接 GitHub 才能执行仓库相关任务。

### 4) Microsoft 365 Copilot（M365 Copilot）

**最适合：** 在 Word、Excel、PowerPoint、Outlook、Teams 中进行企业原生 PM 工作，以及基于 Graph 的上下文关联。
**使用场景：** 团队已经在 Microsoft 365 生态中工作，需要在日常文档和协作流程中使用 AI 时。

核心能力：
- 基于 Microsoft Graph 的上下文关联，遵循租户权限边界。

### 5) n8n

**最适合：** 确定性自动化流水线和系统间编排。
**使用场景：** 需要可重复的工作流（采集、转换、验证、发布）并具备运维控制能力时。

核心能力：
- 基于 Git 的源代码控制/环境（企业版功能）和强大的自托管控制面。

### 6) Lovable

**最适合：** 快速 UX/原型输出，可同步到 GitHub 供下游工程使用。
**使用场景：** 需要快速演示界面和面向利益相关者的概念验证时。

核心能力：
- 双向 GitHub 同步，需要仓库路径稳定性。

### 7) MoltBot (OpenClaw) [实验性]

**最适合：** 在主流供应商默认设置之外，快速实验替代智能体行为和工作流。
**使用场景：** 想要对比现有工具栈的输出质量、速度和可控性时。

核心能力：
- 灵活的实验平台，用于与 Codex/Claude/Copilot 模式进行并行对比。

---

## 实际分工

1. **叙事 + PM 文档起草：** Microsoft 365 Copilot 和 ChatGPT
2. **技能编写 + 严格合规：** Codex、VS Code、Cursor
3. **工作流自动化 + 打包：** n8n + 仓库脚本（`add-a-skill`、`build-a-skill`、`find-a-skill`、`test-a-skill`）
4. **原型/演示界面：** Lovable
5. **实验性基准测试通道：** MoltBot (OpenClaw) 用于受控 A/B 工作流试验
6. **最终质量关卡：** `scripts/test-a-skill.sh` + 元数据检查 + 人工审查

---

## 防护措施

- 优先使用仓库原生标准，而非工具默认设置。
- 保持指令文件版本控制（`AGENTS.md`、`CLAUDE.md`、Copilot/Cursor 指令资产）。
- 将生成的输出视为草稿，直到通过测试和人工审查验证。
- 对于企业环境，选择遵循租户访问控制和最小权限原则的工具。
- 明确记录计划/功能假设，因为可用性可能因计划和部署区域而异。
- 将实验性工具（例如 MoltBot/OpenClaw）排除在默认发布路径之外，除非它们通过相同的合规检查。

---

## 官方参考资料

- Microsoft 365 Copilot 概述：[Microsoft Learn](https://learn.microsoft.com/en-us/microsoft-365-copilot/microsoft-365-copilot-overview)
- Microsoft 365 Copilot Chat 概述：[Microsoft Learn](https://learn.microsoft.com/en-us/copilot/overview)
- n8n 文档首页：[n8n Docs](https://docs.n8n.io/)
- n8n 源代码控制和环境：[n8n Docs](https://docs.n8n.io/source-control-environments/)
- n8n 隐私和安全责任：[n8n Docs](https://docs.n8n.io/privacy-security/what-you-can-do/)
- Lovable GitHub 集成：[Lovable Docs](https://docs.lovable.dev/integrations/github)
- Cursor 文档：[Cursor Docs](https://cursor.com/docs)
- VS Code 自定义指令：[VS Code Docs](https://code.visualstudio.com/docs/copilot/customization/custom-instructions)
- VS Code 提示文件：[VS Code Docs](https://code.visualstudio.com/docs/copilot/customization/prompt-files)
- Codex 与 ChatGPT 计划：[OpenAI Help](https://help.openai.com/en/articles/11369540-codex-in-chatgpt)
- ChatGPT 中的应用：[OpenAI Help](https://help.openai.com/en/articles/11487775-connectors-in-chatgpt/)
