---
title: "Posts: RAG's evolution"
note: "[[notes/rags-evolution]]"
research: "[[research/rags-evolution]]"
pillars: [business-first-ai, evals-and-reliability]
status: draft, needs Mahdi's review and [FILL]s
---

# Posts: RAG's evolution

Credit line: *Idea from IBM Technology's "RAG's Evolution: From Simple Retrieval to Agentic AI": https://www.youtube.com/watch?v=JB2P5Gk23VI*

## LinkedIn

**Hook options**
1. The hardest part of AI isn't generating answers. It's deciding what to look at.
2. Your RAG is only as good as its search.
3. Five stages of search, from BM25 to agents. Most teams are stuck at stage four.

**Post (≈191 words)**

> The hardest part of AI isn't generating answers. It's deciding what to look at.
>
> IBM Technology has a clear video on how retrieval grew up:
>
> 1. Keyword search: fast, precise, no idea what you mean.
> 2. Semantic search: embeddings, so 'espresso' sits near 'coffee'.
> 3. Hybrid: both together. Still the default.
> 4. RAG: search first, then let the model answer with sources.
> 5. Agentic RAG: the agent decides whether to search, where, what to ask, and when it has enough.
>
> Two findings worth knowing if you run RAG in production:
>
> → Anthropic's Contextual Retrieval work cut retrieval failures by 49% with better chunk context and hybrid search, and by 67% with a reranker added. Stage-four basics still pay.
>
> → On Google's FRAMES multi-hop benchmark, a model scored 0.40 with no retrieval and 0.66 with multi-step retrieval. But that meant several model calls in a row per question.
>
> So agentic RAG isn't free. It trades latency and cost for accuracy on hard questions.
>
> My rule of thumb: [FILL: when you move a use case from fixed RAG to agentic retrieval].
>
> Which stage is your search at today?
>
> Video: https://www.youtube.com/watch?v=JB2P5Gk23VI

**Hashtags:** #RAG #AIEngineering #GenerativeAI #AIAgents

## X single post

**Hook options**
1. Your RAG is only as good as its search.
2. The hard part of AI isn't generation. It's deciding what to look at.

**Post (236 chars)**
> Your RAG is only as good as its search.
> Adding a reranker cut retrieval failures 67% in Anthropic's tests. Fix the boring part first.
> Good history of search to agentic RAG from IBM Technology: https://www.youtube.com/watch?v=JB2P5Gk23VI

## X thread (7 posts)

**Hook options**
1. From BM25 to agentic RAG in 7 posts. 🧵
2. Why your RAG gives bad answers: the search. 🧵

1/ From keyword search to agentic RAG in 7 posts. 🧵

2/ Keyword search (BM25): matches words, not meaning. 'help Python': code or a pet snake?

3/ Semantic search: embeddings put 'espresso' near 'coffee'. Hybrid search combines both and is still the default.

4/ RAG: search first, add results to the prompt, answer with sources. No retraining.
But the answer is only as good as the search.

5/ Advanced RAG: rerank, rewrite queries. Anthropic saw retrieval failures drop 67% with contextual retrieval plus a reranker.

6/ Agentic RAG: retrieval becomes a tool. The agent decides if, where, what and when to stop.
On FRAMES, multi-step retrieval took a model from 0.40 to 0.66. More calls, more latency.

7/ Video: https://www.youtube.com/watch?v=JB2P5Gk23VI
FRAMES: https://arxiv.org/abs/2409.12941

**Hashtags (X):** #RAG #AI

## Visual suggestion
A five-step staircase: keyword, semantic, hybrid, RAG, agentic RAG. Label the last step 'more accurate, more calls'.

## Best posting time
- LinkedIn: Tue-Thu, 11:30 Tehran time (09:00 CET) or 17:30 Tehran time (09:00 US Eastern). [FILL: main audience region]
- X: 17:30-19:30 Tehran time.
