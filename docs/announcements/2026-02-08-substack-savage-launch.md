# Substack 草稿 (犀利 + 技术型) — 2026年2月8日

## 标题

给智能代理的产品管理技能（因为"更好的提示词"不是系统）

## 副标题

从提示词轮盘赌到可复用的产品管理工作操作系统。

## 草稿

让我帮你省点痛苦。

如果你的AI工作流程是"打开聊天，输入英雄般的提示词，祈祷"，那你就不是有工作流程。
你有一台老虎机。

这对于玩具任务可能还行。
对于真正的产品管理工作来说，那就是垃圾。

所以我构建了这个：
[产品管理技能](https://github.com/deanpeters/Product-Manager-Skills)

不是提示词堆砌。
是一个技能系统。

在产品管理领域20年，之前15年是软件工程师，我关心一件事：
当日程表着火、利益相关者不耐烦，你的团队需要在中午之前做出决定时，它能工作吗？

我现在的使命是把梯子递交给下一代产品经理。
这也是为什么我对过去3.5年在[Productside](https://productside.com/)的工作感到自豪。

## 我们是如何走到这一步的（版本演进）

- **v0.05（2026年2月1日）：** 根植于**我的提示词库**以及与Claude的早期聊天机器人工作流程。
  [产品管理提示词](https://github.com/deanpeters/product-manager-prompts)
- **v0.1（2026年2月4日）：** 基于**我精选的Substack帖子**。Claude初稿，Codex清理以满足更广泛的技能市场分发要求。
  [Dean Peters的Substack](https://deanpeters.substack.com/)
- **v0.2（2026年2月8日）：** 受我们在Productside的最佳产品管理和数字产品管理课程中教授的指标类型启发，外加AI产品管理课程中的"构建任何东西"/"测试任何东西"活动/模板。同样的模式：Claude勾勒，Codex交付。
  [Productside产品管理课程](https://productside.com/product-management-courses/)

## 这个代码库到底是什么

三个层次：

- **组件技能：** 可复用的产物和模板
- **交互技能：** 引导问题的决策流程
- **工作流技能：** 端到端编排

翻译一下：
少说"请帮我写个PRD"，多说"用已知的权衡运行一个规范化的流程"。

## 双代理工作流程（人们一直在问）

这是核心方法：

1. **Claude勾勒**结构、选项和初稿。
2. **Codex定稿**实现，运行测试，修补边缘情况，并执行合规。

为什么要这样分工？

- Claude对于第一轮形状快速且有生成能力。
- Codex对于文件级编辑、验证和标准执行是精确的。

思考：一个代理用于构思速度，一个用于生产级完成。

在这个代码库中，"完成"意味着通过明确的关卡，而不是"在聊天中看起来不错"。

```bash
# 严格遵守所有技能
python3 scripts/check-skill-metadata.py

# 深度检查一个技能
./scripts/test-a-skill.sh --skill finance-based-pricing-advisor --smoke
```

如果失败，就不是"差不多完成了"。
那是没完成。

## 技术现实（没有花哨的手势）

你现在可以用确定性辅助工具构建、查找和测试技能：

```bash
# 通过引导向导构建一个技能
./scripts/build-a-skill.sh

# 按类型+关键词查找现有技能
./scripts/find-a-skill.sh --keyword pricing --type interactive

# 用合规性+冒烟检查测试一个技能
./scripts/test-a-skill.sh --skill finance-based-pricing-advisor --smoke

# 将原始内容转换为技能（AI辅助）
./scripts/add-a-skill.sh research/your-framework.md
```

是的，有严格的合规性验证，因为"差不多"是质量的葬身之地。

## 最小示例

即使是元数据也被当作合同对待：

```yaml
---
name: feature-investment-advisor
description: 使用收入影响、成本结构、ROI和战略价值评估功能投资。
type: interactive
---
```

如果结构松散，就会通过验证。
应该如此。

## 实用的提示词模式

当与代理一起使用技能时，避免模糊的请求。
使用明确的操作上下文：

```text
使用 skills/feature-investment-advisor/SKILL.md。
一步一步运行交互流程。
一次问一个问题。
最后给我：
1) 建议
2) 假设
3) 关键风险
4) 什么数据会改变决定。
```

仅这一改变就能消除很多"AI混沌"。

## 为什么这很重要

大多数产品经理表现不佳不是因为他们不够努力。
他们被系统支持得太少，这些系统太空洞、太通用或太脆弱。

提示词有用，但通常是一次性的糖分高潮。
技能是可复用的操作系统。

如果你是较新的产品经理，这应该帮助你更快地成长。
如果你是有经验的，我希望得到你的反驳和贡献。

没有炒作。
没有产品经理角色扮演。
只有有效的框架。

从这里开始：
[产品管理技能](https://github.com/deanpeters/Product-Manager-Skills)
