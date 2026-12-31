# Engineering lifecycle · 工程生命周期

[English index](../README.md) · [中文目录](../README.zh-CN.md)

## English · Quick

```text
For this change, trace the real entry point, implement and test, connect the tested code to the production path and verify the selected implementation. Check dead code, dead paths, temporary artifacts and superseded logic. Remove only confirmed in-scope leftovers and rerun affected checks. Report what shipped in the build and what remains unverified. Do not deploy.
```

**Check** — Does the final build exercise the new path after cleanup?

**Professional · append to Quick**

> Trace forward from UI, API or job to visible effect and backward from changed symbols to consumers. Check flags, dynamic registration, mock isolation and unused dependencies. Preserve regression tests, compatibility and rollback. Compare failure and success cases before and after cleanup. List retained items with reasons and report unrelated debt without modifying it.

**Agent instruction**

> For code changes verify production wiring and reachability, remove confirmed in-scope dead, temporary or replaced code, preserve useful tests and compatibility, then rebuild and retest. Report gaps. Deployment requires authorization.

## 中文 · 快速使用

```text
针对本次改动，先追踪真实入口，完成实现和测试，将已测逻辑接入正式路径，验证运行时选中的实现。检查死代码、死路径、临时残留和被替代的旧逻辑。只清理范围内确认无用的部分，重新验证。说明构建实际包含的内容与未验证项，不部署。
```

**验收** — 清理后的最终构建确实走新路径吗？

**专业版 · 追加到快速提示词**

> 从界面、接口或任务正查到可见结果，从改动符号反查消费者。核实开关、动态注册、模拟隔离与无用依赖。保留回归测试、兼容及回滚能力。清理前后对比成功和失败场景。说明保留项及原因，范围外技术债只报告。

**长期规则**

> 改动代码时验证正式接入与可达性，只清理范围内确认无用的死代码、临时残留和旧实现，保留有效测试与兼容能力，随后重新构建、复测并说明缺口。部署须有授权。
