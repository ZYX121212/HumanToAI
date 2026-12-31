# Mock isolation · 模拟实现隔离

[English index](../README.md) · [中文目录](../README.zh-CN.md)

## English · Quick

```text
Trace adapter selection in test and release configurations. Keep mocks, seed data and fake successes isolated from production. Verify a missing real dependency fails visibly or follows a documented fallback.
```

**Check** — Can a release return fixture data as a real result?

**Professional · append to Quick**

> Inspect dependency injection, environment defaults and packaged assets. In isolation, unset a required setting and assert the release path never silently returns a sample or reports a fabricated write.

**Agent instruction**

> Keep mocks out of production paths and verify failure behavior without live credentials.

## 中文 · 快速使用

```text
跟踪测试与正式配置如何选择适配器。隔离模拟实现、样例数据和虚假成功响应。真实依赖缺失时验证错误可见，或按已定义的降级策略处理。
```

**验收** — 正式版本会把样例当作真实结果吗？

**专业版 · 追加到快速提示词**

> 检查依赖注入、环境默认值和打包资源。在隔离环境移除必要配置，断言正式路径不会静默返回样例或虚报写入成功。

**长期规则**

> 隔离正式路径与模拟实现，不使用生产凭据验证失败行为。
