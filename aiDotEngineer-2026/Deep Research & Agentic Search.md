---
tags: [ai-engineer, agentic-search, deep-research, bm25, hybrid-search, inference, mcp, aiDotEngineer-2026]
source: https://www.youtube.com/@aiDotEngineer/videos
batch: 41
parent: RAG, Search & Memory
videos: 12
notebook: d7150fe0-9586-4161-822c-0cc9486520a2
updated: 2026-11-03
---

# Deep Research & Agentic Search

## TL;DR
- **Context engineering is "roughly 80% agentic search"** (Elastic). Agents decide when and how to search, rewrite queries and hop across sources, unlike fixed RAG pipelines.
- **BM25 is back.** Lexical search is cheap, fast and easy to inspect. The consensus is hybrid search (vector + BM25 fused with RRF or linear combination), not vector-only.
- **Deep research agents** plan, call web and YouTube tools, cite sources, accept human feedback, and polish drafts with an **evaluator-optimizer loop** exposed via MCP/FastMCP.
- **Inference is a recurring cost.** Prefix caching, quantization and KV-cache compression decide the economics.
- ⚠️ Gemini's answer covered only **4 topics across 5 of the 12 videos**. The other 7 are title-only.

## Key ideas

### 1. Agentic search replaces fixed pipelines
The agent controls retrieval: whether to search, which query to use, and whether to make another hop. Related: [[Is RAG Dead? Retrieval Basics]], [[Retrieval Signals & Agent Graphs]].

### 2. Hybrid lexical + semantic retrieval
BM25 handles literal matches cheaply; vectors handle paraphrase. Fusing the two beats either alone.

### 3. Evaluator-optimizer loops for quality
One LLM writes and another critiques and edits, iterating until the draft passes. The tools are packaged with MCP. Related: [[Autoresearch & Research Agents]].

### 4. Personal "AI Research OS"
Anchoring the agent in personal notes, files and values removes the chore of maintaining a second brain. Related: [[Agent Memory Systems]].

### 5. Serving cost shapes architecture
Every query costs compute, so prefix caching and KV compression are product decisions, not just infrastructure tweaks.

```mermaid
flowchart TD
  U[Research question] --> PL[Planner agent]
  PL -->|decide: search?| AS{Agentic search}
  AS --> BM[BM25 lexical]
  AS --> VS[Vector search]
  BM & VS --> RRF[RRF / linear fusion]
  AS --> WT[Web / YouTube tools via MCP]
  RRF & WT --> CTX[Curated context]
  CTX --> W[Writer LLM]
  W --> EV[Evaluator LLM]
  EV -->|edits| W
  EV -->|pass| OUT[Cited report]
  H[Human feedback] -.-> PL
  subgraph Serving
    PC[Prefix cache] --- KV[KV-cache compression / quantization]
  end
  W -.runs on.-> Serving
```

## Shared themes and disagreements
- **Shared:**
  - Managing scarce resources (compute, tokens, embedding size, memory).
  - Moving from static pipelines to agent-driven workflows.
  - Open-source, production-ready code over theory.
- **Disagreement: semantic vs. lexical.** The field defaults to embeddings, but speakers argue BM25 is faster, cheaper and easier for models to read, so they favor hybrids. The uncovered talk titles (Hornet.dev's "unreasonable effectiveness of BM25", LlamaIndex's "Grep or Embeddings?", Elastic's "Vector Isn't Enough") point the same way, though they are titles only.
- **Disagreement: agent complexity.** Highly autonomous multi-agent systems vs. simple, controlled workflows that keep enterprise clients away from unpredictable behavior.

## Per-video notes
> Speakers and dates come from the metadata. Gemini garbled the names ("Hershel Jan" = Harshul Jain, "Leonei" = Leonie Monigatti, "Mahi" = Mehedi Hassan, "Samrudi/Pauline" = Samridhi / Paul Iusztin).

### [Full Workshop: Build Your Own Deep Research Agents](https://www.youtube.com/watch?v=mYSRn6PC1mc)
- **Speakers:** Louis-François Bouchard, Paul Iusztin, Samridhi · **Date:** 2026-04-20
- Deep research system: plans research, uses web and YouTube analysis tools, cites sources, and takes human-in-the-loop feedback.
- Tools, prompts and resources are exposed through MCP/FastMCP to agents such as Claude.
- An evaluator-optimizer loop iteratively reviews and edits drafts.
- **Keywords:** deep research, MCP, FastMCP, evaluator-optimizer

### [Agentic Search for Context Engineering](https://www.youtube.com/watch?v=ynJyIKwjonM)
- **Speaker:** Leonie Monigatti (Elastic) · **Date:** 2026-05-08
- Context engineering is curating sources into the context window, "roughly 80% agentic search".
- Contrasts fixed RAG with agentic RAG: dynamic search, query rewriting, multi-hop.
- BM25 is efficient, inspectable and cheap compared with heavy embedding models.
- Hybrid search via RRF or linear combination.
- Cites Jimmy Lin's Waterloo group on corpus interaction.
- **Keywords:** context engineering, agentic RAG, BM25, hybrid search

### [Feedback Loops are All You Need](https://www.youtube.com/watch?v=ON5LIT0M4do)
- **Speaker:** Mehedi Hassan (Granola) · **Date:** 2026-05-10
- Match inferred (Gemini: "Product Engineering at Granola").
- Real-time transcription of system and microphone audio, combined with the user's scratchpad, produces accurate notes.
- Philosophy: AI features should integrate smoothly and "not get in your way".
- **Keywords:** product engineering, transcription, Granola

### [Turn 10,994 Notes Into Memory](https://www.youtube.com/watch?v=ZRM_TfEZcIo)
- **Speakers:** Paul Iusztin (Decoding AI) & Louis-François Bouchard (Towards AI) · **Date:** 2026-06-26
- Match inferred: Gemini merged this into the deep-research section as the "AI Research OS".
- The OS is anchored in personal notes, files and values, which removes the friction of organizing a second brain.
- **Keywords:** second brain, personal memory, research OS

### [AI on Your Lakehouse: Context Comes in Shapes, Not Queries](https://www.youtube.com/watch?v=kRkcNOsRyYg)
- **Speaker:** Zach Blumenfeld (Neo4j) · **Date:** 2026-07-23
- Not covered in Gemini's answer (title only).

### [Deep dive on LLM Inference at Scale](https://www.youtube.com/watch?v=y2W4FNAuPEA)
- **Speakers:** Harshul Jain (Audible) & Tanmay Sah (independent) · **Date:** 2026-09-08
- Inference is a recurring operating cost that scales with every query.
- Covers transformer layers, attention and prefix caching (vLLM) for shared tokens.
- Quantization and KV-cache compression shrink memory and allow longer context.
- Includes benchmarks and a decision chart for choosing a serving engine.
- **Keywords:** inference, vLLM, prefix caching, KV cache, quantization

### [The Search Engine for the Agentic Web](https://www.youtube.com/watch?v=59AA5kIoqjA)
- **Speaker:** Will Bryk (Exa) · **Date:** 2026-09-16
- Not covered in Gemini's answer (title only).

### [The unreasonable effectiveness of BM25 for agentic search](https://www.youtube.com/watch?v=fZH97QHHYjY)
- **Speaker:** Jo Kristian Bergum (Hornet.dev) · **Date:** 2026-09-16
- Not covered in Gemini's answer (title only).

### [Grep or Embeddings? Agentic Search Over Company Documents](https://www.youtube.com/watch?v=X4w2Pkz5tDY)
- **Speaker:** George He (LlamaIndex) · **Date:** 2026-10-07
- Not covered in Gemini's answer (title only).

### [Teaching Agents to Search with NVIDIA Data Designer](https://www.youtube.com/watch?v=qFaKvbVc5cE)
- **Speaker:** Dhruv Nathawani (NVIDIA) · **Date:** 2026-10-11
- Not covered in Gemini's answer (title only).

### [Vector Isn't Enough: Hybrid Search & Retrieval](https://www.youtube.com/watch?v=ksjwtQop4os)
- **Speakers:** Jeff Vestal & James Williams (Elastic) · **Date:** 2026-10-11
- Not covered in Gemini's answer (title only).

### [Version-Controlled Search: The Web as It Was](https://www.youtube.com/watch?v=vS2IA9pq0Q4)
- **Speaker:** Ryan Ahern (Exa) · **Date:** 2026-10-19
- Not covered in Gemini's answer (title only).

## Glossary
| Term | Definition |
|---|---|
| Agentic search | An LLM decides when to search, rewrites queries and does multi-hop retrieval |
| BM25 | Lexical ranking function based on term frequency and IDF |
| Hybrid search | Combining lexical and vector results |
| RRF | Reciprocal Rank Fusion: rank-based fusion of result lists |
| Prefix caching | Reusing KV-cache for shared prompt prefixes |
| MCP | Model Context Protocol: an open standard exposing tools, resources and prompts to agents |
| Evaluator-optimizer loop | Generator and critic LLMs iterate on a draft |

## Background and context
- **Prefix caching:** vLLM's design docs describe it as caching "kv-cache blocks of processed requests" and reusing them for requests with the same prefix. They call it "almost a free lunch" that doesn't change outputs; vLLM implements it with hash-based blocks ([vLLM docs](https://docs.vllm.ai/en/latest/design/prefix_caching.html)).
- **BM25:** Okapi BM25 is a ranking function from the probabilistic retrieval framework of the 1970s–80s (Robertson, Spärck Jones and others), a TF-IDF-like function ([Wikipedia](https://en.wikipedia.org/wiki/Okapi_BM25)).

## References
- Videos: see links above (12).
- https://docs.vllm.ai/en/latest/design/prefix_caching.html
- https://en.wikipedia.org/wiki/Okapi_BM25
- Gemini notebook `d7150fe0-9586-4161-822c-0cc9486520a2` (Nabat account)
- Index: [[README]]
