---
title: "Research: RAG's evolution, latest findings"
note: "[[notes/rags-evolution]]"
date_researched: 2026-10-26
tags: [research, rag, agentic-rag, semantic-search]
---

# RAG's evolution: what newer research adds

Links checked 2026-10-26 with curl. HTTP 200: arxiv.org, www.anthropic.com.

| # | Finding | Source | Date | Takeaway |
|---|---|---|---|---|
| 1 | Contextual Retrieval (adding chunk-specific context before embedding, plus contextual BM25) cut top-20 retrieval failures by 49% (5.7% to 2.9%); adding a reranker cut them by 67% (to 1.9%). | [Anthropic, Introducing Contextual Retrieval](https://www.anthropic.com/engineering/contextual-retrieval) | Sep 19, 2024 | The 'advanced RAG' stage still has big, cheap wins: hybrid search plus reranking. |
| 2 | FRAMES benchmark (multi-hop questions): Gemini-Pro-1.5 reached 0.40 accuracy with no retrieval, 47.4% with BM25 (4 docs), and 0.66 with a multi-step retrieval pipeline. Even with perfect retrieval it reached 72.9%. The multi-step setup needed several sequential model calls per question. | [Krishna et al., Fact, Fetch, and Reason (FRAMES), arXiv 2409.12941](https://arxiv.org/abs/2409.12941) | Sep 2024, revised Jan 2025 | Iterative (agentic) retrieval helps a lot on hard questions, at the cost of latency and calls. |
| 3 | Survey of agentic RAG: output-level metrics (answer correctness, retrieval accuracy) are not enough because intermediate decisions shape results; it calls for benchmarks that score reasoning trajectories and planning. | [Singh et al., Agentic Retrieval-Augmented Generation: A Survey on Agentic RAG, arXiv 2501.09136](https://arxiv.org/abs/2501.09136) | Jan 2025 | Agentic RAG needs per-step evals, same as other agents. |
| 4 | Survey unifying RAG and reasoning: plain RAG falls short on multi-step inference, while reasoning-only approaches hallucinate; systems that interleave search and reasoning reach state-of-the-art on knowledge-intensive benchmarks. | [Li et al., Towards Agentic RAG with Deep Reasoning, arXiv 2507.09477](https://arxiv.org/abs/2507.09477) | Jul 2025 | Confirms the video's direction of travel. |

Rows 1 and 2 are from late 2024 (row 2 revised 2025). They are included because they give the clearest numbers for the stages in the video.

Back to [[notes/rags-evolution]] · [[posts/rags-evolution]]
