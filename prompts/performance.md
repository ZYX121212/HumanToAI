# Performance engineering · 性能工程

[English index](../README.md) · [中文目录](../README.zh-CN.md)

## English · Quick

```text
Define start and end events from the user's perspective. Measure a baseline, isolate the largest contributor and change one thing at a time. Repeat under comparable load. Report sample size, cold and warm results, errors and quality checks. Use percentiles only when supported by the sample.
```

**Check** — Does the user see the result sooner under comparable conditions?

**Professional · append to Quick**

> Name the start and end events. Record raw timings for comparable runs, distinguish first useful output from completion and track error rates.

**Agent instruction**

> Compare representative workloads before and after changes and report sample size and quality.

## 中文 · 快速使用

```text
从用户视角定义起止事件。测量基线，定位最大耗时，每次改变一个因素。在相近负载下复测。报告样本量、冷热结果、错误及质量检查。样本足够时才报告分位数。
```

**验收** — 相同条件下用户能更早看到结果吗？

**专业版 · 追加到快速提示词**

> 定义起止事件，记录同条件原始耗时，区分首次有效输出和全部完成，同时跟踪错误率。

**长期规则**

> 用代表性负载对比改动前后，报告样本量和质量表现。
