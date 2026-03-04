# 使用 PM 技能与 ChatGPT

您可以通过三种方式将此技能仓库与 ChatGPT 结合使用，具体取决于您希望设置的可重复性程度。

如果您想先在本地测试技能，请使用 Streamlit（beta）游乐场：

```bash
pip install -r app/requirements.txt
streamlit run app/main.py
```

---

## 选项 1：在 ChatGPT 应用中连接 GitHub（最适合活跃仓库）

当您希望 ChatGPT 从 GitHub 读取当前文件时使用此选项。

可用性可能因计划和销售地区而异。

1. 在 ChatGPT 中打开 **Settings**。
2. 进入 **Apps**（或 **Connected Apps**，取决于 UI 版本）。
3. 连接 **GitHub** 并授权访问。
4. 在聊天中，请 ChatGPT 通过路径使用本仓库中的技能文件。

示例：

```text
Use skills/prioritization-advisor/SKILL.md from deanpeters/Product-Manager-Skills and guide me through choosing a framework for a B2B roadmap.
```

---

## 选项 2：构建具有技能知识的自定义 GPT（最适合复用）

当您希望拥有一个始终携带选定技能的可复用 PM 助手时使用此选项。

1. 在 ChatGPT 中创建一个新 GPT。
2. 将技能文件作为知识上传。
3. 添加指示，告诉 GPT 严格遵循技能结构。
4. 保存并测试。

关于此仓库的重要说明：
- ChatGPT GPT 知识期望上传的文件；这些上传的文件没有 GitHub 自动同步。
- 本仓库将源文件存储为 `SKILL.md`。要获得 Claude 风格的兼容打包，请运行：

```bash
bash scripts/package-claude-skills.sh
```

然后从 `dist/claude-skills/<skill-name>/Skill.md` 上传生成的文件（或者如果您只使用 ChatGPT，也可以直接上传原始 `SKILL.md` 文件）。

---

## 选项 3：使用带有文件的 ChatGPT 项目（最适合单一计划）

当您希望将文件、聊天和指令分组在一起进行项目范围的工作时使用此选项。

1. 在 ChatGPT 中创建一个项目。
2. 上传一个或多个技能文件（或一个精选的小集合）。
3. 添加要求技能合规输出的项目指令。
4. 在该项目中运行您的 PM 任务。

---

## 推荐的项目/GPT 指令片段

```text
When solving PM tasks, use the uploaded skill files as the operating standard.
Follow each skill's sections in order: Purpose, Key Concepts, Application, Examples, Common Pitfalls, References.
If context is missing, ask up to 3 clarifying questions before drafting.
```

---

## 官方参考

- [ChatGPT 应用（包含 GitHub）](https://help.openai.com/en/articles/11487775-connectors-in-chatgpt/)
- [创建 GPT](https://help.openai.com/en/articles/8554397-creating-a-gpt)
- [GPT 中的知识](https://help.openai.com/en/articles/8843948)
- [ChatGPT 项目](https://help.openai.com/en/articles/10169521-using-projects-in-chatgpt)
