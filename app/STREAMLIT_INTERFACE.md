# PM 技能演练场 — Streamlit 界面（测试版）

一个本地 Web 应用，用于在安装到 Claude Code、Cowork 或 Codex 之前浏览和测试 PM 技能与可用的 LLM API。

**状态：** Streamlit（测试版）。这是一个正在开发中的新功能，我们正在积极测试和改进。欢迎通过 [GitHub Issues](https://github.com/deanpeters/Product-Manager-Skills/issues) 或 [LinkedIn](https://linkedin.com/in/deanpeters) 反馈。

**教学目标：** 降低从"我听说过这个技能"到"我见过它在我的场景中如何运作"的门槛。用户选择一个主题，了解他们将进入什么，然后运行该技能——对于交互式技能提供完整的多轮对话、进度追踪，并在每一步都提供明确的退出路径。

---

## 本地运行

```bash
# 从仓库根目录
pip install -r app/requirements.txt
streamlit run app/main.py
```

**API 密钥：** 仅支持环境变量。在 `app/.env` 中设置一个或多个提供商密钥（复制 `app/.env.example`），或在启动前在 shell 中导出。

**提供商 + 模型：** 侧边栏自动检测环境设置中可用的提供商，如果未找到则显示 API 设置警告/说明，并允许用户每个会话选择提供商和模型。

```bash
cp app/.env.example app/.env
# 编辑 app/.env 并添加一个或多个密钥（以及可选的默认值）

# 示例：
# ANTHROPIC_API_KEY=sk-ant-...
# ANTHROPIC_MODEL=claude-sonnet-4-6
# ANTHROPIC_MODELS=claude-haiku-4-5-20251001,claude-sonnet-4-6
# OPENAI_API_KEY=sk-...
# OPENAI_MODEL=gpt-4o-mini
# OPENAI_MODELS=gpt-4o-mini,gpt-4o
# OLLAMA_ENABLED=1
# OLLAMA_BASE_URL=http://localhost:11434
# OLLAMA_MODEL=qwen2.5:latest
# OLLAMA_MODELS=qwen2.5:latest,llama3.2:latest
```

**内置的快速/强大默认模型：**
- `anthropic`：`claude-haiku-4-5-20251001`（快速）、`claude-sonnet-4-6`（强大）
- `openai`：`gpt-4o-mini`（快速）、`gpt-4o`（强大）
- `ollama`：`qwen2.5:latest`（快速）、`llama3.2:latest`（强大）

---

## 架构

### 文件结构

```
app/
  main.py                   # 单文件 Streamlit 应用
  requirements.txt          # streamlit, anthropic, openai, pyyaml, python-dotenv
  .env.example              # 多提供商 API 密钥 + 模型模板
  .env                      # 你的本地环境变量（git 忽略）
  STREAMLIT_INTERFACE.md    # 本文件
```

### 技能如何加载

`load_skills()` 遍历 `skills/*/SKILL.md`，解析 YAML 头信息，并将 `##` 章节提取到字典中。所有技能内容使用 `@st.cache_data` 缓存——修改技能文件需要清除缓存或重启应用。

每个技能解析的字段：

| 字段 | 来源 | 必填 |
|-------|--------|----------|
| `name` | 头信息 | 是 |
| `description` | 头信息 | 是 |
| `type` | 头信息 | 是 |
| `theme` | 头信息 | 可选 |
| `best_for` | 头信息 | 可选 |
| `scenarios` | 头信息 | 可选 |
| `estimated_time` | 头信息 | 可选 |
| `sections` | 从 `##` 标题解析 | 派生 |
| `purpose_short` | Purpose 部分的第一段 | 派生 |
| `has_examples` | 是否存在 `examples/` 子目录 | 派生 |

### 四个界面

```
首页（主题浏览器）
  └─ 主题（技能卡片）
       └─ 技能详情（预览 + 场景输入）
            └─ 会话（运行技能）
```

导航基于状态（`st.session_state.view`）。`nav()` 辅助函数处理所有转换，并在每次移动时干净地重置会话状态。

### 会话类型

**组件技能**（单次）：
- 用户输入场景 → 一次 API 调用 → 将产物渲染为 markdown
- "尝试不同场景"返回技能详情

**交互式技能**（多轮聊天）：
- 会话开始前显示预检信息框（设置期望，命名退出路径）
- 会话启动时自动发送第一条用户消息；Claude 以技能的步骤 0 开始
- 进度指示器从助手消息中解析 `Q1/3` / `Context Q2/3` / `Step N of M` 模式
- 使用 `st.chat_input` 进行自由输入；输入 `done`、`bail`、`exit` 或 `quit` 优雅结束会话
- 侧边栏始终显示：**↩ 重新开始** · **← 不同的技能** · **🏠 首页**

**工作流技能**（基于阶段）：
- 从 Application 部分的 `### Phase N` 模式自动检测阶段
- 阶段单选选择器让用户可以跳转到任何阶段
- 每个阶段：输入上下文 → 运行 → 输出 → 重新运行或继续下一阶段

### 系统提示

每个会话使用完整的 `SKILL.md` 正文作为系统提示，并为交互式技能添加简短的引导补充：

```python
def build_system_prompt(skill):
    # 完整技能正文 +（对于交互式）引导规则：
    # - 一次只问一个问题
    # - 显示 Q1/3 风格的进度标签
    # - 保持技能的结构真实性
```

---

## 为技能添加主题元数据

技能只有在其头信息中有 `theme` 字段时才会出现在主题浏览器中。所有其他技能出现在首页的"所有其他技能"折叠面板中。

**将这些可选字段添加到 `SKILL.md` 头信息：**

```yaml
---
name: your-skill-name
description: "..."
type: component|interactive|workflow
theme: career-leadership          # 以下 7 个主题别名之一
best_for:
  - "纯语言用例（显示为技能卡片中的项目符号）"
  - "另一个用例"
  - "第三个用例"
scenarios:
  - "用户可以一键加载的预建场景"
  - "另一个场景"
estimated_time: "10-15 分钟"
---
```

**7 个主题别名：**

| 别名 | 显示名称 |
|------|-------------|
| `career-leadership` | 职业与领导力 |
| `discovery-research` | 发现与研究 |
| `strategy-positioning` | 战略与定位 |
| `pm-artifacts` | 撰写 PM 文档 |
| `finance-metrics` | 财务与指标 |
| `ai-agents` | AI 与智能体 |
| `workshops-facilitation` | 工作坊与引导 |

**验证：** 添加这些字段不会破坏 `scripts/check-skill-metadata.py`——验证器只检查必填字段（`name`、`description`、`type`），忽略未知键。

**当前已标记：** 7 个主题中共有 16 个技能（每个主题最少 2 个，职业与领导力有 4 个）。其余 30 个技能可以在后续迭代中使用相同的头信息模式进行标记。

---

## UX 设计决策

**主题优先，而非类型优先。** 用户带着要完成的任务而来（"我正在准备总监面试"），而非带着技能类型而来（"我想要一个交互式技能"）。主题映射到场景；类型徽章（🧱 🔄 🎭）设置交互期望。

**交互式和工作流技能的预检。** 在开始多轮会话之前，用户能看到他们将进入的内容：预计时间、对话将产生什么，以及退出控制在哪里。组件技能直接进入输出——它们是单次性的。

**退出始终可见。** 在会话期间，侧边栏始终显示重新开始、不同的技能和首页。这些可以干净地重置状态而不丢失技能选择上下文。在聊天中输入 `done` 或 `bail` 也会优雅退出。

**进度来自技能本身。** 基于引导协议构建的交互式技能已经发出 `Q1/3` 风格的进度标签。应用解析这些标签而不是维护单独的步骤计数器，因此进度追踪在技能更新时自动保持正确。

**场景芯片作为脚手架。** 预建场景降低了新用户的空白画布焦虑。它们存储在技能的头信息中，而不是硬编码在应用中——将场景添加到技能会自动使它们在演练场中可用。

---

## 部署（Streamlit 社区云）

应用可以部署，但它仅使用环境变量密钥加载并支持多个提供商。

**选项 A：共享密钥并设置使用限制**
- 设置一个或多个提供商密钥（`ANTHROPIC_API_KEY`、`OPENAI_API_KEY`）或启用本地 Ollama（`OLLAMA_ENABLED=1` 和 `OLLAMA_BASE_URL`）。
- 可选设置默认和可用模型（`ANTHROPIC_MODEL`、`OPENAI_MODEL`、`OLLAMA_MODEL` 和 `*_MODELS` 列表）。
- 添加速率限制（例如，每个会话最大 token 数）以避免失控的成本。
- 尚未实现。

**选项 B：私有部署**
- 保持应用内部使用并控制对托管环境的访问。
- 如果你不想公开暴露共享 API 密钥支持的端点，建议使用此方式。

**部署步骤：**
1. 派生或推送此仓库到 GitHub
2. 连接到 [streamlit.io/cloud](https://streamlit.io/cloud)
3. 设置主文件为 `app/main.py`
4. 设置 Python 版本为 3.11+

---

## 已知限制

- **缓存刷新：** 技能更改需要重启应用或清除 Streamlit 的缓存（`st.cache_data.clear()`）。在积极开发技能期间，使用 `streamlit run app/main.py --server.fileWatcherType poll` 运行以自动重载。
- **30 个未标记技能的技能：** 没有 `theme` 标签的技能出现在首页的折叠面板中。请参阅[为技能添加主题元数据](#adding-theme-metadata-to-a-skill)将它们提升为主题卡片。
- **无流式传输：** API 响应在完成后一次性全部渲染。流式传输将改善长输出的感知响应能力——未来增强。
- **工作流阶段检测：** 阶段从 Application 部分的 `### Phase N` 标题自动检测。没有此命名约定的工作流技能显示为单个"完整工作流"阶段。

---

## 未来增强

- **流式响应**以降低感知延迟
- **共享托管密钥**选项，为公共演示提供会话级速率限制
- **相关技能面板**——从技能的 References 部分显示交叉引用
- **导出对话**——将会话下载为 markdown
- **其余 30 个技能的主题元数据**——后续标记迭代
- **搜索**——跨技能名称、描述和 best_for 项目符号进行关键词搜索
