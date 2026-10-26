---
title: "Posts: RAG vs CAG"
note: "[[notes/rag-vs-cag]]"
research: "[[research/rag-vs-cag]]"
pillars: [business-first-ai, demo-vs-production]
status: draft, needs Mahdi's review and [FILL]s
---

# Posts: RAG vs CAG

Credit line (use in every version): *Idea from IBM Technology's "RAG vs. CAG: Solving Knowledge Gaps in AI Models": https://www.youtube.com/watch?v=HdafI0t3sEY*

## LinkedIn

**Hook options**
1. "Should we use RAG?" is the wrong first question.
2. Not every AI assistant needs a vector database.
3. The cheapest retrieval system is the one you don't build.

**Post (≈205 words)**

> "Should we use RAG?" is the wrong first question.
>
> The better one: how big is the knowledge, and how often does it change?
>
> I watched IBM Technology's breakdown of RAG vs CAG this week. It's a clean way to frame a choice teams often make by habit.
>
> RAG fetches a few relevant chunks for each question.
> CAG loads all the knowledge into the model's context once and reuses it.
>
> My short version:
> → Large or fast-changing knowledge, or you need citations: RAG.
> → Small, stable knowledge where speed matters: CAG can be simpler and faster.
> → Long sessions on one case: retrieve the subset, then keep it loaded.
>
> Two things newer research adds:
> 1. In a 2025 study across 12 datasets, long context beat RAG overall (56.3% vs 49.0% correct), yet almost 10% of questions could only be answered by RAG. Neither wins everywhere.
> 2. Chroma tested 18 models in 2025 and found reliability drops as input gets longer. "Just load everything" has a cost too.
>
> So we don't pick by fashion. We pick by test: [FILL: how your team compares options, e.g. "50 real questions, both setups, same scoring"].
>
> What's in your knowledge base: 200 pages or 2 million?
>
> Video: https://www.youtube.com/watch?v=HdafI0t3sEY
> Study: https://arxiv.org/abs/2501.01880
> Context Rot: https://www.trychroma.com/research/context-rot

**Hashtags:** #RAG #LLM #AIEngineering #GenerativeAI

## X single post

**Hook options**
1. Not every AI assistant needs a vector database.
2. RAG or CAG? Ask how big and how fresh your knowledge is first.

**Post (≈235 chars)**
> Not every AI assistant needs a vector database.
> Small, stable docs: load them once and cache (CAG).
> Huge, changing docs or citations: retrieve (RAG).
> Clear explainer from IBM Technology: https://www.youtube.com/watch?v=HdafI0t3sEY
> #RAG

## X thread (6 posts)

**Hook options**
1. "Should we use RAG?" is the wrong first question. 🧵
2. RAG vs CAG in 6 posts, with what newer research says. 🧵

1/ "Should we use RAG?" is the wrong first question.
Ask: how big is the knowledge, and how often does it change? 🧵

2/ RAG: index your docs, fetch 3-5 relevant chunks per question, answer from those.
Scales to millions of docs. Only as good as the retriever.

3/ CAG: load all the docs into context once, cache the model's state, answer every question from it.
No retrieval step, so faster. Capped by the window, and recompute when data changes.

4/ Rule of thumb:
Small + stable + speed matters → CAG
Big, changing, or needs citations → RAG
Long sessions on one case → retrieve, then keep it loaded

5/ Newer data: a 2025 study over 12 datasets found long context beat RAG overall, but ~10% of questions were only answered by RAG.
https://arxiv.org/abs/2501.01880
Test both on your own questions.

6/ Credit: IBM Technology, "RAG vs. CAG: Solving Knowledge Gaps in AI Models"
https://www.youtube.com/watch?v=HdafI0t3sEY

**Hashtags (X):** #RAG #LLM

## Visual suggestion
A two-column card: left "RAG: fetch what you need" (docs → index → top-k → LLM), right "CAG: load once, reuse" (docs → KV cache → LLM), with the decision tree from [[notes/rag-vs-cag]] underneath. Export the Mermaid diagram or redraw it in Canva at 1200×1500.

## Best posting time
- LinkedIn: Tue-Thu, 11:30 Tehran time (09:00 CET for Europe), or 17:30 Tehran time (09:00 US Eastern) if US hiring managers are the main audience. [FILL: where most of your target audience is]
- X: same days, 17:30-19:30 Tehran time (morning in US East).
