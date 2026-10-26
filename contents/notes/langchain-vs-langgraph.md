---
title: "Note: LangChain vs LangGraph"
source: "[[sources/langchain-vs-langgraph]]"
video: https://www.youtube.com/watch?v=qAF1NjEVHhY
channel: IBM Technology
category: "[[book/chapters/05-frameworks-and-loops]]"
pillars: [demo-vs-production]
tags: [langchain, langgraph, frameworks, state-management, dag, deep-agents]
---

# Chains for known sequences, graphs for loops and state

#langchain #langgraph #frameworks #statemanagement #dag #deepagents

**Chapter:** [[book/chapters/05-frameworks-and-loops]] · **Pillars:** demo vs production
**Related:** [[notes/agentic-ai-frameworks]] · [[notes/loop-engineering]] · [[research/langchain-vs-langgraph]] · [[posts/langchain-vs-langgraph]]

## Summary
LangChain builds LLM apps as chains of components: document loaders, text splitters, prompts, LLMs and memory, executed in order (retrieve, summarize, answer), and each step can use a different model. LangGraph, part of the same ecosystem, builds stateful systems as graphs: nodes are actions, edges are transitions, and a shared state object (for example a task list) is readable and writable by every node. Chains behave like a DAG that always moves forward; graphs allow loops and revisiting states. Pick LangChain for known sequential pipelines, LangGraph for long interactive agents that must keep context.

## Key ideas
- **LangChain:** modular components chained in a fixed order. Good when you know the exact steps.
- **Mix models per step:** the summarizer and the answerer can be different LLMs.
- **LangGraph:** nodes, edges and shared state; a router node uses an LLM to pick the next action.
- **Structure:** chain = DAG, always forward; graph = loops and revisits allowed.
- **State:** LangChain passes data along and has memory components; LangGraph makes state a first-class object.
- **Repo note:** the source file is tagged '!!! Deep Agents is missing !!!'. The video predates LangChain's Deep Agents; see research.

## Diagrams
```mermaid
flowchart LR
  subgraph LangChain
    L[Load + split] --> S[Summarize chain] --> A[Answer chain + memory]
  end
```

```mermaid
flowchart TB
  subgraph LangGraph
    P[Process input: LLM router] --> AT[Add task] --> P
    P --> CT[Complete task] --> P
    P --> SU[Summarize] --> P
    ST[(Shared state: task list)] -.- AT & CT & SU
  end
```

## Notable quotes
- "allows for loops and revisiting previous states" [▶ 6:47](https://www.youtube.com/watch?v=qAF1NjEVHhY&t=407s)
- "doesn't easily maintain a persistent state across multiple runs" [▶ 8:15](https://www.youtube.com/watch?v=qAF1NjEVHhY&t=495s)

## Mahdi's angle (needs [FILL])
- When did a fixed chain stop being enough for you? [FILL]

Source: [[sources/langchain-vs-langgraph]] · Back to [[book/outline]]
