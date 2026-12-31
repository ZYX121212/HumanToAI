# A project with existing rules · 已有规范的项目

A fictional web project already requires the team to run export tests. The audit finds a toolbar and a CSV writer but no check connecting the two. Select `dead-paths`, skip duplicate testing guidance and retain the existing sentence. Replace SOURCE_COMMIT with the actual source revision when adapting this example.

假设某网页项目已有导出测试要求，但缺少工具栏到文件写入的验证。选用 `dead-paths`，跳过重复规则，保留原句。实际接入时用来源提交号替换 SOURCE_COMMIT。

```markdown
# Project rules
Run the export tests before submitting a change.

<!-- HumanToAI:manual-begin -->
<!-- ZYX121212/HumanToAI@SOURCE_COMMIT ids=dead-paths -->
- For CSV changes, verify that an editor can export from the toolbar and a viewer cannot.
<!-- HumanToAI:manual-end -->
```

On a second pass keep this file unchanged. If someone adds an accessibility check inside the block, preserve it during updates and removal. Use these markers only for agent-authored adaptations.

再次执行时保持文件不变。如果有人在区块内增加无障碍检查，更新和卸载时保留该要求。这种标记仅用于 Agent 手工适配。
