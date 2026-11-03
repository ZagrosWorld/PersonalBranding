---
tags: [ai-engineer, agents, workflows, production, aiDotEngineer-2026]
source: https://www.youtube.com/@aiDotEngineer/videos
batch: 32
parent: Agents in Production
videos: 11
notebook: b6ba999f-e427-435e-9be6-ec42e979ca93
updated: 2026-11-03
---

# Coding Workflows & Production Access

## TL;DR
- Domain grounding beats off-the-shelf.
- Synthetic data is messy at scale.
- Bank AI is an org problem.

## Key ideas
1. **Data.** Related: [[Open RAG & Personalization]].

```mermaid
flowchart LR
  N0[clinical AI] --> N1[GPU deploy] --> N2[synthetic data] --> N3[finance]
```

## Per-video notes
> Speakers and dates come from YouTube metadata. Gemini merged the two synthetic-data talks; FQwTqUmcbRg marked uncovered.

### [Full Walkthrough: Workflow for AI Coding](https://www.youtube.com/watch?v=-QFHIoCo-Ko)
- **Speaker:** Matt Pocock · **Date:** 2026-04-24
- Not covered in the notebook answer.

### [GPU Cloud Deployment Without Leaving Your IDE](https://www.youtube.com/watch?v=zDGHt0LB-dA)
- **Speaker:** Audry Hsu, RunPod · **Date:** 2026-06-09
- Deploy GPU cloud workloads from inside the IDE.
- **Keywords:** GPU deploy

### [We Gave an Agent Production Code Access and Then Tried to Sleep at Night](https://www.youtube.com/watch?v=LqLoYksJ6do)
- **Speaker:** Moritz Johner, Form3 · **Date:** 2026-07-20
- Not covered in the notebook answer.

### [The Messy Reality of Scale: Synthetic Data and Pre-Training](https://www.youtube.com/watch?v=KhYifX22yhE)
- **Speaker:** Marah Abdin & Robert McHardy, poolside · **Date:** 2026-07-25
- *Matched to this video by inference.*
- Synthetic data at pre-training scale is messy (Gemini merged two synthetic-data talks; mapped here).
- **Keywords:** synthetic data

### [Why Off-the-Shelf AI Doesn't Understand Money](https://www.youtube.com/watch?v=Owb8g3yDyzo)
- **Speaker:** Udi Menkes, Intuit · **Date:** 2026-07-29
- Generic models misread financial semantics; domain grounding needed.
- **Keywords:** finance

### [Emulated: The Data for Fully Autonomous Software Engineers and Companies](https://www.youtube.com/watch?v=zkX03APVj0M)
- **Speaker:** Joseph Wang · **Date:** 2026-07-31
- Not covered in the notebook answer.

### [IT Admin for the AI Workforce](https://www.youtube.com/watch?v=q-WOjZhOMCA)
- **Speaker:** Sarthak Aggarwal, Decawork · **Date:** 2026-08-20
- Not covered in the notebook answer.

### [Inside 847 Production Clinical AI Notes](https://www.youtube.com/watch?v=yqF6XhzbWBk)
- **Speaker:** Sebastian Fox, Composo · **Date:** 2026-08-22
- Analysis of 847 production clinical AI notes.
- **Keywords:** clinical AI

### [One Operator, Many Drones: Inside Skydio's Autonomy Stack](https://www.youtube.com/watch?v=2wgPHvW0mG8)
- **Speaker:** Suchet Bargoti, Skydio · **Date:** 2026-09-24
- Skydio's autonomy stack lets one operator run many drones.
- **Keywords:** autonomy

### [Lessons from Generating 12 Trillion Synthetic Tokens](https://www.youtube.com/watch?v=FQwTqUmcbRg)
- **Speaker:** Bogdan Gaza, DatologyAI · **Date:** 2026-10-02
- Not covered in the notebook answer.

### [Deploying AI Inside a Bank Is Not an Engineering Problem](https://www.youtube.com/watch?v=3ZlQk4-knWM)
- **Speaker:** Paden Gayle, Applied AI Engineers · **Date:** 2026-10-13
- Bank AI deployment is organizational and regulatory, not just engineering.
- **Keywords:** banking

## Shared themes and disagreements
- Shared: Domain grounding beats off-the-shelf.

## Glossary
| Term | Definition |
|---|---|
| Synthetic data | Artificially generated training data |

## Background and context
- Synthetic data are "artificially generated data not produced by real-world events" ([Wikipedia](https://en.wikipedia.org/wiki/Synthetic_data)).

## References
- Videos: [-QFHIoCo-Ko](https://www.youtube.com/watch?v=-QFHIoCo-Ko) · [zDGHt0LB-dA](https://www.youtube.com/watch?v=zDGHt0LB-dA) · [LqLoYksJ6do](https://www.youtube.com/watch?v=LqLoYksJ6do) · [KhYifX22yhE](https://www.youtube.com/watch?v=KhYifX22yhE) · [Owb8g3yDyzo](https://www.youtube.com/watch?v=Owb8g3yDyzo) · [zkX03APVj0M](https://www.youtube.com/watch?v=zkX03APVj0M) · [q-WOjZhOMCA](https://www.youtube.com/watch?v=q-WOjZhOMCA) · [yqF6XhzbWBk](https://www.youtube.com/watch?v=yqF6XhzbWBk) · [2wgPHvW0mG8](https://www.youtube.com/watch?v=2wgPHvW0mG8) · [FQwTqUmcbRg](https://www.youtube.com/watch?v=FQwTqUmcbRg) · [3ZlQk4-knWM](https://www.youtube.com/watch?v=3ZlQk4-knWM)
- https://en.wikipedia.org/wiki/Synthetic_data
- Gemini notebook `b6ba999f-e427-435e-9be6-ec42e979ca93`
- Index: [[README]]
