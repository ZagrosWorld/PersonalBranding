---
title: "Note: RAG vs. CAG"
source: "[[sources/rag-vs-cag]]"
video: https://www.youtube.com/watch?v=HdafI0t3sEY
channel: IBM Technology
category: "[[topics/knowledge-and-retrieval]]"
pillars: [business-first-ai, demo-vs-production]
tags: [rag, cag, kv-cache, long-context, architecture]
---

# RAG vs. CAG: when to fetch knowledge and when to preload it

#rag #cag #kvcache #longcontext #aiarchitecture

**Category:** [[topics/knowledge-and-retrieval]] · **Pillars:** business-first AI, demo vs production
**Related:** [[notes/context-engineering-failure-modes]] (preloading everything = more context to rot) · [[notes/benchmarks-vs-reality]] (latency vs accuracy trade-off) · [[research/rag-vs-cag]] · [[posts/rag-vs-cag]]

## Summary
LLMs don't know what wasn't in their training data. Two ways to fix that: **RAG** retrieves a few relevant chunks per question from a vector index; **CAG** loads the whole knowledge base into the context once, caches the model's internal state (the KV cache), and answers every question from it. The choice comes down to *when and how knowledge is processed*. RAG wins on scale, freshness and citations. CAG wins on latency and simplicity when the knowledge is small and stable. Often the best answer is both.

## Key ideas
- **RAG is two phases.** Offline: chunk docs, embed, store in a vector DB. Online: embed the question, similarity search, put top-k chunks (the speaker says "three to five passages") in the prompt.
- **RAG is modular.** Swap the vector DB, the embedding model or the LLM without rebuilding.
- **CAG preloads everything** in one forward pass and keeps the KV cache, so the model "has already read" the docs.
- **Accuracy:** RAG is only as good as its retriever. CAG guarantees the facts are present but leaves the model to find them, and it may mix in unrelated info.
- **Latency:** CAG is lower (no retrieval step).
- **Scale:** RAG scales to millions of docs; CAG is capped by the context window.
- **Freshness:** RAG updates incrementally; CAG must recompute the cache when data changes.
- **Rule of thumb from the video:** RAG for large, changing, citation-heavy knowledge; CAG for a fixed set that fits in the window when speed matters; hybrid (retrieve a subset, then cache it as working memory) for complex follow-up sessions.

## The three scenarios
| Scenario | Video's answer | Why |
|---|---|---|
| IT help desk bot, 200-page manual, updated a few times a year | CAG | Small, static, speed matters |
| Legal research over thousands of changing cases, needs citations | RAG | Huge, dynamic, citations |
| Clinical decision support with follow-up questions | Both | Retrieve the patient subset, then cache it for the session |

## Diagram
```mermaid
flowchart LR
  Q[User question]
  subgraph RAG
    D1[Docs] --> C1[Chunk + embed] --> V[(Vector DB)]
    Q --> R[Retriever] --> V --> K[Top-k chunks] --> L1[LLM]
  end
  subgraph CAG
    D2[All docs] --> P[One forward pass] --> KV[(KV cache)]
    Q --> L2[LLM + KV cache]
    KV --> L2
  end
```

```mermaid
flowchart TD
  A{Knowledge fits in the context window?} -- No --> RAG[Use RAG]
  A -- Yes --> B{Changes often or needs citations?}
  B -- Yes --> RAG
  B -- No --> C{Latency critical?}
  C -- Yes --> CAG[Use CAG]
  C -- No --> E[Either. Start simple]
  RAG --> F{Long follow-up sessions on a subset?}
  F -- Yes --> H[Hybrid: retrieve, then cache]
```

## Notable quotes
- "So the fundamental distinction between RAG and CAG comes down to when and how knowledge is processed." [▶ 6:52](https://www.youtube.com/watch?v=HdafI0t3sEY&t=412s)
- "If the retriever works well, then it actually shields the LLM from receiving irrelevant information." [▶ 8:21](https://www.youtube.com/watch?v=HdafI0t3sEY&t=501s)
- (On the clinical case) "Both." [▶ 14:21](https://www.youtube.com/watch?v=HdafI0t3sEY&t=861s)

## Caveats to flag when posting
- The video says typical context windows are "32,000 to 100,000 tokens". That is dated; many 2025-2026 models offer far more. Don't repeat it as current. See [[research/rag-vs-cag]].
- Bigger windows don't remove the trade-off: see context rot in [[notes/context-engineering-failure-modes]].

## Mahdi's angle (needs [FILL])
- Which of these patterns has your team shipped, and what made you pick it? [FILL]
