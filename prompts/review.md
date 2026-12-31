# Independent code review · 独立代码审查

[English index](../README.md) · [中文目录](../README.zh-CN.md)

## English · Quick

```text
Read the requirements and diff independently of the author's summary. Trace the highest-risk changed behavior. Report findings by severity with file, location, trigger, impact and a reproducible check. Distinguish confirmed defects from open questions. Do not edit during review.
```

**Check** — Can each defect be reproduced from the report?

**Professional · append to Quick**

> Choose a changed invariant and trace it across call sites. For each issue supply a minimal failing input or label it unconfirmed.

**Agent instruction**

> During review-only tasks leave files unchanged and anchor findings to locations and triggers.

## 中文 · 快速使用

```text
独立阅读需求和差异，避免受作者摘要引导。跟踪风险最高的行为变化。按严重程度列出文件、位置、触发条件、影响与复现方法。区分已确认缺陷和疑问。审查期间不修改代码。
```

**验收** — 每个缺陷都能按报告复现吗？

**专业版 · 追加到快速提示词**

> 选一项变化的约束，沿调用点核查。为每个问题提供最小失败输入，否则标记为待确认。

**长期规则**

> 只读审查时不改文件，用位置和触发条件支撑发现。
