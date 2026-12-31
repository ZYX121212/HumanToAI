# No dead code · 清理死代码

[English index](../README.md) · [中文目录](../README.zh-CN.md)

## English · Quick

```text
Trace each changed production symbol back to a real caller. Check dynamic registration, reflection, build variants, plugins and external API consumers before declaring anything unused. Remove only confirmed leftovers within scope. Run the affected builds and tests. Report uncertain cases separately.
```

**Check** — Which production caller reaches each retained symbol?

**Professional · append to Quick**

> For each suspect list static callers, dynamic registrations and supported variants. Keep uncertain APIs and verify removals in affected builds.

**Agent instruction**

> Trace changed symbols to production consumers. Check dynamic and public use before removal.

## 中文 · 快速使用

```text
从每个改动过的生产符号反查实际调用方。检查动态注册、反射、构建变体、插件和外部 API 消费者。只在范围内删除确认废弃的代码。运行相关构建和测试，单列存疑项。
```

**验收** — 每个保留的符号由哪个生产入口触发？

**专业版 · 追加到快速提示词**

> 为每个疑点列出静态调用、动态注册和支持的构建变体。保留存疑接口并在相关构建中验证删除。

**长期规则**

> 反查改动符号的生产消费者，删除前检查动态调用和公共接口。
