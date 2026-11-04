---
tags: [ai-engineer, evals, model-routing, contamination, harness, continual-learning, visual-reasoning, aiDotEngineer-2026]
source: https://www.youtube.com/@aiDotEngineer/videos
batch: 49
parent: Evals, Observability & Reliability
videos: 11
notebook: 11b72ca9-d72f-4614-9b98-f3b8144807af
updated: 2026-11-04
---

# Eval Pitfalls & Model Behavior

## TL;DR
- **Contaminated benchmarks mislead.** Datacurve's DeepSWE (Gemini: "Deep Suite") has **113 original tasks** across ~100 repos in five languages and replaced SWE-bench Pro on Artificial Analysis' coding index.
- **Stop chasing benchmarks for routing.** DigitalOcean gives three reasons to drop the one-model habit: runaway cost, model fit, and failover risk. Cognition's router reportedly beats single frontier models.
- **The harness, not the model, is the production boundary**: own the state, order the mutation, prove the action. "A transcript tells you what the agent said; a receipt tells you what the system allowed."
- **Train on your own knowledge.** Will Brown (Prime Intellect) argues progress comes from training on enterprise workflows and production traces, not prompts.
- **Continual learning** needs both stability (keep the past) and plasticity (update priors).
- **Frontier models still reason poorly about images** (chessboard hallucinations, Elorian).
- 1 of 11 talks uncovered (State of Data). Off-batch material in Gemini's answer was dropped.

## Key ideas

### 1. Benchmark hygiene
Scraped GitHub PRs bring clustering, PR leakage and brittle verifiers. Related: [[LLM Benchmarking]], [[Coding Benchmarks & Evals at Scale]].

### 2. Routing as an eval problem
Routing is about knowing each model's strengths per task, not just using smaller models. Workloads have shifted to reasoning and "heartbeat" agents that emit tokens constantly.

### 3. Deterministic harness around a probabilistic engine
Engine vs. steering, brakes, dashboard and black box. Related: [[Harness Engineering & Agent Surfaces]].

### 4. From prompts to weights
Implicit org knowledge (emails, meetings) becomes training data and blended real/synthetic environments. Related: [[Self-Improving Agents]].

### 5. Generative media and world models
Low-latency generation unlocks iteration; video models are pitched as world models that complement language.

```mermaid
flowchart LR
  Q[Task] --> R{Router}
  R -->|cost / fit / failover| M1[Frontier model]
  R --> M2[Small or local model]
  M1 & M2 --> H[Harness: own state · order mutation · prove action]
  H --> RC[Receipt: allowed / attempted / executed / confirmed]
  RC --> EV[Evals on clean benchmarks: DeepSWE]
  EV -->|contamination-free signal| R
  RC --> TR[Production traces] --> TRAIN[Training + continual learning]
  TRAIN --> M2
```

## Shared themes and disagreements
- **Shared:**
  - Multi-model orchestration beats single monoliths.
  - Data quality over raw scale.
  - Long-horizon execution with robust harnesses.
- **Disagreement: benchmark trust.** Many developers still rely on SWE-bench-style leaderboards; Datacurve argues they are contaminated and need replacement.
- **Disagreement: capability vs. control.** Some push smarter or larger models; the harness view says the model is only an engine and control sits in deterministic code.

## Per-video notes
> Gemini renamed most speakers or left them unnamed. Matches marked inferred are judged from content against the 11 batch URLs. Speakers and dates come from the metadata. Gemini spellings: "Demetrio" = Dumitru Erhan, "Deep Suite" = DeepSWE, "Data Curve" = Datacurve, "Client" = Cline (likely), "Archa" = Archana Kamath, "Elorium" = Elorian. Unmatched names in Gemini's list (Serena, Walden, Tate, Jandra Matic, "Schmidt Herburver", "Mini Suite") are not used.

### [Evals Are Broken, Use Them Anyway](https://www.youtube.com/watch?v=QuuIywMG4s8)
- **Speaker:** Ara Khan (Cline) · **Date:** 2026-06-06
- Match inferred, low confidence (Gemini Video 5, "Unnamed Speaker (Client)").
- Hill climbing showed uneven performance across model families: strong on Anthropic, weaker at first on Gemini and mini models.
- Supporting more model families opened up whole user groups.
- Evaluation is iterative, driven by community feedback.
- **Keywords:** hill climbing, model families, community feedback

### [Stop Making Models Bigger, Make Them Behave](https://www.youtube.com/watch?v=TNwJ1LMiENk)
- **Speaker:** Kobie Crawford (Snorkel) · **Date:** 2026-06-10
- Match inferred (Gemini Video 6, unnamed "research team").
- The title is a punchy way of saying big wins come from high-quality data applied to the right problem.
- Research partnerships with UC Berkeley groups (Gemini: "RLM" and Agentica).
- **Keywords:** data quality, research partnerships

### [DeepSWE: A Contamination-Resistant Coding Benchmark](https://www.youtube.com/watch?v=Yk87oUPVaxU)
- **Speaker:** James Shi (Datacurve) · **Date:** 2026-07-26
- 113 original long-horizon tasks in TypeScript, JavaScript, Python, Rust and Go across ~100 repos (low tasks-per-repo median).
- Replaced SWE-bench Pro on Artificial Analysis' coding index because of clustering, PR leakage and brittle verifiers.
- Clear separation between top frontier models (Claude, GPT, Gemini Pro).
- Next: wider taxonomy, bug localization, refactoring tasks, better harnesses.
- **Keywords:** DeepSWE, contamination, long-horizon SWE

### [State of Data](https://www.youtube.com/watch?v=ZyIoTOAbRfs)
- **Speaker:** Sean Cai (Independent / State of Data) · **Date:** 2026-07-26
- Not covered in Gemini's answer (title only).

### [The Model Was Right. The Harness Failed.](https://www.youtube.com/watch?v=BInpv7lGp1o)
- **Speaker:** Vinoth Govindarajan (OpenAI) · **Date:** 2026-07-29
- Match inferred (Gemini Video 7, unnamed; content fits the title).
- The harness owns state transitions, authority checks, ordered commits and receipts.
- Three rules: own the state, order the mutation, prove the action.
- Model = engine; harness = steering, brakes, road rules, dashboard, black box.
- **Keywords:** production harness, receipts, state transitions

### [The State of Model Routing](https://www.youtube.com/watch?v=QHBjufYK8TA)
- **Speakers:** NVIDIA, Cognition, OpenRouter panel · **Date:** 2026-08-06
- Model routing is new and fast-moving, with room for startups.
- Cognition's router (Gemini: "Fusion") reportedly outperforms individual frontier models.
- Routing means knowing each model's behavior per task, not only using smaller models.
- Workloads moved from QA to reasoning and constant "heartbeat" agents.
- Goals: quality, cost, local vs. cloud.
- **Keywords:** model routing, heartbeats, OpenRouter

### [Beyond Static Intelligence: Evaluating Continual Learning](https://www.youtube.com/watch?v=iqloyWCGYQQ)
- **Speaker:** Parth Asawa (UC Berkeley) · **Date:** 2026-08-12
- Match inferred (Gemini Video 9, unnamed).
- Stability failures: agents lose past information and revert to over-predictions.
- Plasticity: updating priors from new information.
- Evaluated with externalized memory (a notepad system); models miss new cohort definitions or study schemas.
- **Keywords:** stability, plasticity, external memory

### [Preferences Over Benchmarks: Model Routing](https://www.youtube.com/watch?v=FvxY8oPoI8o)
- **Speakers:** Archana Kamath & Tyler Gillam (DigitalOcean) · **Date:** 2026-08-22
- Chasing top benchmark scores is the wrong instinct for model selection.
- Three reasons: exploding spend (companies capping usage), model fit, risk and failover.
- Cost-optimization discipline is arriving in months, not the 15 years cloud took.
- DigitalOcean puts inference routing between infrastructure and managed agents.
- **Keywords:** inference router, cost, failover

### [SOTA Generative Media Panel](https://www.youtube.com/watch?v=KLDdXOw6jIc)
- **Speakers:** Dumitru Erhan, Shane Gu & Nicole Brichtova (Google DeepMind) · **Date:** 2026-08-30
- New models (Nano Banana) with ~3-second latency enable fast ideation.
- Gemini Omni Flash APIs bring multimodal capabilities to developers.
- Video models as world models capturing causal information; language is a "lossy single pipe".
- Hard parts: instruction following, physical and spatial consistency (virtual try-on, interior design).
- **Keywords:** Nano Banana, Omni, world models

### [The Best Models Still Reason Like Toddlers](https://www.youtube.com/watch?v=A_I8mw8yfns)
- **Speaker:** Andrew Dai (Elorian) · **Date:** 2026-09-23
- Frontier models (Claude, ChatGPT, Gemini) hallucinate chessboard squares.
- Generative video lacks physical grounding and produces "Hollywood" physics.
- Classic vision tools (SAM 3, YOLO, Mask R-CNN) label pixels but don't reason.
- Visual thinking needs multi-step interaction (e.g., draw boxes, narrow options). Mechanical design and CAD are largely untouched.
- **Keywords:** visual reasoning, grounding, CAD

### [Your Company Should Train Its Own AI Models](https://www.youtube.com/watch?v=5SRjPT2Eo7A)
- **Speaker:** Will Brown (Prime Intellect) · **Date:** 2026-11-02
- Implicit knowledge sits in emails, meeting notes and between the lines.
- Real progress comes from training on high-value repeatable workflows, not prompts.
- Production traces become blended real and synthetic environments.
- Goal: self-improving organizations whose agents scale with internal data.
- **Keywords:** enterprise training, continual learning, environments

## Glossary
| Term | Definition |
|---|---|
| Model routing | Sending each request to the best-fit model by cost, quality or availability |
| Contamination | Benchmark tasks leaking into training data |
| Production harness | Deterministic layer managing state, authority checks, commits and receipts |
| Receipt | Record of what the system allowed, attempted, executed and confirmed |
| Stability / plasticity | Keeping old knowledge vs. adapting to new data |
| World model | Learned predictive model of an environment's dynamics |
| Visual grounding | Linking language concepts to spatial and physical reality in images |

## Background and context
- **Stability-plasticity dilemma:** Wikipedia's "Catastrophic interference" article describes catastrophic forgetting as a "radical manifestation of the 'sensitivity-stability' dilemma or the 'stability-plasticity' dilemma": building a network that is "sensitive to, but not disrupted by, new information" ([Wikipedia](https://en.wikipedia.org/wiki/Catastrophic_interference)).

## References
- Videos linked above (11).
- https://en.wikipedia.org/wiki/Catastrophic_interference
- Gemini notebook `11b72ca9-d72f-4614-9b98-f3b8144807af` (Nabat account)
- Index: [[README]]
