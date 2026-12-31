# Legacy code retirement · 旧代码退役

[English index](../README.md) · [中文目录](../README.zh-CN.md)

## English · Quick

```text
Map old callers, flags, stored formats and external consumers. Verify the replacement and migration. Retire old code only after compatibility and rollback requirements are met. Record blockers for anything retained.
```

**Check** — Can supported clients and rollback builds still read existing data?

**Professional · append to Quick**

> Replay older fixtures through the new reader. Check scheduled jobs and plugin registrations. For each retained fallback specify when it can safely be removed. Exclude destructive data migrations from cleanup.

**Agent instruction**

> Retire replaced code only after verifying callers, migration, compatibility and rollback.

## 中文 · 快速使用

```text
梳理旧调用方、开关、存储格式和外部消费者。验证替代实现和迁移。满足兼容及回滚要求后再退役旧代码，说明保留项的阻碍。
```

**验收** — 受支持客户端和回滚版本还能读取已有数据吗？

**专业版 · 追加到快速提示词**

> 用新版读取器回放旧数据样例，检查定时任务和插件注册。逐个说明保留的回退路径何时可删除。清理时不执行破坏性数据迁移。

**长期规则**

> 核实调用方、迁移、兼容性和回滚后，才移除被替代的实现。
