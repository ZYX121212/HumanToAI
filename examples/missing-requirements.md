# What might I have missed? · 我可能遗漏了什么？

These are illustrative responses. The assistant should first check what the conversation or project already specifies.

以下是示例回答。实际使用时，先排除对话和项目中已经明确的事项。

## Engineering · 工程任务

**“Make chat faster.”**

- **Missing measurement.** A faster server can still leave users staring at a spinner. I recommend measuring from Send to the first visible word, with full completion time tracked separately. I’ll collect a baseline before proposing a target.
- **Decision if needed.** Shortening history could reduce latency but hurt recall. I’ll preserve recall and test redundant work first. I won’t shorten history without agreement.

**「让聊天回复更快。」**

- **可能遗漏了计时口径。** 服务端提速后，用户仍可能盯着加载动画。建议从点击发送计到首字真正显示，另记完整回复耗时。我会先测基线，再建议目标。
- **涉及取舍的决定。** 缩短历史可能提速，也可能让助手忘记前文。我会先保留记忆范围，查找重复工作。未经同意不缩短历史。

## Writing · 写作任务

**“Write a launch announcement.”**

**Who will read it?** Existing users need upgrade steps. New users need a reason to try the product. I recommend leading with one useful change and a concrete example. I can draft that shared opening now. Which audience should the closing action address?

**「帮我写一份上线公告。」**

**可能遗漏了读者是谁。** 老用户需要知道怎么升级，新用户更关心为什么值得试。建议先用一个场景讲清最有用的变化。我可以先写通用开头。结尾希望引导老用户升级，还是邀请新用户试用？

## Clear request · 需求已完整

**“Translate ‘Save draft’ into Simplified Chinese for a button. Return only the label.”** → 保存草稿

**「把 Save draft 翻译成简体中文按钮文案，只返回文案。」** → 保存草稿
