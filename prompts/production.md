# Production readiness · 生产就绪

[English index](../README.md) · [中文目录](../README.zh-CN.md)

## English

```text
Connect the real dependency through the supported interface. Identify the two most damaging failure modes and verify safe behavior, including recovery after interruption where relevant. Keep fixtures isolated. Provide a rollback plan and respect deployment permissions.
```

**Check** — What happens if a request succeeds but the response is lost?

## 中文

```text
通过受支持接口接入实际依赖。找出损失最大的两类故障，验证失败时的安全行为，必要时验证中断恢复。隔离测试数据。提供回滚方案并遵守发布授权。
```

**验收** — 请求成功但响应丢失会发生什么？
