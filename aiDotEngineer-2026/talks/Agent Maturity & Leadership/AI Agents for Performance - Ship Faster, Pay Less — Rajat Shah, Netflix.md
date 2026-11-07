---
title: "AI Agents for Performance: Ship Faster, Pay Less"
speaker: ["Rajat Shah"]
company: Netflix
date: 2026-07-27
url: https://www.youtube.com/watch?v=CgsWxRUY5Eo
batch: "Agent Maturity & Leadership"
format: recorded talk (~33.5 min, slides, no Q&A)
tags: [performance-engineering, profiling, pattern-catalog, canary, shift-left, code-review-agents, netflix]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Agent Maturity & Leadership]]

# AI Agents for Performance: Ship Faster, Pay Less — Rajat Shah (Netflix)

Self-identified: "I am Rajat Shah. I'm a staff" software engineer at Netflix AI platform ([0:04](https://youtu.be/CgsWxRUY5Eo?t=4)). Production savings numbers were "shown" on a slide (around 12:01, not in captions) — only percentages spoken are recorded here. "spectator metrics" = Netflix Spectator library (our gloss). **Coverage:** all 898 available caption segments (0:00–33:36) read; no caption-free stretches ≥10 s. Slides not seen. No Q&A (recorded format).

## TL;DR
- Code is authored "at a 10x faster speed" ([0:55](https://youtu.be/CgsWxRUY5Eo?t=55)) and compute cost grows with it; the agent "doesn't know specific details" of your platforms ([1:50](https://youtu.be/CgsWxRUY5Eo?t=110)).
- Human perf loop: profile one instance, open in a "visualizer" ([2:41](https://youtu.be/CgsWxRUY5Eo?t=161)), treasure-hunt hot paths, search repos, send review — done rarely, often "at 2:00 a.m." ([4:35](https://youtu.be/CgsWxRUY5Eo?t=275)). Could an LLM replace the "20 minutes" of hot-path hunting ([4:49](https://youtu.be/CgsWxRUY5Eo?t=289))?
- Assumptions: every profiler "speaks the same language" ([5:18](https://youtu.be/CgsWxRUY5Eo?t=318)) (call stack, self/inclusive CPU); agents know common anti-patterns (O(n²), loop invariants, repeated allocation, contention/batching).
- Experiment 1: from the call stack alone, the agent saw an "immutable map" copy inside a tensor merge ([7:57](https://youtu.be/CgsWxRUY5Eo?t=477)) and called it "quadratic" ([8:27](https://youtu.be/CgsWxRUY5Eo?t=507)); it was "consuming 8.8% of the CPU" ([11:15](https://youtu.be/CgsWxRUY5Eo?t=675)). Steps: code search → check out the "commit that is currently running" ([9:39](https://youtu.be/CgsWxRUY5Eo?t=579)) → trace call path → send code review, all "in less than 5 minutes" ([11:46](https://youtu.be/CgsWxRUY5Eo?t=706)).
- Experiment 2: a metrics counter object created each hot-path iteration was found in "seven different services" ([13:45](https://youtu.be/CgsWxRUY5Eo?t=825)) via cross-repo search, potential savings "between 0.5" and 4.6% CPU ([13:55](https://youtu.be/CgsWxRUY5Eo?t=835)).
- Memory: a "long-term memory" ([15:20](https://youtu.be/CgsWxRUY5Eo?t=920)) as a central "catalog" ([15:32](https://youtu.be/CgsWxRUY5Eo?t=932)) of patterns/anti-patterns — "a stateful catalog and a" "stateless LLM" ([15:47](https://youtu.be/CgsWxRUY5Eo?t=947)–[15:50](https://youtu.be/CgsWxRUY5Eo?t=950)); start "with just a markdown" files Git repo ([17:23](https://youtu.be/CgsWxRUY5Eo?t=1043)); seed from "Jeff Dean" C++ post ([18:42](https://youtu.be/CgsWxRUY5Eo?t=1122)), PyTorch "torch fix" ([18:52](https://youtu.be/CgsWxRUY5Eo?t=1132)), internal playbooks. Entries: symbols, confirmed services, "confidence level" ([19:51](https://youtu.be/CgsWxRUY5Eo?t=1191)), bad and good pattern.
- Noise control: still require "human approval" ([20:21](https://youtu.be/CgsWxRUY5Eo?t=1221)); agent runs unit/integration tests first, then automated "canary" ([22:25](https://youtu.be/CgsWxRUY5Eo?t=1345)) — same traffic to old/new for ~"10 minutes" ([22:43](https://youtu.be/CgsWxRUY5Eo?t=1363)); any "increase in error rate" is a red signal ([23:10](https://youtu.be/CgsWxRUY5Eo?t=1390)). "this is not an AI problem" ([23:25](https://youtu.be/CgsWxRUY5Eo?t=1405)). "Profiler gives the estimate, canary gives ground truth" ([23:45](https://youtu.be/CgsWxRUY5Eo?t=1425)).
- "shift left" ([24:41](https://youtu.be/CgsWxRUY5Eo?t=1481)): reactive path builds the catalog → reviewer agent leaves "inline" comments ([25:04](https://youtu.be/CgsWxRUY5Eo?t=1504)) → coding agent consults catalog while writing; catalog must be "hierarchical" so it doesn't flood context ([26:29](https://youtu.be/CgsWxRUY5Eo?t=1589)).
- Foundations: test coverage "rock solid" ([27:33](https://youtu.be/CgsWxRUY5Eo?t=1653)), canary automation, profiling integration. Maturity: level 1 LLM for identification only; level 2 fixed workflow with tools/hooks, scheduled "every week" ([32:02](https://youtu.be/CgsWxRUY5Eo?t=1922)); "level three" autonomy ([33:01](https://youtu.be/CgsWxRUY5Eo?t=1981)) needs evals, sandboxing, "prompt injection" guardrails ([32:47](https://youtu.be/CgsWxRUY5Eo?t=1967)).

## Architecture
```mermaid
flowchart LR
  P[Trigger profiler on prod instance] --> A[Agent reads call stack]
  CAT[Central pattern catalog markdown git repo] --> A
  A --> CS[Code search and checkout prod commit]
  CS --> FX[Proposed fix]
  FX --> T[Unit and integration tests]
  T --> CN[Canary old vs new same traffic]
  CN --> CR[Code review]
  CR --> H[Engineer approves]
  A --> CAT
  CAT --> RV[Reviewer agent inline comments]
  CAT --> CA[Coding agent at authoring time]
```

## Evidence
- Spoken: 8.8% CPU hotspot; fix pipeline under 5 minutes; one pattern in 7 services, 0.5–4.6% CPU potential. Latency savings were on-slide only.

## Lessons
- Put AI on top of deterministic verification (tests, canary); keep human merge.

## Quotes
- "Profiler gives the estimate, canary gives ground truth." ([23:45](https://youtu.be/CgsWxRUY5Eo?t=1425))

## Q&A
None (recorded).

## Our analysis: layered context for Mahdi
- Software factories: a concrete reactive→proactive maturity path with a shared learned-knowledge artifact.
- Reliable AI: canary-as-judge is outcome verification, not model self-assessment.

## Key concepts
[[Pattern catalog]] · [[Profiling agents]] · [[Canary verification]] · [[Shift left]] · [[Agent autonomy levels]] · [[Human approval gate]]

## Open questions
- How is catalog confidence updated when canaries disagree across services?

## References
- Talk: https://www.youtube.com/watch?v=CgsWxRUY5Eo
