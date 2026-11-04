---
tags: [small-models, on-device, fine-tuning, edge-ai, rl, ai-engineer, aiDotEngineer-2026]
source: https://www.youtube.com/@aiDotEngineer/videos
batch: 80
parent: Training, Fine-Tuning & RL
videos: 12
notebook: 597a326b-8ba8-4967-9c1e-fa15ab57c3b7
updated: 2026-11-04
---

# Small & On-Device Models

## TL;DR
- **Specialization beats scale:** 350M–4B models with good data match or beat giants.
- **Snorkel:** a 4B Qwen reaches ~60% pass@1 on finance tasks vs. 51% for the 235B variant, and generalizes to BFCL.
- **LFM 2.5 350M** beats LFM2 on GPQA, IFBench and tool use.
- **Self-healing ETL:** deterministic rules, then Q-learning for bounded choices, then external safety overrides on AWS.
- **Google AI Edge:** MediaPipe and LiteRT on 2.7B+ devices.
- **Web video for robot world models:** ~1M hours of video plus 62 robot hours.
- 8 of 12 talks covered (6 inferred), 4 skipped.

## Key ideas

### 1. Small model post-training
Related: [[RL & Post-Training]].

### 2. Determinism plus learned policy
Safety outside the policy. Related: [[Guardrails & Compliance]].

### 3. On-device
Related: [[Gemini Multimodal & On-Device]].

### 4. Data flywheels
Production diffs as signal. Related: [[Prompt Engineering & DSPy]].

```mermaid
flowchart LR
  R[Deterministic anomaly rules] --> Q[Q-learning policy: retry/rollback]
  Q --> S[Safety overrides]
  S -->|uncertain| H[Escalate to human]
  S --> A[Act: Lambda, EventBridge]
```

## Shared themes and disagreements
- **Shared:**
  - Specialization over scale.
  - Agentic discipline and safety guards.
  - Data flywheels from production traces.
- **Disagreement: open vs. closed in security.** Fine-tuned open models vs. a frontier lead.
- **Disagreement: RL vs. SFT.** Distillation may be too SFT-like for doom-loop reduction.

## Per-video notes
> Speakers and dates come from the metadata. Gemini spellings: "Charles" = Charles Dickens (Snorkel), "Thomas & Yuri" = Thom Wolf & Uri Rolls, "LFM 2.5M" = LFM 2.5 350M, "PFCL/T2bench" = BFCL/τ²-bench, "JPA" = likely GEPA (unconfirmed).

### [Everything I Learned Training Frontier Small Models](https://www.youtube.com/watch?v=fLUtUkqYHnQ)
- **Speaker:** Maxime Labonne, Liquid AI · **Date:** 2026-04-29
- Match inferred (Gemini §2).
- Scaling with tokens holds at small size.
- LFM 2.5 350M beats LFM2 350M.
- Target capabilities (extraction, tools).
- Local models for latency and regulated use.
- **Keywords:** LFM, small models

### [From 46% to 90%: Fine-Tuning Tiny LLMs for On-Device Agents](https://www.youtube.com/watch?v=-TiET_K-E_g)
- **Speaker:** Cormac Brick, Google · **Date:** 2026-05-20
- Match inferred (Gemini §8).
- Latency, privacy, offline, cost.
- MediaPipe, LiteRT-LM, LiteRT on CPU/GPU/NPU.
- 2.7B+ devices; Gemini Nano via AICore.
- **Keywords:** Google AI Edge

### Introducing WebMCP: Agents in the Browser ([video](https://www.youtube.com/watch?v=LMbeDEQO6QM))
- **Speaker:** RL Nabors · **Date:** 2026-05-23
- Not covered in Gemini's answer (title only).

### How We Built Zeta2: Training an Edit Prediction Model in Production ([video](https://www.youtube.com/watch?v=phchDt63qAA))
- **Speaker:** Ben Kunkle, Zed · **Date:** 2026-05-30
- Not covered in Gemini's answer (title only).

### Frontier results, on device ([video](https://www.youtube.com/watch?v=fWXJM-J0ZB8))
- **Speaker:** RL Nabors, Arize · **Date:** 2026-06-28
- Not covered in Gemini's answer (title only).

### [Using RL Agent to Detect and Remediate ETL Pipeline Failures](https://www.youtube.com/watch?v=LrGCT7G_rU8)
- **Speaker:** Anna Marie Benzon · **Date:** 2026-06-28
- Match inferred (Gemini §6).
- ~2.5-day manual recovery vs. minutes.
- Rules → Q-learning → safety overrides.
- EventBridge, Lambda, CloudWatch, Glue, S3.
- Escalate to humans when uncertain.
- **Keywords:** self-healing ETL

### [Training Frontier Models to Out-Think Hackers](https://www.youtube.com/watch?v=O-CBZ3JtRvo)
- **Speakers:** Uri Rolls, Arithmetic & Thom Wolf, Hugging Face · **Date:** 2026-07-23
- Multi-hour, ARC-AGI-like cyber exploration.
- Open models are vital for defense.
- Models struggle with the leap to exploitation.
- **Keywords:** cyber benchmark

### [From RL to IRL](https://www.youtube.com/watch?v=Cc0_nyxROBA)
- **Speaker:** Gaurav Mishra, Amazon AGI Lab · **Date:** 2026-08-14
- Match inferred (Gemini §3; low confidence).
- RL beats SFT when tasks are easy to generate but hard to demonstrate, and verifiable.
- Friction: partial screenshots, irreversible actions, expiring credentials.
- Coding fits RL.
- **Keywords:** RL vs SFT

### [How do you diffuse AI into the real world?](https://www.youtube.com/watch?v=B0fjR3yaZFU)
- **Speaker:** Varun Shenoy, Long Lake · **Date:** 2026-08-28
- Match inferred (Gemini §5; low confidence).
- Co-pilot → co-worker spectrum.
- Real work is edge cases.
- Implicit diff feedback plus internal post-training.
- Reflective optimization on top-50 trajectories.
- **Keywords:** enterprise flywheel

### [Physical AI's Next Bottleneck Is Finding the Right Video](https://www.youtube.com/watch?v=I_VEh7XSwyc)
- **Speaker:** Rafael Levi, Bright Data · **Date:** 2026-09-24
- Match inferred (Gemini §1).
- Web video teaches physics and cause and effect.
- Meta: ~1M hours of video plus 62 robot hours.
- Bottleneck: search and tooling.
- **Keywords:** web video, world models

### Beating RL With Reflection: GEPA and Optimize Anything ([video](https://www.youtube.com/watch?v=OA-Mc60Rboo))
- **Speaker:** Lakshya A. Agrawal, GEPA · **Date:** 2026-09-26
- Not covered in Gemini's answer (title only).

### [Small Models, Big Results: Training a Finance Agent for Under $500](https://www.youtube.com/watch?v=TyPpSRXGhbc)
- **Speaker:** Charles Dickens, Snorkel AI · **Date:** 2026-10-10
- Reliability and data over scale.
- 4B ~60% vs. 235B 51% pass@1.
- Failures: schema hallucination, context flooding.
- FinQA with 2–5 tables generalizes to BFCL.
- **Keywords:** finance agent

## Glossary
| Term | Definition |
|---|---|
| SLM | Small language model |
| LiteRT | Runtime formerly called TensorFlow Lite |
| pass@1 | Single-attempt success rate |
| Q-learning | Value-based RL method |
| World model | Model of physical dynamics |

## Background and context
- Using one neural network's output to train another has been studied as the teacher-student configuration ([source](https://en.wikipedia.org/wiki/Knowledge_distillation)).

## References
- Videos linked above (12).
- https://en.wikipedia.org/wiki/Knowledge_distillation
- Gemini notebook `597a326b-8ba8-4967-9c1e-fa15ab57c3b7` (Nabat account)
- Index: [[README]]
