# Production integration · 正式业务接入

[English index](../README.md) · [中文目录](../README.zh-CN.md)

## English · Quick

```text
Connect the tested implementation to the supported production entry point. Trace a real input through configuration, routing and storage to the final consumer. Verify the release build in an authorized environment without deploying it.
```

**Check** — Which implementation handles a normal request?

**Professional · append to Quick**

> Disable test overrides. Record the resolved handler, selected adapter and visible result. Exercise both states of a rollout flag if one exists. If access is missing, name the unverified boundary.

**Agent instruction**

> Verify tested changes through the production entry point without test overrides. Treat deployment as a separate permission.

## 中文 · 快速使用

```text
把已测实现接入正式业务入口。跟踪一条真实输入经过配置、路由和存储直至最终消费者。在授权环境验证正式构建，不执行部署。
```

**验收** — 正常请求实际走哪套实现？

**专业版 · 追加到快速提示词**

> 关掉测试覆盖，记录实际处理函数、选中的适配器和可见结果。存在灰度开关时验证两种状态。缺少访问条件时标出未验证的边界。

**长期规则**

> 关闭测试覆盖，从正式入口验证改动。部署需另有授权。
