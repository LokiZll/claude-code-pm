# 添加技能实用指南

**目的：** 使用 AI 智能体将原始 PM 内容自动转换为正式技能。

---

## 概述

`add-a-skill.sh` 实用工具通过以下方式简化技能创建：
1. **分析** 原始 PM 内容（笔记、框架、模板）
2. **建议** 适当的技能类型和结构
3. **生成** 包含示例和模板的完整技能文件
4. **验证** 元数据和结构
5. **自动更新** 项目文档
6. **暂存** 文件以供 git 提交

此实用工具采用**适配器驱动**设计。它开箱即用地支持 Claude Code，支持与任何 AI CLI 配合使用的手动模式（`--agent manual`），并可通过自定义适配器进行扩展。

---

## 快速开始

### 前置条件

1. **使用以下执行模式之一：**
   - [Claude Code](https://claude.ai/download)（推荐，完全集成）
   - `--agent manual`（在任何 AI CLI 中运行提示，然后粘贴回复）
   - 基于 `scripts/adapters/ADAPTER_TEMPLATE.sh` 的自定义适配器

2. **确保已安装 Python 3**（用于验证）

3. **使脚本可执行：**
   ```bash
   chmod +x scripts/add-a-skill.sh
   ```

### 基本用法

```bash
# 从文件
./scripts/add-a-skill.sh research/my-framework.md

# 从标准输入
cat notes.txt | ./scripts/add-a-skill.sh

# 从剪贴板（macOS）
pbpaste | ./scripts/add-a-skill.sh

# 从剪贴板（Linux）
xclip -o | ./scripts/add-a-skill.sh

# 直接文本
./scripts/add-a-skill.sh --text "My framework for..."
```

### 使用特定智能体

```bash
# 使用 Claude Code（默认自动检测）
./scripts/add-a-skill.sh research/content.md

# 使用手动模式（适用于任何 AI CLI）
./scripts/add-a-skill.sh --agent manual research/content.md
```

### 查看可用智能体

```bash
./scripts/add-a-skill.sh --list-agents
```

---

## 工作流程

该实用工具遵循 8 步流程，包含交互式检查点：

### 步骤 1：接收内容
**发生什么：** 从文件、标准输入或参数读取内容

**用户操作：** 通过您偏好的方式提供内容

**输出：** 确认内容大小和来源

---

### 步骤 2：分析内容
**发生什么：** AI 智能体分析内容并建议：
- 技能类型（组件、交互式、工作流）
- 技能名称
- 结构和章节
- 前提条件和依赖
- 缺失信息

**用户操作：** 审核分析结果，批准或退出

**示例输出：**
```
Analysis:
---------
This content describes a framework for prioritization decisions.

Recommendation: Create 1 Interactive Skill

Skill Name: prioritization-framework-advisor
Type: Interactive
Structure:
  - Purpose: Guide PMs through prioritization using RICE framework
  - Key Concepts: RICE scoring, tradeoff analysis
  - Application: 4-step interactive flow with enumerated options
  - Examples: Sample prioritization scenarios
  - Common Pitfalls: Score manipulation, analysis paralysis

Prerequisites: None
Missing: Benchmark scores for different product stages

Continue? [y/N]
```

---

### 步骤 3：生成计划
**发生什么：** AI 创建详细的实现计划：
- 精确的文件路径和名称
- 每个技能的 YAML 前言
- 章节大纲
- 支持文件（模板、示例）
- 需要更新的文档

**用户操作：** 审核计划，批准或退出

**示例输出：**
```
Implementation Plan:
-------------------

Skill: prioritization-framework-advisor

Files to create:
  skills/prioritization-framework-advisor/
    ├── SKILL.md (624 lines)
    ├── template.md (prioritization scorecard)
    └── examples/
        ├── saas-feature-prioritization.md
        └── roadmap-tradeoffs.md

YAML frontmatter:
  name: prioritization-framework-advisor
  description: Guide PMs through feature prioritization using RICE framework with tradeoff analysis
  type: interactive

Sections:
  1. Purpose (2 paragraphs)
  2. Key Concepts (RICE, ICE, Value vs Effort, Tradeoffs)
  3. Application (4-step interactive flow)
  4. Examples (2 scenarios)
  5. Common Pitfalls (5 failure modes)
  6. References (links to related skills)

Documentation updates:
  - CLAUDE.md: Increment skill count, add to current phase
  - README.md: Add to Interactive Skills section (alphabetically)

Approve plan? [y/N]
```

---

### 步骤 4：生成文件
**发生什么：** AI 生成完整的技能文件，包含：
- 带有正确 YAML 前言的 SKILL.md
- 所有必需的章节
- 模板（如果是组件技能）
- 用法演示示例
- 正确的交叉引用

**用户操作：** 无（自动执行）

**输出：**
```
Generated files:
  /tmp/tmp.abc123/skills/
    └── prioritization-framework-advisor/
        ├── SKILL.md
        ├── template.md
        └── examples/
            ├── saas-feature-prioritization.md
            └── roadmap-tradeoffs.md
```

---

### 步骤 5：验证
**发生什么：** 对每个技能运行 `scripts/check-skill-metadata.py` 以验证：
- YAML 前言有效
- `name` 字段 ≤ 64 个字符
- `description` 字段 ≤ 200 个字符
- `type` 为以下之一：component, interactive, workflow

**用户操作：** 审核验证结果，继续或退出

**示例输出：**
```
Validating: prioritization-framework-advisor

✓ YAML frontmatter is valid
✓ name: "prioritization-framework-advisor" (34 chars, ≤64) ✓
✓ description: "Guide PMs through feature..." (87 chars, ≤200) ✓
✓ type: "interactive" is valid ✓

✓ Passed validation

All skills passed validation ✓
```

---

### 步骤 6：审核技能
**发生什么：** 提示您在安装前审核生成的技能

**用户操作：**
1. 审核 SKILL.md 文件
2. 检查示例和模板
3. 验证结构和内容
4. 批准安装或退出

**可选：** 在您的编辑器/文件浏览器中打开技能目录

**输出：**
```
Generated skills are in: /tmp/tmp.abc123/skills

Please review before installing.

Open skills directory? [Y/n]

Ready to install? [y/N]
```

---

### 步骤 7：安装技能
**发生什么：** 将技能目录从临时位置复制到 `skills/`

**用户操作：** 如果技能已存在，确认覆盖

**输出：**
```
Copying skill files to skills/...

✓ Installed: prioritization-framework-advisor

Installed 1 skill
```

---

### 步骤 8：更新文档
**发生什么：** AI 生成并应用以下更新：
- `CLAUDE.md` — 技能计数、阶段状态
- `README.md` — 添加到相应章节（按字母顺序）
- `docs/` — 如果创建了技能套件则添加新文档

**用户操作：** 批准文档更新

**输出：**
```
Generating documentation updates...

Updates needed:
  • CLAUDE.md — Increment Interactive skills count
  • README.md — Add to Interactive Skills list

Generate updates with AI? [Y/n]

✓ Documentation updated
```

---

### 步骤 9：暂存以提交
**发生什么：** 暂存所有新的和修改的文件以进行 git 提交

**用户操作：** 审核暂存的更改，手动提交

**输出：**
```
Staging files for commit...

✓ Files staged for commit

Git Status:
A  skills/prioritization-framework-advisor/SKILL.md
A  skills/prioritization-framework-advisor/template.md
A  skills/prioritization-framework-advisor/examples/saas-feature-prioritization.md
A  skills/prioritization-framework-advisor/examples/roadmap-tradeoffs.md
M  CLAUDE.md
M  README.md

Next steps:
  1. Review staged changes: git diff --staged
  2. Commit changes: git commit -m 'Add prioritization-framework-advisor skill'
  3. Push to remote: git push
```

---

## 命令参考

### 选项

```bash
--agent <name>      # 使用特定适配器（claude-code、manual 或自定义）
--list-agents       # 列出可用适配器和安装状态
--text "content"    # 直接作为参数提供内容
--dry-run           # 仅生成 + 验证；跳过安装/文档/暂存
--help, -h          # 显示帮助信息
```

### 输入方法

**1. 从文件：**
```bash
./scripts/add-a-skill.sh research/my-framework.md
```

**2. 从标准输入：**
```bash
cat notes.txt | ./scripts/add-a-skill.sh
echo "My content" | ./scripts/add-a-skill.sh
```

**3. 从剪贴板：**
```bash
# macOS
pbpaste | ./scripts/add-a-skill.sh

# Linux
xclip -o | ./scripts/add-a-skill.sh
xsel -b | ./scripts/add-a-skill.sh
```

**4. 从参数：**
```bash
./scripts/add-a-skill.sh --text "My framework for stakeholder mapping..."
```

### 示例

**基本用法：**
```bash
# 分析研讨会笔记
./scripts/add-a-skill.sh research/workshop-notes.md

# 转换框架文档
./scripts/add-a-skill.sh docs/my-framework.md
```

**使用特定适配器：**
```bash
# 使用手动模式（在您偏好的 AI CLI 中运行提示）
./scripts/add-a-skill.sh --agent manual research/content.md
```

**来自不同来源：**
```bash
# 从文件
./scripts/add-a-skill.sh research/content.md

# 从标准输入
cat brainstorm.txt | ./scripts/add-a-skill.sh

# 从剪贴板（macOS）
pbpaste | ./scripts/add-a-skill.sh

# 直接文本
./scripts/add-a-skill.sh --text "Framework: Use RICE for prioritization"
```

**检查适配器状态：**
```bash
# 列出所有适配器及其可用性
./scripts/add-a-skill.sh --list-agents
```

---

## 智能体适配器

该实用工具使用**适配器模式**来支持不同的 AI CLI 工具。

### 可用适配器

- **claude-code** — Claude Code CLI（默认，推荐）
- **manual** — 终端复制/粘贴模式；适用于任何 AI CLI
- **custom adapters** — 使用 `scripts/adapters/ADAPTER_TEMPLATE.sh` 构建

### 自动检测

如果未指定适配器，脚本会按优先级顺序尝试可用的适配器：
1. Claude Code (`claude`)
2. 手动模式 (`manual`)

### 创建新适配器

请参阅 `scripts/adapters/ADAPTER_TEMPLATE.sh` 获取完整模板。

**必需的函数：**
1. `adapter_check_available()` — 检查智能体 CLI 是否已安装
2. `adapter_analyze_content()` — 分析内容并建议技能
3. `adapter_generate_plan()` — 生成详细的实现计划
4. `adapter_generate_skill()` — 生成技能文件
5. `adapter_update_documentation()` — 生成文档更新
6. `adapter_apply_documentation_updates()` — 应用文档更新

**示例适配器结构：**
```bash
# scripts/adapters/my-agent.sh

adapter_check_available() {
    command -v my-agent &> /dev/null
}

adapter_analyze_content() {
    local content="$1"
    # 使用分析提示调用 my-agent
    echo "$content" | my-agent analyze --format=skills
}

# ... 实现其他函数
```

**测试您的适配器：**
```bash
# 检查适配器是否加载
source scripts/adapters/my-agent.sh
adapter_check_available && echo "OK"

# 使用 add-a-skill.sh 测试
./scripts/add-a-skill.sh --agent my-agent test-content.md

# 验证它是否出现在列表中
./scripts/add-a-skill.sh --list-agents
```

---

## 面向非技术背景的 PM

此实用工具采用**教学优先**设计 — 它在自动化繁琐部分的同时教您了解技能创建。

### 您需要了解的内容

**使用该实用工具之前：**
1. 您有原始 PM 内容（框架、模板、流程）
2. 您想将其转换为技能
3. 您已安装 AI CLI（推荐 Claude Code）

**该实用工具的作用：**
- 读取您的内容
- 让 AI 分析并建议技能结构
- 在创建任何内容之前向您展示计划
- 生成完整的、已验证的技能文件
- 更新所有文档
- 暂存文件以供 git 提交

**您仍然掌控的内容：**
- 每一步都批准/拒绝
- 审核生成的内容
- 准备好后手动提交
- 如需要可编辑生成的技能

### 初学者分步指南

1. **安装 Claude Code**（最简单的方式）：
   - 从 https://claude.ai/download 下载
   - 按照安装说明操作
   - 使用您的 Anthropic 账户进行身份验证

2. **准备您的内容：**
   - 将您的框架/笔记保存到文件（例如 `my-framework.md`）
   - 或将其放在剪贴板中准备粘贴

3. **使脚本可执行**（一次性）：
   ```bash
   chmod +x scripts/add-a-skill.sh
   ```

4. **运行该实用工具：**
   ```bash
   ./scripts/add-a-skill.sh my-framework.md
   ```

5. **按照提示操作：**
   - 审核 AI 的分析 → 批准或拒绝
   - 审核实现计划 → 批准或拒绝
   - 等待文件生成（自动）
   - 审核验证结果
   - 审核生成的技能 → 批准安装
   - 批准文档更新
   - 审核 git 暂存的文件

6. **准备好后提交：**
   ```bash
   git commit -m "Add my-new-skill"
   ```

### 常见问题

**问：如果我不喜欢生成的技能怎么办？**
答：在步骤 6（审核）时，对安装说"否"。文件会保留在 `/tmp/` 供您审核和手动复制/编辑。

**问：我可以在生成后编辑技能吗？**
答：可以。安装后，根据需要编辑 `skills/skill-name/SKILL.md`。

**问：如果验证失败怎么办？**
答：脚本会显示失败原因（通常是名称/描述太长）。您可以继续或退出并调整。

**问：我需要了解 git 吗？**
答：基本知识会有帮助。脚本会暂存文件但不提交 — 您控制何时提交。

**问：我可以在没有 Claude Code 的情况下使用它吗？**
答：可以。使用 `--agent manual`，在您偏好的 AI CLI 中运行提示，然后将回复粘贴回终端。

---

## 故障排除

### 找不到适配器

**问题：**
```
✗ Error: No supported adapters found.
```

**解决方案：**
1. 检查可用适配器：`./scripts/add-a-skill.sh --list-agents`
2. 使用手动模式：`./scripts/add-a-skill.sh --agent manual <input-file>`
3. 安装 Claude Code 或创建自定义适配器

---

### 验证失败

**问题：**
```
✗ Failed validation: name exceeds 64 characters
```

**解决方案：**
1. 审核错误消息
2. 选项 A：继续执行（不推荐用于市场）
3. 选项 B：退出并手动缩短技能名称

---

### 文件生成失败

**问题：**
```
Error: Failed to parse files from AI response
```

**解决方案：**
1. AI 的输出格式可能与预期的标记不匹配
2. 脚本会回退到直接创建文件
3. 如果失败，检查临时目录中的部分输出
4. 使用临时目录中的内容手动创建技能

---

### 文档更新失败

**问题：**
```
⚠ Skipping documentation updates
```

**解决方案：**
1. 对 AI 辅助更新说"否"
2. 手动更新：
   - `CLAUDE.md` — 增加技能计数，添加到当前阶段
   - `README.md` — 按字母顺序将技能添加到相应章节

---

### 权限被拒绝

**问题：**
```
bash: ./scripts/add-a-skill.sh: Permission denied
```

**解决方案：**
```bash
chmod +x scripts/add-a-skill.sh
```

---

## 高级用法

### 自定义适配器开发

请参阅 `scripts/adapters/ADAPTER_TEMPLATE.sh` 获取完整指南。

**步骤：**
1. 复制模板：`cp scripts/adapters/ADAPTER_TEMPLATE.sh scripts/adapters/my-agent.sh`
2. 实现必需的函数
3. 测试：`./scripts/add-a-skill.sh --agent my-agent --list-agents`
4. 使用：`./scripts/add-a-skill.sh --agent my-agent content.md`

### 批量处理

处理多个文件：
```bash
for file in research/*.md; do
    echo "Processing $file..."
    ./scripts/add-a-skill.sh "$file"
done
```

### 与其他工具集成

**配合 pandoc（转换格式）：**
```bash
pandoc notes.docx -t markdown | ./scripts/add-a-skill.sh
```

**配合 curl（从 URL）：**
```bash
curl -s https://example.com/framework.md | ./scripts/add-a-skill.sh
```

**配合 grep（提取章节）：**
```bash
grep -A 50 "^# My Framework" notes.md | ./scripts/add-a-skill.sh
```

---

## 最佳实践

1. **从干净、结构良好的内容开始**
   - 清晰的标题和章节
   - 包含示例和反模式
   - 具体而非抽象

2. **在每个检查点审核**
   - 不要盲目批准一切
   - 检查 AI 是否理解您的意图
   - 验证示例是否相关

3. **提交前验证**
   - 审核生成的 SKILL.md
   - 测试示例
   - 检查交叉引用

4. **更新文档**
   - 让 AI 更新 CLAUDE.md 和 README.md
   - 提交前审核更改
   - 确保保持按字母顺序排列

5. **深思熟虑地提交**
   - 写清晰的提交信息
   - 每次提交一个技能（通常）
   - 如有相关，引用相关的问题/PR

---

## 教学收益

此实用工具教会您：

1. **技能结构** — 通过看 AI 生成正确的结构
2. **技能类型** — 理解组件 vs 交互式 vs 工作流
3. **质量标准** — 验证教会您市场要求
4. **文档实践** — 如何维护项目文档
5. **Git 工作流** — 暂存、审核、提交

**边做边学：** 每次使用该实用工具时，您会看到：
- AI 如何解释原始内容
- 什么使得技能结构良好
- 技能如何相互交叉引用
- 为什么验证很重要
- 文档如何保持同步

---

## 贡献

想要改进该实用工具？

**贡献领域：**
1. **新适配器** — 添加对更多 AI CLI 的支持
2. **更好的解析** — 改进从 AI 响应中提取文件
3. **模拟运行模式** — 预览而不创建文件
4. **模板** — 为常见技能类型预建提示
5. **测试** — 适配器的自动化测试

请参阅 `CONTRIBUTING.md` 了解一般贡献指南。

---

## 相关文档

- `CLAUDE.md` — 技能提炼协议
- `docs/Building PM Skills.md` — 手动技能创建指南
- `scripts/check-skill-metadata.py` — 验证脚本
- `scripts/adapters/ADAPTER_TEMPLATE.sh` — 适配器开发指南

---

## 支持

**问题：**
- GitHub Issues：https://github.com/deanpeters/product-manager-skills/issues
- 包含：操作系统、使用的智能体、错误消息、输入内容（如果不敏感）

**问题：**
- 首先查看文档
- 搜索现有问题
- 在讨论区提问

---

## 变更日志

### 2026-02-08
- 初始版本
- Claude Code 适配器
- 8 步工作流程
- 自动检测
- 验证集成
- 文档生成
