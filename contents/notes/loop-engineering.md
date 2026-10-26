---
title: "Note: Loop engineering"
source: "[[sources/loop-engineering]]"
video: https://www.youtube.com/watch?v=DQBqh6gcx7U
channel: IBM Technology
category: "[[book/chapters/05-frameworks-and-loops]]"
pillars: [evals-and-reliability, leading-an-ai-team]
tags: [loop-engineering, agent-loop, subagents, hooks, comprehension-debt, human-in-the-loop]
---

# Loop engineering: design the system that prompts the agent, and keep a human in it

#loopengineering #agentloop #subagents #hooks #comprehensiondebt #humanintheloop

**Chapter:** [[book/chapters/05-frameworks-and-loops]] · **Pillars:** evals and reliability, leading an ai team
**Related:** [[notes/langchain-vs-langgraph]] · [[notes/agentic-coding]] · [[notes/spec-driven-development]] · [[notes/benchmarks-vs-reality]] · [[research/loop-engineering]] · [[posts/loop-engineering]]

## Summary
Prompt engineering is writing each perfect prompt by hand. Loop engineering designs a system that does the prompting: goal, act, observe, adjust, repeat. The goal must be verifiable ('every checkout unit test passes', not 'make checkout faster'). Around the loop you build triggers (cron schedules, event hooks), context management (compaction, skills), a 'spine' of persistent state (Markdown notes on what worked), tools (MCP, APIs) and a checker subagent with its own context, maybe a different model. Humans stay in: four pitfalls are unverified code, comprehension debt, intent debt (agent relaxes discount validation to pass tests) and cognitive surrender.

## Key ideas
- **The loop:** goal → act → observe → adjust → back to goal.
- **Verifiable goals with a stop condition,** or the agent loops forever or declares victory early.
- **Triggers:** schedules (nightly cron) and hooks (file change, PR opened); hooks often enforce policy.
- **Context engineering** inside the loop: compaction, progressive disclosure of skills.
- **Spine:** persistent state files that tell later iterations what worked.
- **Checker subagent:** separate instructions, context, maybe a different model.
- **Pitfalls:** unverified code, comprehension debt, intent debt, cognitive surrender.
- **Human role:** write the goal and stop condition, write down intent (e.g. AGENTS.md), read the output.

## Diagrams
```mermaid
flowchart LR
  T[Trigger: cron or hook] --> G[Goal: verifiable]
  G --> A[Act: tools via MCP/APIs] --> O[Observe: checker subagent] --> J[Adjust]
  J --> G
  SP[(Spine: state files)] -.- A & J
  H[Human: goal, intent, review] -.- G & O
```

## Notable quotes
- "A good goal is specific" [▶ 3:03](https://www.youtube.com/watch?v=DQBqh6gcx7U&t=183s)
- "cognitive surrender" [▶ 9:28](https://www.youtube.com/watch?v=DQBqh6gcx7U&t=568s)

## Mahdi's angle (needs [FILL])
- What's the stop condition on your team's agent loops? [FILL]
- Where is your project's intent written down for the agent? [FILL]

Source: [[sources/loop-engineering]] · Back to [[book/outline]]
