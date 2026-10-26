---
title: "Posts: Skills vs MCP vs RAG vs memory"
note: "[[notes/skills-vs-mcp-vs-rag-vs-memory]]"
research: "[[research/skills-vs-mcp-vs-rag-vs-memory]]"
pillars: [demo-vs-production, evals-and-reliability]
status: draft, needs Mahdi's review and [FILL]s
---

# Posts: Skills vs MCP vs RAG vs memory

Credit line: *Idea from IBM Technology's "Skills vs MCP vs RAG vs Memory": https://www.youtube.com/watch?v=X4FVEEegCbk*

## LinkedIn

**Hook options**
1. Skills, MCP, RAG, memory. Four tools, four different jobs.
2. Stop throwing more context at your agent. Give it the right kind.
3. One 500 error explains the whole agent knowledge stack.

**Post (≈187 words)**

> Stop throwing more context at your agent. Give it the right kind.
>
> IBM Technology uses one 500 error on a checkout page to compare four ways to give an agent knowledge:
>
> → Skill: the procedure. Check the error rate, then recent deploys, and know when to stop and call a human.
> → MCP: the reach. Actually read the logs and metrics.
> → RAG: what people wrote down. Manuals, dependency maps.
> → Memory: what the agent learned. What really fixed this last time, written back after the fix.
>
> The rule of thumb is simple:
> Written by people → RAG
> Learned by the agent → memory
> Repeatable procedure → skill
> Live system or action → MCP
>
> Why not just stuff everything into the context window? Chroma tested 18 models in 2025 and found performance drops as input grows, even on simple tasks.
>
> All four are also becoming open standards: Agent Skills was published as an open spec in December 2025, and MCP now sits in the Linux Foundation's Agentic AI Foundation.
>
> On my team, [FILL: which of the four you rely on most and why].
>
> Which one do you overuse?
>
> Video: https://www.youtube.com/watch?v=X4FVEEegCbk

**Hashtags:** #AIAgents #MCP #RAG #ContextEngineering

## X single post

**Hook options**
1. Skills, MCP, RAG, memory: four different jobs.
2. Don't add more context. Add the right kind.

**Post (200 chars)**
> Agent knowledge, in one rule:
> Written by people → RAG
> Learned by the agent → memory
> Repeatable procedure → skill
> Live system or action → MCP
> IBM Technology: https://www.youtube.com/watch?v=X4FVEEegCbk

## X thread (7 posts)

**Hook options**
1. Skills vs MCP vs RAG vs memory, with one 500 error. 🧵
2. Four ways to give an agent knowledge. 🧵

1/ Skills vs MCP vs RAG vs memory, explained with one 500 error. 🧵

2/ Option zero: dump runbooks, dashboards and history into context. The agent gets lost. Chroma found 18 models get worse as input grows.

3/ Skill: the procedure. Check error rate, check recent deploys, escalate to a human when stuck. Loaded only when needed.

4/ MCP: the reach. The skill says check the error rate; MCP lets the agent actually read the logs and metrics.

5/ RAG: what people wrote down. Manuals, dependency maps, retrieved by semantic search.

6/ Memory: what the agent learned. The real cause last time, and the fix written back for next time.

7/ Video: https://www.youtube.com/watch?v=X4FVEEegCbk

**Hashtags (X):** #AIAgents #MCP

## Visual suggestion
A 2x2 grid: 'written by people / learned by agent' vs 'knowledge / action', with RAG, memory, skill, MCP in the cells and a 500 error icon in the middle.

## Best posting time
- LinkedIn: Tue-Thu, 11:30 Tehran time (09:00 CET) or 17:30 Tehran time (09:00 US Eastern). [FILL: main audience region]
- X: 17:30-19:30 Tehran time.
