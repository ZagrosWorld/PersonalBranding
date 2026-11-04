---
tags: [durable-agents, workflows, real-time, continual-learning, healthcare, ai-engineer, aiDotEngineer-2026]
source: https://www.youtube.com/@aiDotEngineer/videos
batch: 85
parent: Multi-Agent & Orchestration
videos: 9
notebook: d5b99500-9410-4976-b539-fd419fc8a5a2
updated: 2026-11-04
---

# Durable Agents & Workflows

## TL;DR
- **Building the median:** AI code defaults to median output. Distribution and a "novelty budget" are the moats. Open weights don't mean open inference, and a demo means "start working from here".
- **AI UX is broken by transport (Ably):** single-client HTTP streams fail. You need resumable delivery, cross-device continuity, and live steering.
- **remobi:** a PWA that bridges mobile touch to tmux to monitor terminal agents.
- **Verifiable continual learning (RELAI):** model, harness and memory layers. Replayability, holisticness, lifelongness, efficiency.
- **Oncology prior auth (Risa):** EV, auth-status, medical-necessity and submission agents with a self-healing loop.
- 5 of 9 talks covered, 4 skipped.

## Key ideas

### 1. Durability beyond demos
Related: [[Agent Runtimes & Architecture]].

### 2. Resumable streams
Related: [[Voice Agent Engineering]].

### 3. Learning without regressions
Related: [[Compute, Data & Continual Learning]].

### 4. Vertical multi-agent pipelines
Related: [[Healthcare, Biology & Industry AI]].

```mermaid
flowchart LR
  F[Production failure] --> SIM[Lift to replayable simulation]
  SIM --> R{Route fix}
  R --> M[Model weights]
  R --> H[Harness: prompts/skills/tools]
  R --> ME[Memory]
  M & H & ME --> REG[Regression check] --> DEP[Deploy]
```

## Shared themes and disagreements
- **Shared:**
  - Beyond fragile demos.
  - State, recovery and reliability.
  - Structured layers.
- **Disagreement: where innovation happens.** Hari: distribution and novelty; others: architecture and learning loops.
- **Disagreement: interaction.** Rich real-time messaging vs. a lightweight tmux PWA.

## Per-video notes
> Speakers and dates come from the metadata. Gemini spellings: "Hari" = Hariprasad Sudharshan, "Sel It / Reli" = Soheil Feizi / RELAI, "Anan Shankar / Resa" = Anant Shankhdhar / Risa Labs, "Remobi" = remobi.app.

### Building durable Agents with Workflow DevKit & AI SDK ([video](https://www.youtube.com/watch?v=kmV-qg4uoNI))
- **Speaker:** Peter Wielander, Vercel · **Date:** 2026-01-06
- Not covered in Gemini's answer (title only).

### OpenAI + @Temporalio : Building Durable, Production Ready Agents ([video](https://www.youtube.com/watch?v=k8cnVCMYmNc))
- **Speaker:** Cornelia Davis, Temporal · **Date:** 2026-01-12
- Not covered in Gemini's answer (title only).

### Two Roads to Durable Agents: Replay vs. Snapshot ([video](https://www.youtube.com/watch?v=svCnShDvgQg))
- **Speaker:** Eric Allam, CEO, Trigger.dev · **Date:** 2026-05-10
- Not covered in Gemini's answer (title only).

### [Why Your AI UX Is Broken (and It's Not the Model's Fault)](https://www.youtube.com/watch?v=YNJvm7t3yq8)
- **Speaker:** Mike Christensen, Ably · **Date:** 2026-05-17
- Single-client HTTP streams limit UX.
- Survive Wi-Fi to cellular switches; resume.
- Sync across devices and tabs.
- Steer agents mid-task.
- **Keywords:** real-time messaging

### Using Spec-Driven Development for Production Workflows ([video](https://www.youtube.com/watch?v=IddXPepIAS4))
- **Speaker:** Erik Hanchett, AWS · **Date:** 2026-06-28
- Not covered in Gemini's answer (title only).

### [Continual Learning for AI Agents: From Failures to Durable Improvements](https://www.youtube.com/watch?v=2IxD9OB3XuQ)
- **Speaker:** Soheil Feizi, RELAI · **Date:** 2026-07-04
- Learn without forgetting.
- Model, harness and memory layers.
- VCL: proven to help, proven not to break.
- Lift logs into simulations.
- **Keywords:** verifiable continual learning

### [remobi.app: Don't change your terminal workflow for mobile](https://www.youtube.com/watch?v=5192csoTkVo)
- **Speaker:** not named in the metadata · **Date:** 2026-07-12
- "AI psychosis" urge to monitor agents.
- Trust issues with relays and SSH UX.
- PWA bridging touch to tmux.
- Switch plan mode from mobile.
- **Keywords:** remobi

### [Can Oncology Workflows Run Without Human Touch?](https://www.youtube.com/watch?v=_cVfz88_j7A)
- **Speaker:** Anant Shankhdhar, Risa Labs · **Date:** 2026-07-19
- Prior authorizations for cancer patients.
- EV, auth, medical-necessity and submission agents.
- Patient graph vs. policy, with confidence scores.
- Self-healing loop.
- **Keywords:** oncology prior auth

### [I Spent Two Years Building the Median](https://www.youtube.com/watch?v=0JZy5AuuQzc)
- **Speaker:** Hariprasad Sudharshan · **Date:** 2026-10-14
- AI output defaults to the median.
- Distribution is the moat; novelty budget.
- Open weights ≠ open inference.
- Demos are a starting point.
- **Keywords:** median, novelty

## Glossary
| Term | Definition |
|---|---|
| Durable execution | Workflows that survive crashes and resume |
| VCL | Verifiable continual learning |
| Resumable stream | Stream that continues after reconnect |
| Prior authorization | Insurer pre-approval for treatment |
| Novelty budget | Investment in non-median ideas |

## Background and context
- Distributed systems are systems whose components sit on networked computers and coordinate by passing messages ([source](https://en.wikipedia.org/wiki/Distributed_computing)).

## References
- Videos linked above (9).
- https://en.wikipedia.org/wiki/Distributed_computing
- Gemini notebook `d5b99500-9410-4976-b539-fd419fc8a5a2` (Nabat account)
- Index: [[README]]
