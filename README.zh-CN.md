# HumanToAI

**AI 正在变得越来越聪明，让我们也更善于与它协作。**

[English](README.md) · [完整示例](examples/export.md#中文示例) · [贡献指南](CONTRIBUTING.md)

34 条中英双语提示词，帮助你讲清需求、评估方案和验证工程结果。每条都附有一个验收问题。

## 接入项目 · 复制给 Codex

打开自己的项目，发送下面这段话即可，无需安装软件包。

```text
阅读 https://github.com/ZYX121212/HumanToAI 及同一提交下的 AGENTS.md、INSTALL.md 和 manifest.json。
分析我当前的项目和已有规范，只挑选与项目相关的规则，结合真实开发流程改写，整合到本项目的 AGENTS.md。
保留已有内容与本地修改，跳过重复和冲突项，验证再次执行不会重复添加。报告差异和选择理由。不要上传项目数据、执行远程脚本或提交代码。
```

[安装与更新](INSTALL.md#中文) · [合并示例](examples/integration.md) · [机器可读清单](manifest.json)

**只想审查**，可以在末尾追加「本次只报告规范缺口和建议差异，不修改任何文件。」

**后续更新**，可以说「对比 HumanToAI 已记录的来源版本和最新版本，保留自定义修改，更新适用规则，冲突项只展示差异。」

## 直接复制 · 选择使用层级

单次任务用**快速版**，复杂任务追加**专业版**，项目反复需要的要求选用**长期规则**。

**哪些该问，哪些该直接做？** 关键需求边界由你决定，专业工作由 AI 主动完成，有价值的扩展只提建议。[查看登录与会议记录示例](examples/missing-requirements.md)。

**持续维护项目 Skill**。开发前匹配、读取并应用相关 Skill。首次确认就[记录项目开发要求](prompts/workflow-to-skill.md)，变更或取消时当次同步，每次交付前复查可复用经验和失效规则。开发时默认在项目根目录创建或复用 `.agents/skills/`，每项写入 `.agents/skills/<技能名>/SKILL.md`。只读时不创建。

沿用项目目录约定。全局规则放在 `AGENTS.md`，决策和接口约定放在 `docs/`，回归测试放在 `tests/`。Skill 引用这些内容。代码或接口变更后，验证行为、更新受影响的步骤并清理过时指引。

```sh
python3 tools/build.py --lang zh --level agent missing-requirements professional-completion proactive-suggestions workflow-to-skill
```

## 试试这一条

> 点击导出按钮后没有反应。请从真实界面跟踪点击事件，直到文件下载完成。检查路由、权限和最终文件内容，指出第一个出错的位置。保留原有权限限制。

功能写好了却用不到，先查[不可达路径](prompts/dead-paths.md)。一段代码似乎没人调用，先查[死代码](prompts/dead-code.md)。[完整示例](examples/export.md#中文示例)展示了两者的区别。

## 组合使用

在提示词前写明任务、约束和期望结果。也可以在仓库根目录用 Python 3.9 或更高版本运行以下命令。

```sh
python3 tools/build.py --lang zh root-cause dead-paths end-to-end
python3 tools/build.py --level pro --lang zh root-cause dead-paths end-to-end
python3 tools/build.py --level agent --lang zh root-cause dead-paths end-to-end
```

工具按顺序拼接所选提示词，全程离线。使用前请检查组合后的指令是否冲突。

## 提示词目录

### 思考与执行

| 提示词 | 验收问题 |
|---|---|
| [明确需求边界](prompts/missing-requirements.md) | 哪项决定确实需要用户做？ |
| [自动补全专业要求](prompts/professional-completion.md) | 哪些必要工作已主动完成并验证？ |
| [主动建议潜在需求](prompts/proactive-suggestions.md) | 拒绝这条建议后仍能拿到约定结果吗？ |
| [持续维护项目开发要求和实践](prompts/workflow-to-skill.md) | 下次开发能否按最新要求操作并发现曾经的错误？ |
| [先理解再执行](prompts/understand.md) | 其他人能否判断任务何时完成？ |
| [第一性原理](prompts/first-principles.md) | 什么约束排除了最便宜的方案？ |
| [独立判断](prompts/independent.md) | 如果我改变偏好，证据还能支持原结论吗？ |
| [根因分析](prompts/root-cause.md) | 在隔离环境撤回改动后，症状会重现吗？ |
| [完成全部任务](prompts/finish.md) | 每个要求都有结果或具体阻碍吗？ |
| [避免虚假完成](prompts/honest-status.md) | 审查者今天可以独立核实哪条结论？ |
| [依据证据回答](prompts/evidence.md) | 引用材料真的支持对应主张吗？ |
| [主动证伪](prompts/challenge.md) | 什么现象能推翻方案？ |
| [保持上下文](prompts/context.md) | 新协作者能否直接接续工作？ |
| [最小复杂度](prompts/simplify.md) | 删去什么仍能通过所有验收？ |

### 软件工程

| 提示词 | 验收问题 |
|---|---|
| [清理死代码](prompts/dead-code.md) | 每个保留的符号由哪个生产入口触发？ |
| [排查不可达路径](prompts/dead-paths.md) | 真实入口确实触发了目标实现吗？ |
| [架构优先](prompts/architecture.md) | 两个组件是否可能对同一状态给出矛盾结果？ |
| [优先复用](prompts/reuse.md) | 哪一项具体需求无法通过复用满足？ |
| [生产就绪](prompts/production.md) | 请求成功但响应丢失会发生什么？ |
| [端到端验证](prompts/end-to-end.md) | 审查者能复现相同的用户操作吗？ |
| [性能工程](prompts/performance.md) | 相同条件下用户能更早看到结果吗？ |
| [独立代码审查](prompts/review.md) | 每个缺陷都能按报告复现吗？ |
| [需求完整性](prompts/coverage.md) | 每个原始约束都有对应检查吗？ |
| [持续自主执行](prompts/continue.md) | 约定范围内还有值得执行的工作吗？ |

### 工程收尾与全仓审计

日常开发用[工程生命周期](prompts/engineering-lifecycle.md)检查正式接入、清理和复测。检查全仓时单独使用[只读审计](prompts/technical-debt-audit.md)，确认发现后再指定整改范围。

```sh
python3 tools/build.py --lang zh --level pro engineering-lifecycle
python3 tools/build.py --lang zh --level pro technical-debt-audit duplicate-audit
```

| 提示词 | 验收问题 |
|---|---|
| [正式业务接入](prompts/production-integration.md) | 正常请求实际走哪套实现？ |
| [开发残留清理](prompts/development-cleanup.md) | 哪些临时产物可能进入正式包？ |
| [旧代码退役](prompts/legacy-retirement.md) | 受支持客户端和回滚版本还能读取已有数据吗？ |
| [模拟实现隔离](prompts/mock-isolation.md) | 正式版本会把样例当作真实结果吗？ |
| [无用依赖清理](prompts/dependency-cleanup.md) | 全新安装能构建所有受影响变体吗？ |
| [重复实现审查](prompts/duplicate-audit.md) | 哪些看似重复的实现承担不同保证？ |
| [全项目技术债审计](prompts/technical-debt-audit.md) | 每个候选删除项有哪些证据？ |
| [正式版本就绪检查](prompts/release-readiness.md) | 有哪些证据能确定被验收的产物版本？ |
| [清理后回归验证](prompts/post-cleanup.md) | 哪些检查在清理后的最终版本上运行过？ |
| [工程生命周期](prompts/engineering-lifecycle.md) | 清理后的最终构建确实走新路径吗？ |

## 验证与许可

首批模板为原创内容，**尚未经过效果对照评测**。比较提示词时请固定模型、工具、任务和初始状态，公开基线、重复次数、失败案例和评分标准。移除凭据和私人信息。

采用 [MIT 许可](LICENSE)，欢迎用中文或英文参与贡献。
