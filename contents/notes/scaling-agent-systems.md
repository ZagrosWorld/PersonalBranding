---
title: "Note: Scaling agent systems"
source: "[[sources/scaling-agent-systems]]"
video: https://www.youtube.com/watch?v=fCHe_fOqlYA
channel: IBM Technology
category: "[[book/chapters/06-multi-agent-and-scale]]"
pillars: [demo-vs-production, business-first-ai]
tags: [scaling, multi-agent, cost-per-decision, error-propagation, capability-placement, architecture]
---

# Scaling agents is a systems design problem, not a model problem

#scaling #multiagent #costperdecision #errorpropagation #capabilityplacement #architecture

**Chapter:** [[book/chapters/06-multi-agent-and-scale]] · **Pillars:** demo vs production, business first ai
**Related:** [[notes/multi-agent-systems]] · [[notes/agent-operating-system]] · [[notes/agentic-ai-frameworks]] · [[research/scaling-agent-systems]] · [[posts/scaling-agent-systems]]

## Summary
Traditional scaling adds infrastructure for more users with the same behavior. Scaling agents usually means expanding capability: more tools, knowledge and scope. The plan-execute-remember-reflect loop stays the same, but each decision costs more context, so latency and cost grow non-linearly. Worse, failures propagate: a travel agent reads 'Washington' as DC instead of Washington State, and that assumption drives the plan, the bookings and memory. The root cause is ownership: one agent owning everything. Decompose into components with bounded responsibility. Then choose horizontal scaling (new agents, more coordination cost) or vertical (more tools or subagents inside an agent, more per-agent complexity). Rule of thumb: split capabilities that are reusable and independent (fact checking); embed ones that are tightly coupled and context-dependent (rank and filter inside retrieval).

## Key ideas
- **Two meanings of scale:** more requests vs more capability. The second changes everything.
- **Cost per decision** and cost per successful outcome rise non-linearly with scope.
- **Failures propagate** across time and into memory (Washington DC vs State).
- **Ownership is the bottleneck:** decompose into bounded responsibilities.
- **Horizontal vs vertical:** coordination cost vs per-agent complexity.
- **Split if reusable and independent; embed if tightly coupled.**

## Diagrams
```mermaid
flowchart TD
  C{New capability} -->|reusable + independent| S[Separate agent: e.g. fact checker]
  C -->|tightly coupled + shared context| E[Embed: e.g. rank/filter inside retriever]
  S --> CO[Pay coordination cost]
  E --> CX[Pay per-agent complexity]
```

## Notable quotes
- "Agents are easy to demo and surprisingly hard to scale" [▶ 0:00](https://www.youtube.com/watch?v=fCHe_fOqlYA&t=0s)
- "Failures are not isolated, they propagate" [▶ 5:18](https://www.youtube.com/watch?v=fCHe_fOqlYA&t=318s)
- "it's a systems design problem, not a model capability problem" [▶ 6:43](https://www.youtube.com/watch?v=fCHe_fOqlYA&t=403s)

## Mahdi's angle (needs [FILL])
- Which capability did you split out or embed, and what did it cost? [FILL]

Source: [[sources/scaling-agent-systems]] · Back to [[book/outline]]
