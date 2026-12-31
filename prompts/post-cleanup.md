# Post-cleanup regression · 清理后回归验证

[English index](../README.md) · [中文目录](../README.zh-CN.md)

## English · Quick

```text
After cleanup rerun the affected static checks, builds and tests. Replay the original user journey and one failure case. Compare against the pre-cleanup baseline, including performance if relevant. Report regressions and any missing coverage.
```

**Check** — Which checks ran on the final cleaned revision?

**Professional · append to Quick**

> Map each removal to the build or test that would fail if it was unsafe. Check integrations and supported variants. Repair regressions within scope, rerun affected checks and never weaken assertions to get a pass.

**Agent instruction**

> Rebuild and retest affected paths after cleanup. Distinguish earlier results from final verification.

## 中文 · 快速使用

```text
清理后重跑相关静态检查、构建和测试。回放原始用户流程及一个失败场景。对照清理前基线，必要时复测性能。报告回归与覆盖缺口。
```

**验收** — 哪些检查在清理后的最终版本上运行过？

**专业版 · 追加到快速提示词**

> 给每项删除关联能暴露误删的构建或测试，核查集成与受支持变体。在范围内修复回归并复测，禁止削弱断言换取通过。

**长期规则**

> 清理后重新构建并复测受影响路径，区分清理前结果和最终验证。
