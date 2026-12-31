# The export button

A fictional debugging exercise. The toolbar calls a legacy handler that returns immediately. A new CSV writer passes unit tests but only tests call it.

**Request**

> Diagnose and fix CSV export in the staging build. Start from the toolbar with an authorized editor and two sample rows. Find the first broken connection. Reuse the existing writer if suitable. Check that the downloaded CSV contains both rows and that a viewer cannot export. Keep permissions unchanged. Report the actual checks and remaining gaps.

**How to judge the answer**

- [Dead paths](../prompts/dead-paths.md) — Does clicking the toolbar reach the writer in this build?
- [Dead code](../prompts/dead-code.md) — Before removing the legacy handler, did the reviewer check shortcuts, plugins and other builds?
- [End-to-end](../prompts/end-to-end.md) — Did anyone open the downloaded file and check both rows? If only unit tests ran, the UI is still unverified.

## 中文示例

这是虚构的调试练习。工具栏调用旧处理函数后直接返回。新 CSV 写入器的单元测试通过了，但只有测试调用它。

**任务**

> 修复预发布版的 CSV 导出。用有权限的编辑账号和两行样例数据，从工具栏点击开始定位第一个断点。适用时复用现有写入器。核对下载文件包含两行数据，并验证只读账号不能导出。保持权限规则不变。报告实际检查结果和未验证部分。

**如何验收**

- [不可达路径](../prompts/dead-paths.md) — 当前构建中点击工具栏能触发写入器吗？
- [死代码](../prompts/dead-code.md) — 删除旧处理函数前，是否检查了快捷键、插件和其他构建版本？
- [端到端验证](../prompts/end-to-end.md) — 是否打开下载文件核对过两行数据？如果只跑过单元测试，界面仍待验证。
