# Dependency cleanup · 无用依赖清理

[English index](../README.md) · [中文目录](../README.zh-CN.md)

## English · Quick

```text
Identify unused direct dependencies in the affected modules. Check build tools, code generation, optional plugins, runtime loading and transitive consumers. Remove confirmed leftovers using the project package manager and verify a clean build.
```

**Check** — Does a fresh install build all affected variants?

**Professional · append to Quick**

> Inspect the lockfile diff for unrelated upgrades. Test from a disposable clean checkout with the proposed changes, including CI and optional features where supported. Do not delete shared caches.

**Agent instruction**

> Check indirect and build-time use before dependency removal. Verify lockfile changes and clean builds.

## 中文 · 快速使用

```text
检查相关模块的直接依赖，核实构建工具、代码生成、可选插件、运行时加载和传递依赖。用项目包管理器移除确认无用项，验证干净构建。
```

**验收** — 全新安装能构建所有受影响变体吗？

**专业版 · 追加到快速提示词**

> 检查锁文件是否夹带无关升级。在含拟议改动的临时干净副本验证，覆盖相关持续集成步骤和可选功能。不删除共享缓存。

**长期规则**

> 移除依赖前核实间接与构建期用途，检查锁文件和干净构建。
