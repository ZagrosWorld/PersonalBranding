---
tags: [ai-engineer, rag, chunking, agentic-search, quantization, enterprise-search, aiDotEngineer-2026]
source: https://www.youtube.com/@aiDotEngineer/videos
batch: 40
parent: RAG, Search & Memory
videos: 12
notebook: 9b28b7bc-e16d-4449-9527-7caac389ed3f
updated: 2026-11-03
---

# Is RAG Dead? Retrieval Basics

## TL;DR
- RAG isn't dead. Naive "retrieve-then-generate" is fading, and retrieval has become core infrastructure for agents.
- No single chunk size wins; results depend on the query. Using multiple chunking strategies and merging them with RRF reportedly gives **20–40% more recall** (AI21).
- Prompting models to write **one descriptive sentence** instead of stuffing keywords gives better semantic queries. Good harnesses mix overview search, semantic search and grep.
- RL-trained search sub-agents scale with compute and reportedly cut tokens **30–50%** (SID.ai).
- Long context costs about $10 per query vs. cents for retrieval and dilutes attention. Hybrid approaches win.
- Enterprise retrieval requires permissions: Bridgewater's vault holds **100M+ permissioned documents**.

## Key ideas

### 1. Chunking is lossy compression
Fixed 512-token chunks with overlap trade broad context for detail. Indexing at several granularities and fusing the results with RRF is a cheap fix. Related: [[Open RAG & Personalization]].

### 2. Teach agents to search
LLMs write poor keyword queries. Ask for a concise descriptive sentence instead, show the agent early results so it learns the corpus vocabulary, and combine overview search, semantic search and grep. Related: [[Deep Research & Agentic Search]].

### 3. RL for search
Hand-built pipelines (BM25, query rewriting, rerankers) can be replaced by RL-trained sub-agents in verifiable environments. These set metadata filters themselves, in an AlphaZero-like way.

### 4. Lexical search at web scale is hard
Inverted indexes, compressed posting lists and early-discard scoring can make web-scale text search more expensive than vector search.

### 5. Controlled harnesses and permissions
Watershed's coding agents get scoped primitives and deterministic final outputs. Bridgewater's AI analyst respects document-level permissions.

### 6. Compression at the edge
1–2-bit quants with key layers kept at 16-bit; new attention variants (MLA, sparse attention) complicate the process. The goal is frontier-class intelligence on phones.

```mermaid
flowchart LR
  Q[User / agent question] --> F[Query as 1 descriptive sentence]
  F --> O[Overview search]
  F --> S[Semantic search]
  F --> G[grep / lexical]
  subgraph Index
    C1[Chunks 256] & C2[Chunks 512] & C3[Chunks 2k]
  end
  S --> C1 & C2 & C3
  C1 & C2 & C3 --> RRF[Reciprocal Rank Fusion]
  O & G & RRF --> P{Permission filter}
  P --> CTX[Context window]
  CTX --> LLM
  RL[RL-trained search sub-agent] -.replaces hand-tuned pipeline.-> F
```

## Shared themes and disagreements
- **Shared:**
  - Retrieval evolved rather than died.
  - Agents need controlled harnesses and permission boundaries.
  - Local and edge AI for privacy.
- **Disagreement: long context vs. retrieval.** Long context helps global reasoning, but cost and attention dilution push speakers toward hybrids.
- **Disagreement: lexical vs. semantic.** Vector search dominates the buzz, but web-scale lexical search and hybrid sparse-dense pipelines remain hard, and models write poor keyword queries without guidance.

## Per-video notes
> Gemini named few speakers and returned 12 sections that don't map one-to-one onto the 12 videos. Matches marked **inferred** are judged from content. One Gemini section ("The New Hire Theory of AI Agents": treat agents like smart first-day hires, with domain experts curating the knowledge) could not be matched confidently. Speakers and dates come from the metadata.

### [RAG is dead, right??](https://www.youtube.com/watch?v=UM6sFg_jdlE)
- **Speaker:** Kuba Rogut (Turbopuffer) · **Date:** 2026-06-09
- Match inferred (Gemini: "High-Scale Semantic Search and Context Engineering").
- Search volume hit an inflection point in late 2025/2026; context engineering has replaced first-generation RAG.
- Adding semantic search to coding tools raised answer accuracy by 12–24%.
- Filter large corpora down to the relevant subset before it enters the context window.
- **Keywords:** context engineering, turbopuffer, semantic search

### [How we taught agents to use good retrieval](https://www.youtube.com/watch?v=1IdzkRVmWAA)
- **Speaker:** Hanna Lichtenberg (Mixedbread AI) · **Date:** 2026-07-07
- Match inferred (Gemini: "Building Precise Search Agents").
- LLMs write keyword or grep-style queries that confuse semantic search.
- Asking for "one concise descriptive sentence" avoids BM25-style keyword stuffing.
- Combine overview search, semantic search and grep.
- Showing early results teaches the agent the corpus vocabulary.
- **Keywords:** query formulation, agentic search, harness

### [Respect The Process](https://www.youtube.com/watch?v=CLttOU7n6sI)
- **Speaker:** Andrew Dumit (Watershed Technology) · **Date:** 2026-07-07
- Sustainability work involves expert judgment, e.g. allocating carbon across co-products.
- Free-running agent code brings operational risk.
- The harness provides scoped primitives and keeps control of execution.
- Deterministic outcomes let non-coders validate the results.
- **Keywords:** harness, process control, sustainability

### [Compression at the Edge](https://www.youtube.com/watch?v=J4_jCrTxMkk)
- **Speakers:** Panel: NVIDIA, Unsloth, Hugging Face, Ollama · **Date:** 2026-08-07
- 1–2-bit quants with key layers at 16-bit run huge models locally (~76% accuracy cited).
- Compression is "artisanal": the layer choice balances latency and quality.
- MLA and sparse attention complicate compression.
- Goal: frontier intelligence on phones, with local control and privacy.
- **Keywords:** quantization, edge AI, Unsloth, Ollama

### [Stop Chunking Like It's 2022](https://www.youtube.com/watch?v=r9OwPx_HoV0)
- **Speaker:** Yuval Belfer (AI21 Labs) · **Date:** 2026-09-16
- Retrieval has become infrastructure, not obsolete.
- Fixed chunking is lossy: it loses either context or nuance.
- Indexing the same data at several chunk sizes shows no size dominates; it depends on the query.
- Multi-strategy chunking plus RRF reportedly gives 20–40% recall gains.
- **Keywords:** chunking, RRF, recall

### [Where RL Will Take Search](https://www.youtube.com/watch?v=iJVxxxHM_Oc)
- **Speaker:** Maximilian-David Rumpf (SID.ai) · **Date:** 2026-09-16
- Gemini attributes this to the "CEO/Founder of Citing", likely a mistranscription of SID.
- Hand-built pipelines (BM25, rewriting, rerankers) are slow and costly with general LLMs.
- RL-trained sub-agents scale with compute and cut tokens 30–50%.
- Verifiable environments let models learn search strategies and filters, like AlphaZero.
- **Keywords:** reinforcement learning, search agents, verifiable environments

### [Connect AI to Billions of Legal Documents](https://www.youtube.com/watch?v=V-isu4eTHgw)
- **Speakers:** Simon Eskildsen (turbopuffer) & Jacob Lauritzen (Legora) · **Date:** 2026-09-16
- Match inferred, low confidence (Gemini: "Megacrash Course in Text Search").
- Lexical search relies on inverted indexes, dictionary lookups and compressed posting lists.
- Intersecting posting lists needs early-discard scoring.
- At web scale, text search can cost more than vector search.
- **Keywords:** inverted index, posting lists, lexical search

### [Pinecone 2.0](https://www.youtube.com/watch?v=IN-rb-9WmiY)
- **Speaker:** Edo Liberty (Pinecone) · **Date:** 2026-09-16
- Not covered in Gemini's answer (title only).

### [Weight Folding, CUDA Streams, and the Bug That Made My Model Speak Backwards](https://www.youtube.com/watch?v=c1hGBoWw20A)
- **Speaker:** Filip Makraduli · **Date:** 2026-09-19
- Possibly Gemini's "Research Journey in Transformers & Retrieval" section (low confidence). It describes moving transformer research into vLLM and Hugging Face, plus rerankers and embeddings. Otherwise not covered (title only).

### [Large clusters for small models](https://www.youtube.com/watch?v=g4SsanB0gMc)
- **Speaker:** Daniel Svonava (Superlinked) · **Date:** 2026-09-19
- Match inferred (Gemini: "Self-Hosting Small Open Models").
- Fully open (Apache 2.0) stack with a shared central queue and worker side-channels.
- Self-hosted small models produce thousands of tokens per second per GPU.
- Autoresearch loops train retrieval LoRAs for under $1.
- **Keywords:** self-hosting, small models, LoRA

### [Can Your AI Analyst Keep a Secret?](https://www.youtube.com/watch?v=u_jvuCjuvEk)
- **Speakers:** Aaron Linsky (Bridgewater) & Nikhil Benesch (turbopuffer) · **Date:** 2026-10-25
- Bridgewater has 50 years of encoding market understanding, from legal pads to Scala and Python to machines.
- Research circle: perception, hypothesis, investigation, systemization, trading.
- Data: Delorean (macro time series) and a vault of 100M+ permission-controlled documents.
- Gemini names "Nick Hill (CTO)" as co-speaker; the metadata says Nikhil Benesch.
- **Keywords:** permissions, enterprise search, Bridgewater

### [Better Search Took This AI Agent From 36% to 98% Accuracy](https://www.youtube.com/watch?v=3Ad73Onx3Aw)
- **Speaker:** Aamir Shakir (Mixedbread) · **Date:** 2026-11-03
- Match inferred (Gemini: "Visual Grounding and Agentic Search").
- Layout-aware retrieval finds tables (e.g. Intel Foundry segment revenue) and bounding boxes.
- Bounding boxes let agents cite exact sources.
- Complex qualitative questions trigger multi-page agentic search.
- **Keywords:** visual grounding, bounding boxes, citations

## Glossary
| Term | Definition |
|---|---|
| RRF | Reciprocal Rank Fusion: merges ranked lists by summing 1/(k + rank) |
| Chunking | Splitting documents into retrieval units |
| Agentic search | An LLM iteratively plans and runs search calls |
| Context engineering | Deciding what goes into the context window |
| Quantization | Lowering weight precision to shrink models |
| Posting list | The list of documents containing a term in an inverted index |

## Background and context
- **RRF:** Elastic's docs describe Reciprocal Rank Fusion as "a method for combining multiple result sets with different relevance indicators into a single result set" that "requires no tuning". Each document scores Σ 1/(k + rank) across result sets, which is why it suits multi-chunk-size fusion ([Elastic docs](https://www.elastic.co/docs/reference/elasticsearch/rest-apis/reciprocal-rank-fusion)).

## References
- Videos: [UM6sFg_jdlE](https://www.youtube.com/watch?v=UM6sFg_jdlE) · [1IdzkRVmWAA](https://www.youtube.com/watch?v=1IdzkRVmWAA) · [CLttOU7n6sI](https://www.youtube.com/watch?v=CLttOU7n6sI) · [J4_jCrTxMkk](https://www.youtube.com/watch?v=J4_jCrTxMkk) · [r9OwPx_HoV0](https://www.youtube.com/watch?v=r9OwPx_HoV0) · [iJVxxxHM_Oc](https://www.youtube.com/watch?v=iJVxxxHM_Oc) · [V-isu4eTHgw](https://www.youtube.com/watch?v=V-isu4eTHgw) · [IN-rb-9WmiY](https://www.youtube.com/watch?v=IN-rb-9WmiY) · [c1hGBoWw20A](https://www.youtube.com/watch?v=c1hGBoWw20A) · [g4SsanB0gMc](https://www.youtube.com/watch?v=g4SsanB0gMc) · [u_jvuCjuvEk](https://www.youtube.com/watch?v=u_jvuCjuvEk) · [3Ad73Onx3Aw](https://www.youtube.com/watch?v=3Ad73Onx3Aw)
- https://www.elastic.co/docs/reference/elasticsearch/rest-apis/reciprocal-rank-fusion
- Gemini notebook `9b28b7bc-e16d-4449-9527-7caac389ed3f` (Nabat account)
- Index: [[README]]
