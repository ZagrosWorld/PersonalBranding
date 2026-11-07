---
tags: [ai-engineer, agents, managed-agents, factories, continual-learning, aiDotEngineer-2026]
source: https://www.youtube.com/@aiDotEngineer/videos
batch: 15
parent: Agents in Production
videos: 11
notebook: 2ad52225-d7a6-4bb9-9106-0ba53e72c0d4
updated: 2026-11-07
---

# Managed Agents & Agent Factories

## TL;DR
- Managed agents run in cloud sandboxes; developers own product, tasks and context, the vendor runs loop and harness.
- Coordinator patterns and dynamic flows beat single agents on ambitious tasks.
- Continuous learning aims for each mistake to happen once (Lovable).
- Agents can cluster failures and derive eval criteria themselves.
- A factory runs dozens of named agents with memory layers and a nightly "sleep cycle".

## Talk notes

| Date | Talk |
|---|---|
| 2026-06-02 | [[How Lovable self-improves every hour — Benjamin Verbeek, Lovable]] |
| 2026-06-28 | [[The Agentic AI Engineer - Benedikt Sanftl, Mutagent]] |
| 2026-07-11 | [[The Factory That Dreams - 39 AI Agents, No Framework - Rushabh Doshi, Machinecraft]] |
| 2026-08-11 | [[Claude Managed Agents and Evolution of Agentic Surfaces — Gagan Bhat & Isabella Kai He, Anthropic]] |
| 2026-09-26 | [[How We Built an Agent That Improves Itself — Zubin Aysola, Weights & Biases]] |
| 2026-10-12 | [[Scheduled Agents, Dreaming and Q&A - Claude Managed Agents (Part 3 of 4) — Anthropic]] |
| 2026-10-12 | [[Decoupling the Brain from the Hands - Claude Managed Agents (Part 1 of 4) — Anthropic]] |
| 2026-10-12 | [[Hiring Employable Agents + Startup Battlefield Finals — Howie Liu, HyperAgent]] |
| 2026-10-16 | [[Why One AI Agent Isn’t Enough (And How to Run 1,000) - CJ Avilla & Harrison Stall, Anthropic]] |
| 2026-10-26 | [[Build Your Own Team of Managed Agents - Jack Wotherspoon, Google DeepMind]] |
| 2026-10-27 | [[We Kept Rebuilding Our AI Agent. Here's What Survived - Fuad Ali, Arize AI]] |

## Key ideas
1. **Managed agents.** Related: [[Agent Sandboxes & Harnesses]].
2. **Orchestration.** Related: [[Multi-Agent Architectures]].
3. **Self-improvement.** Related: [[Self-Improving Agents]].
4. **Memory.** Related: [[Agent Memory Systems]].

```mermaid
flowchart LR
  Dev[Developer: product, tasks, context] --> MA[Managed harness + loop]
  MA --> SB[Cloud sandbox]
  MA --> F[Flows: fan-out, verify, synthesize]
```

## Per-video notes
> Speakers and dates come from YouTube metadata. Gemini claims Lovable "coined vibe coding"; this is not supported and is omitted. Machinecraft: Gemini says 36 agents, the title says 39. Anthropic Part 1 mapping is inferred.

### [How Lovable self-improves every hour](https://www.youtube.com/watch?v=KA5kPbdkK2E)
- **Speaker:** Benjamin Verbeek, Lovable · **Date:** 2026-06-02
- 200k projects/day; goal is that a mistake happens only once.
- Long-lived projects give longitudinal data.
- **Keywords:** continuous learning

### [The Agentic AI Engineer](https://www.youtube.com/watch?v=pSto5YaNGUo)
- **Speaker:** Benedikt Sanftl, Mutagent · **Date:** 2026-06-28
- Human review bottlenecks; agents cluster failures and write eval criteria into specs.
- **Keywords:** agentic AI engineer

### [The Factory That Dreams: 39 AI Agents, No Framework](https://www.youtube.com/watch?v=jtzh-GBXBWc)
- **Speaker:** Rushabh Doshi, Machinecraft · **Date:** 2026-07-11
- Indian manufacturer, named agent "pantheon", no framework or ML budget.
- Working memory, pinned facts, episodic history, salience gate; nightly dream report.
- **Keywords:** agent factory

### [Claude Managed Agents and Evolution of Agentic Surfaces](https://www.youtube.com/watch?v=K0X9QDRkIdg)
- **Speaker:** Gagan Bhat & Isabella Kai He, Anthropic · **Date:** 2026-08-11
- Not covered in the notebook answer.

### [How We Built an Agent That Improves Itself](https://www.youtube.com/watch?v=XyV6bSMyq-I)
- **Speaker:** Zubin Aysola, Weights & Biases · **Date:** 2026-09-26
- Agent that runs its own research with self-reinforcement loops in open sandboxes.
- **Keywords:** self-improving agent

### [Scheduled Agents, Dreaming and Q&A: Claude Managed Agents (Part 3 of 4)](https://www.youtube.com/watch?v=qJtcEDc_WJU)
- **Speaker:** Anthropic · **Date:** 2026-10-12
- Not covered in the notebook answer.

### [Decoupling the Brain from the Hands: Claude Managed Agents (Part 1 of 4)](https://www.youtube.com/watch?v=Uv0nAf_7tyU)
- **Speaker:** Anthropic · **Date:** 2026-10-12
- *Matched to this video by inference.*
- Evolution from message API to delegated tasks; developer owns context, Anthropic owns brain and hands.
- **Keywords:** brain vs hands

### [Hiring Employable Agents + Startup Battlefield Finals](https://www.youtube.com/watch?v=EEt3ZSG4a1s)
- **Speaker:** Howie Liu, HyperAgent · **Date:** 2026-10-12
- Fleets of employable agents; humans as unblockers gating high-impact actions.
- Startup showcases include a multiplayer human-agent markdown editor.
- **Keywords:** employable agents

### [Why One AI Agent Isn’t Enough (And How to Run 1,000)](https://www.youtube.com/watch?v=kiClTcJUnhc)
- **Speaker:** CJ Avilla & Harrison Stall, Anthropic · **Date:** 2026-10-16
- Flows let Claude choose topology: classify-and-act, fan-out/synthesize, adversarial verify.
- **Keywords:** Flows, coordinators

### [Build Your Own Team of Managed Agents](https://www.youtube.com/watch?v=Y_p3y6zP5QE)
- **Speaker:** Jack Wotherspoon, Google DeepMind · **Date:** 2026-10-26
- Cloud sandboxes let agents code, research and test without taxing local machines.
- **Keywords:** managed agents

### [We Kept Rebuilding Our AI Agent. Here's What Survived](https://www.youtube.com/watch?v=YIhvrvHtonk)
- **Speaker:** Fuad Ali, Arize AI · **Date:** 2026-10-27
- Not covered in the notebook answer.

## Shared themes and disagreements
- Shared: hosted harness + sandbox is becoming the default.
- Tension: no-framework builds vs. managed platforms.

## Glossary
| Term | Definition |
|---|---|
| Managed agent | Vendor-hosted agent loop with sandboxed sessions |

## Background and context
- Anthropic docs: Managed Agents is a hosted harness running the loop with sessions in an Anthropic-managed or self-hosted sandbox, versus the Agent SDK you run yourself ([Agent SDK overview](https://docs.claude.com/en/docs/agent-sdk/overview)).

## References
- Videos: [KA5kPbdkK2E](https://www.youtube.com/watch?v=KA5kPbdkK2E) · [pSto5YaNGUo](https://www.youtube.com/watch?v=pSto5YaNGUo) · [jtzh-GBXBWc](https://www.youtube.com/watch?v=jtzh-GBXBWc) · [K0X9QDRkIdg](https://www.youtube.com/watch?v=K0X9QDRkIdg) · [XyV6bSMyq-I](https://www.youtube.com/watch?v=XyV6bSMyq-I) · [qJtcEDc_WJU](https://www.youtube.com/watch?v=qJtcEDc_WJU) · [Uv0nAf_7tyU](https://www.youtube.com/watch?v=Uv0nAf_7tyU) · [EEt3ZSG4a1s](https://www.youtube.com/watch?v=EEt3ZSG4a1s) · [kiClTcJUnhc](https://www.youtube.com/watch?v=kiClTcJUnhc) · [Y_p3y6zP5QE](https://www.youtube.com/watch?v=Y_p3y6zP5QE) · [YIhvrvHtonk](https://www.youtube.com/watch?v=YIhvrvHtonk)
- https://docs.claude.com/en/docs/agent-sdk/overview
- Gemini notebook `2ad52225-d7a6-4bb9-9106-0ba53e72c0d4`
- Index: [[README]]
