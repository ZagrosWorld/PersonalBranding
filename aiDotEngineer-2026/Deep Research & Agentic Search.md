---
tags: [ai-engineer, agents, deep-research, search, aiDotEngineer-2026]
source: https://www.youtube.com/@aiDotEngineer/videos
batch: 41
parent: Agents in Production
videos: 12
notebook: d7150fe0-9586-4161-822c-0cc9486520a2
updated: 2026-11-03
---

# Deep Research & Agentic Search

## TL;DR
- Search is context engineering.
- Inference cost recurs.
- Feedback loops win.

## Key ideas
1. **BM25.** Related: [[Is RAG Dead? Retrieval Basics]].

```mermaid
flowchart LR
  N0[inference] --> N1[deep research] --> N2[agentic search] --> N3[feedback]
```

## Per-video notes
> Speakers and dates come from YouTube metadata. Gemini covered 4 of 12 videos.

### [Full Workshop: Build Your Own Deep Research Agents](https://www.youtube.com/watch?v=mYSRn6PC1mc)
- **Speaker:** Louis-François Bouchard, Paul Iusztin, Samridhi · **Date:** 2026-04-20
- Building deep research and writing agents.
- **Keywords:** deep research

### [Agentic Search for Context Engineering](https://www.youtube.com/watch?v=ynJyIKwjonM)
- **Speaker:** Leonie Monigatti, Elastic · **Date:** 2026-05-08
- Agentic search as context engineering.
- **Keywords:** agentic search

### [Feedback Loops are All You Need](https://www.youtube.com/watch?v=ON5LIT0M4do)
- **Speaker:** Mehedi Hassan, Granola · **Date:** 2026-05-10
- Feedback loops in product engineering at Granola.
- **Keywords:** feedback

### [Turn 10,994 Notes Into Memory](https://www.youtube.com/watch?v=ZRM_TfEZcIo)
- **Speaker:** Paul Iusztin, Decoding AI & Louis-François Bouchard, Towards AI · **Date:** 2026-06-26
- Not covered in the notebook answer.

### [AI on Your Lakehouse: Context Comes in Shapes, Not Queries](https://www.youtube.com/watch?v=kRkcNOsRyYg)
- **Speaker:** Zach Blumenfeld, Neo4j · **Date:** 2026-07-23
- Not covered in the notebook answer.

### [Deep dive on LLM Inference at Scale](https://www.youtube.com/watch?v=y2W4FNAuPEA)
- **Speaker:** Harshul Jain, Audible & Tanmay Sah, Independent AI Researcher · **Date:** 2026-09-08
- Inference cost and throughput from first principles.
- **Keywords:** inference

### [The Search Engine for the Agentic Web](https://www.youtube.com/watch?v=59AA5kIoqjA)
- **Speaker:** Will Bryk, Exa · **Date:** 2026-09-16
- Not covered in the notebook answer.

### [The unreasonable effectiveness of BM25 for agentic search](https://www.youtube.com/watch?v=fZH97QHHYjY)
- **Speaker:** Jo Kristian Bergum, Hornet.dev · **Date:** 2026-09-16
- Not covered in the notebook answer.

### [Grep or Embeddings? Agentic Search Over Company Documents](https://www.youtube.com/watch?v=X4w2Pkz5tDY)
- **Speaker:** George He, LlamaIndex · **Date:** 2026-10-07
- Not covered in the notebook answer.

### [Teaching Agents to Search with NVIDIA Data Designer](https://www.youtube.com/watch?v=qFaKvbVc5cE)
- **Speaker:** Dhruv Nathawani, NVIDIA · **Date:** 2026-10-11
- Not covered in the notebook answer.

### [Vector Isn't Enough: Hybrid Search & Retrieval](https://www.youtube.com/watch?v=ksjwtQop4os)
- **Speaker:** Jeff Vestal & James Williams, Elastic · **Date:** 2026-10-11
- Not covered in the notebook answer.

### [Version-Controlled Search: The Web as It Was](https://www.youtube.com/watch?v=vS2IA9pq0Q4)
- **Speaker:** Ryan Ahern, Exa · **Date:** 2026-10-19
- Not covered in the notebook answer.

## Shared themes and disagreements
- Shared: Search is context engineering.

## Glossary
| Term | Definition |
|---|---|
| BM25 | Lexical ranking function |

## Background and context
- BM25 "is a ranking function used by search engines" ([Wikipedia](https://en.wikipedia.org/wiki/Okapi_BM25)).

## References
- Videos: [mYSRn6PC1mc](https://www.youtube.com/watch?v=mYSRn6PC1mc) · [ynJyIKwjonM](https://www.youtube.com/watch?v=ynJyIKwjonM) · [ON5LIT0M4do](https://www.youtube.com/watch?v=ON5LIT0M4do) · [ZRM_TfEZcIo](https://www.youtube.com/watch?v=ZRM_TfEZcIo) · [kRkcNOsRyYg](https://www.youtube.com/watch?v=kRkcNOsRyYg) · [y2W4FNAuPEA](https://www.youtube.com/watch?v=y2W4FNAuPEA) · [59AA5kIoqjA](https://www.youtube.com/watch?v=59AA5kIoqjA) · [fZH97QHHYjY](https://www.youtube.com/watch?v=fZH97QHHYjY) · [X4w2Pkz5tDY](https://www.youtube.com/watch?v=X4w2Pkz5tDY) · [qFaKvbVc5cE](https://www.youtube.com/watch?v=qFaKvbVc5cE) · [ksjwtQop4os](https://www.youtube.com/watch?v=ksjwtQop4os) · [vS2IA9pq0Q4](https://www.youtube.com/watch?v=vS2IA9pq0Q4)
- https://en.wikipedia.org/wiki/Okapi_BM25
- Gemini notebook `d7150fe0-9586-4161-822c-0cc9486520a2`
- Index: [[README]]
