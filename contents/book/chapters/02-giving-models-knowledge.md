# Chapter 2: Giving models knowledge: RAG, CAG and the web
#chapter #part-i #fundamentals

Part I: Foundations · Level: Fundamentals · Pillars: Business-first AI; Demo vs production · Status: **done**

## Overview
Why models have knowledge gaps and the main ways to fill them: retrieval, cache-augmented generation, and live web access.

## Prerequisites
- [[book/chapters/01-what-agents-are|Ch1: What AI agents are (and are not)]]

## Videos
| Section | Video | Channel | Length | Status |
|---|---|---|---|---|
| 2.1 RAG vs CAG | [[../../notes/rag-vs-cag|RAG vs. CAG: Solving Knowledge Gaps in AI Models]] ([video](https://www.youtube.com/watch?v=HdafI0t3sEY)) | IBM Technology | 15:59 | done |
| 2.2 How RAG evolved toward agentic retrieval | [[../../notes/rags-evolution|RAG's Evolution: From Simple Retrieval to Agentic AI]] ([video](https://www.youtube.com/watch?v=JB2P5Gk23VI)) | IBM Technology | 8:48 | done |
| 2.3 Web access for models | [[../../notes/why-ai-needs-web-access|Why Does AI Need Access to the Web?]] ([video](https://www.youtube.com/watch?v=IRtSdLX_Obw)) | IBM Technology | 19:03 | done |

## Key concepts
_From the chapter notes._
- Knowledge cutoff
- RAG pipeline (retriever, vector DB, generator)
- CAG and KV cache
- Agentic RAG
- Grounding with web search
- **Keyword search:** inverted index, ranked by TF-IDF or BM25. Fast and precise, blind to synonyms and intent ('help Python': code or pet snake?)
- **Semantic search:** embeddings learned from large text corpora; similar meanings sit close together
- **Hybrid search:** keyword precision plus semantic recall. Still the norm
- **Models are snapshots;** knowledge freezes at training cutoff
- **Hallucination here is missing knowledge,** not missing intelligence
- **Agents fail confidently, at scale, very fast,** and errors cascade across agents (purchasing to marketing to finance)

## Related research
- [[research/rag-vs-cag]]
- [[research/rags-evolution]]
- [[research/why-ai-needs-web-access]]

## Posts available
- [[posts/rag-vs-cag]] (LinkedIn, X single, X thread)
- [[posts/rags-evolution]] (LinkedIn, X single, X thread)
- [[posts/why-ai-needs-web-access]] (LinkedIn, X single, X thread)

## See also
- [[book/chapters/03-context-and-memory|Ch3: Context engineering and memory]]

Up: [[book/outline]] · Path: [[study-path]]
