# 引导范围维护

## 存在原因

引导行为是共享的。如果在一个引导技能中出现问题，通常所有继承相同协议的地方都会出现问题。

使用此文件可以快速识别受影响的技能，并一致地应用仓库范围的修复。

## 权威事实来源

- `skills/workshop-facilitation/SKILL.md`

需要保留的核心规则：
- 常规上下文/评分问题应提供快速选择的编号选项（有用时包含「其他（请说明）」）。
- 编号推荐仅用于决策点。

## 如何查找受影响的技能

运行：

```bash
rg -l "workshop-facilitation/SKILL.md" skills/*/SKILL.md | sort
```

这是权威的范围查询。不要仅依赖静态列表。

## 当前范围快照（2026-02-11）

以下文件目前引用了引导来源：

- `skills/acquisition-channel-advisor/SKILL.md`
- `skills/ai-shaped-readiness-advisor/SKILL.md`
- `skills/business-health-diagnostic/SKILL.md`
- `skills/context-engineering-advisor/SKILL.md`
- `skills/customer-journey-mapping-workshop/SKILL.md`
- `skills/discovery-interview-prep/SKILL.md`
- `skills/discovery-process/SKILL.md`
- `skills/epic-breakdown-advisor/SKILL.md`
- `skills/feature-investment-advisor/SKILL.md`
- `skills/finance-based-pricing-advisor/SKILL.md`
- `skills/lean-ux-canvas/SKILL.md`
- `skills/opportunity-solution-tree/SKILL.md`
- `skills/pol-probe-advisor/SKILL.md`
- `skills/positioning-workshop/SKILL.md`
- `skills/prd-development/SKILL.md`
- `skills/prioritization-advisor/SKILL.md`
- `skills/problem-framing-canvas/SKILL.md`
- `skills/product-strategy-session/SKILL.md`
- `skills/roadmap-planning/SKILL.md`
- `skills/skill-authoring-workflow/SKILL.md`
- `skills/tam-sam-som-calculator/SKILL.md`
- `skills/user-story-mapping-workshop/SKILL.md`

## 更新清单

1. 首先编辑 `skills/workshop-facilitation/SKILL.md`。
2. 运行范围查询并在本地措辞可能漂移时修补受影响的技能。
3. 检查是否存在矛盾的语言：

```bash
rg -n "numbered recommendations each turn|numbered recommendations at decision points" skills/*/SKILL.md
```

4. 对更改的技能运行一致性检查：

```bash
python3 scripts/check-skill-metadata.py <changed-skill-paths...>
```
