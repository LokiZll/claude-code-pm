# 代码库指南

## 项目结构与模块组织
- `skills/<skill-name>/SKILL.md` 包含每个技能。技能文件夹使用小写 kebab-case 命名（例如 `skills/user-story/SKILL.md`）。
- `research/` 包含为技能提供参考的文章。
- `docs/` 包含使用指南，包括 `docs/Using PM Skills with Codex.md`。
- `app/` 包含 Streamlit（beta） playground（`app/main.py`）和设置文档（`app/STREAMLIT_INTERFACE.md`）。
- 根目录文档如 `README.md`、`CONTRIBUTING.md`、`PLANS.md` 和 `CLAUDE.md` 说明目录结构、贡献流程和技能提炼。

## 构建、测试和开发命令
这是一个 Markdown 优先的代码库，没有构建系统或自动化测试。
- `rg --files` 快速列出所有文件。
- `rg "SKILL.md"` 查找技能定义。
- `rg "skill-name"` 提交前验证引用。
- `streamlit run app/main.py` 启动 Streamlit（beta）技能 playground。

## 编码风格与命名规范
- 使用 Markdown 写作，标题清晰，段落简洁。
- 技能必须遵循标准部分：Purpose（目的）、Key Concepts（核心概念）、Application（应用）、Examples（示例）、Common Pitfalls（常见陷阱）、References（参考资料）。
- 在每个技能文件顶部包含 frontmatter 字段（`name`、`description`、`type`）。
- 为确保 Claude 网页上传兼容性，`name` 不超过 64 个字符，`description` 不超过 200 个字符。
- 确保技能文件夹名称与 frontmatter 中的 `name` 完全匹配（小写 kebab-case）。
- 对于命令或模板，使用带语言标签的 fenced code blocks。
- 语言要简洁且有观点；避免冗词。

## 测试指南
没有自动化测试。通过以下方式验证更改：
- 确保链接的技能路径可以解析（例如 `skills/prd-development/SKILL.md`）。
- 确认示例和参考资料准确一致。
- 浏览检查结构合规性和可读性。
- 对于 Claude 网页上传，确保 frontmatter 是有效的 YAML，并使用打包辅助工具生成 `Skill.md` 副本。

## 运行原则（先吃自己的狗粮）
- 在做结构决策之前，先使用本代码库自己的定义、脚本和标准。
- 如果要决定技能类型/类别，参考 `README.md`、`CLAUDE.md` 和相关 `SKILL.md` 中的本地标准。
- 优先使用代码库工具（`scripts/find-a-skill.sh`、`scripts/test-a-skill.sh`、`scripts/check-skill-metadata.py`）来证明决策，而不是主观意见。

## 跨代码库边界
- 此代码库是共享的 PM 技能库，不是 Productside playbook 分发库。
- Productside playbook 技能内容必须在 `/Users/deanpeters/Code/productside_playbook_skills` 中创建/编辑。
- 在支持 Productside 工作时，除非明确要求更改此代码库，否则将其视为只读参考/工具。

## Claude 自定义技能兼容性
- Claude 网页上传需要 `Skill.md`（区分大小写）。使用 `scripts/package-claude-skills.sh`。
- 技能下的任何脚本应该是确定性的，避免网络调用，并在技能中记录。
- 在分享或运行之前，检查技能和脚本的安全性。

## 提交和拉取请求指南
- 历史中的提交消息使用祈使语气，主题清晰（例如 `Add agent-orchestration-advisor skill`），有时后面跟问题标签和破折号提供上下文。
- PR 应包含简短摘要、相关问题链接，并注明技能类型（component/interactive/workflow）。
- 如果添加新技能，更新 `README.md` 中的目录以保持计数和表格准确。

## 发布检查清单
- 更新 `README.md` 中的技能计数和表格。
- 确保新技能链接到正确部分（Component/Interactive/Workflow）。
- 抽查 `README.md` 和 `CONTRIBUTING.md` 的交叉链接。
- 确认任何重命名的技能更新了路径和引用。
- 如果 Streamlit beta 有更改，更新 `app/STREAMLIT_INTERFACE.md`、`app/.env.example` 和 `README.md`/`docs/announcements/` 中的发布说明。

## 技能质量期望
- 面向 Agent 的、独立的、实用的。
- 至少包含一个具体示例和一个明确的反模式。
- 首次使用时定义术语，并明确说明权衡取舍。
