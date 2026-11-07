---
title: "Agent Frameworks Considered Harmful"
speaker: ["Rémi Louf"]
company: .txt
date: 2026-08-22
url: https://www.youtube.com/watch?v=KHudyx5wW3U
batch: "Agent Runtimes & Architecture"
format: talk (~20 min, slides and terminal screenshots, no Q&A in captions)
tags: [agent-runtime, event-driven, append-only-log, content-addressing, structured-outputs, replay, background-agents, markdown-agents]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Agent Runtimes & Architecture]]

# Agent Frameworks Considered Harmful — Rémi Louf (.txt)

Speaker does not state his name in captions; says he is CEO of "dot.text", a "15-people company" ([0:51](https://youtu.be/KHudyx5wW3U?t=51)) — name/company per metadata. Caption issues: "PTROS" ≈ PRs; "Cortex" ([6:05](https://youtu.be/KHudyx5wW3U?t=365)) ≈ Codex (unclear); "KV cash" ([13:25](https://youtu.be/KHudyx5wW3U?t=805)) = KV cache; "Intropic" ([16:37](https://youtu.be/KHudyx5wW3U?t=997)) = Anthropic; "LMCBP" unclear; "next" ≈ Nix (unclear). He discloses structured outputs are .txt's specialty, so this was partly dogfooding. **Coverage:** all 564 available caption segments (0:01–20:08) read; caption-free 0:01–0:12 (intro), cause unknown, audio not checked. Slides/screenshots not seen. No Q&A captioned.

## TL;DR
- Put in the "leadership track" ([0:17](https://youtu.be/KHudyx5wW3U?t=17)), he gives half high-level, half technical. After a step change he attributes to "Opus 4.6" ([0:39](https://youtu.be/KHudyx5wW3U?t=39)), he took "2 weeks" away ([0:46](https://youtu.be/KHudyx5wW3U?t=46)) to build agents himself.
- Goal: a background morning brief, like his "robot mower" ([1:37](https://youtu.be/KHudyx5wW3U?t=97)). Today's TUIs are like a "tractor" mower you still ride ([2:32](https://youtu.be/KHudyx5wW3U?t=152)–[2:45](https://youtu.be/KHudyx5wW3U?t=165)); phone apps ("SSH web vibes", [3:04](https://youtu.be/KHudyx5wW3U?t=184)) had him steering agents on his "morning walk" ([3:28](https://youtu.be/KHudyx5wW3U?t=208)) — absurd and transitional.
- Built "the dumbest thing that could possibly work" ([4:09](https://youtu.be/KHudyx5wW3U?t=249)). Frameworks had him editing prompts in code; despite hating "YAML" ([4:43](https://youtu.be/KHudyx5wW3U?t=283)), markdown/YAML agent files are versionable, diffable, reviewable — drop in a folder. Schedules via "cron jobs" ([5:24](https://youtu.be/KHudyx5wW3U?t=324)) that also publish events.
- Events, not graphs: agents declare what they "accepts and returns" ([6:49](https://youtu.be/KHudyx5wW3U?t=409)) as typed events via "structured outputs" ([7:04](https://youtu.be/KHudyx5wW3U?t=424)); voice note → transcribed notes → "voice note processed" → daily brief → Slack. "You have no edges to maintain" ([7:57](https://youtu.be/KHudyx5wW3U?t=477)); "the topology emerges" ([8:14](https://youtu.be/KHudyx5wW3U?t=494)).
- Failures in week one: brief posted "twice" ([8:46](https://youtu.be/KHudyx5wW3U?t=526)), a voice note "vanished" ([8:50](https://youtu.be/KHudyx5wW3U?t=530)), market brief became "garbage" ([8:57](https://youtu.be/KHudyx5wW3U?t=537)) after unversioned prompt edits. Each became a runtime piece — distributed-systems basics.
- Runtime: an "append only events table" ([10:44](https://youtu.be/KHudyx5wW3U?t=644)), events "causally linked" ([10:51](https://youtu.be/KHudyx5wW3U?t=651)), queryable; proper queue/attempt counting. Codex's chat view "is kind of a lie" ([11:33](https://youtu.be/KHudyx5wW3U?t=693)) about what the model saw (compaction [11:50](https://youtu.be/KHudyx5wW3U?t=710), hidden "thinking traces" [11:59](https://youtu.be/KHudyx5wW3U?t=719)). So a "content addressed system" ([10:03](https://youtu.be/KHudyx5wW3U?t=603)) like Git or build systems: system prompt, skill and tool descriptions, user message each stored under a "hash" ([12:45](https://youtu.be/KHudyx5wW3U?t=765)); prompts are lists of hashes; answers stored too. Gains: easier compaction ([13:20](https://youtu.be/KHudyx5wW3U?t=800)) and KV-cache management ([13:25](https://youtu.be/KHudyx5wW3U?t=805)), "auditability" ([13:38](https://youtu.be/KHudyx5wW3U?t=818)), "diffs" between runs ([13:56](https://youtu.be/KHudyx5wW3U?t=836)), "replay" ([14:31](https://youtu.be/KHudyx5wW3U?t=871)) e.g. against "open source models" ([14:46](https://youtu.be/KHudyx5wW3U?t=886)) when costs rose.
- Kernel analogy: runtime schedules, isolates and journals agents; markdown is "user land" ([16:01](https://youtu.be/KHudyx5wW3U?t=961)). Anthropic's structured outputs failed "like 20%" of events ([16:39](https://youtu.be/KHudyx5wW3U?t=999)); the kernel's job is to make "bad actions impossible not just unlikely" ([16:50](https://youtu.be/KHudyx5wW3U?t=1010)) via typed tool calls and typed events — "non-negotiable" ([17:07](https://youtu.be/KHudyx5wW3U?t=1027)).
- Deployed internally: after a month, "20 agents" ([17:27](https://youtu.be/KHudyx5wW3U?t=1047)), some from non-technical staff, plus an "intranet" of briefs ([17:39](https://youtu.be/KHudyx5wW3U?t=1059)).
- Lessons: background agents feel magical; problems are "nothing new under the sun" orchestration ([18:18](https://youtu.be/KHudyx5wW3U?t=1098)); open models "good enough" for this, now no third-party APIs ([18:26](https://youtu.be/KHudyx5wW3U?t=1106)–[18:42](https://youtu.be/KHudyx5wW3U?t=1122)); infra unsettled — "start building before" buying ([18:52](https://youtu.be/KHudyx5wW3U?t=1132)); framework builders should eat their "own dog food" ([19:20](https://youtu.be/KHudyx5wW3U?t=1160)); "steal the code" ([19:55](https://youtu.be/KHudyx5wW3U?t=1195)), not a product.

## Architecture
```mermaid
flowchart LR
  MD[Markdown agent definitions user land] --> K[Runtime kernel schedule isolate journal]
  CR[Cron schedules] --> EV[Typed events]
  EX[Email, CRM, PR, voice note events] --> EV
  EV --> K
  K --> AG[Agents accept and return typed events]
  AG --> EV
  K --> LOG[Append only causal event log]
  K --> CAS[Content addressed prompt and answer store]
  CAS --> RP[Diff and replay on other models]
  AG --> SL[Slack daily brief]
```

## Evidence
- Self-reported: ~20% structured-output failures with a frontier API; 20 agents deployed in a month. No formal eval.

## Lessons
- Make agent topology emergent from typed events; store prompts content-addressed for audit, diff and replay.

## Quotes
- "You have no edges to maintain." ([7:57](https://youtu.be/KHudyx5wW3U?t=477))
- "bad actions impossible not just unlikely" ([16:50](https://youtu.be/KHudyx5wW3U?t=1010))

## Q&A
None in captions.

## Our analysis: layered context for Mahdi
- Software factories: event log + content-addressed prompts is an excellent provenance/reproducibility pattern — the build-system lens applied to agents.
- Librarian lens: content addressing is fixity checking for prompts; replay is reproducibility.

## Key concepts
[[Event-driven agents]] · [[Append-only event log]] · [[Content-addressed prompts]] · [[Prompt replay]] · [[Structured outputs]] · [[Typed events]] · [[Markdown agent definitions]]

## Open questions
- How do typed events evolve (schema versioning) as agents change?

## References
- Talk: https://www.youtube.com/watch?v=KHudyx5wW3U
