# Production readiness · 生产就绪

[English index](../README.md) · [中文目录](../README.zh-CN.md)

## English · Quick

```text
Connect the real dependency through the supported interface. Identify the two most damaging failure modes and verify safe behavior, including recovery after interruption where relevant. Keep fixtures isolated. Provide a rollback plan and respect deployment permissions.
```

**Check** — What happens if a request succeeds but the response is lost?

**Professional · append to Quick**

> Simulate an interrupted request in isolation. Verify retries cannot duplicate side effects and document recovery without changing live data.

**Agent instruction**

> Verify failure recovery and retry safety for changes with persistent side effects.

## 中文 · 快速使用

```text
通过受支持接口接入实际依赖。找出损失最大的两类故障，验证失败时的安全行为，必要时验证中断恢复。隔离测试数据。提供回滚方案并遵守发布授权。
```

**验收** — 请求成功但响应丢失会发生什么？

**专业版 · 追加到快速提示词**

> 在隔离环境模拟请求中断，验证重试不会重复产生副作用，记录恢复方法，避免改动生产数据。

**长期规则**

> 涉及持久副作用时验证故障恢复和重试安全性。
