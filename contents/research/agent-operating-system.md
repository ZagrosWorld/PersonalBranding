---
title: "Research: Agent operating system, latest findings"
note: "[[notes/agent-operating-system]]"
date_researched: 2026-10-26
tags: [research, agent-os, orchestration, memory]
---

# Agent operating system: what newer research adds

Links checked 2026-10-26 with curl. HTTP 200: arxiv.org, genai.owasp.org, research.google.

| # | Finding | Source | Date | Takeaway |
|---|---|---|---|---|
| 1 | AIOS, a research 'LLM agent operating system', puts a kernel between agents and LLM and tool resources, providing scheduling, context, memory, storage and access control; the authors report up to 2.1x faster execution serving agents built with various frameworks. | [Mei et al., AIOS: LLM Agent Operating System (arXiv 2403.16971, COLM 2025)](https://arxiv.org/abs/2403.16971) | 2025 (COLM) | The video's architecture exists as open-source research, not just a metaphor. |
| 2 | OWASP's GenAI Security Project published a Top 10 for Agentic Applications for 2026, covering risks such as goal hijacking, tool misuse and identity and privilege abuse. | [OWASP GenAI Security Project](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/) | Dec 2025 | Identity, sandboxing and guardrails map directly to the risks security teams will audit. |
| 3 | Independent multi-agent systems amplified errors up to 17.2x, while centralized systems with an orchestrator kept it to 4.4x. | [Google Research, Towards a science of scaling agent systems](https://research.google/blog/towards-a-science-of-scaling-agent-systems-when-and-why-agent-systems-work/) | Dec 2025 | A scheduler or orchestrator layer is also an error-containment layer. |

Confirm the exact OWASP risk names on the page before quoting them.

Back to [[notes/agent-operating-system]] · [[posts/agent-operating-system]]
