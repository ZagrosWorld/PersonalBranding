---
title: "Note: Agentic AI frameworks"
source: "[[sources/agentic-ai-frameworks]]"
video: https://www.youtube.com/watch?v=ZVPlLaehjLk
channel: IBM Technology
category: "[[book/chapters/05-frameworks-and-loops]]"
pillars: [demo-vs-production, business-first-ai]
tags: [frameworks, langgraph, crewai, autogen, llamaindex, microsoft-agent-framework]
---

# Don't ask which framework is best. Ask what system you're building.

#frameworks #langgraph #crewai #autogen #llamaindex #microsoftagentframework

**Chapter:** [[book/chapters/05-frameworks-and-loops]] · **Pillars:** demo vs production, business first ai
**Related:** [[notes/langchain-vs-langgraph]] · [[notes/multi-agent-systems]] · [[notes/power-of-ai-agents]] · [[research/agentic-ai-frameworks]] · [[posts/agentic-ai-frameworks]]

## Summary
An agentic framework is a toolkit with predefined architectures, integrations, monitoring, task management and communication protocols. The video sorts projects into five types and matches frameworks: linear workflows (LangChain, LlamaIndex for retrieval-heavy, LangGraph for complex); autonomous multi-agent systems (AutoGen, BabyAGI, CrewAI); role-based teams (CrewAI, AutoGen with structure, ChatDev); production orchestration (Microsoft Agent Framework, LangGraph); and rapid prototyping (LangFlow, Flowise).

## Key ideas
- **Predictable → workflow** (customer support: search KB, reply, open ticket).
- **Exploratory → autonomous agents** (planner, coder, reviewer on open-ended problems).
- **Teamwork → role-based** (researcher, writer, editor with strict roles).
- **Production → orchestration frameworks** with deep API, database and workflow integration (AI ops agent).
- **Testing ideas → visual prototyping tools** (drag-and-drop canvas).
- Workflow vs autonomy is the first decision; the framework follows.

## Diagrams
```mermaid
flowchart TB
  Q{What are you building?}
  Q -->|Predictable| W[Linear workflow: LangChain, LlamaIndex]
  Q -->|Exploratory| A[Autonomous: AutoGen, CrewAI]
  Q -->|Teamwork| R[Role-based: CrewAI, ChatDev]
  Q -->|Production| P[Orchestration: MS Agent Framework, LangGraph]
  Q -->|Testing ideas| F[Prototyping: LangFlow, Flowise]
```

## Notable quotes
- "If it's predictable, use a workflow approach" [▶ 11:09](https://www.youtube.com/watch?v=ZVPlLaehjLk&t=669s)

## Mahdi's angle (needs [FILL])
- Which category is most of your team's work, honestly? [FILL]

Source: [[sources/agentic-ai-frameworks]] · Back to [[book/outline]]
