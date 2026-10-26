---
title: "Note: Skills vs MCP vs RAG vs memory"
source: "[[sources/skills-vs-mcp-vs-rag-vs-memory]]"
video: https://www.youtube.com/watch?v=X4FVEEegCbk
channel: IBM Technology
category: "[[book/chapters/03-context-and-memory]]"
pillars: [demo-vs-production, evals-and-reliability]
tags: [agent-skills, mcp, rag, agent-memory, context-engineering, incident-response]
---

# Four ways to give an agent knowledge, and when to use each

#agentskills #mcp #rag #agentmemory #contextengineering #incidentresponse

**Chapter:** [[book/chapters/03-context-and-memory]] · **Pillars:** demo vs production, evals and reliability
**Related:** [[notes/four-types-of-agent-memory]] · [[notes/agent-skills-best-practices]] · [[notes/context-engineering-failure-modes]] · [[notes/rags-evolution]] · [[research/skills-vs-mcp-vs-rag-vs-memory]] · [[posts/skills-vs-mcp-vs-rag-vs-memory]]

## Summary
Using a 500 error on a checkout page, the video compares four ways to give an agent knowledge it doesn't have from training. Dumping runbooks, dashboards and customer history into the context window lets the agent get lost. A skill gives it a procedure (check error rate, then recent deploys) plus judgment about when to escalate to a human, loaded only when needed. MCP lets it actually reach logs and metrics through MCP servers. RAG retrieves documents people wrote (manuals, dependency maps). Memory holds what the agent learned itself, like the real cause last time, and writes back the fix.

## Key ideas
- **Don't throw all context in:** the agent can get lost, hit dead ends or act generically.
- **Skill = procedure + judgment,** loaded by progressive disclosure. Includes when to stop and escalate to a human.
- **MCP = reach:** the agent is the MCP host; each system sits behind an MCP server that knows how to talk to it.
- **RAG = knowledge someone wrote down,** retrieved by semantic search from documents stored deliberately.
- **Memory = knowledge the agent picked up from experience,** read before and written after the task.
- **Rule of thumb:** written down → RAG; learned from experience → memory; repeatable procedure → skill; look something up or act in the world → MCP.

## Diagrams
```mermaid
flowchart TB
  E[500 error on checkout] --> S[Skill: triage runbook + escalate rule]
  S --> M[MCP: read logs and metrics]
  S --> R[RAG: manuals, dependency maps]
  S --> ME[Memory: what fixed it last time]
  M & R & ME --> F[Fix] --> W[Write fix back to memory]
```

```mermaid
flowchart LR
  Q{What kind of knowledge?} -->|Written by people| RAG
  Q -->|Learned by the agent| Memory
  Q -->|Repeatable procedure| Skill
  Q -->|Live system or action| MCP
```

## Notable quotes
- "just throwing context into the fire" [▶ 1:41](https://www.youtube.com/watch?v=X4FVEEegCbk&t=101s)
- "gives the agent a clear procedure" [▶ 3:41](https://www.youtube.com/watch?v=X4FVEEegCbk&t=221s)
- "If it's knowledge the agents picked up from experience" [▶ 8:17](https://www.youtube.com/watch?v=X4FVEEegCbk&t=497s)

## Mahdi's angle (needs [FILL])
- Which of the four does your team lean on too much? [FILL]
- Where does your incident runbook live today, and could it become a skill? [FILL]

Source: [[sources/skills-vs-mcp-vs-rag-vs-memory]] · Back to [[book/outline]]
