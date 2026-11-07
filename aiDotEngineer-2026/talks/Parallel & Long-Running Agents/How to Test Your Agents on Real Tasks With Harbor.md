---
title: "How to Test Your Agents on Real Tasks With Harbor"
speaker: [Xander Song]
company: Arize AI
date: 2026-10-26
url: https://www.youtube.com/watch?v=kRJjSOYqW0I
batch: "Parallel & Long-Running Agents"
format: talk + discussion + Phoenix demo (~56 min)
tags: [harbor, agent-evals, verifiers, oracles, sandboxes, daytona, pass-at-k, atif, openinference, phoenix, mcp, skills-testing]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Parallel & Long-Running Agents]]

# How to Test Your Agents on Real Tasks With Harbor — Xander Song (Arize AI)

Coverage (audit 2026-11-07): all 1,489 caption segments, 0:01–55:52 (talk with Q&A throughout, Phoenix demo, closing Q&A), read end to end from the saved JSON.

## TL;DR
- Theme: "shipping based on evidence rather than vibes".
- **Harbor** (open source; speaker is a power user, not a maintainer): a task = `instruction.md` + Dockerfile environment with real data + `tests/` verifiers (+ optional oracle solution). Each trial is a fresh container; verifiers check **side effects** and write a reward to `reward.txt`.
- Hold tasks and verifiers constant, change the agent (harness, skills, prompts, tools), rerun, compare. Trials × agents × tasks are independent, so they scale on sandbox providers; aggregate to pass@k.
- **Oracles** debug data, environment and verifiers before spending tokens on agents.
- Arize case: a one-line prompt change steering aggregate questions to a new read-only SQL MCP tool. Reward stayed the same; GraphQL calls, tool calls and turns went down.

## The problem
Agent changes are hard to verify: agents are stochastic, and tests coupled to the implementation broke "even though the true functionality of the agent was still intact" when a tool changed ([13:40](https://youtu.be/kRJjSOYqW0I?t=820)). Arize must support three agent surfaces on Phoenix: a coding agent with CLI, a coding agent with MCP, and its own server-side agent Pixie.

## Solution architecture
```mermaid
flowchart LR
  H[Harbor CLI on host<br/>laptop or GitHub Actions] --> J[Job = dataset x agents x k trials]
  J --> C1[Fresh Docker / Daytona sandbox<br/>seeded data: SQLite, git repo...]
  C1 --> A[Agent under test or Oracle script<br/>reads instruction.md]
  A -->|side effects| C1
  C1 --> V[Verifiers mounted after the run<br/>scripts, SQL, REST, LLM-judge]
  V --> R[reward.txt 0/1]
  A -.-> T[ATIF trajectory JSON]
  T --> OI[OpenInference / OpenTelemetry]
  R & OI --> P[Phoenix: versioned datasets,<br/>experiments, job diffs, trace views]
  R --> K[pass@k, aggregates]
```
- Verifiers are mounted "after the agent finishes. And that's to prevent the agent from cheating" ([10:00](https://youtu.be/kRJjSOYqW0I?t=600)).
- Contract: "did I put my scripts in the right place" (start-task, verifier and oracle scripts in the image) ([27:15](https://youtu.be/kRJjSOYqW0I?t=1635)). No linter for it; Harbor's skills help set it up.
- Example task: fix a failing up-migration; the verifier runs the migration, expects exit code zero, checks columns and indexes ([8:24](https://youtu.be/kRJjSOYqW0I?t=504)).
- Arize setup: whole single-node Phoenix server + SQLite with realistic data + test client in one Docker image; tasks like "find some hallucinated LLM calls from the last week of my traces and add them to a data set"; verifiers hit REST or query SQLite ([24:06](https://youtu.be/kRJjSOYqW0I?t=1446)).
- Dataset generation: Claude brainstormed aggregate and non-aggregate user queries across app domains and wrote oracle solutions; the human spot-checked ([36:39](https://youtu.be/kRJjSOYqW0I?t=2199)).

## Additional source detail (audit)
- **Oracles build confidence in verifiers** ([9:10](https://youtu.be/kRJjSOYqW0I?t=550)–[9:50](https://youtu.be/kRJjSOYqW0I?t=590)): passing verifiers against an oracle lets you "vibe a little harder" without reviewing verifiers line by line. In the SQL case, some verifiers were LLM-as-judge and others were SQL or REST checks ([36:39](https://youtu.be/kRJjSOYqW0I?t=2199)–[37:40](https://youtu.be/kRJjSOYqW0I?t=2260)).
- **Optimization vs correctness** ([39:38](https://youtu.be/kRJjSOYqW0I?t=2378)–[43:00](https://youtu.be/kRJjSOYqW0I?t=2580)): reward stayed high because nothing was broken; the goal was fewer tool calls. You name the reward and write its script. Peeking at the trajectory (did it use SQL?) is "cheating" but acceptable for optimization goals. Their regression tests stay pure (right answer only).
- **Phoenix job-diff demo** ([43:56](https://youtu.be/kRJjSOYqW0I?t=2636)–[48:20](https://youtu.be/kRJjSOYqW0I?t=2900)): two jobs, Opus 5 before and after the prompt change. In aggregate, GraphQL calls went down, SQL calls up, tool counts and turns down, reward unchanged. Per task, e.g. "What are the three most expensive models by total cost?", with oracle-derived expected answers. One task unexpectedly showed SQL calls going down. A filter (second experiment with a lower tool-call count) uses an in-browser local model to write a query DSL, which "messed that up", so he typed the expression himself. The trace view shows the Pixie bash emulator calling GraphQL underneath, replaced by a direct SQL query after the change. He also asks the agent itself to analyse experiments, which is how they bootstrap data.
- **Skill-firing tests** ([49:00](https://youtu.be/kRJjSOYqW0I?t=2940)–[51:10](https://youtu.be/kRJjSOYqW0I?t=3070)): another skill's front matter "treads on your feet" so yours stops firing. Either rely on end-to-end outcomes, or write single-turn "did the right skill fire" tests. Those are easy to write, more coupled, and flaky if skill names change.
- **Evaluated unit** ([52:15](https://youtu.be/kRJjSOYqW0I?t=3135)–[54:15](https://youtu.be/kRJjSOYqW0I?t=3255)): Claude Code plus Arize's MCP server, skills, CLI and APIs together, since they don't tweak Claude Code itself.
- **Data handling** ([55:16](https://youtu.be/kRJjSOYqW0I?t=3316)–[55:52](https://youtu.be/kRJjSOYqW0I?t=3352)): a reused realistic SQLite collection, trimmed by Claude per task and pushed to cloud storage. A one-off process for now.
- Phoenix also exposes skills, CLIs and an MCP server so Claude, Codex and Cursor can reach the data ([19:40](https://youtu.be/kRJjSOYqW0I?t=1180)).

## Numbers
| Claim | Value | Source |
|---|---|---|
| Sandbox concurrency | Daytona "runs quite fast with like 200 concurrent workers" | [15:16](https://youtu.be/kRJjSOYqW0I?t=916) |
| Example trial count | "three trials for k equals 1 2 3" (pass@3) | [14:44](https://youtu.be/kRJjSOYqW0I?t=884) |
| Reward format | binary, "zero or one or pass fail" | [2:04](https://youtu.be/kRJjSOYqW0I?t=124) |
| Prompt-change effect | tool calls and turns down, SQL use up, reward unchanged; called "modest drops" on a small dataset | [38:24](https://youtu.be/kRJjSOYqW0I?t=2304), [44:52](https://youtu.be/kRJjSOYqW0I?t=2692) |
No absolute values for the drops are read out in the transcript.

## What failed / tried first
- Tests coupled to implementation (tool changes broke them).
- Agents paginating REST/GraphQL to answer aggregate questions; even after adding the SQL tool the agent sometimes picked the wrong tool until the prompt said to prefer SQL for counts and group-bys ([35:05](https://youtu.be/kRJjSOYqW0I?t=2105)).
- In-browser local model for natural-language filtering in the demo "messed that up".

## Lessons
- Verifiers should treat the agent as a black box, like integration tests, so you can "refactor under green".
- Peeking into trajectories (e.g. did it use SQL, did the skill fire) is fine for optimization goals but couples tests and hurts maintainability.
- Validate verifiers against an oracle before running agents.
- The unit under test can be a hybrid: Claude Code + your MCP server + skills + CLI, evaluated together.
- Distributed systems are harder to containerize; find a stable interface and avoid sliding back into mocks.
- "getting the data is the hard part"; realistic data finds realistic issues ([55:18](https://youtu.be/kRJjSOYqW0I?t=3318)).

## Quotes
- "The theme of today's talk is shipping based on evidence rather than vibes." ([0:32](https://youtu.be/kRJjSOYqW0I?t=32))
- "oracles basically let you work out all the the the kinks in your pipeline before you ever throw an agent into the mix" ([7:22](https://youtu.be/kRJjSOYqW0I?t=442))
- "the verifiers are agnostic of the implementation of your agent" ([10:31](https://youtu.be/kRJjSOYqW0I?t=631))

## Tools, models, companies
Harbor, ATIF (agent trajectory interchange format), Arize Phoenix, OpenInference (spec donated to CNCF / the OTel working group, per the speaker), OpenTelemetry/OTLP, SQLite, Postgres, REST, GraphQL, MCP, Pixie, Daytona, Modal, E2B, Docker, GitHub Actions, Claude Code ("opus 5"), Codex ("gbt5"), Cursor.

## Q&A highlights
- What goes in the environment? "it's just a Docker container. So, you just pop whatever you want in there" ([12:37](https://youtu.be/kRJjSOYqW0I?t=757)).
- Distributed systems: probably harder; carve the agent behind a stable interface; Harbor can run multiple images ([29:21](https://youtu.be/kRJjSOYqW0I?t=1761)).
- Data scale: they use curated subsets; use full data if testing behaviour on a full database.
- Why Phoenix vs. Harbor alone: dataset versioning, experiments, job-to-job task-level diffs, trace inspection. Harbor also has its own UI and a hosted service.
- Regression tests: early days; organized around skills, happy paths across models and providers.
- Production traces flow via OTLP; in Harbor runs the database is seeded instead.

## Layered context for Mahdi
- **Reliable AI:** task + environment + side-effect verifier + oracle is the cleanest evidence-not-vibes loop for agents; core material for [[Evaluating Shipped Agents]] and [[Agent Observability]].
- **Software factory:** put Harbor-style jobs in CI as the factory's acceptance gate for any harness, skill or prompt change.
- **Personal brand:** demo a Harbor suite for your own skills (e.g. the knowledge-gathering pipeline) and publish the before/after.
- **Founder:** health-app agents can be tested on seeded, de-identified data with verifiers on outputs; no real patient data in sandboxes.

## Key concepts
[[Harbor]] · [[Side-effect verifiers]] · [[Oracle solutions]] · [[pass@k]] · [[ATIF]] · [[OpenInference]] · [[Refactor under green]]

## Open questions
- Exact before/after numbers for the SQL prompt change? (not read out)
- How to version the seeded data with tasks at team scale? (partly answered: Phoenix dataset versioning)

## References
- Talk: https://www.youtube.com/watch?v=kRJjSOYqW0I
