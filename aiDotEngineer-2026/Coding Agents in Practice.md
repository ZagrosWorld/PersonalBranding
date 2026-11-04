---
tags: [ai-engineer, agents, coding-agents, skills, verification, aiDotEngineer-2026]
source: https://www.youtube.com/@aiDotEngineer/videos
batch: 28
parent: Agents in Production
videos: 11
notebook: a5761525-dd71-43a5-8931-dc90c0fcfea7
updated: 2026-11-03
---

# Coding Agents in Practice

## TL;DR
- Reliability is the bottleneck.
- Skills fix stale knowledge.
- Improve the harness, not the line.

## Key ideas
1. **Skills.** Related: agent skills (no dedicated note yet).
2. **Durability.** Related: [[Sandboxing & Human-in-the-Loop]].

```mermaid
flowchart LR
  A[Agent] --> S[Skills + fresh docs] --> V[Upstream verification] --> A
```

## Per-video notes
> Speakers and dates come from YouTube metadata. Gemini gave no speakers; four mappings inferred by topic. Two videos uncovered.

### [Skill issue: Lessons from skilling up coding agents to use Langfuse](https://www.youtube.com/watch?v=vNCY9kXXyDQ)
- **Speaker:** Marc Klingen, Clickhouse · **Date:** 2026-05-20
- Agents use stale pre-training knowledge; skills give guidelines and up-to-date docs and prompt clarifying questions.
- **Keywords:** skills

### [Cooking with Agents in VS Code](https://www.youtube.com/watch?v=dyHpnnlkTc8)
- **Speaker:** Liam Hampton, Microsoft · **Date:** 2026-05-21
- One-shot prompts fail; VS Code unifies local, background and remote agents with custom agents, hooks, skills.
- **Keywords:** VS Code agents

### [Your Coding Agent Should Do AI System Engineering](https://www.youtube.com/watch?v=JomVvNDjGb8)
- **Speaker:** Ben Burtenshaw, Hugging Face · **Date:** 2026-05-21
- Coding agents can do ML systems engineering with standardized repos on Hugging Face.
- **Keywords:** AI systems engineering

### [Recursive Coding Agents](https://www.youtube.com/watch?v=3hXJI2q0Jz8)
- **Speaker:** Raymond Weitekamp, OpenProse · **Date:** 2026-06-25
- Bottleneck is reliability, not intelligence; recursive LMs treat context as an object of computation via a REPL.
- **Keywords:** recursive agents

### [Field Guide to Fable](https://www.youtube.com/watch?v=9fubhllmsBU)
- **Speaker:** Thariq Shihipar, Anthropic · **Date:** 2026-07-06
- Not covered in the notebook answer.

### [Your coding agent doesn't always follow your rules](https://www.youtube.com/watch?v=MpZzWMdmQCE)
- **Speaker:** Talha Sheikh, Checkout.com · **Date:** 2026-07-08
- Not covered in the notebook answer.

### [Every Harness Will Become A Claw](https://www.youtube.com/watch?v=8qWIPUia2O8)
- **Speaker:** Sam Bhagwat, Mastra · **Date:** 2026-07-21
- *Matched to this video by inference.*
- Durable agents persist streams and resume; planning modes, sub-agents, auto-compaction.
- **Keywords:** durable harnesses

### [Persona Engineering: A Field Guide to AI Synthetic Personas](https://www.youtube.com/watch?v=YnNF55QV0zs)
- **Speaker:** Ishan Anand, InsightSciences.ai · **Date:** 2026-07-29
- Synthetic personas are like weather forecasts; unanchored prompt confounders are a key failure.
- **Keywords:** personas

### [Coding Agents Don't Scale Themselves. Neither Do Your Teams.](https://www.youtube.com/watch?v=zCJtYuqwm7E)
- **Speaker:** Patrick Debois, Tessl · **Date:** 2026-08-22
- *Matched to this video by inference.*
- Developers become managers of agents; fix the harness, not each line.
- **Keywords:** agent management

### [Your Coding Agent Is 6 Months Out of Date](https://www.youtube.com/watch?v=cKhpeEBnT1o)
- **Speaker:** Jakub Hojsan, Exa · **Date:** 2026-10-02
- *Matched to this video by inference.*
- Generic web search isn't enough; verify dependency bumps against upstream sources.
- **Keywords:** upstream verification

### [We Mapped 115 Microservices for Our Coding Agents](https://www.youtube.com/watch?v=k2ClBT4aqAg)
- **Speaker:** Kamalakannan Nandagopal, Postman · **Date:** 2026-10-08
- *Matched to this video by inference.*
- LLM-maintained docs decay without curation; memory carries tribal knowledge.
- **Keywords:** enterprise docs

## Shared themes and disagreements
- Shared: verification loops.

## Glossary
| Term | Definition |
|---|---|
| RLM | Recursive language model |

## Background and context
- MCP is an open-source standard for connecting AI applications to external systems ([MCP intro](https://modelcontextprotocol.io/docs/getting-started/intro)).

## References
- Videos: [vNCY9kXXyDQ](https://www.youtube.com/watch?v=vNCY9kXXyDQ) · [dyHpnnlkTc8](https://www.youtube.com/watch?v=dyHpnnlkTc8) · [JomVvNDjGb8](https://www.youtube.com/watch?v=JomVvNDjGb8) · [3hXJI2q0Jz8](https://www.youtube.com/watch?v=3hXJI2q0Jz8) · [9fubhllmsBU](https://www.youtube.com/watch?v=9fubhllmsBU) · [MpZzWMdmQCE](https://www.youtube.com/watch?v=MpZzWMdmQCE) · [8qWIPUia2O8](https://www.youtube.com/watch?v=8qWIPUia2O8) · [YnNF55QV0zs](https://www.youtube.com/watch?v=YnNF55QV0zs) · [zCJtYuqwm7E](https://www.youtube.com/watch?v=zCJtYuqwm7E) · [cKhpeEBnT1o](https://www.youtube.com/watch?v=cKhpeEBnT1o) · [k2ClBT4aqAg](https://www.youtube.com/watch?v=k2ClBT4aqAg)
- https://modelcontextprotocol.io/docs/getting-started/intro
- Gemini notebook `a5761525-dd71-43a5-8931-dc90c0fcfea7`
- Index: [[README]]
