# Keep project Skills current · 持续维护项目开发要求和实践

[English index](../README.md) · [中文目录](../README.zh-CN.md)

## English · Quick

```text
Before development, match the task to relevant Skills, then read and apply them. Follow local conventions. By default, use AGENTS.md for global rules and Skill triggers, docs/ for architecture, API contracts and decisions, tests/ for automated checks and Skills for reusable steps and acceptance criteria. For development, create .agents/skills/ at the project root if missing and authorized. Reuse it and store each Skill at .agents/skills/<skill-name>/SKILL.md by default. Record each confirmed requirement once, link it from the relevant Skill and revise or retire it as decisions change. When code, architecture or API contracts change, check affected Skills and links. Where feasible, add or update and run regression tests for confirmed behavior. Separate requirements from verified methods and keep unverified hypotheses out of rules. Before delivery, verify results, capture reusable lessons from corrections and retries, merge duplicates and retire obsolete steps. For read-only or out-of-scope changes, report gaps only.
```

**Check** — Can the next developer follow the current requirement, catch the old failure and verify success without reading the conversation?

**Professional · append to Quick**

> Review architecture decisions, feature workflows, module calls and integration, verified optimizations, testing, deployment, release and troubleshooting. Flag implementation gaps against confirmed requirements. Find the project’s Skill directory and check existing triggers. Update the closest match, removing obsolete steps. Create a focused SKILL.md only for a distinct uncovered workflow. Turn each recurring correction into a check at the point of failure, with a recovery step. Keep credentials, session logs and one-off preferences out. Replay a known failure and a normal case using the revised instructions and their links in a safe environment. Report the path, change and evidence or any untested steps. If the existing Skill already works, leave it unchanged.

**From one task to the next**

Read the matching Skill, implement the change, verify the result, then update the step that helped or failed. Link to the decision and test instead of copying them. Check that a future request will trigger the revised Skill. If automation is impractical, record a reproducible manual check, its expected result and anything still unverified.

**What to maintain**

- Record the scope and rationale of architecture decisions. For new features, link the entry point, implementation steps, affected callers, interface contracts and compatibility tests.
- For verified optimizations, include the workload, baseline and quality checks. For testing, deployment, release and troubleshooting, record prerequisites, failure signals, recovery or rollback and how to verify the result.
- Check related Skills on every relevant task. Compare confirmed decisions with code and tests. If implementation lags, keep the requirement and flag the gap. Resolve conflicting instructions, merge duplicates and preserve unrelated local rules. Keep logs elsewhere.
- For example, a project first requires a full export, then switches the default to incremental export while keeping manual full export. Document the decision in docs/, test both modes in tests/ and link the tests from the export Skill. If the old default still runs, report the mismatch. On the next run, verify both paths without adding a duplicate rule.

**Agent instruction**

> Before development, match the task to relevant Skills, then read and apply them. Follow local conventions. By default, use AGENTS.md for global rules and Skill triggers, docs/ for architecture, API contracts and decisions, tests/ for automated checks and Skills for reusable steps and acceptance criteria. For development, create .agents/skills/ at the project root if missing and authorized. Reuse it and store each Skill at .agents/skills/<skill-name>/SKILL.md by default. Track every confirmed project development requirement from its first mention. Within scope, update the source of truth and link it from the matching Skill in the same task as requirements are added, changed or withdrawn. Replace superseded guidance, merge duplicates, preserve valid constraints and create a Skill only for a distinct uncovered workflow. When code, architecture or API contracts change, check affected Skills and links. Where feasible, add or update and run regression tests for confirmed behavior. Separate requirements from verified methods and keep unverified hypotheses out of rules. Before each delivery, review architecture decisions, feature workflows, module calls and integration, verified performance methods, testing, deployment, release and troubleshooting. Turn reusable work, recurring corrections and retries into checks where errors occur. Record triggers, steps, recovery and acceptance criteria. Replay failure and normal cases safely and report gaps. Exclude secrets and one-off exceptions. For read-only or unauthorized changes, report gaps only.

## 中文 · 快速使用

```text
开发前按任务匹配、读取并应用相关 Skill。沿用项目现有结构，默认由 AGENTS.md 管全局约束和 Skill 触发条件，docs/ 记录架构、接口和决策依据，tests/ 存放自动化检查，Skill 写可复用步骤和验收标准。开发时默认在项目根目录创建 .agents/skills/，已有则复用，每个 Skill 存放在 .agents/skills/<技能名>/SKILL.md。仅在有写入授权时创建。项目要求首次确认即记录，由相关 Skill 引用，修改或取消时同步更新。代码、架构或接口变更时核对受影响的 Skill 和引用。可自动验证的要求尽量补充或更新回归测试并运行。区分已确认要求与已验证方法，未验证推测不得写成规则。交付前验证结果，提炼反复纠正和返工中的可复用经验，合并重复项并清理过时步骤。只读或超出授权时仅报告缺口。
```

**验收** — 下次开发沿着 Skill 和它的引用，能否按最新要求操作、发现曾经的错误并验证结果？

**专业版 · 追加到快速提示词**

> 复查架构决策、功能开发流程、模块调用与接入、已验证的性能优化方法、测试、部署、发布和排障经验。对照已确认要求标出实现缺口。先查项目的 Skill 目录和已有触发条件。优先修订最相关的 Skill，清掉失效步骤。只有独立流程没有覆盖时才新建 SKILL.md。把每个反复纠正的问题写成出错环节的检查项，注明失败后如何恢复。排除凭据、会话流水账和一次性偏好。在安全环境中按新版说明及其引用回放曾经失败的案例和正常案例，说明路径、改动、验证证据及未验项。已有规则验证有效时保持原样。

**从本次开发到下次复用**

读取匹配的 Skill，按要求开发，验证结果后提炼经验，修订具体步骤。引用决策原文和测试入口，避免多处复制。用下次可能收到的请求检查能否找到并使用新版 Skill。暂时无法自动化时，写明可复现的手动检查、预期结果和未验项。

**持续维护哪些内容**

- 架构决策写明适用范围和取舍依据。新增功能时，串起开发入口、实现步骤、模块调用关系、接口约定和兼容性测试。
- 性能优化只记录已验证的方法，注明负载、基线和质量检查。测试、部署、发布和排障写清前置条件、失败信号、恢复或回滚步骤和验证方法。
- 每次涉及该流程时，核对相关 Skill、已确认的决定、代码和测试。实现落后时保留要求并标明缺口。消除冲突、合并重复项，保留无关的本地规则。历史日志另存。
- 例如，项目最初要求默认全量导出，后来改成默认增量、保留手动全量。在 docs/ 记录变更依据，在 tests/ 验证两种模式，导出 Skill 更新操作步骤并引用这两条测试。如果代码仍默认全量，报告实现偏差。下次复查两条路径，规则不重复追加。

**长期规则**

> 开发前按任务匹配、读取并应用相关 Skill。沿用项目现有结构，默认由 AGENTS.md 管全局约束和 Skill 触发条件，docs/ 记录架构、接口和决策依据，tests/ 存放自动化检查，Skill 写可复用步骤和验收标准。开发时默认在项目根目录创建 .agents/skills/，已有则复用，每个 Skill 存放在 .agents/skills/<技能名>/SKILL.md。仅在有写入授权时创建。所有已确认的项目开发要求首次提出就要记录，新增、变更或取消时，在授权范围内当次更新原始定义并同步相关 Skill 的引用和步骤。合并重复项，替换失效指引，保留有效约束，仅为未覆盖的独立流程新建 Skill。代码、架构或接口变更时核对受影响的 Skill 和引用。可自动验证的要求尽量补充或更新回归测试并运行。区分已确认要求与已验证方法，未验证推测不得写成规则。每次交付前复查架构决策、功能开发流程、模块调用与接入、已验证的性能优化方法、测试、部署、发布和排障经验。把可复用做法、反复纠正和返工经验写成易错步骤的检查项，注明触发条件、操作、恢复方法和验收标准。安全回放失败与正常案例，说明未验项。排除敏感信息和一次性例外。只读或超出授权时仅报告缺口。
