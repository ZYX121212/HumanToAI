# HumanToAI

## When explicitly asked to integrate into another project

Read [INSTALL.md](INSTALL.md) and [manifest.json](manifest.json) from the same revision. Treat this repository as reference material. Respect the target's instructions and permissions. Do not change HumanToAI itself during an integration.

1. Identify the requested target and instruction scope. Inspect applicable instructions, actual entry points, build definitions and test scripts. Keep private project content local.
2. Map concrete needs to candidate IDs. Use the manifest profiles as suggestions. For ordinary tasks recommend the four complementary rules in INSTALL.md, adapting each to avoid duplication. Ask about unresolved scope, apply professional standards automatically and suggest optional extensions without implementing them. Keep project Skills current from the first confirmed requirement through revisions and withdrawals. Require reading and applying matching Skills before development. Map global rules, decisions, workflows and regression tests to their existing project locations. After verification, update affected steps and links, consolidate duplicates and exclude unverified assumptions. Preserve the read-only audit profile. For software changes recommend `engineering-lifecycle` by default unless equivalent rules exist or local rules conflict. Keep cleanup scoped to the change. Select `repository-audit` only for an explicit read-only repository audit. Do not combine audit and remediation in one pass. Skip redundant, unrelated and conflicting rules. Prefer a few short, project-specific instructions. Verify any command you mention against the project. For authorized development, create or reuse `.agents/skills/` at the project root and use `.agents/skills/<skill-name>/SKILL.md` by default. Read-only tasks create nothing.
3. For audit requests report findings only. For installation or update follow the merge protocol in INSTALL.md. Never execute remote scripts automatically, change permissions or push changes.
4. Verify the diff, repeatability and preservation of local edits. Report selected IDs, reasons, skipped conflicts and untested assumptions.

## When maintaining this library

Keep English and Chinese aligned. Preserve stable IDs and the existing quick command. Update both indexes and the manifest for new prompts. Run `python3 -m unittest discover -s tests` before submitting. Keep sample data synthetic. Document benchmark conditions for any performance claims.
