---
title: "Research: RAG vs CAG, latest findings"
note: "[[notes/rag-vs-cag]]"
date_researched: 2026-10-26
tags: [research, rag, cag, long-context]
---

# RAG vs CAG: what newer research adds

Links checked 2026-10-26 (all returned HTTP 200). Numbers are quoted as the source states them.

| # | Finding | Source | Date | Takeaway |
|---|---|---|---|---|
| 1 | The paper that named CAG. Preloads a limited, manageable knowledge base into an extended context and caches runtime parameters; "CAG eliminates retrieval latency and minimizes retrieval errors", with "comparable or superior results with reduced complexity" for constrained knowledge bases. | [Chan et al., *Don't Do RAG: When Cache-Augmented Generation is All You Need for Knowledge Tasks*, arXiv 2412.15605 (ACM Web Conf 2025 companion)](https://arxiv.org/abs/2412.15605) | v1 Dec 2024, published 2025 | CAG is a real option when the knowledge is small and stable, exactly as the video says. |
| 2 | Across 12 datasets and 13,628 questions, long context (LC) answered 56.3% correctly vs 49.0% for RAG, yet "almost 10% can be only answered correctly by RAG". RAG did better on dialogue-based and general queries; chunk-based retrieval lagged summarization-based retrieval. | [Li et al., *Long Context vs. RAG for LLMs: An Evaluation and Revisits*, arXiv 2501.01880](https://arxiv.org/abs/2501.01880) | Jan 2025 | Neither wins everywhere. Measure on your own questions before picking. |
| 3 | Vendor prompt caching makes "preload and reuse" cheap in practice: Anthropic says caching can reduce "costs by up to 90% and latency by up to 85% for long prompts". | [Anthropic, *Prompt caching with Claude*](https://www.anthropic.com/news/prompt-caching) · [current docs](https://platform.claude.com/docs/en/build-with-claude/prompt-caching) | Announced Aug 2024, docs current 2026 | CAG-style setups are now a product feature, not a research trick. Vendor numbers are "up to". |
| 4 | Longer inputs degrade reliability across all 18 models tested, even on simple tasks. | [Chroma, *Context Rot*](https://www.trychroma.com/research/context-rot) | Jul 14, 2025 | The cost of "load everything": the model may not use it well. Links to [[research/context-engineering-failure-modes]]. |

## How this changes the video's message
- The video's "32K to 100K tokens is typical" figure is dated. Windows are much larger now, but finding #4 shows bigger windows don't mean better use of them.
- Finding #2 backs the video's "it depends" with data: test both on your own question set.

Back to [[notes/rag-vs-cag]] · [[posts/rag-vs-cag]]
