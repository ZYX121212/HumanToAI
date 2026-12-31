# Architecture first · 架构优先

[English index](../README.md) · [中文目录](../README.zh-CN.md)

## English · Quick

```text
Map the existing entry points, state owners, storage and external contracts affected by the change. Identify the authoritative owner of each decision. Implement at that boundary. Document any changed contract, migration and rollback path.
```

**Check** — Can two components now disagree about the same state?

**Professional · append to Quick**

> Trace one write and its subsequent read across modules. Identify which layer can reject invalid state and how old clients behave.

**Agent instruction**

> Keep changes at the authoritative boundary and verify compatibility of modified contracts.

## 中文 · 快速使用

```text
梳理涉及的入口、状态归属、存储和外部契约。找出各项决策的权威模块，在对应边界实现。说明契约变化、迁移与回滚路径。
```

**验收** — 两个组件是否可能对同一状态给出矛盾结果？

**专业版 · 追加到快速提示词**

> 追踪一次跨模块写入与随后读取，明确哪层拒绝非法状态及旧客户端表现。

**长期规则**

> 在权威模块边界修改，验证变更契约的兼容性。
