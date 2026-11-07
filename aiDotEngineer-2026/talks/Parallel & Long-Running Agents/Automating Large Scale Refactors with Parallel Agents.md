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

Coverage (audit 2026-11-07): all 1,497 caption segments, 0:00–76:20, read end to end from the saved JSON (0:00–36:49 in this pass, 36:49–76:20 in the earlier pass). The captions from about 71:33 to the end are fragmentary; see the source-gap note below.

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
- Fixer: "by far the most powerful fixer that we have uses the open agent SDK" in its own environment; "every fixer produces a nice tidy for request ready for human approval" ([25:44](https://youtu.be/rcsliSIy_YU?t=1544)).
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

## Additional source detail, talk and demo (audit, 0:00–36:49)
- **Speaker** ([1:00](https://youtu.be/rcsliSIy_YU?t=60)–[2:30](https://youtu.be/rcsliSIy_YU?t=150)): Robert Brennan is co-founder and CEO of OpenHands, with over a decade each in open-source dev tools and NLP. OpenHands began as OpenDevin the day after Devin's demo, so that the future of the job "shouldn't happen in a black box". Today "pretty much every line of code that I write goes through an agent".
- **Adoption feel** ([8:00](https://youtu.be/rcsliSIy_YU?t=480)–[8:40](https://youtu.be/rcsliSIy_YU?t=520)): handing work to a fleet of agents feels like the jump from IC to manager.
- **More client examples** ([10:06](https://youtu.be/rcsliSIy_YU?t=606)–[11:40](https://youtu.be/rcsliSIy_YU?t=700)): automating docs and release notes. One client uses the SDK to scan Datadog logs ("data.logs" in the captions) and, on each new error pattern, add error handling in the codebase. Another migrates Spark 2 jobs to Spark 3. OpenHands moved its own front end from Redux to Zustand.
- **Refactor SDK demo detail** ([19:38](https://youtu.be/rcsliSIy_YU?t=1178)–[26:40](https://youtu.be/rcsliSIy_YU?t=1600), presented by Calvin): directory-based batches are colour-coded on the file graph. A batch with no dependencies turned out to hold one probably-empty file, and a human can move it or add a note. Complexity measures flag batches that need care. LLM verifier reports list code-smell findings file by file and turn a batch green or red. While a fixer runs, which is sped up in the video, you keep verifying in dependency order until a batch is blocked by an unfinished dependency. The fixer's PR touched "a couple hundred lines", mostly extracting a nested block into its own function, and included reviewer notes. A fixed batch must be re-verified. They have also used the tool for typing and test improvements.
- **Context sharing, in full** ([31:40](https://youtu.be/rcsliSIy_YU?t=1900)–[34:20](https://youtu.be/rcsliSIy_YU?t=2060)): the motivation is that 10 agents hitting the same problem should share the fix (e.g. "use library 1.2.3 instead of 1.2.2"). Humans can paste messages or edit `AGENTS.md` or a microagent. Agent-edited files work best when agents submit PRs to them with human review. Messaging can be broadcast or point-to-point.
- **Workshop framing** ([34:41](https://youtu.be/rcsliSIy_YU?t=2081)–[36:40](https://youtu.be/rcsliSIy_YU?t=2200)): copy-pasteable prompts are on the slides, around slide 29. Parallel per-CVE agents mean you merge PRs as they're ready, and one unsolvable CVE doesn't block the rest.

## Hands-on walkthrough (workshop, [36:49](https://youtu.be/rcsliSIy_YU?t=2209)–[70:24](https://youtu.be/rcsliSIy_YU?t=4224))
Added in the 2026-11-07 audit; the earlier note summarised this stretch as setup only.
- **Plan in pseudo-code** ([36:49](https://youtu.be/rcsliSIy_YU?t=2209)): create an LLM, pass it to an agent with tools (terminal, file editor, task tracker for planning), give it a workspace and run. A first scanner agent finds the vulnerabilities, then the script iterates over them and sends a new agent per CVE.
- **Prerequisites** ([37:19](https://youtu.be/rcsliSIy_YU?t=2239)–[42:42](https://youtu.be/rcsliSIy_YU?t=2562)): a new GitHub repo, a GitHub token (he prefers a classic personal access token with just the `repo` scope, so agents can open PRs) and an LLM key. Signing up at app.all-hands.dev gives a "$10 free credit" for LLM use; existing users could ask for a bump.
- **Agent server** ([37:51](https://youtu.be/rcsliSIy_YU?t=2271)–[38:23](https://youtu.be/rcsliSIy_YU?t=2303)): a Docker container houses all agent work, which runs agents "securely and more scalably" than on a laptop. For thousands of CVEs you would run it on a Kubernetes cluster; the workshop uses one container.
- **Repo context** ([46:42](https://youtu.be/rcsliSIy_YU?t=2802)–[47:13](https://youtu.be/rcsliSIy_YU?t=2833)): add an `AGENTS.md`, or for OpenHands a microagent (`.openhands/microagents/repo.md` by convention) describing the repo and linking the SDK docs and SDK repo. Optional, but it makes the build easier.
- **Prompt 1, hello world** ([45:39](https://youtu.be/rcsliSIy_YU?t=2739)–[54:37](https://youtu.be/rcsliSIy_YU?t=3277)): point the agent at the SDK docs and check the LLM key works with a single completion. Keep keys in environment variables so they are not committed. The first attempt failed because the agent got the API docs slightly wrong; pasting the error back fixed it.
- **CLI vs web UI** ([51:52](https://youtu.be/rcsliSIy_YU?t=3112)): he normally prefers the OpenHands web UI and pulls locally, and used the CLI only to show the script running. An attendee's run on the web app had already opened a PR. Interrupt the CLI with Ctrl-P (pause), then type corrections or "continue" ([56:43](https://youtu.be/rcsliSIy_YU?t=3403)).
- **Prompt 2, scanner agent** ([55:10](https://youtu.be/rcsliSIy_YU?t=3310)–[61:57](https://youtu.be/rcsliSIy_YU?t=3717)): the SDK agent takes a GitHub repo, connects to the remote workspace at `localhost:8000` (the Docker agent server), clones the repo into the container and scans it. Trivy was not installed at first; the agent then ran a Trivy scan. Generated code: LLM → agent with terminal and file-editor tools → remote workspace → a **conversation** ("one chunk of context" the agent manages) → send the task.
- **Prompt 3, getting results out** ([61:57](https://youtu.be/rcsliSIy_YU?t=3717)–[66:06](https://youtu.be/rcsliSIy_YU?t=3966)): the agent saves vulnerabilities to a JSON file, and the script uses the workspace's execute-command and file helpers to read `vulnerabilities.json` back out of the container and iterate over it.
- Install friction: attendees hit `uv tool install` entry-point errors and a deprecated `-ai` package; the suggested workarounds were a newer uv, the release binary, Docker, or `uv run`.

**Real source gap:** from about [71:33](https://youtu.be/rcsliSIy_YU?t=4293) to the end (76:20) the captions are fragmentary ("Focus. Enough of us.", "SC", "Heat."). The remaining CVE-fixing prompts and any closing remarks can't be recovered from this transcript.

## Q&A (workshop)
- Observation events: each step is an action (tool call) and an observation (its output); the conversation is the whole trajectory ([68:16](https://youtu.be/rcsliSIy_YU?t=4096)).
- Why paste prompts one by one: to show the build process; a cleaner multi-file demo repo exists ([70:24](https://youtu.be/rcsliSIy_YU?t=4224)).
- Interrupting the CLI: pause, then type corrections or "continue".
The setup troubleshooting is summarised in the hands-on walkthrough above.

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
