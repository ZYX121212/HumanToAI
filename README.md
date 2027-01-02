# HumanToAI

**AI is getting smarter. Let's get better at working with it.**

[简体中文](README.zh-CN.md) · [Worked example](examples/export.md) · [Contribute](CONTRIBUTING.md)

34 bilingual prompts for clearer requests, better decisions and verifiable software changes. Each pairs a copyable instruction with a question you can use to check the result.

## Integrate · Paste into Codex

Open your project and send this request. No package installation is required.

```text
Read https://github.com/ZYX121212/HumanToAI and its AGENTS.md, INSTALL.md and manifest.json at the same commit.
Inspect my current project and existing instructions. Select only relevant rules, adapt them to real project workflows and merge them into my project's AGENTS.md.
Preserve local edits, skip duplicates and conflicts, and verify a second pass makes no changes. Report the diff and reasons. Do not upload project data, run remote scripts or commit changes.
```

[Installation and updates](INSTALL.md) · [Before you merge](examples/integration.md) · [Machine-readable catalog](manifest.json)

**Audit only** — Add “Report gaps and proposed edits only. Do not modify any files.”

**Update** — Ask the agent to compare the recorded source revision with the latest version, preserve customizations and preview conflicting changes.

## Copy · Choose your level

Use **Quick** for a single request, append **Professional** for a more detailed task, or pick **Agent instruction** for a recurring project rule.

**What should the agent decide?** Ask about consequential scope choices, handle routine professional work automatically and offer optional improvements without implementing them. [Login and meeting examples](examples/missing-requirements.md).

**Keep project Skills current** — Read and use the matching Skill before development. [Record each confirmed requirement](prompts/workflow-to-skill.md) when first agreed, revise it when decisions change and review reusable practices before every delivery. For authorized development, create or reuse `.agents/skills/` at the project root and use `.agents/skills/<skill-name>/SKILL.md` by default. Read-only tasks create nothing.

Keep global rules in `AGENTS.md`, decisions and contracts in `docs/`, and regression tests in `tests/` or their local equivalents. Link them from Skills. After code or API changes, verify behavior, update affected steps and remove stale guidance.

```sh
python3 tools/build.py --level agent missing-requirements professional-completion proactive-suggestions workflow-to-skill
```

## Try one

> The export button does nothing. Trace a click from the real UI to the downloaded file. Check routing, permissions and the final file contents. Show where the first failure occurs. Keep existing permissions intact.

Start with [No dead paths](prompts/dead-paths.md) for a feature nobody can reach. Use [No dead code](prompts/dead-code.md) to find code nobody calls. See the [worked example](examples/export.md) for the difference.

## Build a prompt

Copy a block from the library and prepend your task, constraints and expected outcome. Or run this locally with Python 3.9+ from the repository root.

```sh
python3 tools/build.py root-cause dead-paths end-to-end
python3 tools/build.py --level pro root-cause dead-paths end-to-end
python3 tools/build.py --level agent root-cause dead-paths end-to-end
```

The tool joins selected instructions in order. Review the result for conflicting instructions before use. It makes no network requests.

## Library

### Thinking and execution

| Prompt | Check |
|---|---|
| [Discover requirement boundaries](prompts/missing-requirements.md) | Which decision belongs to the user? |
| [Apply professional standards automatically](prompts/professional-completion.md) | What did the agent actually do and verify without prompting? |
| [Suggest valuable extensions](prompts/proactive-suggestions.md) | Can I decline this idea and still get the agreed result? |
| [Maintain project Skills](prompts/workflow-to-skill.md) | Can the next developer follow the latest requirements and catch earlier mistakes? |
| [Understand before acting](prompts/understand.md) | Can someone else tell when the task is done? |
| [First principles](prompts/first-principles.md) | Which constraint rules out the cheapest option? |
| [Independent judgment](prompts/independent.md) | Would the recommendation survive a change in my stated preference? |
| [Root cause analysis](prompts/root-cause.md) | Does reversing the change bring the symptom back in isolation? |
| [Complete the task](prompts/finish.md) | Does every requested item have a result or a specific blocker? |
| [No false completion](prompts/honest-status.md) | Which claim could a reviewer independently verify today? |
| [Evidence-based answers](prompts/evidence.md) | Does the cited material actually support the claim? |
| [Challenge your solution](prompts/challenge.md) | What observation would disprove the solution? |
| [Preserve context](prompts/context.md) | Could a new collaborator resume without repeating finished work? |
| [Minimum complexity](prompts/simplify.md) | What can be removed while all acceptance checks still pass? |

### Software engineering

| Prompt | Check |
|---|---|
| [No dead code](prompts/dead-code.md) | Which production caller reaches each retained symbol? |
| [No dead paths](prompts/dead-paths.md) | Does the real entry point trigger the intended implementation? |
| [Architecture first](prompts/architecture.md) | Can two components now disagree about the same state? |
| [Reuse before building](prompts/reuse.md) | Which specific requirement cannot be met by reuse? |
| [Production readiness](prompts/production.md) | What happens if a request succeeds but the response is lost? |
| [End-to-end verification](prompts/end-to-end.md) | Can a reviewer repeat the exact user journey? |
| [Performance engineering](prompts/performance.md) | Does the user see the result sooner under comparable conditions? |
| [Independent code review](prompts/review.md) | Can each defect be reproduced from the report? |
| [Requirement coverage](prompts/coverage.md) | Does every original constraint have a check? |
| [Continuous execution](prompts/continue.md) | Is there useful work left within the agreed scope? |

### Engineering lifecycle and cleanup

For daily work use [Engineering lifecycle](prompts/engineering-lifecycle.md) to check production wiring, cleanup and retesting. Request a separate [read-only audit](prompts/technical-debt-audit.md) for repository-wide findings.

```sh
python3 tools/build.py --level pro engineering-lifecycle
python3 tools/build.py --level pro technical-debt-audit duplicate-audit
```

| Prompt | Check |
|---|---|
| [Production integration](prompts/production-integration.md) | Which implementation handles a normal request? |
| [Development cleanup](prompts/development-cleanup.md) | Which temporary artifacts could ship? |
| [Legacy code retirement](prompts/legacy-retirement.md) | Can supported clients and rollback builds still read existing data? |
| [Mock isolation](prompts/mock-isolation.md) | Can a release return fixture data as a real result? |
| [Dependency cleanup](prompts/dependency-cleanup.md) | Does a fresh install build all affected variants? |
| [Duplicate implementation audit](prompts/duplicate-audit.md) | Which apparent duplicates enforce different guarantees? |
| [Technical debt audit](prompts/technical-debt-audit.md) | What evidence supports each removal candidate? |
| [Release readiness](prompts/release-readiness.md) | What evidence identifies the exact artifact reviewed? |
| [Post-cleanup regression](prompts/post-cleanup.md) | Which checks ran on the final cleaned revision? |
| [Engineering lifecycle](prompts/engineering-lifecycle.md) | Does the final build exercise the new path after cleanup? |

## Evidence and license

These are original templates. Their impact has **not been benchmarked**. To compare prompts, keep the model, tools, task and starting state fixed. Publish the baseline, repetitions, failures and evaluation criteria. Remove secrets and private data.

[MIT License](LICENSE) · Contributions welcome in English or Chinese.
