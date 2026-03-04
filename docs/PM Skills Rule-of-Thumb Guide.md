# PM 技能经验法则指南（非技术 PM 适用）

如果所有这些内容让您感到困惑，请先使用本页。

---

## 30 秒决策

1. **我不写代码，只想要聊天中的结果**
   使用 **ChatGPT Projects**（上传几个技能文件）或 **Claude 技能 ZIP 上传**。

2. **我会用终端，想要最好的质量/控制**
   使用 **Claude Code** 或 **Codex** 对接本地仓库。

3. **我的公司是微软优先**
   使用 **M365 Copilot**，并配合经批准的连接器和治理。

4. **我需要跨工具自动化**
   使用 **n8n** 配合本仓库的脚本。

---

## 简单法则

- **本地仓库** = 最佳控制和最高质量
- **ZIP 上传** = 对非技术用户最简单（Claude 技能）
- **应用/连接器/MCP** = 最适合企业集成和自动化

---

## 我应该选择哪种方法？

| 场景 | 最佳选择 | 原因 |
|---|---|---|
| "我今天只需要一个 PM 产出" | ChatGPT Project + 上传技能文件 | 快速启动，无需代码 |
| "我使用 Claude 应用，想要可重用的技能" | Claude 自定义技能 ZIP 上传 | 与 Claude 技能 UI 配合使用 |
| "我想要最好的质量和可重复的工作流程" | Claude Code 或 Codex 对接本地仓库 | 完整文件访问 + 紧密迭代 |
| "我的组织需要企业级控制" | M365 Copilot（+ 经批准的连接器） | 治理和租户边界 |
| "我需要管道，而不是一次性的聊天" | n8n + 仓库脚本 | 可重复的自动化 |

---

## 初学者默认设置（先使用这些）

### 默认 A：ChatGPT（非技术）

1. 创建一个 ChatGPT Project。
2. 从 `skills/<skill-name>/SKILL.md` 上传 1-3 个技能。
3. 在 Project 指令中粘贴以下内容：

```text
Use uploaded skill files as operating standards.
Follow sections in order: Purpose, Key Concepts, Application, Examples, Common Pitfalls, References.
Ask up to 3 clarifying questions when context is missing.
```

### 默认 B：Claude（非技术）

1. 运行 `./scripts/zip-a-skill.sh --preset core-pm`（或 `--skill <skill-name>`）。
2. 打开 `dist/skill-zips/`。
3. 在 Claude 技能设置中上传 ZIP。

---

## 常见困惑（及解决方法）

- **"我可以将本地文件夹同步到聊天应用吗？"**
  通常不能。请使用本地编码工具、文件上传或应用连接。

- **"我需要 MCP 吗？"**
  不需要，不是起步必需的。MCP 是一个高级集成路径。

- **"我需要 ZIP 文件来做所有事吗？"**
  不需要。ZIP 主要是 Claude 自定义技能工作流程。

- **"我应该使用一个巨大的全能技能文件吗？"**
  不应该。从 1-3 个专注的技能开始，以获得更好的输出质量。

---

## 下一步去哪里

- Claude 设置：[`docs/Using PM Skills with Claude.md`](Using%20PM%20Skills%20with%20Claude.md)
- Codex 设置：[`docs/Using PM Skills with Codex.md`](Using%20PM%20Skills%20with%20Codex.md)
- ChatGPT 设置：[`docs/Using PM Skills with ChatGPT.md`](Using%20PM%20Skills%20with%20ChatGPT.md)
- 构建您自己的技能：[`docs/Building PM Skills.md`](Building%20PM%20Skills.md)
