---
title: "Posts: Four types of agent memory"
note: "[[notes/four-types-of-agent-memory]]"
research: "[[research/four-types-of-agent-memory]]"
pillars: [demo-vs-production, evals-and-reliability]
status: draft, needs Mahdi's review and [FILL]s
---

# Posts: Four types of agent memory

Credit line: *Idea from IBM Technology's "The 4 Types of AI Agent Memory": https://www.youtube.com/watch?v=BacJ6sEhqMo*

## LinkedIn

**Hook options**
1. Memory is what separates a chatbot from an agent.
2. Your agent's hardest memory problem isn't remembering. It's forgetting.
3. Four types of agent memory, and most agents need only two.

**Post (≈205 words)**

> Memory is what separates a chatbot from an agent.
>
> IBM Technology breaks agent memory into four types, based on the CoALA framework from Princeton:
>
> 1. Working memory: the context window. Fast, but it fills up, and things buried in the middle get lost.
> 2. Semantic memory: facts and conventions. In practice often just a Markdown file like CLAUDE.md, loaded every session.
> 3. Procedural memory: skills. The agent sees a short index and loads the full skill only when a task needs it.
> 4. Episodic memory: notes from past sessions. Not full transcripts, but 'last time the bug was in the middleware'.
>
> The practical part: not every agent needs all four. A routing bot needs working memory. A password-reset bot adds a skill. A coding agent uses all four.
>
> The hard part is episodic memory. What do you delete? When is a memory stale? As the video puts it, for agents forgetting is an engineering problem.
>
> One data point: Mem0's 2025 paper reported about 90% lower token cost than replaying full context, from storing distilled memories instead.
>
> In our agents, [FILL: what you store between sessions and how you expire it].
>
> Which memory type is missing from your agent?
>
> Video: https://www.youtube.com/watch?v=BacJ6sEhqMo

**Hashtags:** #AIAgents #AgentMemory #ContextEngineering #AIEngineering

## X single post

**Hook options**
1. For agents, forgetting is an engineering problem.
2. Four memory types. Most agents need two.

**Post (252 chars)**
> Four types of agent memory:
> Working = context window
> Semantic = facts (often a CLAUDE.md)
> Procedural = skills
> Episodic = distilled past sessions
> The hard one is episodic. Forgetting is an engineering problem.
> https://www.youtube.com/watch?v=BacJ6sEhqMo

## X thread (6 posts)

**Hook options**
1. The 4 types of AI agent memory. 🧵
2. Why your agent repeats mistakes: memory. 🧵

1/ The 4 types of AI agent memory, in 6 posts. 🧵

2/ Working: the context window. Fast like RAM, but volatile and capped. Overfill it and the model loses track.

3/ Semantic: facts and conventions. Often just a Markdown file like CLAUDE.md loaded at session start.

4/ Procedural: skills. A short index in context; the full instructions load only when a task needs them.

5/ Episodic: distilled notes from past sessions. Hardest to get right, because forgetting is an engineering problem.

6/ Not every agent needs all four. Routing bot: working. Password-reset bot: + a skill. Coding agent: all four.
https://www.youtube.com/watch?v=BacJ6sEhqMo

**Hashtags (X):** #AIAgents #AI

## Visual suggestion
Four stacked boxes labelled RAM, notebook, recipe book and diary, each mapped to working, semantic, procedural and episodic memory.

## Best posting time
- LinkedIn: Tue-Thu, 11:30 Tehran time (09:00 CET) or 17:30 Tehran time (09:00 US Eastern). [FILL: main audience region]
- X: 17:30-19:30 Tehran time.
