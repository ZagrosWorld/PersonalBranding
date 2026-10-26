---
title: "Note: Benchmarks vs reality"
source: "[[sources/benchmarks-vs-reality]]"
video: https://www.youtube.com/watch?v=nVImVgKpoOY
channel: IBM Technology
category: "[[topics/evals-and-reliability]]"
pillars: [evals-and-reliability, demo-vs-production, business-first-ai]
tags: [evals, benchmarks, llm-as-judge, latency, slo, agents]
---

# Benchmarks vs reality: why a #1 leaderboard model can still break your app

#evals #benchmarks #llmasajudge #slo #aiagents

**Category:** [[topics/evals-and-reliability]] · **Pillars:** evals and reliability, demo vs production, business-first AI
**Related:** [[notes/context-engineering-failure-modes]] (each agent step is a failure point) · [[notes/rag-vs-cag]] (RAG workloads have a different token shape) · [[research/benchmarks-vs-reality]] · [[posts/benchmarks-vs-reality]]

## Summary
A leaderboard tests one thing; production tests everything else. Every AI app balances **accuracy, performance and cost**, and you usually get two of three. You need two kinds of evaluation: **model evaluation** (is it right for my domain?) and **system evaluation** (is it fast enough, can it scale, what does it cost?). For agents, evaluate every step, not just the final answer. A leaderboard score is a starting point, not the finish line.

## Key ideas
- **Model evals:** reference-based (MMLU/MMMU: known answers), execution-based (SWE-bench, Terminal-Bench: run the tests), reference-free (tone, helpfulness, hallucination) via **LLM-as-a-judge**, calibrated against domain experts. "You can't blindly trust" the judge.
- **System evals:** time to first token, inter-token latency, request latency, throughput. Prefill is compute-heavy, decode is memory-heavy, so workload shape matters.
- **Benchmark with your token distribution.** The video's examples: chat 128 in / "1098" out (as captioned; possibly 1,024), RAG ~4,000 in / 512 out, agents ~512 / 512 (illustrative, from the speaker).
- **Set SLOs**, e.g. p99 under a latency target, and find the throughput inflection point where latency spikes. That's your capacity number.
- **Agents are chains of decisions.** Check intent, tool choice, retrieval, each one.
- **Evaluation pyramid (bottom up):** system performance → formatting → safety and bias → factual accuracy → domain-specific evals. Teams often start at the top and it collapses.

## Diagrams
```mermaid
flowchart TB
  T5[Domain-specific evals]
  T4[Factual accuracy]
  T3[Safety and bias]
  T2[Formatting]
  T1[System performance: latency, throughput, cost]
  T1 --> T2 --> T3 --> T4 --> T5
```

```mermaid
flowchart LR
  U[User input] --> O[Orchestrator] --> I{Intent right?}
  I --> TC[Tool choice right?] --> RT[Retrieval relevant?] --> S[Safety check] --> A[Answer]
```

## Notable quotes
- "And you want to figure that out before your users do it for you." [▶ 2:01](https://www.youtube.com/watch?v=nVImVgKpoOY&t=121s)
- "You can't blindly trust the LLM here in this situation to make that call." [▶ 5:25](https://www.youtube.com/watch?v=nVImVgKpoOY&t=325s)
- "The mistake that a lot of teams make is actually just starting from the top of the pyramid." [▶ 13:02](https://www.youtube.com/watch?v=nVImVgKpoOY&t=782s)
- "A leaderboard score for a model's performance in a certain area is just a starting point." [▶ 14:33](https://www.youtube.com/watch?v=nVImVgKpoOY&t=873s)

## Mahdi's angle (needs [FILL])
- What does your team test before shipping, and what's your latency target? [FILL: real SLOs only]
