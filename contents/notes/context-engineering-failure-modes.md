---
title: "Note: Context engineering, 4 failure modes"
source: "[[sources/context-engineering-failure-modes]]"
video: https://www.youtube.com/watch?v=BwXremQ-i6I
channel: IBM Technology
category: "[[topics/agents-and-context-engineering]]"
pillars: [evals-and-reliability, demo-vs-production]
tags: [context-engineering, agents, context-rot, reliability]
---

# Context engineering: 4 ways an agent's context goes bad, and 4 fixes

#contextengineering #aiagents #contextrot #reliability

**Category:** [[topics/agents-and-context-engineering]] · **Pillars:** evals and reliability, demo vs production
**Related:** [[notes/rag-vs-cag]] (CAG = deliberately filling the window) · [[notes/benchmarks-vs-reality]] (evaluate each step of an agent) · [[research/context-engineering-failure-modes]] · [[posts/context-engineering-failure-modes]]

## Summary
Context windows grew to a million tokens or more, but agents don't get more reliable with more context. The speaker cites a study of 18 frontier models that all got less reliable as input grew ("context rot"). Attention is a finite budget. Context engineering is deciding what goes into the window at each step. Using a database-migration agent as the running example, the video names four failure modes and four fixes, and every fix works by throwing something away.

## What fills an agent's window
System prompt → task (a few lines) → project instructions (e.g. agents.md) → tool definitions → message history (grows every step) → tool results (biggest band: files, test output, logs, schema dumps).

## The 4 failure modes and fixes
| Failure mode | What happens | Example in the video | Fix |
|---|---|---|---|
| **Poisoning** | A mistake gets into context and is treated as fact | Agent misreads docs, notes "new driver retries automatically", deletes good retry code | **Validate** before writing conclusions (one connection test) |
| **Distraction** | Long history becomes the strongest pattern; agent repeats itself | An hour of past actions steers the next step | **Compact** (summarize), move detail into files and pull it back when needed |
| **Confusion** | Too many tool definitions make tool choice harder | A model failed with 46 tools, passed with 19 | **Curate** the handful of tools the job needs |
| **Clash** | Context contradicts itself | Wrong note and its correction both sit in the window | **Prune** the superseded version, or start a fresh window with the current state |

## Diagram
```mermaid
flowchart LR
  P[Poisoning<br/>false note saved] -->|Validate| OK[Lean, trustworthy context]
  D[Distraction<br/>history takes over] -->|Compact| OK
  C[Confusion<br/>too many tools] -->|Curate| OK
  X[Clash<br/>contradictions] -->|Prune| OK
  P -.later corrected.-> X
```

## Notable quotes
- "A recent study looked at 18 frontier models and it turned out that they all got less reliable as the context window got bigger." [▶ 0:36](https://www.youtube.com/watch?v=BwXremQ-i6I&t=36s)
- "Essentially, an attention budget, and to me, this is kind of the crux of it." [▶ 4:16](https://www.youtube.com/watch?v=BwXremQ-i6I&t=256s)
- "A summary of the summary can start to drift like a photocopy of a photocopy." [▶ 8:17](https://www.youtube.com/watch?v=BwXremQ-i6I&t=497s)
- "An agent can get better at long tasks, by holding less." [▶ 9:54](https://www.youtube.com/watch?v=BwXremQ-i6I&t=594s)

## Sources behind the video's numbers
- The "18 frontier models" study is Chroma's *Context Rot* report (July 2025). The 46 vs 19 tools example is from Drew Breunig's *How Long Contexts Fail* (June 2025), citing a quantized Llama 3.1 8B. Links in [[research/context-engineering-failure-modes]].

## Mahdi's angle (needs [FILL])
- A real case where an agent or pipeline on your team acted on bad context, and what you changed. [FILL]
