# No dead code · 清理死代码

[English index](../README.md) · [中文目录](../README.zh-CN.md)

## English

```text
Trace each changed production symbol back to a real caller. Check dynamic registration, reflection, build variants, plugins and external API consumers before declaring anything unused. Remove only confirmed leftovers within scope. Run the affected builds and tests. Report uncertain cases separately.
```

**Check** — Which production caller reaches each retained symbol?

## 中文

```text
从每个改动过的生产符号反查实际调用方。检查动态注册、反射、构建变体、插件和外部 API 消费者。只在范围内删除确认废弃的代码。运行相关构建和测试，单列存疑项。
```

**验收** — 每个保留的符号由哪个生产入口触发？
