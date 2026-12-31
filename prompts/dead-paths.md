# No dead paths · 排查不可达路径

[English index](../README.md) · [中文目录](../README.zh-CN.md)

## English

```text
Start at a real entry point. Trace a valid input through routing, flags, permissions, state transitions and the final consumer. Exercise it in a supported configuration and verify the visible effect. Test a denied case too. Flag branches reachable only through direct test calls.
```

**Check** — Does the real entry point trigger the intended implementation?

## 中文

```text
从真实入口出发，跟踪合法输入经过路由、开关、权限、状态变化直至最终消费者。在受支持配置下执行并验证可见结果。再测试一个应被拒绝的场景，标出仅能靠测试直接调用的分支。
```

**验收** — 真实入口确实触发了目标实现吗？
