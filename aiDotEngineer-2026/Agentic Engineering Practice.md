---
tags: [ai-engineer, agents, agentic-engineering, collaboration, harness, aiDotEngineer-2026]
source: https://www.youtube.com/@aiDotEngineer/videos
batch: 18
parent: Agents in Production
videos: 11
notebook: cc84768e-da5e-44d5-9d9e-1d477d25c900
updated: 2026-11-07
---

# Agentic Engineering Practice

## TL;DR
- Agents are deterministic software harnessing non-deterministic models; domain-specific agents scope tools and context tightly.
- Shift left and expose logs/metrics/traces via APIs so agents can verify their own work.
- When production is cheap, team alignment is the bottleneck (GitHub Next ACE).
- Beware plausible-but-unverified fixes; use runtime context and human-friendly review gates.
- Research → plan → implement → feedback; disable unused MCP tools to save context.

## Talk notes

| Date | Talk |
|---|---|
| 2026-04-07 | [[Agentic Engineering - Working With AI, Not Just Using It — Brendan O'Leary]] |
| 2026-04-08 | [[Platforms for Humans and Machines - Engineering for the Age of Agents — Juan Herreros Elorza]] |
| 2026-04-26 | [[Collaborative AI Engineering - One Dev, Two Dozen Agents, Zero Alignment — Maggie Appleton, GitHub]] |
| 2026-04-27 | [[Scaling GitHub for your Agents — Sam Morrow, GitHub]] |
| 2026-06-28 | [[The Future Is Domain-Specific Agents - Justin Schroeder, StandardAgents]] |
| 2026-06-28 | [[Building an Autonomous Engineering Org - Angie Jones, Agentic AI Foundation]] |
| 2026-07-08 | [[I Run a Fleet of AI Agents Across Three Machines. Here's What Broke. - Kyle Jaejun Lee, KRAFTON]] |
| 2026-07-19 | [[From Blind Spots to Merged PRs - Continuous Agentic Performance Optimization - May Walter, Hud]] |
| 2026-08-09 | [[Multiplayer agentic engineering — Arjun Singh, Superconductor]] |
| 2026-09-14 | [[Harness Engineering - Building the Production Cage for Powerful Domain Agents — Mike Chambers, AWS]] |
| 2026-09-23 | [[You’re Not Thinking Big Enough - Rebuilding Food Systems with AI Agents — Cody Menefee, Firecrawl]] |

## Key ideas
1. **Collaboration.** Related: [[AI-Native Engineering Teams]], [[Pull Requests & Decision Records]].
2. **Harness.** Related: [[Harness Engineering & Agent Surfaces]].
3. **Verification.** Related: [[Code Quality & Autonomy]].

```mermaid
flowchart LR
  R[Research] --> P[Plan] --> I[Implement] --> F[Feedback via APIs/CLIs] --> R
```

## Per-video notes
> Speakers and dates come from YouTube metadata. Most Gemini speakers were "unattributed"; several mappings are inferred.

### [Agentic Engineering: Working With AI, Not Just Using It](https://www.youtube.com/watch?v=BEKc4P87XKo)
- **Speaker:** Brendan O'Leary · **Date:** 2026-04-07
- *Matched to this video by inference.*
- Workflow: research, plan, implement, feedback. AI amplifies thinking but cannot replace it.
- Turn off unused MCP servers to save context.
- **Keywords:** workflow

### [Platforms for Humans and Machines: Engineering for the Age of Agents — Juan Herreros Elorza](https://www.youtube.com/watch?v=cCRO3ChaYhM)
- **Speaker:** not named in metadata · **Date:** 2026-04-08
- *Matched to this video by inference.*
- Fail early locally (shift left). Agents cannot read dashboards; expose telemetry via APIs/CLIs.
- **Keywords:** machine-readable platforms

### [Collaborative AI Engineering: One Dev, Two Dozen Agents, Zero Alignment](https://www.youtube.com/watch?v=ClWD8OEYgp8)
- **Speaker:** Maggie Appleton, GitHub · **Date:** 2026-04-26
- Critiques "one dev, two dozen Claudes"; alignment is the bottleneck. PRs/issues/Slack/Jira poorly fit; ACE prototype.
- **Keywords:** collaborative AI engineering

### [Scaling GitHub for your Agents](https://www.youtube.com/watch?v=0n3MKk7r60w)
- **Speaker:** Sam Morrow, GitHub · **Date:** 2026-04-27
- Not covered in the notebook answer.

### [The Future Is Domain-Specific Agents](https://www.youtube.com/watch?v=spNAUEgq_A8)
- **Speaker:** Justin Schroeder, StandardAgents · **Date:** 2026-06-28
- Agent stack: model, prompt, tools, skills, MCP, history. Domain-specific agents via tight scoping.
- **Keywords:** domain-specific agents

### [Building an Autonomous Engineering Org](https://www.youtube.com/watch?v=whue9_YquGA)
- **Speaker:** Angie Jones, Agentic AI Foundation · **Date:** 2026-06-28
- *Matched to this video by inference.*
- Staged maturity from no AI to autonomous delegation across thousands of engineers.
- **Keywords:** org maturity

### [I Run a Fleet of AI Agents Across Three Machines. Here's What Broke.](https://www.youtube.com/watch?v=4kYl2_mqmnQ)
- **Speaker:** Kyle Jaejun Lee, KRAFTON · **Date:** 2026-07-08
- Not covered in the notebook answer.

### [From Blind Spots to Merged PRs: Continuous Agentic Performance Optimization](https://www.youtube.com/watch?v=JJGbw4ggaFs)
- **Speaker:** May Walter, Hud · **Date:** 2026-07-19
- "Plausible unverified" fixes; runtime function-level context; score high-ROI perf work; avoid flooding PRs.
- **Keywords:** runtime intelligence

### [Multiplayer agentic engineering](https://www.youtube.com/watch?v=OL7kfezynJM)
- **Speaker:** Arjun Singh, Superconductor · **Date:** 2026-08-09
- Move agents into shared channels with visual artifacts; turn external signals into code changes in cloud sandboxes.
- **Keywords:** multiplayer engineering

### [Harness Engineering: Building the Production Cage for Powerful Domain Agents](https://www.youtube.com/watch?v=gxVZ_1tuuq4)
- **Speaker:** Mike Chambers, AWS · **Date:** 2026-09-14
- *Matched to this video by inference.*
- A harness is the fastening that controls the model; agents you use vs. build differ.
- **Keywords:** harness engineering

### [You’re Not Thinking Big Enough: Rebuilding Food Systems with AI Agents](https://www.youtube.com/watch?v=ztlXKfPCT3Q)
- **Speaker:** Cody Menefee, Firecrawl · **Date:** 2026-09-23
- Rotational grazing is non-deterministic; drones + LLM analysis; Open Pasture knowledge base via Firecrawl.
- **Keywords:** agriculture

## Shared themes and disagreements
- Shared: verification and shared context over raw throughput.

## Glossary
| Term | Definition |
|---|---|
| Shift left | Catch failures as early and locally as possible |

## Background and context
- OpenTelemetry provides vendor-neutral APIs/SDKs for traces, metrics and logs, the kind of machine-readable telemetry agents can query ([OpenTelemetry](https://opentelemetry.io/)).

## References
- Videos: [BEKc4P87XKo](https://www.youtube.com/watch?v=BEKc4P87XKo) · [cCRO3ChaYhM](https://www.youtube.com/watch?v=cCRO3ChaYhM) · [ClWD8OEYgp8](https://www.youtube.com/watch?v=ClWD8OEYgp8) · [0n3MKk7r60w](https://www.youtube.com/watch?v=0n3MKk7r60w) · [spNAUEgq_A8](https://www.youtube.com/watch?v=spNAUEgq_A8) · [whue9_YquGA](https://www.youtube.com/watch?v=whue9_YquGA) · [4kYl2_mqmnQ](https://www.youtube.com/watch?v=4kYl2_mqmnQ) · [JJGbw4ggaFs](https://www.youtube.com/watch?v=JJGbw4ggaFs) · [OL7kfezynJM](https://www.youtube.com/watch?v=OL7kfezynJM) · [gxVZ_1tuuq4](https://www.youtube.com/watch?v=gxVZ_1tuuq4) · [ztlXKfPCT3Q](https://www.youtube.com/watch?v=ztlXKfPCT3Q)
- https://opentelemetry.io/
- Gemini notebook `cc84768e-da5e-44d5-9d9e-1d477d25c900`
- Index: [[README]]
