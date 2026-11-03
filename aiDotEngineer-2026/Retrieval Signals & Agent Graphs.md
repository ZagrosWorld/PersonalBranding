---
tags: [ai-engineer, agents, retrieval, memory, graphs, aiDotEngineer-2026]
source: https://www.youtube.com/@aiDotEngineer/videos
batch: 35
parent: Agents in Production
videos: 12
notebook: 959c9093-5fd0-49b8-8516-8dce6533b454
updated: 2026-11-03
---

# Retrieval Signals & Agent Graphs

## TL;DR
- Carry user signal past retrieval.
- Memory becomes skills.
- Harness shapes memory.

## Key ideas
1. **Memory.** Related: [[Agent Memory Systems]].

```mermaid
flowchart LR
  N0[Gemma 4] --> N1[orchestration] --> N2[skills] --> N3[user signal]
```

## Per-video notes
> Speakers and dates come from YouTube metadata. Gemini headings were generic; most mappings inferred. Videos 1,2,6,9,11 unmatched.

### [From Chaos to Choreography: Multi-Agent Orchestration Patterns That Actually Work](https://www.youtube.com/watch?v=2czYyrTzILg)
- **Speaker:** Sandipan Bhaumik · **Date:** 2026-04-08
- *Matched to this video by inference.*
- Multi-agent coordination patterns and failure recovery.
- **Keywords:** orchestration

### [Gemma 4 Deep Dive](https://www.youtube.com/watch?v=_A367W_qvc8)
- **Speaker:** Cassidy Hardin, Researcher, Google DeepMind · **Date:** 2026-04-27
- Gemma 4 architecture improvements.
- **Keywords:** Gemma 4

### [User Signal Dies at the Retrieval Boundary](https://www.youtube.com/watch?v=Jx4ZFEAq6bY)
- **Speaker:** Sonam Pankaj, StarlightSearch · **Date:** 2026-06-28
- User signal is lost at the retrieval boundary.
- **Keywords:** user signal

### [Learned Execution Graphs for Anomaly Detection & Drift in APIs](https://www.youtube.com/watch?v=u1yaOeEX4e8)
- **Speaker:** Ritvik Pandya, JP Morgan Chase · **Date:** 2026-07-22
- Not covered in the notebook answer.

### [CrabRAG: Why Automated Assistants Need Graph Memory, Not More Tokens](https://www.youtube.com/watch?v=Q0VkgCyNVUg)
- **Speaker:** Stephen Chin, Neo4j · **Date:** 2026-07-22
- Not covered in the notebook answer.

### [Total Recall: Agent Memory and Harness Engineering](https://www.youtube.com/watch?v=xs-ob87TTzg)
- **Speaker:** Ignacio Martinez, Oracle · **Date:** 2026-09-18
- *Matched to this video by inference.*
- Harness design and memory architecture.
- **Keywords:** harness

### [Modality Misalignment and Originality Attribution in Short-Form Video](https://www.youtube.com/watch?v=jNE8No-wvok)
- **Speaker:** Aditya Gautam, Meta · **Date:** 2026-09-23
- Not covered in the notebook answer.

### [Agent Memory Is Solved. Agent Learning Isn't.](https://www.youtube.com/watch?v=9_oy4owGtPI)
- **Speaker:** Karthik Ranganathan, Yugabyte · **Date:** 2026-10-05
- Not covered in the notebook answer.

### [Turning Agent Memory Into Skills That Work](https://www.youtube.com/watch?v=XPj3mIKEtI4)
- **Speaker:** Will Lyon, Neo4j · **Date:** 2026-10-08
- *Matched to this video by inference.*
- Reasoning graphs turn memory into actionable skills.
- **Keywords:** skills

### [From Context to Memory: Your Agents Need a Real Memory Layer](https://www.youtube.com/watch?v=BIhiYL4U9_M)
- **Speaker:** Anders Swanson, Oracle · **Date:** 2026-10-09
- Not covered in the notebook answer.

### [Build a Research Agent with Claude Managed Agents (Part 2 of 4)](https://www.youtube.com/watch?v=FGftGOzfohc)
- **Speaker:** Anthropic · **Date:** 2026-10-12
- *Matched to this video by inference.*
- Long-running memory stores and sub-agent provisioning.
- **Keywords:** managed agents

### [Memory-Aware Agent Harnesses for Anti-Money Laundering](https://www.youtube.com/watch?v=KtBivPzmOM8)
- **Speaker:** Nacho Martinez, Oracle · **Date:** 2026-10-17
- Not covered in the notebook answer.

### Notebook sections not matched to a video
- Retrieval signals intro
- Shared state excerpt
- Memory mechanics
- Memory loop
- Open Claw scaling

## Shared themes and disagreements
- Shared: Carry user signal past retrieval.

## Glossary
| Term | Definition |
|---|---|
| Harness | Runtime scaffolding around a model |

## Background and context
- Gemma is described as Google DeepMind's "most capable open models" ([deepmind.google](https://deepmind.google/models/gemma/)).

## References
- Videos: [2czYyrTzILg](https://www.youtube.com/watch?v=2czYyrTzILg) · [_A367W_qvc8](https://www.youtube.com/watch?v=_A367W_qvc8) · [Jx4ZFEAq6bY](https://www.youtube.com/watch?v=Jx4ZFEAq6bY) · [u1yaOeEX4e8](https://www.youtube.com/watch?v=u1yaOeEX4e8) · [Q0VkgCyNVUg](https://www.youtube.com/watch?v=Q0VkgCyNVUg) · [xs-ob87TTzg](https://www.youtube.com/watch?v=xs-ob87TTzg) · [jNE8No-wvok](https://www.youtube.com/watch?v=jNE8No-wvok) · [9_oy4owGtPI](https://www.youtube.com/watch?v=9_oy4owGtPI) · [XPj3mIKEtI4](https://www.youtube.com/watch?v=XPj3mIKEtI4) · [BIhiYL4U9_M](https://www.youtube.com/watch?v=BIhiYL4U9_M) · [FGftGOzfohc](https://www.youtube.com/watch?v=FGftGOzfohc) · [KtBivPzmOM8](https://www.youtube.com/watch?v=KtBivPzmOM8)
- https://deepmind.google/models/gemma/
- Gemini notebook `959c9093-5fd0-49b8-8516-8dce6533b454`
- Index: [[README]]
