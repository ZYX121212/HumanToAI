# Release readiness · 正式版本就绪检查

[English index](../README.md) · [中文目录](../README.zh-CN.md)

## English · Quick

```text
Inspect a candidate built with release settings. Verify the entry point, packaged resources, dependency selection, migration safety and rollback instructions. Report blockers and unverified checks. Do not publish or deploy.
```

**Check** — What evidence identifies the exact artifact reviewed?

**Professional · append to Quick**

> Record revision, build variant and artifact digest. Compare against the tested build. Check for debug endpoints, secrets and sample assets without revealing values. Explain whether a clean install and an upgrade were verified.

**Agent instruction**

> Tie release checks to a specific artifact. Readiness never grants deployment permission.

## 中文 · 快速使用

```text
检查正式配置构建的候选产物。验证业务入口、打包资源、依赖选择、迁移安全和回滚说明。报告阻碍与未验证项，不发布、不部署。
```

**验收** — 有哪些证据能确定被验收的产物版本？

**专业版 · 追加到快速提示词**

> 记录提交号、构建变体和产物摘要。与已测构建对照。检查调试入口、秘密和样例资源，不泄露具体值。说明全新安装与升级是否都已验证。

**长期规则**

> 正式验收绑定具体产物。通过就绪检查不代表获准部署。
