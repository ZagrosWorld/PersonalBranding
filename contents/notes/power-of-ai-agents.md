---
title: "Note: The power of AI agents"
source: "[[sources/power-of-ai-agents]]"
video: https://www.youtube.com/watch?v=2j26a5dmCnI
channel: IBM Technology
category: "[[book/chapters/01-what-agents-are]]"
pillars: [business-first-ai, demo-vs-production]
tags: [ai-agents, agentic-ai, multi-agent, orchestration, insurance]
---

# What makes AI agents useful: plan, then act across the whole system

#aiagents #agenticai #multiagent #orchestration #insurance

**Chapter:** [[book/chapters/01-what-agents-are]] · **Pillars:** business first ai, demo vs production
**Related:** [[notes/five-ai-myths]] (limits of autonomy) · [[notes/multi-agent-systems]] · [[notes/agentic-ai-frameworks]] · [[research/power-of-ai-agents]] · [[posts/power-of-ai-agents]]

## Summary
Traditional models react and predict. Agents take initiative: they are goal-driven, context-aware, keep short- and long-term memory, plan multistep workflows and then carry them out. Their power comes from what they can reach: APIs, databases, cloud resources, the local machine, even accelerator firmware, and other agents. The worked example is a car insurance claim: a claim agent plans parsing, policy matching, image processing, fraud detection and audit, sending each step to the best available resource, then hands client communication to a second, specialist agent.

## Key ideas
- **Agents vs traditional models:** reactive and predictive vs initiative, goal-driven and context-aware, with memory used to learn, reflect and adjust.
- **Two powers:** planning complex multistep workflows, and executing them through the software ecosystem (the speaker calls it the "metaverse").
- **Reach:** APIs, customer apps, databases, cloud resources, the host machine, accelerator card firmware, and other AI agents.
- **Claim example:** parse (NLP model in the cloud), policy match (LLM on a PCIe accelerator), image processing (GPU bank), fraud detection (specialized card), audit (database), client interaction.
- **Specialize agents like people:** claim processing and client communication need different skills, so use a second agent.
- The speaker claims this can raise accuracy and lower operational cost. No numbers are given.

## Diagrams
```mermaid
flowchart LR
  C[Claim data] --> A[Claim agent: plans]
  A --> P[Parse: NLP model, cloud]
  A --> M[Policy match: LLM on accelerator]
  A --> I[Images: GPU bank]
  A --> F[Fraud: specialized card]
  A --> D[Audit: database]
  A --> B[Client agent] --> U[Customer]
```

## Notable quotes
- "So, unlike traditional AI models that are reactive and predictive, AI agents are initiative." [▶ 1:03](https://www.youtube.com/watch?v=2j26a5dmCnI&t=63s)
- "need to process insurance claims are vastly different than the skills you need to interact" [▶ 8:41](https://www.youtube.com/watch?v=2j26a5dmCnI&t=521s)

## Mahdi's angle (needs [FILL])
- Which process in your business has steps that clearly need different 'specialists'? [FILL: real workflow]
- Where would you keep a human in that claim flow? [FILL]

Source: [[sources/power-of-ai-agents]] · Back to [[book/outline]]
