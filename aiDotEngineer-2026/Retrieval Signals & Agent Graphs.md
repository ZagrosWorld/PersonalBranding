---
tags: [ai-engineer, agent-memory, multi-agent, retrieval, gemma, aiDotEngineer-2026]
source: https://www.youtube.com/@aiDotEngineer/videos
batch: 35
parent: RAG, Search & Memory
videos: 12
notebook: 959c9093-5fd0-49b8-8516-8dce6533b454
updated: 2026-11-03
---

# Retrieval Signals & Agent Graphs

## TL;DR
- Simple RAG and flat markdown memory aren't enough; memory needs reasoning traces, decision history and feedback.
- "Agent memory is just more memory, not learning"; shared state (a shared `.md`) is not shared knowledge.
- Going from 1 to 5 agents jumps coordination from 0 to 10+ links; orchestration (auditable) vs. choreography (autonomous), with sagas for recovery.
- User signals die at the retrieval boundary unless memory records whether results helped (Reflect).
- Gemma 4: 2B/4B on-device, 26B MoE (128 experts, 8 active), 31B dense, natively multimodal, Apache 2.0.

## Key ideas

### 1. Reasoning memory as first-class
Neo4j Labs: decision traces, policies, tool results and token usage sit beside short- and long-term memory. Shared traces form a context graph; background distillation turns it into skills loaded by progressive disclosure. Related: [[Agent Memory Systems]].

### 2. The memory loop
Session activity → fact extraction → redaction → enrichment → persistence, scoped by agent, team or org. Feedback labels (helpful, stale, irrelevant, harmful) adjust ranking so mistakes aren't repeated.

### 3. Orchestration vs. choreography
Choreography is event-driven and loosely coupled but hard to debug; orchestration is centralized and easier to audit and roll back, preferred in finance. Sagas pair each step with a compensation. Related: [[Agent Runtimes & Architecture]].

### 4. Harnesses and stores
Harness = swappable wrapper over a model with seven components, including a hybrid file/DB storage layer. Long-running memory stores let sub-agent sessions accumulate domain knowledge over months.

### 5. Multimodal retrieval at 100M+ scale
Meta short-form video: temporal decomposition, perceiver / reviewer / retriever agents, inverted + vector + graph indexes, live user signals in ranking.

```mermaid
flowchart LR
  S[Session activity] --> X[Fact & trace extraction]
  X --> R[Redaction + enrichment]
  R --> P[(Persistence: graph / vector / files)]
  P --> Ret[Retrieval scoped by agent/team/org]
  Ret --> A[Agent acts]
  A --> F{User / outcome signal}
  F -->|helpful / stale / harmful| P
  P --> D[Background distillation]
  D --> SK[Skills via progressive disclosure]
  SK --> A
```

## Shared themes and disagreements
- **Shared:** move beyond static RAG to traces and feedback; complexity explodes with more agents or data, so architecture and observability matter; skills as markdown / open standards loaded on demand.
- **Disagreement - choreography vs. orchestration:** autonomy and loose coupling vs. control and auditability.
- **Disagreement - files vs. databases:** graph/vector DBs (Neo4j) vs. portable markdown files vs. hybrid storage (Oracle harness talk).

## Per-video notes
> Gemini left nearly every speaker "unspecified", so most matches below are **inferred** from content against the YouTube titles. Speakers and dates come from metadata.

### [From Chaos to Choreography: Multi-Agent Orchestration Patterns That Actually Work](https://www.youtube.com/watch?v=2czYyrTzILg)
- **Speaker:** Sandipan Bhaumik · **Date:** 2026-04-08 (estimated)
- Match inferred.
- 1 → 5 agents raises potential connections from 0 to at least 10.
- Choreography (decentralized, event-driven) vs. orchestration (centralized, debuggable, rollback-friendly); hybrid or orchestration for finance.
- Saga pattern: each operation has an execute and a compensate (undo).
- Demo with LangGraph, Unity Catalog, Delta tables and MLflow tracing.
- **Keywords:** orchestration, choreography, saga, Databricks

### [Gemma 4 Deep Dive](https://www.youtube.com/watch?v=_A367W_qvc8)
- **Speaker:** Cassidy Hardin (Google DeepMind) · **Date:** 2026-04-27
- Four sizes: 2B, 4B on-device; 26B MoE; 31B dense.
- Apache 2.0 license.
- 5:1 (or 4:1) local-to-global attention, grouped-query attention, MoE with 128 experts / 8 active.
- Native audio, vision and text; variable aspect ratios via custom vision encoders.
- **Keywords:** Gemma 4, MoE, GQA, multimodal

### [User Signal Dies at the Retrieval Boundary](https://www.youtube.com/watch?v=Jx4ZFEAq6bY)
- **Speaker:** Sonam Pankaj (StarlightSearch) · **Date:** 2026-06-28
- Retrieval boundaries drop user signals, so agents can't learn from success or failure.
- Memory as dynamic reasoning (e.g. check settlement before a refund), not static facts.
- Reflect memory system: gains reported on tau-bench (Gemini: "ToW bench"), BigCodeBench, LongBench.
- Limits: cold start, utility drift, noisy labels, credit/rerank hyperparameters (lambda).
- **Keywords:** Reflect, user signals, feedback memory

### [Learned Execution Graphs for Anomaly Detection & Drift in APIs](https://www.youtube.com/watch?v=u1yaOeEX4e8)
- **Speaker:** Ritvik Pandya (JP Morgan Chase) · **Date:** 2026-07-22
- Not covered in Gemini's answer (title only).

### [CrabRAG: Why Automated Assistants Need Graph Memory, Not More Tokens](https://www.youtube.com/watch?v=Q0VkgCyNVUg)
- **Speaker:** Stephen Chin (Neo4j) · **Date:** 2026-07-22
- Match inferred (Gemini: "Agent Scaling, Open Claw, and Markdown Skills").
- Context stuffing works small but breaks at scale.
- OpenClaw running on home labs in a digital-twin scenario.
- Hermes Agent's end-of-task reflection loop writes new markdown skills.
- **Keywords:** graph memory, OpenClaw, Hermes Agent, context stuffing

### [Total Recall: Agent Memory and Harness Engineering](https://www.youtube.com/watch?v=xs-ob87TTzg)
- **Speaker:** Ignacio Martinez (Oracle) · **Date:** 2026-09-18
- Match inferred (Gemini: "Agent Harnesses and Memory Architecture").
- Harness = swappable wrapper using common OpenAI/Anthropic interfaces.
- Seven harness components, including hybrid file + database storage.
- Memory lets agents retain, reuse, refine and recall; shared memory links parent and sub-agents.
- **Keywords:** harness, hybrid storage, shared memory

### [Modality Misalignment and Originality Attribution in Short-Form Video](https://www.youtube.com/watch?v=jNE8No-wvok)
- **Speaker:** Aditya Gautam (Meta) · **Date:** 2026-09-23
- Match inferred.
- 100M+ messy items: adversarial, multilingual, drifting.
- Temporal decomposition compresses frames by semantic change, not fixed FPS.
- Perceiver, reviewer and retriever agents index across inverted, vector and graph stores; handle modality misalignment.
- Likes, dislikes and comment sentiment feed review and ranking.
- **Keywords:** temporal decomposition, multimodal retrieval, originality

### [Agent Memory Is Solved. Agent Learning Isn't.](https://www.youtube.com/watch?v=9_oy4owGtPI)
- **Speaker:** Karthik Ranganathan (Yugabyte) · **Date:** 2026-10-05
- Match inferred (Gemini: "Excerpt on Shared State").
- Re-deriving context for each new agent burns tokens, like onboarding with no project history.
- Agent memory is more memory, not learning.
- Shared state (a shared `.md`) is not shared knowledge.
- **Keywords:** agent learning, shared state, context cost

### [Turning Agent Memory Into Skills That Work](https://www.youtube.com/watch?v=XPj3mIKEtI4)
- **Speaker:** Will Lyon (Neo4j) · **Date:** 2026-10-08
- Match inferred.
- Reasoning memory (traces, policies, tool results, token usage) as a first-class memory type.
- Shared decision traces form a context graph agents learn from.
- agentskills.io standard + progressive disclosure turn graphs into executable skills.
- Neo4j Labs agent-memory service: background distillation, coherence checks, skill governance.
- **Keywords:** reasoning memory, context graph, skills, Neo4j

### [From Context to Memory: Your Agents Need a Real Memory Layer](https://www.youtube.com/watch?v=BIhiYL4U9_M)
- **Speaker:** Anders Swanson (Oracle) · **Date:** 2026-10-09
- Match inferred (Gemini: "The Memory Loop").
- Lifecycle: activity, extraction, redaction, enrichment, persistence.
- Scope memories by agent, team or org.
- Record feedback (helpful/stale/irrelevant/harmful) to adjust ranking.
- **Keywords:** memory layer, scoping, feedback ranking

### [Build a Research Agent with Claude Managed Agents (Part 2 of 4)](https://www.youtube.com/watch?v=FGftGOzfohc)
- **Speaker:** Anthropic · **Date:** 2026-10-12
- Match inferred (Gemini: "Long-Running Memory Stores & Sub-Agents").
- Sub-agents provisioned with their own prompts, tools, permissions and models.
- Long-running memory stores shared across sessions accumulate knowledge about financial instruments.
- **Keywords:** Claude Managed Agents, sub-agents, memory stores

### [Memory-Aware Agent Harnesses for Anti-Money Laundering](https://www.youtube.com/watch?v=KtBivPzmOM8)
- **Speaker:** Nacho Martinez (Oracle) · **Date:** 2026-10-17
- Match inferred (Gemini: "Agent Memory Mechanics & Workshop Intro").
- Short-term (context window) vs. long-term (vector store) memory.
- Use case: automating suspicious activity reports (SARs) in banking.
- **Keywords:** AML, SAR, agent memory

## Glossary
| Term | Definition |
|---|---|
| Reasoning memory | Stored decision traces, policies and tool results, not just facts |
| Saga pattern | Multi-step operation where each step has a compensating undo |
| Choreography | Decentralized, event-driven coordination |
| Orchestration | Central coordinator directing each step |
| Temporal decomposition | Splitting video by semantic/temporal change instead of fixed frame rate |
| Progressive disclosure | Load only skill names first, full instructions on demand |
| GQA | Grouped-query attention: query heads share key/value heads |
| MoE | Mixture of Experts: a router activates a few expert subnetworks per pass |

## Background and context
- **Saga pattern:** a saga is "a reliably coordinated sequence of local transactions"; if a step fails, earlier steps are undone by compensating transactions, coordinated by choreography (events) or orchestration (a coordinator). Drawbacks: no automatic rollback and no isolation ([microservices.io](https://microservices.io/patterns/data/saga.html)).
- **Agent Skills:** a skill is a folder with a `SKILL.md`; agents load skills by progressive disclosure (discovery, activation, execution). The format was developed by Anthropic and released as an open standard ([agentskills.io](https://agentskills.io)).

## References
- Videos: [2czYyrTzILg](https://www.youtube.com/watch?v=2czYyrTzILg) · [_A367W_qvc8](https://www.youtube.com/watch?v=_A367W_qvc8) · [Jx4ZFEAq6bY](https://www.youtube.com/watch?v=Jx4ZFEAq6bY) · [u1yaOeEX4e8](https://www.youtube.com/watch?v=u1yaOeEX4e8) · [Q0VkgCyNVUg](https://www.youtube.com/watch?v=Q0VkgCyNVUg) · [xs-ob87TTzg](https://www.youtube.com/watch?v=xs-ob87TTzg) · [jNE8No-wvok](https://www.youtube.com/watch?v=jNE8No-wvok) · [9_oy4owGtPI](https://www.youtube.com/watch?v=9_oy4owGtPI) · [XPj3mIKEtI4](https://www.youtube.com/watch?v=XPj3mIKEtI4) · [BIhiYL4U9_M](https://www.youtube.com/watch?v=BIhiYL4U9_M) · [FGftGOzfohc](https://www.youtube.com/watch?v=FGftGOzfohc) · [KtBivPzmOM8](https://www.youtube.com/watch?v=KtBivPzmOM8)
- https://microservices.io/patterns/data/saga.html
- https://agentskills.io
- Gemini notebook `959c9093-5fd0-49b8-8516-8dce6533b454` (Nabat account)
- Index: [[README]]
