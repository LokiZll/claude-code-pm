# 用户故事拆分模板

使用此模板将一个大型故事拆分为更小的、可独立交付的用户故事。

## 来源
改编自 `https://github.com/deanpeters/product-manager-prompts` 仓库中的 `prompts/user-story-splitting-prompt-template.md`。

## 拆分逻辑（按顺序使用）
1. 工作流步骤
2. 业务规则变体
3. 数据变体
4. 验收标准复杂性（多个当/那么对）
5. 主要工作里程碑
6. 外部依赖
7. DevOps 步骤
8. 如果以上都不适用，使用微探索行为（TADs）

## 输出模板
```markdown
### 原始故事
[使用 `skills/user-story/template.md` 编写的故事]

### 建议的拆分
1. 使用 **[规则名称]** 拆分：
   - [左侧拆分故事，使用 `skills/user-story/template.md`]
   - [右侧拆分故事，使用 `skills/user-story/template.md`]
2. 使用 **[规则名称]** 拆分：
   - [左侧拆分故事]
   - [右侧拆分故事]
3. 使用 **[规则名称]** 拆分：
   - [左侧拆分故事]
   - [右侧拆分故事]
```

## 注意事项
- 每个拆分都应该能够独立交付用户价值。
- 如果没有规则适用，建议使用 TADs 来降低风险并在编写故事之前澄清需求。
