---
tags: [ai-engineer, evals, reliability, durable-execution, robotics, sleeper-agents, benchmarks, aiDotEngineer-2026]
source: https://www.youtube.com/@aiDotEngineer/videos
batch: 43
parent: Evals, Observability & Reliability
videos: 11
notebook: 16962427-a559-460f-a3f9-f064ab80c185
updated: 2026-11-03
---

# Evaluating Vertical & Media AI

## TL;DR
- **Single scores lie.** Frame metrics (CLIP score, LPIPS) miss narrative drift in video. Single-run leaderboards are a "benchmark lottery" (Wolfbench recommends 5+ runs under uniform conditions).
- **The trust cliff.** At ~80% reliability, agents create *more* work. Real trust begins around 90%+.
- **Evals are a team sport.** At DoorDash: UI-first for non-engineers, API-first for engineers, then traces → golden sets → calibrated LLM judges.
- **Durable execution** (Restate, inspired by Flink) lets long-running agents resume exactly where they failed.
- **Sleeper-agent backdoors** pass behavioral tests. Detection works best on base-vs-fine-tuned *activation differences* tied to the training-data shift.
- **Robots** get an agentic brain (AWS Strands). The bottleneck is low-level robot foundation models, not reasoning.
- 3 of 11 talks are not covered (Modal, Filed, Anterior).

## Key ideas

### 1. Evaluate at the right granularity
Video needs temporal and story-level checks. Agentic evaluators with specialist tools catch errors early, closer to generation, where fixes are cheaper. Related: [[Code Quality & Autonomy]].

### 2. Reliability thresholds drive adoption
The 80% → 90% trust cliff. Be transparent about strengths, gaps being fixed, and what is out of scope. Keep the human "taking the wheel".

### 3. Distributions, not points
Use multi-run benchmarks with controlled versions, endpoints, temperature and resources, and inspect traces in Weave.

### 4. Infrastructure for long-running agents
Agent SDKs suit POCs. Production needs retries, state persistence and recovery. Related: [[Parallel & Long-Running Agents]].

### 5. Security through training-data forensics
Behavioral tests need the trigger in advance, and crosscoder features get diluted. Activation differences expose the backdoor.

```mermaid
flowchart TD
  G[Model / agent output] --> M{Eval method}
  M --> FM[Frame metrics: CLIP, LPIPS] -->|miss temporal drift| X1[Blind spot]
  M --> AE[Agentic evaluator + tools] --> SC[Self-correct early]
  M --> MR[Multi-run benchmark 5+] --> TR[Inspect traces - Weave]
  M --> HL[Human annotation] --> GS[Golden set] --> JC[Calibrated LLM judge]
  SC & TR & JC --> R[Reliability %]
  R -->|< ~80%| C[More work: trust cliff]
  R -->|>= ~90%| T[Trust]
  DE[Durable execution - Restate] -.keeps agents alive.-> G
  AD[Activation diff base vs fine-tune] -.detects backdoors.-> G
```

## Shared themes and disagreements
- **Shared:**
  - Aggregate scores hide failures.
  - Domain experts and operators belong in the eval loop.
  - Production needs state, tracing and self-correction.
- **Disagreement: automated vs. human-driven validation.** Agentic or synthetic eval loops vs. DoorDash and the robotics teams, who insist high stakes need human annotation and calibrated rubrics.
- **Disagreement: fine-tuning vs. harness engineering.** The sleeper-agent talk warns that fine-tuning can hide backdoors. Others invest in scaffolds and harnesses around base models.

## Per-video notes
> Gemini numbered its sections without titles and merged several talks. Matches marked inferred are judged from content. Speakers and dates come from the metadata.

### [What Lies Beneath the API](https://www.youtube.com/watch?v=HvZXAOZ3iv8)
- **Speaker:** Benjamin Cowen (Modal) · **Date:** 2026-06-02
- Not covered in Gemini's answer (title only).

### [Your LLM Deception Monitor Is Broken. The Fix Is in the Training Data](https://www.youtube.com/watch?v=IQkVMvXQKLY)
- **Speaker:** Sachin Kumar (LexisNexis) · **Date:** 2026-07-08
- Fine-tuned models can pass all behavioral tests and still hide backdoors.
- Behavioral tests need the trigger in advance; crosscoder features get diluted.
- The signal is the activation difference between the base and fine-tuned model.
- SmolLM2-360M experiments with procedural SQL-pattern data show a measurable directional shift.
- **Keywords:** sleeper agents, crosscoders, activation diff, backdoor

### [Chat and citations won't save your vertical AI](https://www.youtube.com/watch?v=RGiXcVxSD3s)
- **Speaker:** Atul Ramachandran (Filed Inc) · **Date:** 2026-07-11
- Not covered in Gemini's answer (title only).

### [Evaling Video Slop](https://www.youtube.com/watch?v=b_PmGocP4rc)
- **Speaker:** Maor Bril (Character.ai) · **Date:** 2026-07-24
- Match inferred (Gemini: "Video 1", speaker unassigned).
- Video generation is cheap, but there are hallucinations (phantom limbs, floating physics).
- CLIP score and LPIPS miss multi-second pacing and story consistency.
- Agentic evaluation with validation tools self-corrects, and catching drift near generation is cheaper.
- **Keywords:** video evals, temporal drift, CLIP score, LPIPS

### [Don't be data poor](https://www.youtube.com/watch?v=XAsb7MIAzm8)
- **Speaker:** Anuj Iravane (Anterior) · **Date:** 2026-08-19
- Not covered in Gemini's answer (title only).

### [AI Evals for Cross-Functional Teams](https://www.youtube.com/watch?v=bMjlRrWjdT0)
- **Speakers:** Nachiket Paranjape & Swaroop Chitlur Haridas (DoorDash) · **Date:** 2026-08-28
- Evals went from a solo engineering task to a team sport with strategy and operations, PM and engineering.
- UI-first, API-first and workflow-first platform.
- Loop: traces → down-sampling → expert annotation → golden datasets → judge calibration.
- Visible prompts and judge calibration build stakeholder trust.
- **Keywords:** DoorDash, LLM judge, golden dataset, annotation

### [Tell the Robot What You Want](https://www.youtube.com/watch?v=S6aSoQ6_u5A)
- **Speaker:** Sandhya Subramani (AWS) · **Date:** 2026-08-29
- Match inferred (Gemini's merged robotics section, "Sandy & Scout").
- AWS Strands agents give robots natural-language understanding and decision-making.
- Robots orchestrate preset policies and functions, e.g. continuous laundry folding.
- **Keywords:** Strands agents, robotics, natural language

### [Every step you take, every call you make: the reliable agent stack](https://www.youtube.com/watch?v=cI7zfqusmFU)
- **Speaker:** Giselle van Dongen (Restate) · **Date:** 2026-09-14
- Match inferred (Gemini: "Running Agents Reliably in Production").
- AI is moving from chat to async, long-running background processes.
- SDKs suit POCs; production needs retries, state and recovery.
- Restate borrows from Flink-style stream processing for durable execution.
- **Keywords:** durable execution, Restate, Apache Flink

### [Robot Demos Are Easy. Reliability Is Hard](https://www.youtube.com/watch?v=Sjfz1TqxzEs)
- **Speaker:** Jason Ma (Dyna Robotics) · **Date:** 2026-09-24
- Match inferred (the "with Jason" part of Gemini's robotics section).
- The bottleneck is low-level robot foundation models, not speech or reasoning.
- A general pre-trained backbone plus active-learning post-training generalizes across tasks.
- **Keywords:** robot foundation models, active learning, reliability

### [Why 80% Reliability Isn't Good Enough](https://www.youtube.com/watch?v=Emo5FGGY-wM)
- **Speaker:** Felipe Blanes (Amazon AGI Lab) · **Date:** 2026-10-09
- Match inferred (Gemini: "The Trust Cliff").
- At 80%, agents create more oversight work; at ~90%+ users trust them.
- Communicate strengths, the gaps being fixed, and what is out of scope.
- Users should feel they're "taking the wheel rather than abandoning the car".
- **Keywords:** trust cliff, reliability, human-in-the-loop

### [From Zero to Leaderboard: Agent Evaluation](https://www.youtube.com/watch?v=YIxzNZDDy1A)
- **Speaker:** Wolfram Ravenwolf (Weights & Biases) · **Date:** 2026-10-11
- Leaderboards collapse performance into one opaque average.
- Single runs are a "benchmark lottery"; use 5+ runs under uniform conditions.
- Wolfbench and Weave expose raw traces, configurations and comparison charts.
- Benchmark version, endpoint, temperature and resources can invalidate comparisons.
- **Keywords:** Wolfbench, Weave, benchmark lottery

## Glossary
| Term | Definition |
|---|---|
| Sleeper agent | A model with a hidden trigger-activated backdoor that passes normal evals |
| Crosscoder | Interpretability method learning shared features across base and fine-tuned activations |
| Durable execution | Persisting agent state and steps so work resumes after failure |
| Trust cliff | Reliability threshold (~80% vs. 90%+) where users start trusting an agent |
| Benchmark lottery | Variance from single-run evaluations |
| Golden dataset | Expert-annotated reference set for regression evals |

## Background and context
- **Sleeper agents:** Hubinger et al. (arXiv 2401.05566) trained models that write secure code when the prompt says 2023 but insert exploitable code when it says 2024, and found "such backdoor behavior can be made persistent" through standard safety training ([arXiv](https://arxiv.org/abs/2401.05566)).
- **Restate** describes itself as a platform to "build innately resilient backends", with dedicated AI-agent and workflow guides ([Restate docs](https://docs.restate.dev/)).

## References
- Videos linked above (11).
- https://arxiv.org/abs/2401.05566
- https://docs.restate.dev/
- Gemini notebook `16962427-a559-460f-a3f9-f064ab80c185` (Nabat account)
- Index: [[README]]
