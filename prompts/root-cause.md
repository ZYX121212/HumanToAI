# Root cause analysis · 根因分析

[English index](../README.md) · [中文目录](../README.zh-CN.md)

## English · Quick

```text
Reproduce the symptom with the smallest representative input. Trace it to the first point where expected and observed behavior diverge. Test a competing cause by changing one variable. If reproduction fails, report the missing observation and keep the diagnosis provisional.
```

**Check** — Does reversing the change bring the symptom back in isolation?

**Professional · append to Quick**

> Record input, expected output and first divergence. Add a regression check and show its result before and after the fix where feasible.

**Agent instruction**

> Reproduce defects and verify the fix with the same failing case. Label unconfirmed causes.

## 中文 · 快速使用

```text
用最小且有代表性的输入复现症状。沿执行过程找出实际与预期第一次偏离的位置。只改变一个变量来检验另一种解释。无法复现时说明缺少的观测，保留结论的不确定性。
```

**验收** — 在隔离环境撤回改动后，症状会重现吗？

**专业版 · 追加到快速提示词**

> 记录输入、预期和首个偏离点。增加回归检查，条件允许时展示修复前后的结果。

**长期规则**

> 复现故障并用同一失败案例验证修复，标注未确认的原因。
