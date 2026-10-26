---
title: "Research: Agentic AI frameworks, latest findings"
note: "[[notes/agentic-ai-frameworks]]"
date_researched: 2026-10-26
tags: [research, frameworks, langgraph, crewai]
---

# Agentic AI frameworks: what newer research adds

Links checked 2026-10-26 with curl. HTTP 200: devblogs.microsoft.com, www.anthropic.com, www.langchain.com. Not 200 to my script: www.gartner.com (403); content confirmed via web search, open in a browser before citing.

| # | Finding | Source | Date | Takeaway |
|---|---|---|---|---|
| 1 | Microsoft Agent Framework 1.0 reached GA for .NET and Python as the unified successor to Semantic Kernel and AutoGen; AutoGen now gets only critical fixes and security patches. | [Microsoft Agent Framework blog, Version 1.0](https://devblogs.microsoft.com/agent-framework/microsoft-agent-framework-version-1-0/) | Apr 3, 2026 | For new builds, the video's AutoGen picks point to Agent Framework now. |
| 2 | LangChain 1.0 and LangGraph 1.0 shipped; create_agent is built on the LangGraph runtime. | [LangChain blog](https://www.langchain.com/blog/langchain-langgraph-1dot0) | Oct 2025 | Stable APIs matter for the production category. |
| 3 | Gartner predicts over 40% of agentic AI projects will be canceled by end of 2027 and estimates only about 130 of thousands of agentic AI vendors are real. | [Gartner press release](https://www.gartner.com/en/newsroom/press-releases/2025-06-25-gartner-predicts-over-40-percent-of-agentic-ai-projects-will-be-canceled-by-end-of-2027) | Jun 25, 2025 | Many 'autonomous' use cases are better as workflows. Start predictable. |
| 4 | Anthropic's guidance separates workflows (LLMs and tools on predefined code paths) from agents (LLMs directing their own process) and recommends the simplest solution, adding complexity only when needed. | [Anthropic, Building effective agents](https://www.anthropic.com/engineering/building-effective-agents) | Dec 19, 2024 | Same split as the video's first two categories. Older than 2025, included as the reference. |

The video's 'agent framework' line refers to Microsoft Agent Framework (Semantic Kernel + AutoGen).

Back to [[notes/agentic-ai-frameworks]] · [[posts/agentic-ai-frameworks]]
