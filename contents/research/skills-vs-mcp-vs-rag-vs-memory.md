---
title: "Research: Skills vs MCP vs RAG vs memory, latest findings"
note: "[[notes/skills-vs-mcp-vs-rag-vs-memory]]"
date_researched: 2026-10-26
tags: [research, agent-skills, mcp, rag]
---

# Skills vs MCP vs RAG vs memory: what newer research adds

Links checked 2026-10-26 with curl. HTTP 200: agentskills.io, arxiv.org, www.linuxfoundation.org, www.trychroma.com.

| # | Finding | Source | Date | Takeaway |
|---|---|---|---|---|
| 1 | Anthropic published Agent Skills as an open standard (specification and reference SDK at agentskills.io). A skill is a folder with a SKILL.md file plus optional scripts and resources, loaded progressively. | [Agent Skills overview (agentskills.io)](https://agentskills.io/home) | Dec 18, 2025 | Skills are portable across tools, not a single vendor feature. |
| 2 | The Linux Foundation formed the Agentic AI Foundation with MCP, goose and AGENTS.md as founding projects; more than 10,000 MCP servers had been published. | [Linux Foundation press release](https://www.linuxfoundation.org/press/linux-foundation-announces-the-formation-of-the-agentic-ai-foundation) | Dec 9, 2025 | MCP is now neutral, foundation-run infrastructure. |
| 3 | Chroma tested 18 LLMs and found performance consistently drops as input length grows, even on simple controlled tasks. | [Chroma, Context Rot](https://www.trychroma.com/research/context-rot) | Jul 14, 2025 | Evidence for the video's warning against dumping everything into context. |
| 4 | Mem0's memory layer reported a 26% relative accuracy gain over OpenAI's memory on the LOCOMO benchmark (LLM-as-judge), and versus full-context, 91% lower p95 latency and over 90% lower token cost. | [Chhikara et al., Mem0, arXiv 2504.19413](https://arxiv.org/abs/2504.19413) | Apr 2025 | Distilled memory beats replaying history. Vendor-authored; treat as a claim to test. |

Row 4 is written by the Mem0 team about its own product.

Back to [[notes/skills-vs-mcp-vs-rag-vs-memory]] · [[posts/skills-vs-mcp-vs-rag-vs-memory]]
