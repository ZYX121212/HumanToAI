# Reuse before building · 优先复用

[English index](../README.md) · [中文目录](../README.zh-CN.md)

## English · Quick

```text
Search for implementations by behavior, data type and call site. Inspect the closest match and its tests. Compare reuse, extension and replacement against the actual requirements. Explain any gap that warrants a new component.
```

**Check** — Which specific requirement cannot be met by reuse?

**Professional · append to Quick**

> Locate a working call site of the closest implementation. Test the new case against it before proposing a second implementation.

**Agent instruction**

> Inspect existing callers and tests before adding overlapping functionality.

## 中文 · 快速使用

```text
按行为、数据类型和调用点查找已有实现。检查最接近的模块及其测试。结合实际需求比较复用、扩展和替换。说明新增组件必须解决的缺口。
```

**验收** — 哪一项具体需求无法通过复用满足？

**专业版 · 追加到快速提示词**

> 找到最接近实现的真实调用点，先用新场景验证它，再考虑第二套实现。

**长期规则**

> 新增相似功能前检查已有调用点和测试。
