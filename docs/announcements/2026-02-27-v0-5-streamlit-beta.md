# v0.5 发布公告 (2026年2月27日) — Streamlit (测试版)

## 帖子元数据

- **帖子标题：** 产品管理技能 v0.5 — Streamlit (测试版) 游乐场
- **帖子副标题：** 本地技能试驾，更安全的密钥处理、供应商/模型选择，以及更清晰的工作流执行。
- **开头（前160个字符）：** v0.5现在包含Streamlit (测试版)：支持Anthropic/OpenAI/Ollama的本地运行技能、明确的工作流阶段，以及反馈优先的迭代。
- **主要链接：** [产品管理技能库](https://github.com/deanpeters/Product-Manager-Skills)

---

## 简短推广帖子

v0.5现在包含**Streamlit (测试版)**。

你现在可以在将技能安装到你首选的代理工作流程之前，在本地试驾产品管理技能。

发布内容：
- 本地游乐场在`app/main.py`
- 供应商/模型选择（Anthropic、OpenAI、Ollama）
- 仅限环境变量的密钥处理
- 工作流UX修复，使基于阶段的技能（如PRD）能够清晰地按阶段运行

这是一个飞行中的功能。欢迎反馈：
- [GitHub Issues](https://github.com/deanpeters/Product-Manager-Skills/issues)
- [Dean的LinkedIn](https://linkedin.com/in/deanpeters)

发布版本：[产品管理技能 v0.5](https://github.com/deanpeters/Product-Manager-Skills)

---

## 长文草稿

### 标题
产品管理技能 v0.5：推出Streamlit (测试版) 游乐场

### 副标题
为什么我们为技能构建了本地测试界面，以及什么变化使工作流运行不那么混乱

### 文章正文

v0.5在这个代码库中添加了一个新的**Streamlit (测试版)**游乐场。

目标很简单：减少从"我找到一个技能"到"我知道这在我的上下文中的表现如何"的摩擦。

现在，你不再直接跳入生产代理流程，而可以在引导界面中本地运行技能，快速验证质量、结构和适用性。

这个测试版中的变化：

1. **技能发现和执行的本地UI**
   - 按主题浏览
   - 运行组件、交互和工作流技能
   - 在迭代时保持上下文和输出可见

2. **多供应商和模型选择**
   - 支持Anthropic、OpenAI和Ollama路径
   - 快速/能力强的模型选项，让你能够有意地权衡成本与深度

3. **更安全的API默认值**
   - 仅限环境变量的密钥处理
   - 应用内设置说明
   - 应用内无密钥输入界面

4. **工作流UX修复**
   - 更好地检测像`prd-development`这样的阶段驱动技能
   - 明确的控制来运行一个阶段或所有阶段
   - 保留每个阶段的输出，使"完成"真正对应生成的内容

这有意标记为**测试版**。这是一个飞行中的功能，我们期望从实际使用中快速改进它。

如果有什么感觉不清晰或坏了，我们希望尽早收到反馈：
- [GitHub Issues](https://github.com/deanpeters/Product-Manager-Skills/issues)
- [LinkedIn](https://linkedin.com/in/deanpeters)
