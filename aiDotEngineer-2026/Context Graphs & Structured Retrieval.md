---
tags: [ai-engineer, agents, graphs, retrieval, aiDotEngineer-2026]
source: https://www.youtube.com/@aiDotEngineer/videos
batch: 39
parent: Agents in Production
videos: 10
notebook: b65ac959-3187-46cf-8e2c-36722c8e5175
updated: 2026-11-03
---

# Context Graphs & Structured Retrieval

## TL;DR
- Structure beats chunks.
- Parse first.
- Graphs add relations.

## Key ideas
1. **Memory.** Related: [[Agent Memory Systems]].

```mermaid
flowchart LR
  N0[Docling] --> N1[GraphRAG] --> N2[BabyAGI] --> N3[memory]
```

## Per-video notes
> Speakers and dates come from YouTube metadata. Gemini covered 7 videos; others marked uncovered. (inferred) = inferred mapping.

### [Connecting the Dots with Context Graphs](https://www.youtube.com/watch?v=eW_vxrjvERk)
- **Speaker:** Stephen Chin, Neo4j · **Date:** 2026-05-16
- Neo4j context graphs.
- **Keywords:** Neo4j

### [When All Context Matters: Extended Cache Augmented Generation](https://www.youtube.com/watch?v=XovaGv4f39A)
- **Speaker:** Luis Romero-Sevilla, Orbis · **Date:** 2026-06-28
- Not covered in the notebook answer.

### [Structuring the Unstructured](https://www.youtube.com/watch?v=-x5GEVnkuRw)
- **Speaker:** Cedric Clyburn, Red Hat · **Date:** 2026-06-28
- Docling document conversion.
- **Keywords:** Docling

### [From Systems of Record to Systems of Context](https://www.youtube.com/watch?v=Btk8wDUVs74)
- **Speaker:** Omri Bruchim & Tomer Ast, monday.com · **Date:** 2026-07-22
- Not covered in the notebook answer.

### [Active Graph Agent Runtime (BabyAGI 4)](https://www.youtube.com/watch?v=khVX_BUnEwU)
- **Speaker:** Yohei Nakajima, Untapped Capital · **Date:** 2026-07-22
- BabyAGI lessons.
- **Keywords:** BabyAGI

### [Stop Fine-Tuning to Fix Retrieval Problems](https://www.youtube.com/watch?v=qflLT3SoVbw)
- **Speaker:** Anant Srivastava · **Date:** 2026-10-04
- *Matched to this video by inference.*
- Memory vs weights.
- **Keywords:** memory

### [Why Your Company Needs a Context Graph (and How to Build It)](https://www.youtube.com/watch?v=cSz7aL2nl2U)
- **Speaker:** Gil Feig, Merge · **Date:** 2026-10-09
- Merge integrations.
- **Keywords:** Merge

### [Beyond RAG: A Relational Context Engine That Cuts Token Burn](https://www.youtube.com/watch?v=ORVh4GivEU0)
- **Speaker:** Unblocked · **Date:** 2026-10-10
- Not covered in the notebook answer.

### [RAG Needs a Map: Using GraphRAG to Retrieve Connected Context](https://www.youtube.com/watch?v=LJ2a9nX3vlo)
- **Speaker:** Nyah Macklin, Neo4j · **Date:** 2026-10-11
- GraphRAG.
- **Keywords:** GraphRAG

### [Beyond RAG: Build a Relational Context Engine from Scratch](https://www.youtube.com/watch?v=spxoDAfh5ig)
- **Speaker:** Peter Werry, Unblocked · **Date:** 2026-10-11
- Unblocked context for code.
- **Keywords:** Unblocked

## Shared themes and disagreements
- Shared: Structure beats chunks.

## Glossary
| Term | Definition |
|---|---|
| Knowledge graph | A type of knowledge base |

## Background and context
- Wikipedia classifies a knowledge graph as a "type of knowledge base" ([Wikipedia](https://en.wikipedia.org/wiki/Knowledge_graph)).

## References
- Videos: [eW_vxrjvERk](https://www.youtube.com/watch?v=eW_vxrjvERk) · [XovaGv4f39A](https://www.youtube.com/watch?v=XovaGv4f39A) · [-x5GEVnkuRw](https://www.youtube.com/watch?v=-x5GEVnkuRw) · [Btk8wDUVs74](https://www.youtube.com/watch?v=Btk8wDUVs74) · [khVX_BUnEwU](https://www.youtube.com/watch?v=khVX_BUnEwU) · [qflLT3SoVbw](https://www.youtube.com/watch?v=qflLT3SoVbw) · [cSz7aL2nl2U](https://www.youtube.com/watch?v=cSz7aL2nl2U) · [ORVh4GivEU0](https://www.youtube.com/watch?v=ORVh4GivEU0) · [LJ2a9nX3vlo](https://www.youtube.com/watch?v=LJ2a9nX3vlo) · [spxoDAfh5ig](https://www.youtube.com/watch?v=spxoDAfh5ig)
- https://en.wikipedia.org/wiki/Knowledge_graph
- Gemini notebook `b65ac959-3187-46cf-8e2c-36722c8e5175`
- Index: [[README]]
