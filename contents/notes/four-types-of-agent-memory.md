---
title: "Note: Four types of agent memory"
source: "[[sources/four-types-of-agent-memory]]"
video: https://www.youtube.com/watch?v=BacJ6sEhqMo
channel: IBM Technology
category: "[[book/chapters/03-context-and-memory]]"
pillars: [demo-vs-production, evals-and-reliability]
tags: [agent-memory, coala, working-memory, semantic-memory, procedural-memory, episodic-memory]
---

# Working, semantic, procedural, episodic: the memory an agent actually needs

#agentmemory #coala #workingmemory #semanticmemory #proceduralmemory #episodicmemory

**Chapter:** [[book/chapters/03-context-and-memory]] · **Pillars:** demo vs production, evals and reliability
**Related:** [[notes/skills-vs-mcp-vs-rag-vs-memory]] · [[notes/context-engineering-failure-modes]] · [[notes/agent-skills-best-practices]] · [[research/four-types-of-agent-memory]] · [[posts/four-types-of-agent-memory]]

## Summary
Using the CoALA framework (Cognitive Architectures for Language Agents, from Princeton), the video maps human memory to four agent memory types. Working memory is the context window: fast, volatile and limited, and quality drops when too much is buried in it. Semantic memory is facts and conventions, often just Markdown files like CLAUDE.md loaded each session. Procedural memory is skills (SKILL.md) loaded by progressive disclosure, about a hundred tokens per skill in the index. Episodic memory is distilled experience from past sessions; it is the hardest, because deciding what to forget is an engineering problem. Not every agent needs all four.

## Key ideas
- **Working memory:** the context window. Like RAM: fast, volatile, capped. Things in the middle get lost.
- **Semantic memory:** facts, rules, conventions. In practice often a Markdown file (CLAUDE.md) loaded at session start.
- **Procedural memory:** skills. The agent sees only name and description (roughly 100 tokens each) until a task needs the full skill.
- **Episodic memory:** distilled notes from past sessions ('last time the auth issue was in the middleware'), not full transcripts.
- **Forgetting is an engineering problem:** what to delete, when knowledge goes stale.
- **Match memory to the agent:** thermostat → working only; password-reset bot → working + procedural; coding agent → all four.

## Diagrams
```mermaid
flowchart TB
  W[Working: context window] --- S[Semantic: CLAUDE.md, docs]
  W --- P[Procedural: skills, loaded on demand]
  W --- E[Episodic: distilled past sessions]
  E -.write back.-> E
```

```mermaid
flowchart LR
  R[Reflex agent] --> W1[Working]
  PW[Password-reset bot] --> W2[Working + Procedural]
  C[Coding agent] --> A[All four]
```

## Notable quotes
- "It's just simply Markdown files" [▶ 3:50](https://www.youtube.com/watch?v=BacJ6sEhqMo&t=230s)
- "forgetting is an engineering problem" [▶ 8:09](https://www.youtube.com/watch?v=BacJ6sEhqMo&t=489s)

## Mahdi's angle (needs [FILL])
- What does your agent remember between sessions, and who decides? [FILL]
- How do you handle stale memories? [FILL]

Source: [[sources/four-types-of-agent-memory]] · Back to [[book/outline]]
