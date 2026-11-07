---
tags: [ai-engineer, agents, self-improving, evals, traces, langfuse, aiDotEngineer-2026]
source: https://www.youtube.com/@aiDotEngineer/videos
batch: 10
parent: Agents in Production
videos: 11
notebook: 5a6e20c5-76ce-48f4-a26a-2c9fd2b39af0
updated: 2026-11-07
---

# Self-Improving Agents

## TL;DR
- Self-improvement is a data-mining problem over production traces.
- Bring domain expertise first; automate the loop only after manual error analysis.
- Loops go from failure signal → investigation → PR, with low-confidence items sent to humans.
- Skills, persistent memory and model routing make agent factories improve over time.

## Talk notes

| Date | Talk |
|---|---|
| 2026-06-28 | [[OpenClaw in Your Hand - Building a Physical AI Terminal - Lech Kalinowski, Callstack]] |
| 2026-07-12 | [[A Song of Types and Agents - Roberto Stagi, Ratel]] |
| 2026-07-18 | [[Stop Burning Tokens - Why self-improvement needs domain expertise first - Annabell Schäfer, Langfuse]] |
| 2026-07-24 | [[From Signal to PR - Anatomy of a Self-Improving Agent — Jason Lopatecki, Arize]] |
| 2026-08-12 | [[Improving Agents is a Data Mining Problem — Vivek Trivedy, LangChain]] |
| 2026-08-21 | [[Building Agents Is Trivial Now, Context Is the Next Frontier — Jeff Ng, Unblocked]] |
| 2026-09-27 | [[Building Self-Improving Agent Software Factories — Suraj Gupta, Warp]] |
| 2026-10-06 | [[The Self-Improving OSS Agent Stack — Marc Klingen, Langfuse]] |
| 2026-10-11 | [[Continuously Improving Agents with Langfuse — Annabell Schäfer & Lotte Verheyden, ClickHouse]] |
| 2026-10-11 | [[Building Self-Learning Loops for Your Agent — Fuad Ali, Arize AI]] |
| 2026-10-26 | [[Agents That Self Improve While You Sleep - Fuad Ali, Arize AI]] |

## Key ideas
1. **Trace mining.** Related: [[Agent Observability]], [[Eval Platforms & Agent o11y]].
2. **Online/offline loops.** Related: [[LLM-as-Judge & Eval Basics]].
3. **Signal to PR.** Related: [[Software Factories]].
4. **Prompt optimization.** Related: [[GEPA, Loops & Prompt Optimization]].

```mermaid
flowchart LR
  P[Production traces] --> E[Online evals]
  E --> F[Failure clusters]
  F --> I[Codebase investigation]
  I --> PR[PR / prompt fix]
  PR --> O[Offline eval on datasets]
  O --> P
  F -->|low confidence| H[Human review queue]
```

## Per-video notes
> Speakers and dates come from YouTube metadata. Mapped by content.

### [OpenClaw in Your Hand: Building a Physical AI Terminal](https://www.youtube.com/watch?v=akk6KRlcwW4)
- **Speaker:** Lech Kalinowski, Callstack · **Date:** 2026-06-28
- Not covered in the notebook answer.

### [A Song of Types and Agents](https://www.youtube.com/watch?v=UlFB6efYN5Q)
- **Speaker:** Roberto Stagi, Ratel · **Date:** 2026-07-12
- Not covered in the notebook answer.

### [Stop Burning Tokens: Why self-improvement needs domain expertise first](https://www.youtube.com/watch?v=eAXxdtNlK04)
- **Speaker:** Annabell Schäfer, Langfuse · **Date:** 2026-07-18
- Self-improvement burns tokens without domain expertise. Do manual error analysis first; keep escape hatches.
- **Keywords:** domain expertise

### [From Signal to PR: Anatomy of a Self-Improving Agent](https://www.youtube.com/watch?v=9HbzAWnKbo4)
- **Speaker:** Jason Lopatecki, Arize · **Date:** 2026-07-24
- Not covered in the notebook answer.

### [Improving Agents is a Data Mining Problem](https://www.youtube.com/watch?v=CvRngaQZQ3Y)
- **Speaker:** Vivek Trivedy, LangChain · **Date:** 2026-08-12
- Improving agents means mining trace data. Sleep-time compute. The economics of when fine-tuning pays off.
- **Keywords:** trace mining, sleep-time compute

### [Building Agents Is Trivial Now, Context Is the Next Frontier](https://www.youtube.com/watch?v=HvMyYLTfvhg)
- **Speaker:** Jeff Ng, Unblocked · **Date:** 2026-08-21
- Not covered in the notebook answer.

### [Building Self-Improving Agent Software Factories](https://www.youtube.com/watch?v=TN3mj92oZ8I)
- **Speaker:** Suraj Gupta, Warp · **Date:** 2026-09-27
- Self-improving factories rely on skills, persistent memory and model routing (Oz).
- **Keywords:** skills, memory

### [The Self-Improving OSS Agent Stack](https://www.youtube.com/watch?v=TeErpYBUIeM)
- **Speaker:** Marc Klingen, Langfuse · **Date:** 2026-10-06
- *Matched to this video by inference.*
- Open-source stack moving from manual to automated improvement loops.
- **Keywords:** OSS loop

### [Continuously Improving Agents with Langfuse](https://www.youtube.com/watch?v=BOCjybvJYM4)
- **Speaker:** Annabell Schäfer & Lotte Verheyden, ClickHouse · **Date:** 2026-10-11
- Workshop: online monitoring + offline datasets/experiments as one continuous loop.
- **Keywords:** Langfuse loop

### [Building Self-Learning Loops for Your Agent](https://www.youtube.com/watch?v=fnuNVFgLjHA)
- **Speaker:** Fuad Ali, Arize AI · **Date:** 2026-10-11
- Failure → codebase investigation → PR. Align evals with human judgment.
- **Keywords:** self-learning loop

### [Agents That Self Improve While You Sleep](https://www.youtube.com/watch?v=UGuNt2_Oz8s)
- **Speaker:** Fuad Ali, Arize AI · **Date:** 2026-10-26
- Overnight improvement; low-confidence fixes go to review queues.
- **Keywords:** review queues

## Shared themes and disagreements
- Shared: traces are the raw material.
- Tension: how much to automate vs. keep human judgment in the loop.

## Glossary
| Term | Definition |
|---|---|
| Sleep-time compute | Using idle time to process traces and improve |
| Online eval | Scoring live production traffic |

## Background and context
- Langfuse describes an AI engineering loop: trace → monitor (dashboards, LLM-as-judge, feedback) → build datasets → experiment → evaluate ([Langfuse docs](https://langfuse.com/docs)).
- Langfuse tracing is built on OpenTelemetry and adds annotation queues for human review ([Langfuse docs](https://langfuse.com/docs)).

## References
- Videos: [akk6KRlcwW4](https://www.youtube.com/watch?v=akk6KRlcwW4) · [UlFB6efYN5Q](https://www.youtube.com/watch?v=UlFB6efYN5Q) · [eAXxdtNlK04](https://www.youtube.com/watch?v=eAXxdtNlK04) · [9HbzAWnKbo4](https://www.youtube.com/watch?v=9HbzAWnKbo4) · [CvRngaQZQ3Y](https://www.youtube.com/watch?v=CvRngaQZQ3Y) · [HvMyYLTfvhg](https://www.youtube.com/watch?v=HvMyYLTfvhg) · [TN3mj92oZ8I](https://www.youtube.com/watch?v=TN3mj92oZ8I) · [TeErpYBUIeM](https://www.youtube.com/watch?v=TeErpYBUIeM) · [BOCjybvJYM4](https://www.youtube.com/watch?v=BOCjybvJYM4) · [fnuNVFgLjHA](https://www.youtube.com/watch?v=fnuNVFgLjHA) · [UGuNt2_Oz8s](https://www.youtube.com/watch?v=UGuNt2_Oz8s)
- https://langfuse.com/docs
- Gemini notebook `5a6e20c5-76ce-48f4-a26a-2c9fd2b39af0`
- Index: [[README]]
