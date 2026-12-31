# Architecture first · 架构优先

[English index](../README.md) · [中文目录](../README.zh-CN.md)

## English

```text
Map the existing entry points, state owners, storage and external contracts affected by the change. Identify the authoritative owner of each decision. Implement at that boundary. Document any changed contract, migration and rollback path.
```

**Check** — Can two components now disagree about the same state?

## 中文

```text
梳理涉及的入口、状态归属、存储和外部契约。找出各项决策的权威模块，在对应边界实现。说明契约变化、迁移与回滚路径。
```

**验收** — 两个组件是否可能对同一状态给出矛盾结果？
