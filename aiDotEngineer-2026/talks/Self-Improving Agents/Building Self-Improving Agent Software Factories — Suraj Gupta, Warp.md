---
title: "Building Self-Improving Agent Software Factories"
speaker: ["Suraj Gupta"]
company: Warp
date: 2026-09-27
url: https://www.youtube.com/watch?v=TN3mj92oZ8I
batch: "Self-Improving Agents"
format: talk with live demos (~12.5 min, no Q&A)
tags: [software-factories, self-improvement, skills, outer-loop-agent, persistent-memory, model-routing, warp, oz, vendor-talk]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Self-Improving Agents]]

# Building Self-Improving Agent Software Factories — Suraj Gupta (Warp)

**Identity:** captioned as "my name is Siraj Gupta. I lead Harness development at Warp" ([0:12](https://youtu.be/TN3mj92oZ8I?t=12)). The metadata spells it Suraj.

**Caption problems:**
- "Oz" is Warp's cloud agent platform.
- "plot code, Kodak" means Claude Code and Codex.
- "GLM fire" may be GLM-5, which is unverified.
- "Quen" ([10:34](https://youtu.be/TN3mj92oZ8I?t=634)) means Qwen.
- "century" means Sentry.
- "tracked through get" means git.

**Unverified claims:** "about a million" active users ([0:22](https://youtu.be/TN3mj92oZ8I?t=22)) is his claim.

**Coverage:** all 378 available caption segments were read. The captions start at 0:12. There are no caption segments from 12:34 to 12:49 at the very end, where the captions end with "[music]"; that stretch wasn't checked against the audio. The demo screens are on slides only.

## TL;DR
- **Framing:** Warp moved from an agentic terminal to a cloud agent platform for software factories. The new question is how the factory itself self-improves. He covers three levers:
- **1. Skills,** which give agents "procedural memory" ([2:07](https://youtu.be/TN3mj92oZ8I?t=127)). Skills "get stale over time" ([2:28](https://youtu.be/TN3mj92oZ8I?t=148)).
  - Fix: an "outer loop agent" ([2:47](https://youtu.be/TN3mj92oZ8I?t=167), [3:02](https://youtu.be/TN3mj92oZ8I?t=182)) watches the inner-loop agent's runs and updates its skill.
  - Example: Warp's triage agent on its "open-sourced" client repo ([3:22](https://youtu.be/TN3mj92oZ8I?t=202)), run by a workflow on each new GitHub issue.
  - The outer loop agent ([4:14](https://youtu.be/TN3mj92oZ8I?t=254)) collects "thumbs up" or down ([4:28](https://youtu.be/TN3mj92oZ8I?t=268)), user comments and Warp employee comments, synthesizes them and opens a "pull request" ([5:04](https://youtu.be/TN3mj92oZ8I?t=304)) to update the skill. Git history gives observability, and a human reviews the change to prevent regressions.
- **2. Persistent memory:** without it, a Sentry agent re-gathers context and has "wasted a lot of tokens" ([6:10](https://youtu.be/TN3mj92oZ8I?t=370)).
  - Memory is "a fact store" scoped to an agent ([6:18](https://youtu.be/TN3mj92oZ8I?t=378)), extracted by an outer loop.
  - In Oz you can "version this memory" ([7:04](https://youtu.be/TN3mj92oZ8I?t=424)), edit or delete it, and see which run each memory came from. That part of the demo was blocked by an "IP address" gate on staging ([7:22](https://youtu.be/TN3mj92oZ8I?t=442)–[7:25](https://youtu.be/TN3mj92oZ8I?t=445)).
  - A later run reported using "five memories" ([8:07](https://youtu.be/TN3mj92oZ8I?t=487)). Memory works "across all harnesses" ([8:23](https://youtu.be/TN3mj92oZ8I?t=503)).
- **3. Model routing:** running Opus on triage or simple CI fixes is "prohibitively" expensive ([8:57](https://youtu.be/TN3mj92oZ8I?t=537)).
  - Warp's "auto models" ([9:25](https://youtu.be/TN3mj92oZ8I?t=565)) are chosen for "Pareto" efficiency ([9:31](https://youtu.be/TN3mj92oZ8I?t=571)).
  - Custom routers take "a set of rules" ([10:15](https://youtu.be/TN3mj92oZ8I?t=615)), e.g. migrations to GLM, docs to "Quen" ([10:34](https://youtu.be/TN3mj92oZ8I?t=634)). That's still "more of an art than a science" ([10:49](https://youtu.be/TN3mj92oZ8I?t=649)).
  - Next: customer-defined evals instead of a "generic benchmark" ([11:13](https://youtu.be/TN3mj92oZ8I?t=673)). Internally, an "eval sidecar" ([11:51](https://youtu.be/TN3mj92oZ8I?t=711)) uses "best-at-k" ([11:56](https://youtu.be/TN3mj92oZ8I?t=716)) across models in Oz. Finding: "UI tasks are really well done" with GLM ([12:06](https://youtu.be/TN3mj92oZ8I?t=726)).

## Architecture
```mermaid
flowchart LR
  ISSUE[GitHub issue] --> INNER[Inner loop triage agent with skill]
  INNER --> FB[Feedback, thumbs, comments]
  FB --> OUTER[Outer loop agent]
  OUTER -->|PR to update skill| REV[Human review in git]
  REV --> INNER
  OUTER --> MEM[Versioned memory store]
  MEM --> INNER
  SIDE[Eval sidecar best at k] --> ROUTE[Model routing rules]
  ROUTE --> INNER
```

## Evidence
- Internal demos only; there are no quantitative results.

## Lessons
- Run skill updates as PRs with human review so self-improvement is auditable.
- Make memories traceable to their source runs.

## Quotes
- "more of an art than a science" ([10:49](https://youtu.be/TN3mj92oZ8I?t=649))

## Q&A
None.

## Our analysis: layered context for Mahdi
- **Software factories:** this is the clearest concrete recipe in the batch: an outer-loop agent plus git-reviewed skill PRs.
- **Librarian lens:** a versioned, provenance-tracked memory is a catalogue with provenance records.

## Key concepts
[[Software factories]] · [[Self-improving agents]] · [[Agent skills]] · [[Outer loop agent]] · [[Persistent memory]] · [[Model routing]] · [[Best at k]]

## Open questions
- How often do outer-loop skill PRs get rejected?

## References
- Talk: https://www.youtube.com/watch?v=TN3mj92oZ8I
