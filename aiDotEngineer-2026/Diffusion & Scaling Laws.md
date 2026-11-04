---
tags: [diffusion, scaling, pretraining, infrastructure, continual-learning, ai-engineer, aiDotEngineer-2026]
source: https://www.youtube.com/@aiDotEngineer/videos
batch: 81
parent: Training, Fine-Tuning & RL
videos: 9
notebook: a83a691a-6730-4629-a27e-1380213bb4db
updated: 2026-11-04
---

# Diffusion & Scaling Laws

## TL;DR
- **Fewer diffusion steps (NVIDIA):** quantization, context parallelism, caching and step distillation (50 → 4–8 steps) for near-real-time video on B200s.
- **Text diffusion (DeepMind):** denoise token sequences. Harder prompts get more passes; different trade-offs for on-device and low latency.
- **Task fidelity (Snorkel):** task quality equals data quality in Terminal-Bench-style environments.
- **Base models:** next-token prediction on web-scale text with decoder-only transformers.
- **Self-healing training (Crusoe):** Slurm plus Kubernetes; auto-replace nodes on XID79 failures in minutes.
- **Continual learning at 120B–1T (Trajectory):** learn from production traces.
- 6 of 9 talks covered, 3 skipped.

## Key ideas

### 1. Diffusion speed
Related: [[Inference Engines & KV Cache]].

### 2. Data quality
Related: [[RL & Post-Training]].

### 3. Resilient infrastructure
Related: [[Agent Runtimes & Architecture]].

### 4. Learning from deployment
Related: [[Compute, Data & Continual Learning]].

```mermaid
flowchart LR
  N[Noise] -->|denoise steps| X[Image/video/text]
  D[Step distillation 50→4-8] -.-> N
  G[GPU XID79 failure] --> AC[Autoclusters: drain + replace] --> T[Training continues]
```

## Shared themes and disagreements
- **Shared:**
  - Scale and its bottlenecks.
  - Production reality over academic benchmarks.
- **Disagreement: autoregressive vs. diffusion.** Next-token LLMs vs. discrete text diffusion.
- **Disagreement: static vs. dynamic infrastructure.** Slurm partitions vs. Kubernetes elasticity.

## Per-video notes
> Speakers and dates come from the metadata. Gemini spellings: "Zeve" = Ziv Ilan, "Kobe Crawford" = Kobie Crawdord (metadata spelling), "RC AI" = Arcee AI, "Brendan" = Brendan O'Donoghue.

### [Task Fidelity Scaling Laws](https://www.youtube.com/watch?v=YYH0DMQr30A)
- **Speaker:** Kobie Crawdord, Snorkel · **Date:** 2026-06-02
- Task quality equals data quality.
- Containerized Terminal-Bench tasks with acceptance criteria.
- Filtering accepted vs. rejected tasks shows the impact.
- **Keywords:** task fidelity

### [Text Diffusion](https://www.youtube.com/watch?v=r305-aQTaU0)
- **Speaker:** Brendan O’Donoghue, Google DeepMind · **Date:** 2026-06-04
- Corrupt, then iteratively denoise tokens.
- Harder tasks get more passes.
- Fits on-device and low latency.
- **Keywords:** text diffusion

### Road to 5 Million Tokens: Breaking Barriers in Long Context Training ([video](https://www.youtube.com/watch?v=TUnPNY4E2fw))
- **Speaker:** Max Ryabinin, Together AI · **Date:** 2026-06-08
- Not covered in Gemini's answer (title only).

### [You Might Not Need 50 Diffusion Steps](https://www.youtube.com/watch?v=gHs5ZiY80PM)
- **Speaker:** Ziv Ilan, Nvidia · **Date:** 2026-06-16
- Real-time latency gap.
- Quantization, context parallelism, caching, distillation.
- Step distillation 50 → 4/8.
- B200 near-real-time video.
- **Keywords:** step distillation

### [The Base Model Is Dead](https://www.youtube.com/watch?v=xbPriQWXtWM)
- **Speaker:** Varun Singh, Arcee AI · **Date:** 2026-07-31
- World knowledge from web-scale next-token prediction.
- Decoder-only transformers.
- **Keywords:** base models

### [Scaling up Continual Learning](https://www.youtube.com/watch?v=zL1kLftVTlo)
- **Speaker:** Ronak Malde, Trajectory · **Date:** 2026-08-12
- Hundreds of trillions of inference tokens a day.
- Small-model algorithms break at 120B–1T.
- Closed-loop updates from traces.
- **Keywords:** continual learning

### Your Fine-Tuned Model Is Tech Debt: A 50x ROI House of Cards ([video](https://www.youtube.com/watch?v=4loPnxvWWhg))
- **Speaker:** Dan Bjornn, Lease End · **Date:** 2026-08-20
- Not covered in Gemini's answer (title only).

### [GPU Died. Training Didn't: Self-Healing Training at Scale](https://www.youtube.com/watch?v=bRGyYaE0lxI)
- **Speaker:** Crusoe · **Date:** 2026-10-03
- Failures are inevitable at scale.
- Slurm gang scheduling plus Kubernetes elasticity.
- Autoclusters drain and replace XID79 nodes.
- **Keywords:** self-healing training

### A Bank Trained Its Own Foundation Model to Catch Fraud ([video](https://www.youtube.com/watch?v=UB6hoWyh3B0))
- **Speaker:** Freddy Lecue, Wells Fargo · **Date:** 2026-10-23
- Not covered in Gemini's answer (title only).

## Glossary
| Term | Definition |
|---|---|
| Step distillation | Training fewer denoising steps |
| Text diffusion | Iterative denoising of token sequences |
| XID79 | NVIDIA GPU fell-off-bus error |
| Gang scheduling | Co-scheduling all job processes |
| Continual learning | Ongoing updates from new data |

## Background and context
- Diffusion models have several equivalent formalisms, including denoising diffusion probabilistic models, and their denoising backbone is typically a U-net or transformer ([source](https://en.wikipedia.org/wiki/Diffusion_model)).

## References
- Videos linked above (9).
- https://en.wikipedia.org/wiki/Diffusion_model
- Gemini notebook `a83a691a-6730-4629-a27e-1380213bb4db` (Nabat account)
- Index: [[README]]
