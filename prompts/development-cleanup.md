# Development cleanup · 开发残留清理

[English index](../README.md) · [中文目录](../README.zh-CN.md)

## English · Quick

```text
Inspect this change for scratch scripts, debug routes, test credentials, temporary files, hardcoded responses and noisy logs. Remove confirmed leftovers within scope. Preserve regression tests, reusable fixtures and operational diagnostics.
```

**Check** — Which temporary artifacts could ship?

**Professional · append to Quick**

> Compare tracked changes and package contents. Check ownership before touching untracked files. Report exposed credentials privately without printing values and flag rotation needs. Leave shared accounts intact.

**Agent instruction**

> Remove only verified temporary artifacts from this change. Keep useful tests, fixtures and diagnostics.

## 中文 · 快速使用

```text
检查本次改动的临时脚本、调试入口、测试凭据、临时文件、硬编码响应和多余日志。只清理确认无用的残留，保留回归测试、可复用夹具和必要诊断。
```

**验收** — 哪些临时产物可能进入正式包？

**专业版 · 追加到快速提示词**

> 对照版本差异和包内容。处理未跟踪文件前核实归属。发现凭据泄露时私下报告轮换需求，不输出具体值，不删除共享账号。

**长期规则**

> 只清理本次确认废弃的临时产物，保留有效测试、夹具和诊断。
