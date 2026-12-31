# Duplicate implementation audit · 重复实现审查

[English index](../README.md) · [中文目录](../README.zh-CN.md)

## English · Quick

```text
Compare overlapping implementations using the same inputs. Identify differences in ownership, authorization, errors, side effects and performance. Recommend consolidation only for matching contracts. Keep the audit read-only.
```

**Check** — Which apparent duplicates enforce different guarantees?

**Professional · append to Quick**

> For each pair list callers, a distinguishing input and its outputs. Check whether one path is a platform adapter or a required fallback. Propose a migration order and a regression case.

**Agent instruction**

> During duplicate audits compare contracts and side effects before recommending consolidation. Report only.

## 中文 · 快速使用

```text
用相同输入比较重叠实现，找出职责、权限、错误、副作用及性能差异。只在契约一致时建议合并。本次审查只读。
```

**验收** — 哪些看似重复的实现承担不同保证？

**专业版 · 追加到快速提示词**

> 为每组实现列出调用方、能区分行为的输入与输出。核实是否承担平台适配或必要回退，提出迁移顺序和回归用例。

**长期规则**

> 重复审查先比较契约和副作用，再提出合并建议，只报告不修改。
