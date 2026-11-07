---
title: "Automating Large Scale Refactors with Parallel Agents"
speaker: [Robert Brennan, Calvin (demo)]
company: OpenHands
date: 2026-01-08
url: https://www.youtube.com/watch?v=rcsliSIy_YU
batch: "Parallel & Long-Running Agents"
format: workshop (~76 min; talk plus recorded demo, then hands-on CVE exercise)
tags: [agent-orchestration, parallel-agents, refactoring, tech-debt, cve-remediation, openhands-sdk, task-decomposition, verifier-fixer, context-sharing]
transcript: transcribeyoutube.com API (timestamped)
---
Up: [[Parallel & Long-Running Agents]]

# Automating Large Scale Refactors with Parallel Agents — Robert Brennan (OpenHands)

## TL;DR
- Evolution: context-unaware snippets → context-aware autocomplete (Copilot) → autonomous agents (Devin / OpenDevin, early 2024) → **orchestration** of parallel agents, used today by roughly the "top like 1%" of early adopters.
- Orchestration fits big, repeatable, automatable toil: CVE remediation, migrations (Spark 2→3, Redux→Zustand), monolith splits, type annotations, dead code.
- Why one agent fails: context limits, "laziness" ("I migrated three of your 100 services"), missing domain knowledge, compounding errors, no clear definition of done.
- Recipe: decompose into one-shot, PR-sized, parallel, quickly verifiable tasks with clear dependencies; work on an integration branch with scaffolding; aim for about **90% automation**, not 100%.
- Demo: OpenHands Refactor SDK batches a repo by dependency graph, runs an LLM **verifier** per batch, then an agent **fixer** that opens a tidy PR for review.

## The problem
Large refactors are "too big for like you know a single just one shot" ([0:30](https://youtu.be/rcsliSIy_YU?t=30)). Technical limits plus human ones: "we do have this intuition for the problem we can't convey" ([12:23](https://youtu.be/rcsliSIy_YU?t=743)), difficulty decomposing work for agents, need for intermediate review, and no true definition of done.

## Solution architecture
```mermaid
flowchart TD
  H[Human + agent decompose task] --> BR[Integration branch<br/>+ repo micro-agent context + scaffolding]
  BR --> G[Dependency graph of files -> batches<br/>by directory]
  G --> V{Verifier per batch<br/>programmatic or LLM rules}
  V -- green --> N[Unblock dependents]
  V -- red --> F[Fixer: OpenHands agent in clean sandbox<br/>tests, docs, tools]
  F --> PR[Focused PR for human review]
  PR --> V
  N --> V
  BR --> M[All green -> remove scaffolding -> merge to main]
```
- Batches: graph algorithms give guarantees, but "we can simply use the existing directory structure" so related files share a batch ([19:38](https://youtu.be/rcsliSIy_YU?t=1178)). A batch-level graph shows dependencies; batches are processed leaf-first, in dependency order.
- Verifier: a command (tests, linter, type checker) or a language model checking code-smell rules ([21:54](https://youtu.be/rcsliSIy_YU?t=1314)). Goal: turn every node green.
- Fixer: "by far the most powerful fixer that we have uses the open agent SDK" in its own environment; "every fixer produces a nice tidy for request ready for human approval" ([24:28](https://youtu.be/rcsliSIy_YU?t=1468)).
- Decomposition strategies ([29:06](https://youtu.be/rcsliSIy_YU?t=1746)): piece by piece (files, dirs); dependency tree (leaf utilities first, up to the entry point); **scaffolding** to live in both worlds (Redux and Zustand side by side, then rip it out).
- Context sharing ([31:40](https://youtu.be/rcsliSIy_YU?t=1900)): share everything (bad, fills context); human pastes info (doesn't scale); shared `AGENTS.md` agents can edit (needs human review; agents push unimportant things); agent-to-agent messaging (most non-deterministic; two agents looped "wishing each other zen perfection").
- Workshop: one scanner agent picks the tool (Trivy for Docker, `npm audit` for package.json), writes `vulnerabilities.json`; then one agent per CVE updates the dependency, fixes API breaks and opens a PR, in a Docker agent server (Kubernetes for thousands) ([35:16](https://youtu.be/rcsliSIy_YU?t=2116)). SDK shape: LLM → Agent with terminal, file editor and task tracker tools → remote workspace → conversation of action/observation events.

## Numbers
| Claim | Value | Source |
|---|---|---|
| Client CVE remediation speed-up | "30x improvement on time resolutions" | [9:15](https://youtu.be/rcsliSIy_YU?t=555) |
| That client's scale | "tens of thousands of developers, thousands of thousands of repositories" | [9:15](https://youtu.be/rcsliSIy_YU?t=555) |
| Target automation level | "something like 90% automation" | [16:02](https://youtu.be/rcsliSIy_YU?t=962) |
| Starting concurrency | "about three to five concurrent agents" | [17:04](https://youtu.be/rcsliSIy_YU?t=1024) |
| At-scale concurrency | "hundreds even thousands of agents" | [17:35](https://youtu.be/rcsliSIy_YU?t=1055) |
| Demo repo size | "about 380 files uh spanning 60,000 lines of code" | [19:08](https://youtu.be/rcsliSIy_YU?t=1148) |
| Typical productivity lift vs. select tasks | "20% lift" in general; not "3,000%" for all work | [13:58](https://youtu.be/rcsliSIy_YU?t=838) |
| Partial success still valuable | "maybe we get to 90% or 95% solved" | [36:18](https://youtu.be/rcsliSIy_YU?t=2178) |
| Workshop credit | "$10 free credit" | [37:51](https://youtu.be/rcsliSIy_YU?t=2271) |
The 30x figure is a client claim; no baseline is given.

## What failed / tried first
- One-shotting huge migrations (laziness, compounding errors).
- Sharing all context across agents ("basically the same thing as just having a single agent").
- Free-form agent-to-agent chat (non-determinism, loops).
- Local agents with no sandbox: risk of `rm -rf /` and constant approval prompts ([6:38](https://youtu.be/rcsliSIy_YU?t=398)).

## Lessons
- Decompose work the way you would for an engineering team: separable, parallel, ordered, verifiable by CI status.
- Each sub-task should fit one commit or PR so you can "rubber stamp it".
- Use an integration branch plus temporary scaffolding to validate incrementally.
- Review intermediate outputs, not just the final merge.
- Run agents in cloud sandboxes for safety and parallelism.
- Most developers will stay with one local agent; orchestration is for select high-volume tasks.

## Quotes
- "even if you froze large language models today and they didn't get any better, you would still see the job of software engineering changing very drastically over the next two to three years" ([2:32](https://youtu.be/rcsliSIy_YU?t=152))
- "the goal is not to automate this process 100%. It's something like 90% automation" ([16:02](https://youtu.be/rcsliSIy_YU?t=962))
- "Just because the refactor is automated doesn't mean it needs to be viewed." (heard as "viewed", likely "reviewed") ([25:30](https://youtu.be/rcsliSIy_YU?t=1530))

## Tools and companies
OpenHands (MIT-licensed; agent SDK, Refactor SDK, CLI, app.all-hands.dev), Devin, GitHub Copilot, Claude Code, Cursor, Trivy, npm audit, Docker, Kubernetes, LiteLLM, uv, Spark, Redux, Zustand, Java.

## Q&A (workshop)
- Observation events: each step is an action (tool call) and an observation (its output); the conversation is the whole trajectory ([68:16](https://youtu.be/rcsliSIy_YU?t=4096)).
- Why paste prompts one by one: to show the build process; a cleaner multi-file demo repo exists ([70:24](https://youtu.be/rcsliSIy_YU?t=4224)).
- Interrupting the CLI: pause, then type corrections or "continue".
The rest of the recording is setup troubleshooting with little content.

## Layered context for Mahdi
- **Reliable AI:** the verifier → fixer → PR → re-verify loop, with a graph that must turn fully green, is a concrete definition of done for agents.
- **Software factory:** this is a working software factory for maintenance work; compare [[Software Factories]] and [[Pull Requests & Decision Records]].
- **Personal brand:** 90% automation is still an order-of-magnitude lift and the four context-sharing levels are strong teaching material.
- **Founder:** for a small team, schedule CVE-remediation agents early; it's cheap safety with PRs a human merges.

## Key concepts
[[Agent orchestration]] · [[Task decomposition]] · [[Verifier and fixer]] · [[Migration scaffolding]] · [[Context sharing between agents]] · [[CVE remediation]]

## Open questions
- Cost per batch or per CVE fix? (not stated)
- How are verifier false positives handled? (not covered)

## References
- Talk: https://www.youtube.com/watch?v=rcsliSIy_YU
