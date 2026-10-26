---
title: "Note: Agent operating system"
source: "[[sources/agent-operating-system]]"
video: https://www.youtube.com/watch?v=IVGjBxqygmI
channel: IBM Technology
category: "[[book/chapters/06-multi-agent-and-scale]]"
pillars: [demo-vs-production, evals-and-reliability]
tags: [agent-os, orchestration, memory, sandbox, agent-identity, observability, guardrails]
---

# An agent OS: scheduler, memory, tools, identity, observability, guardrails

#agentos #orchestration #memory #sandbox #agentidentity #observability #guardrails

**Chapter:** [[book/chapters/06-multi-agent-and-scale]] · **Pillars:** demo vs production, evals and reliability
**Related:** [[notes/scaling-agent-systems]] · [[notes/secure-agents]] · [[notes/four-types-of-agent-memory]] · [[research/agent-operating-system]] · [[posts/agent-operating-system]]

## Summary
Agents today are 'genius goldfish': capable, but with no memory of what they did, no idea which tools they may use, and no record of why. An agent operating system does for agents what an OS does for apps. Three layers: agents on top, an agent OS kernel in the middle, infrastructure (models, databases, tools) below. Kernel services: a scheduler/orchestrator (a live customer beats a background summary job), a memory manager (short-term, long-term, episodic), a tool manager with sandboxing (code runs only in one folder, no internet unless allowed), an identity manager (short-lived tokens, acting on behalf of a user, audit trail), observability (every decision and tool call traceable), and guardrails and governance (input/output checks, human approval, e.g. refunds over $50 need a human).

## Key ideas
- **Three layers:** agents → agent OS kernel → infrastructure.
- **Scheduler:** prioritize live, user-facing work over background jobs.
- **Memory manager:** short-term, long-term, episodic.
- **Tool manager + sandbox:** a padded room for code execution.
- **Identity:** short-lived tokens and an on-behalf-of chain.
- **Observability:** rewind the tape on every decision.
- **Guardrails:** input and output checks plus human-in-the-loop thresholds.

## Diagrams
```mermaid
flowchart TB
  subgraph Agents
    T[Travel] --- C[Coding] --- S[Support]
  end
  subgraph Kernel[Agent OS kernel]
    SC[Scheduler] --- M[Memory] --- TM[Tools + sandbox] --- ID[Identity] --- O[Observability] --- G[Guardrails]
  end
  subgraph Infra
    LLM[Models] --- DB[Data] --- API[Tools/APIs]
  end
  Agents --> Kernel --> Infra
```

## Notable quotes
- "It's like giving a genius goldfish the keys to your company" [▶ 0:07](https://www.youtube.com/watch?v=IVGjBxqygmI&t=7s)
- "Some decisions are just too important to automate" [▶ 10:28](https://www.youtube.com/watch?v=IVGjBxqygmI&t=628s)
- "who's going to be the principal" [▶ 12:09](https://www.youtube.com/watch?v=IVGjBxqygmI&t=729s)

## Mahdi's angle (needs [FILL])
- Which of the six kernel services is missing from your stack today? [FILL]

Source: [[sources/agent-operating-system]] · Back to [[book/outline]]
