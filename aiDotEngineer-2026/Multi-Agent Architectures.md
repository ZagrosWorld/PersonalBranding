---
tags: [multi-agent, orchestration, software-factory, due-diligence, ai-engineer, aiDotEngineer-2026]
source: https://www.youtube.com/@aiDotEngineer/videos
batch: 86
parent: Multi-Agent & Orchestration
videos: 6
notebook: 092ed551-11b8-403c-a4ed-d0fba8269a8d
updated: 2026-11-04
---

# Multi-Agent Architectures

## TL;DR
- **Human attention, not intelligence, is the bottleneck.**
- **Missions (Factory):** an orchestrator, clean-context workers and validators. Prompt- and skill-driven per the bitter lesson; 16-day runs.
- **Swarms (Ona):** coordination is the missing primitive. Harness engineering via agents.md and micro-steps.
- **AgentCraft:** RTS mechanics, file-map heatmaps and presence to manage around 100 agents.
- **ZS killed its pipeline:** a knowledge graph plus one reasoning agent turned 3–4 weeks into 20–30 minutes.
- **Due diligence:** "70% automated" claims vs. +91% review time and a 24-point gap between graders and humans.
- 6 of 6 talks covered (1 inferred), 0 skipped.

## Key ideas

### 1. Creator–verifier
Related: [[AI Code Review]].

### 2. Harness engineering
Related: [[Harness Engineering & Agent Surfaces]].

### 3. Knowledge graphs
Related: [[Skill Scaling & Task Separation]].

### 4. GTM agents
Related: [[Product Engineering & Enterprise Sales]].

```mermaid
flowchart LR
  O[Orchestrator: plan, validation contract] --> W1[Worker: clean context]
  O --> W2[Worker]
  W1 & W2 --> V[Validator: check + self-heal]
  V -->|milestone| O
```

## Shared themes and disagreements
- **Shared:**
  - Human attention is the bottleneck.
  - Context and harness structure in the repo.
  - Separate execution from validation.
- **Disagreement: architecture.** Prompt/skill-driven vs. formal state machines and graphs.
- **Disagreement: autonomy.** PR volume raises review burden vs. software-factory ideals.

## Per-video notes
> Speakers and dates come from the metadata. Gemini spellings: "Luke" = Luke Alvoeiro (Factory), "Lou" = Lou Bichard (Ona), "Suba & Abilash" = Subbiah Sethuraman & Abhilash Asokan, "Suka" = Soukaïna Abelhad.

### [AgentCraft: Putting the Orc in Orchestration](https://www.youtube.com/watch?v=kR64LOqBBCU)
- **Speaker:** Ido Salomon · **Date:** 2026-04-25
- 100 agents make humans the bottleneck.
- RTS controls.
- File-map heatmaps prevent collisions.
- Campaigns; soft presence.
- **Keywords:** AgentCraft

### [The Multi-Agent Architecture That Actually Ships](https://www.youtube.com/watch?v=ow1we5PzK-o)
- **Speaker:** Luke Alvoeiro, Factory · **Date:** 2026-05-06
- Attention bandwidth limits throughput.
- Delegation, creator-verifier, communication, negotiation, broadcast.
- Orchestrator, workers, validators.
- 16-day missions.
- **Keywords:** Missions

### [The Missing Primitive for Agent Swarms](https://www.youtube.com/watch?v=5Sui_OnSRlY)
- **Speaker:** Lou Bichard, Ona · **Date:** 2026-05-23
- Software factory: remove humans from the SDLC step by step.
- Swarms, fleets, event triggers.
- agents.md, skills, tests.
- Coordination missing; micro-steps.
- **Keywords:** swarms

### [Why We Killed Our Multi-Agent Pipeline](https://www.youtube.com/watch?v=u6jJcIFDLE4)
- **Speakers:** Subbiah Sethuraman and Abhilash Asokan, ZS Associates · **Date:** 2026-07-22
- Pharma commercial analytics.
- LLM stats lookups and handoffs failed.
- Knowledge graph (TRX) plus reasoning agent.
- 3–4 weeks → 20–30 min.
- **Keywords:** knowledge graph

### [The Building Blocks of GTM Orchestration](https://www.youtube.com/watch?v=VjEP0xqTUI0)
- **Speaker:** Arman Vaziri, Ramp · **Date:** 2026-08-26
- Match inferred (Gemini §6).
- GTM agents need full company context.
- Hybrid retrieval in turbopuffer.
- Multi-armed bandits for campaigns.
- Compliance guardrails.
- **Keywords:** GTM, bandits

### [What Technical Due Diligence Finds When the Deck Says “70% Automated”](https://www.youtube.com/watch?v=gDRCpTMCqEU)
- **Speaker:** Soukaïna Abelhad · **Date:** 2026-10-13
- Vanity metrics like "70% automated".
- +98% PRs, +91% review time, +154% PR size.
- Through-processing vs. AI-attributed.
- 24-point grader–human gap.
- **Keywords:** due diligence

## Glossary
| Term | Definition |
|---|---|
| Creator–verifier | One agent makes, another checks |
| Software factory | Autonomous SDLC pipeline |
| Through-processing | End-to-end completion without human touch |
| Multi-armed bandit | Explore/exploit allocation |
| agents.md | Repo file guiding agents |

## Background and context
- A multi-agent system is composed of multiple interacting intelligent agents and can solve problems that are hard for a single agent or monolithic system ([source](https://en.wikipedia.org/wiki/Multi-agent_system)).

## References
- Videos linked above (6).
- https://en.wikipedia.org/wiki/Multi-agent_system
- Gemini notebook `092ed551-11b8-403c-a4ed-d0fba8269a8d` (Nabat account)
- Index: [[README]]
