---
title: "Note: RAG's evolution"
source: "[[sources/rags-evolution]]"
video: https://www.youtube.com/watch?v=JB2P5Gk23VI
channel: IBM Technology
category: "[[book/chapters/02-giving-models-knowledge]]"
pillars: [business-first-ai, evals-and-reliability]
tags: [rag, agentic-rag, semantic-search, hybrid-search, reranking, retrieval]
---

# From keyword search to agentic RAG: the hard part is deciding what to look at

#rag #agenticrag #semanticsearch #hybridsearch #reranking #retrieval

**Chapter:** [[book/chapters/02-giving-models-knowledge]] · **Pillars:** business first ai, evals and reliability
**Related:** [[notes/rag-vs-cag]] · [[notes/why-ai-needs-web-access]] · [[notes/skills-vs-mcp-vs-rag-vs-memory]] · [[research/rags-evolution]] · [[posts/rags-evolution]]

## Summary
Search grew up in steps. Keyword search (inverted indices, TF-IDF, BM25) matches words but not meaning. Semantic search uses learned embeddings so 'espresso' lands near 'coffee', and hybrid systems combine both. LLMs predict text from training data, so they don't know today's facts or your documents. RAG fixes that by searching first and adding results to the prompt, which gives citations and fresh knowledge without retraining. Advanced RAG added rerankers, query rewriting and hybrid retrieval, but the pipeline was still fixed. Agentic RAG makes retrieval a tool: the agent decides whether to search, where, what to ask, and when it has enough.

## Key ideas
- **Keyword search:** inverted index, ranked by TF-IDF or BM25. Fast and precise, blind to synonyms and intent ('help Python': code or pet snake?).
- **Semantic search:** embeddings learned from large text corpora; similar meanings sit close together.
- **Hybrid search:** keyword precision plus semantic recall. Still the norm.
- **LLMs don't retrieve facts,** they predict likely tokens; knowledge is frozen at training time.
- **Naive RAG:** embed documents offline, retrieve once, pass to the model. 'The answer is only as good as the search itself.'
- **Advanced RAG:** rerankers, query rewriting and expansion, hybrid retrieval. More accurate, still static.
- **Agentic RAG:** the agent decides if retrieval is needed, where to search, which questions to ask, and when to stop; it can compare sources, validate claims and iterate.

## Diagrams
```mermaid
flowchart LR
  K[Keyword search: BM25] --> S[Semantic search: embeddings] --> H[Hybrid] --> R[Naive RAG: retrieve once] --> A[Advanced RAG: rerank, rewrite] --> G[Agentic RAG: retrieval as a tool]
```

```mermaid
flowchart TB
  Q[Question] --> D{Need retrieval?}
  D -- no --> ANS[Answer]
  D -- yes --> W[Pick source + write query] --> RET[Retrieve] --> C{Enough? Consistent?}
  C -- no --> W
  C -- yes --> ANS
```

## Notable quotes
- "Well, what if I told you search engines don't actually understand your questions?" [▶ 0:02](https://www.youtube.com/watch?v=JB2P5Gk23VI&t=2s)
- "The answer is only as good as the search itself." [▶ 5:47](https://www.youtube.com/watch?v=JB2P5Gk23VI&t=347s)
- "Retrieval is no longer fixed; it's a tool invoked as part of reasoning." [▶ 7:48](https://www.youtube.com/watch?v=JB2P5Gk23VI&t=468s)
- "And the hardest part of AI isn't generation; it's deciding what to look at." [▶ 8:20](https://www.youtube.com/watch?v=JB2P5Gk23VI&t=500s)

## Mahdi's angle (needs [FILL])
- Which stage is your RAG at, and what made you move (or not) to the next? [FILL]
- What's the first retrieval metric you'd track? [FILL: real practice]

Source: [[sources/rags-evolution]] · Back to [[book/outline]]
