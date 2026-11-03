---
tags: [ai-engineer, agents, memory, aiDotEngineer-2026]
source: https://www.youtube.com/@aiDotEngineer/videos
batch: 37
parent: Agents in Production
videos: 12
notebook: c8e1cdb5-2499-42ec-ac47-1c6c344bb0ed
updated: 2026-11-03
---

# Agent Memory Systems

## TL;DR
- Memory should learn.
- Durability matters.
- Vectors are one layer.

## Key ideas
1. **Graphs.** Related: [[Retrieval Signals & Agent Graphs]].

```mermaid
flowchart LR
  N0[video] --> N1[durable] --> N2[PayPal] --> N3[learning memory]
```

## Per-video notes
> Speakers and dates come from YouTube metadata. Gemini covered 5 videos; others marked uncovered. (inferred) = inferred mapping.

### [Viktor: AI Coworker That Lives in Slack](https://www.youtube.com/watch?v=ohKt066uFhg)
- **Speaker:** Fryderyk Wiatrowski · **Date:** 2026-05-11
- Not covered in the notebook answer.

### [Context Graphs for Explainable, Decision-Aware AI Agents](https://www.youtube.com/watch?v=abvQEhvRI_c)
- **Speaker:** Andreas Kollegger & Zaid Zaim, Neo4j · **Date:** 2026-05-28
- Not covered in the notebook answer.

### [Video Has No Memory. Here's How We Built One.](https://www.youtube.com/watch?v=mOf-PP4mVjA)
- **Speaker:** James Le, TwelveLabs · **Date:** 2026-07-22
- TwelveLabs video memory.
- **Keywords:** video

### [Lessons from Studying Every Memory System](https://www.youtube.com/watch?v=5ZGyKWjQDr0)
- **Speaker:** Shlok Khemani, Independent · **Date:** 2026-08-12
- Not covered in the notebook answer.

### [Memory Harnesses for Long-Running Research Agents](https://www.youtube.com/watch?v=R3-anFK1YM8)
- **Speaker:** Stefania Druga, Sakana.ai · **Date:** 2026-08-12
- Not covered in the notebook answer.

### [No Memory, No Harness: Why the Database Is the Last Line of Defense](https://www.youtube.com/watch?v=jA_x7F8caHI)
- **Speaker:** Kay Malcolm, Oracle · **Date:** 2026-09-14
- Not covered in the notebook answer.

### [Stop Renting Your AI's Memory](https://www.youtube.com/watch?v=apyrzaWj0Z4)
- **Speaker:** Dylan Couzon, Qdrant · **Date:** 2026-10-02
- Qdrant vector memory.
- **Keywords:** Qdrant

### [Keyword Search Is Dying. Is Your Catalog Ready for AI Agents?](https://www.youtube.com/watch?v=YXb2Wx1r_Pk)
- **Speaker:** PayPal · **Date:** 2026-10-04
- PayPal agent memory.
- **Keywords:** PayPal

### [The Human Is an Async API](https://www.youtube.com/watch?v=jc3kbZkuHTo)
- **Speaker:** Melanie Warrick, Temporal · **Date:** 2026-10-04
- Temporal durable execution for agent memory.
- **Keywords:** durable

### [Giving AI Agents Memory That Learns](https://www.youtube.com/watch?v=KGFyOtl5ktI)
- **Speaker:** Jake Broekhuizen, LangChain · **Date:** 2026-10-08
- *Matched to this video by inference.*
- Memory that learns from use.
- **Keywords:** learning memory

### [Every Building Is a Balance Sheet: Spatial Memory for Real-World Assets](https://www.youtube.com/watch?v=Fe4aSMXsOZ4)
- **Speaker:** Jordi Spranger, Spranic · **Date:** 2026-10-13
- Not covered in the notebook answer.

### [Make Your AI Agents Predictable With Graph Engineering](https://www.youtube.com/watch?v=g_NgCLTibiM)
- **Speaker:** Zachary Blumenfeld, Neo4j · **Date:** 2026-11-03
- Not covered in the notebook answer.

## Shared themes and disagreements
- Shared: Memory should learn.

## Glossary
| Term | Definition |
|---|---|
| Context rot | Quality drops as context grows |

## Background and context
- Chroma reports performance degrading as input length grows ([research.trychroma.com](https://research.trychroma.com/context-rot)).

## References
- Videos: [ohKt066uFhg](https://www.youtube.com/watch?v=ohKt066uFhg) · [abvQEhvRI_c](https://www.youtube.com/watch?v=abvQEhvRI_c) · [mOf-PP4mVjA](https://www.youtube.com/watch?v=mOf-PP4mVjA) · [5ZGyKWjQDr0](https://www.youtube.com/watch?v=5ZGyKWjQDr0) · [R3-anFK1YM8](https://www.youtube.com/watch?v=R3-anFK1YM8) · [jA_x7F8caHI](https://www.youtube.com/watch?v=jA_x7F8caHI) · [apyrzaWj0Z4](https://www.youtube.com/watch?v=apyrzaWj0Z4) · [YXb2Wx1r_Pk](https://www.youtube.com/watch?v=YXb2Wx1r_Pk) · [jc3kbZkuHTo](https://www.youtube.com/watch?v=jc3kbZkuHTo) · [KGFyOtl5ktI](https://www.youtube.com/watch?v=KGFyOtl5ktI) · [Fe4aSMXsOZ4](https://www.youtube.com/watch?v=Fe4aSMXsOZ4) · [g_NgCLTibiM](https://www.youtube.com/watch?v=g_NgCLTibiM)
- https://research.trychroma.com/context-rot
- Gemini notebook `c8e1cdb5-2499-42ec-ac47-1c6c344bb0ed`
- Index: [[README]]
