# Root cause analysis · 根因分析

[English index](../README.md) · [中文目录](../README.zh-CN.md)

## English

```text
Reproduce the symptom with the smallest representative input. Trace it to the first point where expected and observed behavior diverge. Test a competing cause by changing one variable. If reproduction fails, report the missing observation and keep the diagnosis provisional.
```

**Check** — Does reversing the change bring the symptom back in isolation?

## 中文

```text
用最小且有代表性的输入复现症状。沿执行过程找出实际与预期第一次偏离的位置。只改变一个变量来检验另一种解释。无法复现时说明缺少的观测，保留结论的不确定性。
```

**验收** — 在隔离环境撤回改动后，症状会重现吗？
