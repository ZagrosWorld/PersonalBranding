---
title: "Research: LangChain vs LangGraph, latest findings"
note: "[[notes/langchain-vs-langgraph]]"
date_researched: 2026-10-26
tags: [research, langchain, langgraph, frameworks]
---

# LangChain vs LangGraph: what newer research adds

Links checked 2026-10-26 with curl. HTTP 200: devblogs.microsoft.com, www.langchain.com.

| # | Finding | Source | Date | Takeaway |
|---|---|---|---|---|
| 1 | LangChain 1.0 and LangGraph 1.0 shipped as stable releases. LangChain's new create_agent API is built on the LangGraph runtime, so the two are now layers of one stack rather than alternatives. | [LangChain blog, LangChain and LangGraph Agent Frameworks Reach v1.0 Milestones](https://www.langchain.com/blog/langchain-langgraph-1dot0) | Oct 2025 | The video's either/or is now 'LangChain on top, LangGraph underneath'. |
| 2 | LangChain's Deep Agents package targets autonomous, long-running work with built-in planning, a filesystem, subagents and persistence, on top of LangGraph. | [LangChain blog, Doubling down on Deep Agents](https://www.langchain.com/blog/doubling-down-on-deepagents) | 2025 | Fills the 'Deep Agents is missing' gap flagged in the repo: a third, higher-level option. |
| 3 | Microsoft Agent Framework 1.0 reached general availability for .NET and Python as the successor to Semantic Kernel and AutoGen, with graph-based workflows. | [Microsoft Agent Framework blog, Version 1.0](https://devblogs.microsoft.com/agent-framework/microsoft-agent-framework-version-1-0/) | Apr 3, 2026 | Graph-based, stateful orchestration is now the norm across vendors. |

Exact day of the LangChain 1.0 post and the Deep Agents post date should be confirmed on the pages.

Back to [[notes/langchain-vs-langgraph]] · [[posts/langchain-vs-langgraph]]
