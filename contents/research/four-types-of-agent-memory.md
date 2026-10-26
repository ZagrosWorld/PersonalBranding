---
title: "Research: Four types of agent memory, latest findings"
note: "[[notes/four-types-of-agent-memory]]"
date_researched: 2026-10-26
tags: [research, agent-memory, coala, working-memory]
---

# Four types of agent memory: what newer research adds

Links checked 2026-10-26 with curl. HTTP 200: agentskills.io, arxiv.org, www.trychroma.com.

| # | Finding | Source | Date | Takeaway |
|---|---|---|---|---|
| 1 | CoALA proposes a framework for language agents with modular memory (working plus long-term episodic, semantic and procedural), a structured action space and a decision loop. | [Sumers, Yao, Narasimhan, Griffiths, Cognitive Architectures for Language Agents, arXiv 2309.02427](https://arxiv.org/abs/2309.02427) | 2023 (TMLR 2024) | The source of the video's four types. Older than 2025, included as the primary reference. |
| 2 | Chroma tested 18 LLMs and found performance consistently declines as input length grows, even on simple controlled tasks. | [Chroma, Context Rot](https://www.trychroma.com/research/context-rot) | Jul 14, 2025 | Supports the video's point that working memory is capped in practice, not only by window size. |
| 3 | Agent Skills became an open standard: a skill is a folder with SKILL.md plus optional scripts and resources, loaded progressively. | [Agent Skills overview (agentskills.io)](https://agentskills.io/home) | Dec 18, 2025 | Procedural memory now has a portable format. |
| 4 | Mem0 reported a 26% relative accuracy gain over OpenAI's memory on LOCOMO, and versus full-context, 91% lower p95 latency and over 90% lower token cost. | [Chhikara et al., Mem0, arXiv 2504.19413](https://arxiv.org/abs/2504.19413) | Apr 2025 | Distilled episodic memory beats replaying transcripts. Vendor-authored. |

The '100 tokens per skill' figure is the speaker's estimate.

Back to [[notes/four-types-of-agent-memory]] · [[posts/four-types-of-agent-memory]]
