---
tags: [ai-engineer, agents, rag, retrieval, aiDotEngineer-2026]
source: https://www.youtube.com/@aiDotEngineer/videos
batch: 40
parent: Agents in Production
videos: 12
notebook: 9b28b7bc-e16d-4449-9527-7caac389ed3f
updated: 2026-11-03
---

# Is RAG Dead? Retrieval Basics

## TL;DR
- Lexical still matters.
- Chunking matters.
- RL improves search.

## Key ideas
1. **Agentic.** Related: [[Deep Research & Agentic Search]].

```mermaid
flowchart LR
  N0[compression] --> N1[chunking] --> N2[Watershed] --> N3[RL]
```

## Per-video notes
> Speakers and dates come from YouTube metadata. Gemini covered 10 videos; others marked uncovered. (inferred) = inferred mapping.

### [RAG is dead, right??](https://www.youtube.com/watch?v=UM6sFg_jdlE)
- **Speaker:** Kuba Rogut, Turbopuffer · **Date:** 2026-06-09
- *Matched to this video by inference.*
- Turbopuffer.
- **Keywords:** Turbopuffer

### [How we taught agents to use good retrieval](https://www.youtube.com/watch?v=1IdzkRVmWAA)
- **Speaker:** Hanna Lichtenberg, Mixedbread AI · **Date:** 2026-07-07
- *Matched to this video by inference.*
- Search agent.
- **Keywords:** agent

### [Respect The Process](https://www.youtube.com/watch?v=CLttOU7n6sI)
- **Speaker:** Andrew Dumit, Watershed Technology Inc. · **Date:** 2026-07-07
- Watershed.
- **Keywords:** Watershed

### [Compression at the Edge](https://www.youtube.com/watch?v=J4_jCrTxMkk)
- **Speaker:** NVIDIA, Unsloth, HuggingFace, Ollama · **Date:** 2026-08-07
- Context compression.
- **Keywords:** compression

### [Stop Chunking Like It's 2022](https://www.youtube.com/watch?v=r9OwPx_HoV0)
- **Speaker:** Yuval Belfer, AI21 Labs · **Date:** 2026-09-16
- Chunking.
- **Keywords:** chunking

### [Where RL Will Take Search](https://www.youtube.com/watch?v=iJVxxxHM_Oc)
- **Speaker:** Maximilian-David Rumpf, SID.ai · **Date:** 2026-09-16
- RL for search.
- **Keywords:** RL

### [Connect AI to Billions of Legal Documents](https://www.youtube.com/watch?v=V-isu4eTHgw)
- **Speaker:** Simon Eskildsen, turbopuffer & Jacob Lauritzen, Legora · **Date:** 2026-09-16
- *Matched to this video by inference.*
- Lexical search still strong.
- **Keywords:** lexical

### [Pinecone 2.0](https://www.youtube.com/watch?v=IN-rb-9WmiY)
- **Speaker:** Edo Liberty, Pinecone · **Date:** 2026-09-16
- Not covered in the notebook answer.

### [Weight Folding, CUDA Streams, and the Bug That Made My Model Speak Backwards](https://www.youtube.com/watch?v=c1hGBoWw20A)
- **Speaker:** Filip Makraduli · **Date:** 2026-09-19
- Not covered in the notebook answer.

### [Large clusters for small models](https://www.youtube.com/watch?v=g4SsanB0gMc)
- **Speaker:** Daniel Svonava, Superlinked · **Date:** 2026-09-19
- *Matched to this video by inference.*
- Small models for retrieval.
- **Keywords:** small models

### [Can Your AI Analyst Keep a Secret?](https://www.youtube.com/watch?v=u_jvuCjuvEk)
- **Speaker:** Aaron Linsky, Bridgewater & Nikhil Benesch, turbopuffer · **Date:** 2026-10-25
- Bridgewater.
- **Keywords:** Bridgewater

### [Better Search Took This AI Agent From 36% to 98% Accuracy](https://www.youtube.com/watch?v=3Ad73Onx3Aw)
- **Speaker:** Aamir Shakir, Mixedbread · **Date:** 2026-11-03
- *Matched to this video by inference.*
- Mixedbread 36%→98% claim.
- **Keywords:** Mixedbread

### Notebook sections not matched to a video
- Two remaining sections

## Shared themes and disagreements
- Shared: Lexical still matters.

## Glossary
| Term | Definition |
|---|---|
| BM25 | Lexical ranking function |

## Background and context
- BM25 "is a ranking function used by search engines" ([Wikipedia](https://en.wikipedia.org/wiki/Okapi_BM25)).

## References
- Videos: [UM6sFg_jdlE](https://www.youtube.com/watch?v=UM6sFg_jdlE) · [1IdzkRVmWAA](https://www.youtube.com/watch?v=1IdzkRVmWAA) · [CLttOU7n6sI](https://www.youtube.com/watch?v=CLttOU7n6sI) · [J4_jCrTxMkk](https://www.youtube.com/watch?v=J4_jCrTxMkk) · [r9OwPx_HoV0](https://www.youtube.com/watch?v=r9OwPx_HoV0) · [iJVxxxHM_Oc](https://www.youtube.com/watch?v=iJVxxxHM_Oc) · [V-isu4eTHgw](https://www.youtube.com/watch?v=V-isu4eTHgw) · [IN-rb-9WmiY](https://www.youtube.com/watch?v=IN-rb-9WmiY) · [c1hGBoWw20A](https://www.youtube.com/watch?v=c1hGBoWw20A) · [g4SsanB0gMc](https://www.youtube.com/watch?v=g4SsanB0gMc) · [u_jvuCjuvEk](https://www.youtube.com/watch?v=u_jvuCjuvEk) · [3Ad73Onx3Aw](https://www.youtube.com/watch?v=3Ad73Onx3Aw)
- https://en.wikipedia.org/wiki/Okapi_BM25
- Gemini notebook `9b28b7bc-e16d-4449-9527-7caac389ed3f`
- Index: [[README]]
