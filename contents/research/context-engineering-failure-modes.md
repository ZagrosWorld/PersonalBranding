---
title: "Research: context engineering, latest findings"
note: "[[notes/context-engineering-failure-modes]]"
date_researched: 2026-10-26
tags: [research, context-engineering, agents]
---

# Context engineering: what newer research adds

Links checked 2026-10-26 (all returned HTTP 200).

| # | Finding | Source | Date | Takeaway |
|---|---|---|---|---|
| 1 | Evaluated 18 LLMs (incl. GPT-4.1, Claude 4, Gemini 2.5, Qwen3): "model performance consistently degrades with increasing input length", even on simple controlled tasks; distractors hurt more as input grows. Code is public. | [Hong, Troynikov, Huber, *Context Rot*, Chroma](https://www.trychroma.com/research/context-rot) · [repo](https://github.com/chroma-core/context-rot) | Jul 14, 2025 | This is the "18 frontier models" study the video cites. |
| 2 | Origin of the four failure-mode names (poisoning, distraction, confusion, clash) and the 46 vs 19 tools example: a quantized Llama 3.1 8B failed "with all 46 tools ... even though the context was well within the 16k context window. But when they only gave the model 19 tools, it succeeded." | [Drew Breunig, *How Long Contexts Fail*](https://www.dbreunig.com/2025/06/22/how-contexts-fail-and-how-to-fix-them.html) · [*How to Fix Your Context*](https://www.dbreunig.com/2025/06/26/how-to-fix-your-context.html) | Jun 22 and 26, 2025 | Credit Breunig when using the 4 names. The tool example is one small model, not all models. |
| 3 | Anthropic frames context as "a critical but finite resource" and good context engineering as finding the smallest set of high-signal tokens. Recommends just-in-time retrieval, compaction, structured note-taking and sub-agents for long tasks. | [Anthropic, *Effective context engineering for AI agents*](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents) | Sep 29, 2025 | A model vendor saying the same thing: less, better context. |
| 4 | Anthropic's API now ships compaction, context editing (tool-result clearing) and a memory tool as first-party features; the cookbook explains when each applies. | [Anthropic cookbook: Memory vs. Compaction vs. Tool Clearing](https://github.com/anthropics/claude-cookbooks/blob/main/tool_use/context_engineering/context_engineering_tools.ipynb) | current (checked Oct 2026) | The video's fixes (compact, prune, move to files) are becoming platform features. |

Back to [[notes/context-engineering-failure-modes]] · [[posts/context-engineering-failure-modes]]
