# Minimum complexity · 最小复杂度

[English index](../README.md) · [中文目录](../README.zh-CN.md)

## English · Quick

```text
Compare the smallest change that meets all requirements with a more general design. Count new dependencies, public interfaces and states to maintain. Prefer the simpler option unless a concrete requirement justifies the extra cost.
```

**Check** — What can be removed while all acceptance checks still pass?

**Professional · append to Quick**

> Sketch the change without the proposed abstraction. Name the concrete failing requirement or adopt the smaller design.

**Agent instruction**

> Justify new abstractions and dependencies against a simpler working alternative.

## 中文 · 快速使用

```text
比较满足全部要求的最小改动和更通用的设计。列出新增依赖、公共接口和需维护的状态。只有具体需求能证明额外成本合理时才采用复杂方案。
```

**验收** — 删去什么仍能通过所有验收？

**专业版 · 追加到快速提示词**

> 尝试去掉拟新增抽象，指出具体无法满足的要求，否则采用更小的设计。

**长期规则**

> 引入抽象和依赖前，与可行的简化方案比较并说明必要性。
