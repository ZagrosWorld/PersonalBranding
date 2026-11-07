---
title: "From Signal to PR: Anatomy of a Self-Improving Agent"
speaker: ["Jason Lopatecki"]
company: Arize
date: 2026-07-24
url: https://www.youtube.com/watch?v=9HbzAWnKbo4
batch: "Self-Improving Agents"
format: talk with product walkthrough plus 2 audience questions (~20 min)
tags: [self-improving-agents, observability, traces, skills, sandboxes, online-evals, arize, signal, vendor-talk]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Self-Improving Agents]]

# From Signal to PR: Anatomy of a Self-Improving Agent — Jason Lopatecki (Arize)

**Identity:** self-described as "founder of Arise" ([0:18](https://youtu.be/9HbzAWnKbo4?t=18)) and a builder. The name is from the metadata.

**Caption problems,** flagged and not corrected:
- "Arise" means Arize.
- cloud code / clouded means Claude Code.
- "Tanthropic" means Anthropic.
- "graphana" means Grafana.
- "element as a judge" ([20:01](https://youtu.be/9HbzAWnKbo4?t=1201)) means LLM-as-a-judge.
- "SR" likely means SRE.

**Vendor talk:** the customer names (e.g. "Uber", "bookings", [13:46](https://youtu.be/9HbzAWnKbo4?t=826)) are his own claims.

**Coverage:** all 509 available caption segments (0:01–20:15) were read. The only caption-free stretch of 10 s or more is 0:01–0:12, at the start. The product UI is on screen only.

## TL;DR
- **Background:** Arize's in-product agent is "called Alex" ([0:48](https://youtu.be/9HbzAWnKbo4?t=48)). Its first version "frankly sucked" ([1:01](https://youtu.be/9HbzAWnKbo4?t=61)), about "two years ago" ([1:04](https://youtu.be/9HbzAWnKbo4?t=64)). Signal is their next generation.
- **Thesis:** "observability used to be for" humans ([2:03](https://youtu.be/9HbzAWnKbo4?t=123)). Now coding agents with skills (Pyroscope, Google Cloud, [2:20](https://youtu.be/9HbzAWnKbo4?t=140)) consume telemetry, the "smoke" thrown off your system ([2:31](https://youtu.be/9HbzAWnKbo4?t=151)).
  - The goal is systems that "autonomously fix" themselves ([3:01](https://youtu.be/9HbzAWnKbo4?t=181)).
  - "the bottleneck is actually not the" fix ([3:43](https://youtu.be/9HbzAWnKbo4?t=223)); it's confidence that the fix is right.
- **Inverted loop** ([4:16](https://youtu.be/9HbzAWnKbo4?t=256)): instead of a human finding issues and an agent fixing them, the agent analyses the data first and files issues with evidence. The human wakes up to a cold start that's already done.
- **Loop parts:**
  - Triggers: periodic (e.g. "every five minutes", [6:25](https://youtu.be/9HbzAWnKbo4?t=385)) or event-based (errors).
  - Context gathered by observability skills, plus the repo.
  - Skills pull "little temp" files of traces and logs into the repo ([6:56](https://youtu.be/9HbzAWnKbo4?t=416)). The data and code together let the agent propose a fix.
  - Get it working locally first, then move it to "sandboxes" ([7:38](https://youtu.be/9HbzAWnKbo4?t=458)).
- **Example:** Alex hit a "stream" canceled error ([8:26](https://youtu.be/9HbzAWnKbo4?t=506)) after many "to-do update" calls ([8:35](https://youtu.be/9HbzAWnKbo4?t=515)–[8:50](https://youtu.be/9HbzAWnKbo4?t=530)). Signal filed an issue with a one-to-two-line fix. Larger fixes still need a human.
- **Role shift:** "from responder to reviewer" ([9:30](https://youtu.be/9HbzAWnKbo4?t=570)).
  - Traces and evals stay central. You'll "trace 10 times more" and log 10× more ([9:41](https://youtu.be/9HbzAWnKbo4?t=581)–[9:43](https://youtu.be/9HbzAWnKbo4?t=583)), because agents, unlike humans, can dig through it.
  - Arize will "pre-bank" skills ([10:48](https://youtu.be/9HbzAWnKbo4?t=648)): pick your harness, sandbox and skills, an open rather than black-box SRE agent.
- **Product demo:** a "financial trading" agent ([11:20](https://youtu.be/9HbzAWnKbo4?t=680)), with a caveat that he wouldn't recommend building one.
  - Products: AX (SaaS, where Signal lives, VPC-deployable, [11:56](https://youtu.be/9HbzAWnKbo4?t=716)) and "Phoenix" (open source, [11:48](https://youtu.be/9HbzAWnKbo4?t=708)).
  - Signal runs periodically and creates issues: GitHub issues, evaluators or dataset entries, with trace evidence. Examples: missing guardrails, safety and intent issues.
  - Harness: Claude Code. Sandboxes: Claude managed agents, Arize sandboxes in the customer's "VPC" ([13:41](https://youtu.be/9HbzAWnKbo4?t=821)), or "Daytona" ([14:04](https://youtu.be/9HbzAWnKbo4?t=844)).
  - You can track swarms of agents, download transcripts and "resume" a Claude session locally ([14:43](https://youtu.be/9HbzAWnKbo4?t=883)). Prompts and skills are configurable presets.

## Q&A
1. **Why not just connect Claude Code to your data?** ([16:22](https://youtu.be/9HbzAWnKbo4?t=982)) You should, but it takes well-designed data skills: find the right traces, then write them into the repo as files. Harnesses work magically with files; they have "10meg files" in repos ([17:19](https://youtu.be/9HbzAWnKbo4?t=1039)). The skills must be composable, e.g. "Pyroscope skills" for memory issues with cohort facets ([17:33](https://youtu.be/9HbzAWnKbo4?t=1053)).
2. **Where do evals fit?** Evals are layered on production traces as "online evals" ([18:25](https://youtu.be/9HbzAWnKbo4?t=1105)). They're data on the trace that skills can aggregate.
   - LLM-as-judge evals typically target failures you've seen before, e.g. prompt injection. When a failure recurs, you create an evaluator.
   - LLM-as-judge "can run really at" scale across full datasets ([20:01](https://youtu.be/9HbzAWnKbo4?t=1201)).

## Architecture
```mermaid
flowchart LR
  APP[Production agent] -->|traces, logs, online evals| OBS[Observability AX or Phoenix]
  TRIG[Schedule or error event] --> SB[Sandbox with harness e.g. Claude Code]
  OBS -->|skills pull trace files into repo| SB
  REPO[Code repo] --> SB
  SB --> ISS[Issue with evidence, evaluator, or PR]
  ISS --> HUM[Human reviewer]
```

## Evidence
- A product walkthrough plus one concrete small fix example. There are no metrics on fix acceptance rates.

## Lessons
- Write trace data into the repo as files so coding agents can debug.
- Instrument far more than humans could read, because agents read it.

## Quotes
- "from responder to reviewer" ([9:30](https://youtu.be/9HbzAWnKbo4?t=570))

## Our analysis: layered context for Mahdi
- **Beginner:** let an AI watch your app's logs overnight and leave you a to-do list with evidence.
- **Software factories:** the inverted loop (agent triages, human reviews) is a core self-healing factory pattern.
- **Caution:** there's no evidence on how often automated fixes are correct.

## Key concepts
[[Self-improving agents]] · [[Observability]] · [[Traces]] · [[Agent skills]] · [[Online evals]] · [[LLM as judge]] · [[Sandboxes]] · [[Arize Phoenix]]

## Open questions
- What fraction of Signal issues lead to merged fixes?

## References
- Talk: https://www.youtube.com/watch?v=9HbzAWnKbo4
