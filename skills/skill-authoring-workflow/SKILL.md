---
name: skill-authoring-workflow
description: 通过选择构建/添加路径、运行合规检查和在提交前更新文档，将原始PM内容转化为合规的、可发布的技能。
type: workflow
---

## 目的

在没有混乱的情况下创建或更新产品经理技能。此工作流将粗略的笔记、工作坊内容或半成品的提示转储转化为合规的 `skills/<skill-name>/SKILL.md` 资产，这些资产实际上通过验证并属于此仓库。

当你想要发布一个新技能而不需要"我觉得好"的轮盘赌时使用它。

## 关键概念

### 首先使用内部工具

在使用自定义流程之前，使用仓库原生的工具和标准：
- `scripts/find-a-skill.sh`
- `scripts/add-a-skill.sh`
- `scripts/build-a-skill.sh`
- `scripts/test-a-skill.sh`
- `scripts/check-skill-metadata.py`

### 选择正确的创建路径

- **引导式向导（`build-a-skill.sh`）：** 当你有一个想法但没有最终文章时最好。
- **内容优先生成器（`add-a-skill.sh`）：** 当你已经有源内容时最好。
- **手动编辑 + 验证：** 当收紧现有技能时最好。

### 完成定义（无例外）

仅当以下情况时技能才算完成：
1. Frontmatter有效（`name`、`description`、`type`）
2. 部分顺序合规
3. 元数据限制得到尊重（`name` <= 64字符，`description` <= 200字符）
4. 交叉引用可解析
5. README目录计数和表格已更新（如果添加/删除技能）

### 引导真相来源

将此工作流作为引导对话运行时，使用 [`workshop-facilitation`](../workshop-facilitation/SKILL.md) 作为交互协议。

它定义：
- session heads-up + 进入模式（引导、上下文倾倒、最佳猜测）
- 带 plain-language 提示的一次一个问题
- 进度标签（例如，Context Qx/8 和 Scoring Qx/5）
- 中断处理和暂停/恢复行为
- 决策点的编号推荐
- 常规问题的快速选择编号响应选项（包含 `Other (specify)` 当有用时）

此文件定义工作流序列和领域特定输出。如果有冲突，遵循此文件的工作流逻辑。

## 应用

### 阶段1：预检（避免重复工作）

1. 搜索重叠的技能：

```bash
./scripts/find-a-skill.sh --keyword "<topic>"
```

2. 决定类型：
- **组件：** 一个工件/模板
- **交互式：** 3-5个自适应问题 + 编号选项
- **工作流：** 多阶段编排

### 阶段2：生成草稿

如果你有源材料：

```bash
./scripts/add-a-skill.sh research/你的框架.md
```

如果你想要引导式提示：

```bash
./scripts/build-a-skill.sh
```

### 阶段3：收紧技能

手动审查：
- 清晰的"何时使用"指导
- 一个具体示例
- 一个明确的反模式
- 没有填充词或模糊的顾问语言

### 阶段4：严格验证

在考虑提交之前运行严格检查：

```bash
./scripts/test-a-skill.sh --skill <skill-name> --smoke
python3 scripts/check-skill-metadata.py skills/<skill-name>/SKILL.md
```

### 阶段5：与仓库文档集成

如果这是新技能：
1. 将它添加到正确的README类别表
2. 更新技能总数和类别计数
3. 验证链接路径可解析

### 阶段6：可选打包

如果目标是Claude自定义技能上传：

```bash
./scripts/zip-a-skill.sh --skill <skill-name>
# 或打包一个类别：
./scripts/zip-a-skill.sh --type component --output dist/skill-zips
# 或使用策划的起始预设：
./scripts/zip-a-skill.sh --preset core-pm --output dist/skill-zips
```

---

## 示例

### 示例：将工作坊笔记转化为技能

输入：`research/pricing-workshop-notes.md`
目标：新的交互式顾问

```bash
./scripts/add-a-skill.sh research/pricing-workshop-notes.md
./scripts/test-a-skill.sh --skill <new-skill-name> --smoke
python3 scripts/check-skill-metadata.py skills/<new-skill-name>/SKILL.md
```

预期结果：
- 新技能文件夹存在
- 技能通过结构和元数据检查
- README目录条目已添加/更新

### 反模式示例

"我们写了一个很酷的技能，跳过验证，忘记README计数，还是发布了。"

结果：
- 断开的引用
- 不一致的目录数字
- 贡献者和用户困惑

---

## 常见陷阱

- 发送氛围，而不是标准。
- 当任务实际上是组件模板时选择`workflow`。
- 膨胀的描述超过上传限制。
- 忘记在添加技能后更新README计数。
- 将生成的输出视为最终而没有审查。

---

## 参考资料

- `README.md`
- `AGENTS.md`
- `CLAUDE.md`
- `docs/Building PM Skills.md`
- `docs/Add-a-Skill Utility Guide.md`
- `scripts/add-a-skill.sh`
- `scripts/build-a-skill.sh`
- `scripts/find-a-skill.sh`
- `scripts/test-a-skill.sh`
- `scripts/check-skill-metadata.py`
- `scripts/zip-a-skill.sh`
