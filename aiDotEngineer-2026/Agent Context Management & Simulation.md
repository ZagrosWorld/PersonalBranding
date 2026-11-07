---
tags: [ai-engineer, agents, context-management, sub-agents, data-context, aiDotEngineer-2026]
source: https://www.youtube.com/@aiDotEngineer/videos
batch: 17
parent: Agents in Production
videos: 10
notebook: 48a049e1-aa96-40e4-b9d0-dbc1b0893876
updated: 2026-11-07
---

# Agent Context Management & Simulation

## TL;DR
- Solo agent builders end up rebuilding CI/CD; real gates must block artifacts and leave an audit trail.
- Use skills and sub-agents that load context on demand, not one overloaded window.
- Data agents need a data context layer: grain, safe joins and metric definitions, computed deterministically.
- Group-chat agents need privacy-aware choices about when and where to speak.
- Offload heavy intermediate reasoning to isolated sub-agents.

## Talk notes

| Date | Talk |
|---|---|
| 2026-05-10 | [[How we solved Context Management in Agents — Sally-Ann Delucia]] |
| 2026-07-11 | [[Every Solo Agent Builder Eventually Reinvents a Worse Version of CI-CD - Sumaiya Shrabony]] |
| 2026-07-19 | [[Medic for Apache Spark - First Aid for Failing Jobs - Drasko Profirovic, Pinterest]] |
| 2026-07-24 | [[From Agent Traces to Agent Simulations — Rustem Feyzkhanov, Snorkel AI]] |
| 2026-07-29 | [[Wearing the Agent - From Group Chats to Glasses — Sai Krishna Rallabandi]] |
| 2026-08-01 | [[Rethinking Environments for Long-Horizon Work — Rayan Garg, Theta Software]] |
| 2026-08-29 | [[Agents Are Where Microservices Were in 2015 — Roberto Milev & Uday Kanagala, Navan]] |
| 2026-09-14 | [[How We Solved Agent Building — Andrew Qu, Vercel]] |
| 2026-10-11 | [[The Data Context Layer for Agents — Yoni Michael & Brandon Callender, Typedef]] |
| 2026-10-11 | [[Building AI Agents with Real-Time Web Data — Yohan Raju, Bright Data]] |

## Key ideas
1. **Gates.** Related: [[Enterprise Agent Projects & Verification]].
2. **Skills/sub-agents.** Related: [[Agent Skills]], [[Multi-Agent Architectures]].
3. **Data context.** Related: [[Context Graphs & Structured Retrieval]].
4. **Context limits.** Related: [[Agent Context Limits & Speed]].

```mermaid
flowchart LR
  M[Main agent] -->|delegate| S1[Sub-agent: trace parsing]
  M --> SK[Skills loaded on demand]
  S1 -->|summary only| M
  M --> G[Blocking gate + audit log] --> Ship[Artifact]
```

## Per-video notes
> Speakers and dates come from YouTube metadata. Gemini garbled names (e.g. "Salian (Arise)", "Yonyi (Typed)"); metadata used.

### [How we solved Context Management in Agents](https://www.youtube.com/watch?v=esY99nYXxR4)
- **Speaker:** Sally-Ann Delucia · **Date:** 2026-05-10
- Context is a UX problem. Alex harness: planning, 40+ skills.
- Offload span parsing to isolated sub-agents.
- **Keywords:** sub-agents

### [Every Solo Agent Builder Eventually Reinvents a Worse Version of CI/CD](https://www.youtube.com/watch?v=WLXxTaPagA8)
- **Speaker:** Sumaiya Shrabony · **Date:** 2026-07-11
- Polished but subtly wrong outputs are the dangerous failures.
- Gates (voice contracts, claim verification logs, duplication checks) must block and audit.
- **Keywords:** blocking gates

### [Medic for Apache Spark - First Aid for Failing Jobs](https://www.youtube.com/watch?v=0RNNfxpdbQk)
- **Speaker:** Drasko Profirovic, Pinterest · **Date:** 2026-07-19
- Medic triages Spark failures: lifecycle state, parallel hypotheses, evidence, scored root cause, healer agent.
- Moved from brittle LangGraph flows to ReAct.
- **Keywords:** diagnostics agent

### [From Agent Traces to Agent Simulations](https://www.youtube.com/watch?v=Ib5t2RLtxvM)
- **Speaker:** Rustem Feyzkhanov, Snorkel AI · **Date:** 2026-07-24
- Not covered in the notebook answer.

### [Wearing the Agent: From Group Chats to Glasses](https://www.youtube.com/watch?v=s67bE2Ur3bY)
- **Speaker:** Sai Krishna Rallabandi · **Date:** 2026-07-29
- Agents may answer by DM or smart glasses to protect privacy.
- Ideas: per-user LoRA adapters over shared memory; classifiers deciding when to speak.
- **Keywords:** group agents

### [Rethinking Environments for Long-Horizon Work](https://www.youtube.com/watch?v=2aS7aKoXn64)
- **Speaker:** Rayan Garg, Theta Software · **Date:** 2026-08-01
- Not covered in the notebook answer.

### [Agents Are Where Microservices Were in 2015](https://www.youtube.com/watch?v=32nrHU6zHU8)
- **Speaker:** Roberto Milev & Uday Kanagala, Navan · **Date:** 2026-08-29
- Memory pipelines: ingestion, extraction, consolidation. Single master agent with progressively loaded sub-skills (AWS AgentCore memory).
- Confidence scores trigger HITL.
- **Keywords:** skills, memory

### [How We Solved Agent Building](https://www.youtube.com/watch?v=9dYcwOkpCE8)
- **Speaker:** Andrew Qu, Vercel · **Date:** 2026-09-14
- Not covered in the notebook answer.

### [The Data Context Layer for Agents](https://www.youtube.com/watch?v=KhRjivBSwiw)
- **Speaker:** Yoni Michael & Brandon Callender, Typedef · **Date:** 2026-10-11
- Agents fail at impact analysis, join recommendations and safe transformations.
- Compute grain and dependencies deterministically; LLMs only name and summarize.
- **Keywords:** data context layer

### [Building AI Agents with Real-Time Web Data](https://www.youtube.com/watch?v=IK8cC4FScps)
- **Speaker:** Yohan Raju, Bright Data · **Date:** 2026-10-11
- Not covered in the notebook answer.

## Shared themes and disagreements
- Shared: structured context beats bigger windows.
- Tension: deterministic workflows vs. ReAct flexibility.

## Glossary
| Term | Definition |
|---|---|
| Table grain | What one row represents |
| Voice drift | Output slipping into generic AI style |

## Background and context
- Chroma's context-rot study observes that model performance varies significantly as input length changes, even on simple tasks ([Chroma: Context Rot](https://research.trychroma.com/context-rot)).

## References
- Videos: [esY99nYXxR4](https://www.youtube.com/watch?v=esY99nYXxR4) · [WLXxTaPagA8](https://www.youtube.com/watch?v=WLXxTaPagA8) · [0RNNfxpdbQk](https://www.youtube.com/watch?v=0RNNfxpdbQk) · [Ib5t2RLtxvM](https://www.youtube.com/watch?v=Ib5t2RLtxvM) · [s67bE2Ur3bY](https://www.youtube.com/watch?v=s67bE2Ur3bY) · [2aS7aKoXn64](https://www.youtube.com/watch?v=2aS7aKoXn64) · [32nrHU6zHU8](https://www.youtube.com/watch?v=32nrHU6zHU8) · [9dYcwOkpCE8](https://www.youtube.com/watch?v=9dYcwOkpCE8) · [KhRjivBSwiw](https://www.youtube.com/watch?v=KhRjivBSwiw) · [IK8cC4FScps](https://www.youtube.com/watch?v=IK8cC4FScps)
- https://research.trychroma.com/context-rot
- Gemini notebook `48a049e1-aa96-40e4-b9d0-dbc1b0893876`
- Index: [[README]]
