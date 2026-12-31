# Technical debt audit · 全项目技术债审计

[English index](../README.md) · [中文目录](../README.zh-CN.md)

## English · Quick

```text
Audit the repository read-only. Inventory supported builds and entry points. Check dead code, unreachable paths, test residue, legacy branches, duplicated flows and unused dependencies. Report confirmed issues separately from suspects and list unexamined areas.
```

**Check** — What evidence supports each removal candidate?

**Professional · append to Quick**

> Rank findings by impact and removal risk. Include path, caller or missing edge, dynamic-use checks, verification method and rollback plan. Never infer dead code from missing text matches alone. Leave remediation to a separately scoped task.

**Agent instruction**

> Only on explicit request audit the whole project read-only. Separate proven debt, suspects and coverage gaps.

## 中文 · 快速使用

```text
只读审计整个仓库。盘点支持的构建和入口，检查死代码、死路径、测试残留、旧分支、重复流程和无用依赖。区分确认问题与疑点，列出未检查范围。
```

**验收** — 每个候选删除项有哪些证据？

**专业版 · 追加到快速提示词**

> 按影响和删除风险排序。列出路径、调用方或断点、动态用途检查、验证方法和回滚方案。不能只凭搜索无结果判定死代码。整改另行限定范围。

**长期规则**

> 仅在明确要求时只读审计全项目，区分已确认技术债、疑点与覆盖缺口。
