---
tags: [ai-engineer, production-ai, synthetic-data, regulated-ai, evaluation, aiDotEngineer-2026]
source: https://www.youtube.com/@aiDotEngineer/videos
batch: 32
parent: Coding Agents & AI-Assisted Development
videos: 11
notebook: b6ba999f-e427-435e-9be6-ec42e979ca93
updated: 2026-11-03
---

# Coding Workflows & Production Access

## TL;DR
- Frontier models know a lot but fail in production because they lack grounding, verification and domain experience (the "grounding and evaluation gap").
- Clinical scribes fail mostly by omission and misinterpretation, not classic hallucination; a judge agent after generation catches these.
- In 500-day business simulations, frontier LLMs often bankrupted companies; Intuit grounds finance AI on real outcomes with RL.
- The web data wall (~30T tokens, per the talk) pushes pre-training toward synthetic data, which brings its own S3 and GPU-failure headaches.
- In banks, deploying AI is a governance problem first: data owners, allowed uses and hosting come before pipelines.

## Key ideas

### 1. Judge after generating, don't only fix the generator
Composo's clinical-notes talk: expert judgment is tacit and moving, so static rubrics go stale. A post-output judge pulls similar cases, expert corrections and guidelines for each output, and every correction feeds the loop. Related: [[Evaluating Vertical & Media AI]], [[LLM-as-Judge & Eval Basics]].

### 2. Context is not experience
Intuit: models have "read about money" but never seen outcomes, e.g. cutting the largest vendor cost might kill 97% of revenue. RL on state-action-outcome data grounds advice.

### 3. Synthetic data at trillion-token scale
poolside and DatologyAI: automixers for cheap sweeps, web sampling for recall, rephrasing and multi-domain recipes (BeyondWeb). At scale, S3 metadata overhead and GPU failures need robust progress tracking.

### 4. Infra and embodiment
RunPod Flash runs inference from the IDE without Docker rebuilds; Skydio drones sit in docks as infrastructure and turn VLM commands into API trajectories, splitting edge safety from cloud planning.

### 5. Governance in regulated deployments
Every dataset has an owner; confirm accountability, allowed use and hosting before building retrieval. Related: [[Enterprise Readiness & Agent Costs]].

```mermaid
flowchart TB
  M[Frontier model] --> G{Grounding & evaluation gap}
  G --> J[Post-output judge agent<br/>clinical notes - Composo]
  G --> O[Outcome-based RL<br/>finance - Intuit]
  G --> S[Synthetic pre-training data<br/>poolside, DatologyAI]
  G --> E[Edge + cloud autonomy<br/>drones - Skydio]
  G --> GV[Data owner / use / hosting checks<br/>banks]
  J -->|expert corrections| J
  O -->|new outcomes| O
```

## Shared themes and disagreements
- **Shared:** pure prompting is not enough for production; progress comes from feedback loops (judges, RL on outcomes, telemetry retraining); fast iteration needs specialized tooling.
- **Disagreement - scale vs. grounding:** pre-training talks push scale (trillions of synthetic tokens); domain talks argue quantity without outcome grounding produces confident failure.
- **Disagreement - fix at source vs. check after:** Composo prefers post-output checkers over fixing the generator; pre-training teams optimize the base data mix from the ground up.

## Per-video notes
> Speakers and dates from YouTube metadata. Gemini merged the two synthetic-data talks into one section and skipped four videos.

### [Full Walkthrough: Workflow for AI Coding](https://www.youtube.com/watch?v=-QFHIoCo-Ko)
- **Speaker:** Matt Pocock · **Date:** 2026-04-24
- Not covered in Gemini's answer (title only).

### [GPU Cloud Deployment Without Leaving Your IDE](https://www.youtube.com/watch?v=zDGHt0LB-dA)
- **Speaker:** Audry Hsu (RunPod) · **Date:** 2026-06-09
- The usual loop (commit, build Docker, push registry, allocate GPU) is a big productivity drag.
- Flash, RunPod's Python SDK, runs code and inference from the local IDE without container rebuilds.
- Billing only for active request runtime.
- Multi-model pipelines, e.g. Qwen writes prompts, DreamShaper renders, Nano Banana refines.
- **Keywords:** RunPod Flash, serverless GPU, multi-model pipelines

### [We Gave an Agent Production Code Access and Then Tried to Sleep at Night](https://www.youtube.com/watch?v=LqLoYksJ6do)
- **Speaker:** Moritz Johner (Form3) · **Date:** 2026-07-20
- Not covered in Gemini's answer (title only).

### [The Messy Reality of Scale: Synthetic Data and Pre-Training](https://www.youtube.com/watch?v=KhYifX22yhE)
- **Speakers:** Marah Abdin & Robert McHardy (poolside) · **Date:** 2026-07-25
- Gemini combined this with the DatologyAI talk; attribution of individual points is inferred.
- Scaling laws need ever more data, but web text is finite (~30T tokens cited).
- Automixers allow cheap data-mix sweeps before expensive runs; web sampling tuned for recall.
- **Keywords:** data wall, automixer, pre-training data mix

### [Why Off-the-Shelf AI Doesn't Understand Money](https://www.youtube.com/watch?v=Owb8g3yDyzo)
- **Speaker:** Udi Menkes (Intuit) · **Date:** 2026-07-29
- 500-day simulations with $1M capital: frontier LLMs often went bankrupt and lost to rule-based systems.
- "Context is not experience": models lack observed outcomes of real business actions.
- Intuit trains RL models on millions of state-action-outcome vectors.
- Good advisors combine outcome grounding with user preferences and behavior.
- **Keywords:** outcome grounding, RL, business simulation, Intuit

### [Emulated: The Data for Fully Autonomous Software Engineers and Companies](https://www.youtube.com/watch?v=zkX03APVj0M)
- **Speaker:** Joseph Wang · **Date:** 2026-07-31
- Not covered in Gemini's answer (title only).

### [IT Admin for the AI Workforce](https://www.youtube.com/watch?v=q-WOjZhOMCA)
- **Speaker:** Sarthak Aggarwal (Decawork) · **Date:** 2026-08-20
- Not covered in Gemini's answer (title only).

### [Inside 847 Production Clinical AI Notes](https://www.youtube.com/watch?v=yqF6XhzbWBk)
- **Speaker:** Sebastian Fox (Composo) · **Date:** 2026-08-22
- Notes can read fine yet omit vital context (e.g. jaw pain + headache in an elderly patient, possible giant cell arteritis).
- Failures are often misinterpretations ("Humalog" vs "Humulin") or recording the opposite of the final decision.
- Expert judgment is tacit and changes, so static rubrics go stale.
- A per-output judging agent with similar cases, corrections and guidelines; each correction improves the system.
- **Keywords:** ambient scribes, omission, judge agents, context engineering

### [One Operator, Many Drones: Inside Skydio's Autonomy Stack](https://www.youtube.com/watch?v=2wgPHvW0mG8)
- **Speaker:** Suchet Bargoti (Skydio) · **Date:** 2026-09-24
- Docked, always-ready drones for utilities, public safety and construction.
- VLMs turn natural commands ("look for a white jeep") into API trajectories without if-else scripts.
- Safety-critical actions on the edge; long-horizon planning and RL in the cloud.
- **Keywords:** drones as infrastructure, VLM, edge autonomy

### [Lessons from Generating 12 Trillion Synthetic Tokens](https://www.youtube.com/watch?v=FQwTqUmcbRg)
- **Speaker:** Bogdan Gaza (DatologyAI) · **Date:** 2026-10-02
- Merged with the poolside talk in Gemini's answer; attribution inferred.
- Synthetic recipes (rephrasing, multi-domain web/math/code pipelines such as BeyondWeb).
- Trillion-token runs hit S3 metadata overhead and GPU instability; need robust progress tracking.
- **Keywords:** synthetic data, BeyondWeb, rephrasing, infra at scale

### [Deploying AI Inside a Bank Is Not an Engineering Problem](https://www.youtube.com/watch?v=3ZlQk4-knWM)
- **Speaker:** Paden Gayle (Applied AI Engineers) · **Date:** 2026-10-13
- Deployment triggers security, legal and risk audits on infra, data rights and review accountability.
- Identify the accountable data owner, allowed uses and hosting before designing retrieval.
- **Keywords:** governance, data ownership, regulated AI

## Glossary
| Term | Definition |
|---|---|
| Grounding and evaluation gap | Gap between a model's general knowledge and reliable behavior in a real domain |
| Post-output judge | An agent that reviews each generated output with case-specific context |
| Outcome-based grounding | Training on what actually happened after actions, not on text about them |
| Automixer | Component for cheap sweeps over data mixes before large pre-training runs |
| Data wall | The point where high-quality web text runs out |
| Drones as infrastructure | Permanently docked drones launched on demand by high-level commands |

## Background and context
- **BeyondWeb:** DatologyAI's paper describes BeyondWeb as a synthetic data generation framework for pretraining that outperforms Cosmopedia and Nemotron-Synth by up to 5.1 and 2.6 points across 14 benchmarks and trains up to 7.7× faster than open web data ([arXiv 2508.10975](https://arxiv.org/abs/2508.10975)).
- **The data wall:** the same paper says scaling data quantity "eventually leads to diminishing returns, hitting a data wall", and concludes there is "no silver bullet" for synthetic data quality ([arXiv 2508.10975](https://arxiv.org/abs/2508.10975)).

## References
- Videos: [-QFHIoCo-Ko](https://www.youtube.com/watch?v=-QFHIoCo-Ko) · [zDGHt0LB-dA](https://www.youtube.com/watch?v=zDGHt0LB-dA) · [LqLoYksJ6do](https://www.youtube.com/watch?v=LqLoYksJ6do) · [KhYifX22yhE](https://www.youtube.com/watch?v=KhYifX22yhE) · [Owb8g3yDyzo](https://www.youtube.com/watch?v=Owb8g3yDyzo) · [zkX03APVj0M](https://www.youtube.com/watch?v=zkX03APVj0M) · [q-WOjZhOMCA](https://www.youtube.com/watch?v=q-WOjZhOMCA) · [yqF6XhzbWBk](https://www.youtube.com/watch?v=yqF6XhzbWBk) · [2wgPHvW0mG8](https://www.youtube.com/watch?v=2wgPHvW0mG8) · [FQwTqUmcbRg](https://www.youtube.com/watch?v=FQwTqUmcbRg) · [3ZlQk4-knWM](https://www.youtube.com/watch?v=3ZlQk4-knWM)
- https://arxiv.org/abs/2508.10975
- Gemini notebook `b6ba999f-e427-435e-9be6-ec42e979ca93` (Nabat account)
- Index: [[README]]
