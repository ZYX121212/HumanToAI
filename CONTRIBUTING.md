# Contributing · 参与贡献

Open an issue in English or Chinese with the task, failure mode and a proposed improvement. For a pull request, copy [the template format](prompts/understand.md), keep the two text blocks in English then Chinese, and link the file from both indexes. Run the builder in both languages. Ask for translation help if needed.

Submit only material you can license under MIT. Credit sources and link their licenses. Remove personal information, proprietary examples and credentials. Label illustrative output. For performance claims include a reproducible baseline, model version, tool permissions, sample size, scoring criteria and failures.

欢迎用中文或英文提交 Issue，说明具体任务、失败场景与改进建议。提交 PR 时沿用[现有格式](prompts/understand.md)，先英文后中文，更新两个目录，分别运行两种语言的组合命令。需要翻译协助可以留言。

只提交有权按 MIT 许可发布的内容，注明来源和授权链接。移除个人信息、专有案例和凭据。标明虚构示例。效果主张需附可复现基线、模型版本、工具权限、样本量、评分标准和失败案例。

For each language include one quick text block followed by exactly two single-line blockquotes, the professional extension and the agent rule. Register the ID, selection cues and matching rules in [manifest.json](manifest.json). Run `python3 -m unittest discover -s tests`.

每种语言保留一个快速提示词文本块及两个单行引用，依次为专业扩展和长期规则。在清单中登记 ID、适用条件和相同的规则，运行上面的测试命令。
