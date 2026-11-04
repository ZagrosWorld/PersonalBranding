---
tags: [ai-engineer, continual-learning, data-curation, compute-markets, gpu-utilization, aiDotEngineer-2026]
source: https://www.youtube.com/@aiDotEngineer/videos
batch: 64
parent: Inference, Infra & Hardware
videos: 8
notebook: 9362a8a5-7030-4ad6-af78-8d9d9a76ca58
updated: 2026-11-04
---

# Compute, Data & Continual Learning

## TL;DR
- **Data quality multiplies compute.** Datology's Clean / Curate / Create / Compose gave a 14-point absolute gain and frontier parity with orders of magnitude less compute. Custom models can cost "high six figures".
- **Continual learning is a spectrum.** It runs from offline distillation of batch production traces to fully online engines that train while serving. Hinting teaches out-of-distribution behavior (Applied Compute).
- **Scaling compute on context:** plain next-token training on context plateaus, so use progressively harder tasks to learn long-tail skills (Engram).
- **Compute trades in "dark pools":** OTC deals in Slack, Telegram and X; forwards, prepayment facilities and GPU-hour futures are emerging (Jump Trading). Compute Exchange is a neutral marketplace with CME index partnerships.
- **Operating capability decides useful output.** Fixing CPU/IO pipelines (zero-copy, spread scheduling) added 50% training throughput.
- 7 of 8 talks covered (1 inferred), 1 skipped.

## Key ideas

### 1. Data as leverage
Curation bends scaling laws and shortens responses. Related: [[LLM Benchmarking]].

### 2. Learning after deployment
Production traces, distillation and online updates. Related: [[Self-Improving Agents]].

### 3. Compute as a financial commodity
Forwards, indices and futures. Related: [[Inference Engines & KV Cache]].

### 4. Utilization beyond the GPU
CPU preprocessing starves GPUs.

```mermaid
flowchart LR
  RAW[Raw data] --> C1[Clean] --> C2[Curate] --> C3[Create] --> C4[Compose] --> TRAIN[Training]
  PROD[Production traces] --> OFF[Offline distillation] --> ON[Online continual learning]
  ON --> SERVE[Serving] --> PROD
  OTC[OTC dark pools] --> FWD[Forwards / indices] --> FUT[GPU futures]
  CPU[CPU preprocessing] -->|zero-copy| TRAIN
```

## Shared themes and disagreements
- **Shared:**
  - Compute is scarce and expensive.
  - Escape static pre-training cutoffs and redundant data.
- **Disagreement: where to fix scarcity.** Market players (Jump, Compute Exchange) favor liquidity and derivatives; Datology and Engram favor algorithmic and data efficiency.

## Per-video notes
> Speakers and dates come from the metadata. Gemini spellings: "Afon" = Affaan Mustafa, "Carmen Lee"/"Comput" = Carmen Li / Compute Exchange, "Oliver Kenan" = Oliver Kennon, "Semi Analysis" = SemiAnalysis.

### [Data Quality Is the Compute Multiplier](https://www.youtube.com/watch?v=_PdK6x7PQNM)
- **Speaker:** Ari Morcos (DatologyAI) · **Date:** 2026-07-31
- Data quality steepens learning curves and bends scaling laws.
- Four Cs: Clean (filters, decontamination), Curate (classifiers, dedup, resampling), Create, Compose.
- 14-point absolute gain; frontier parity with far less compute.
- Curated data gives shorter responses; custom models for high six figures.
- **Keywords:** data curation, compute multiplier

### [Bringing Continual Learning into Enterprises](https://www.youtube.com/watch?v=ZTA0GwpAUak)
- **Speaker:** Samuel Denton (Applied Compute) · **Date:** 2026-08-12
- Distillation spectrum from offline batch traces to fully online learning.
- Enterprises start offline.
- Holy grail: inference, trace capture, training and serving in one engine.
- Hinting plus traces teaches out-of-distribution behavior without degradation.
- **Keywords:** distillation spectrum, online learning

### [Scaling Compute on Context](https://www.youtube.com/watch?v=WiqDvX6isc4)
- **Speaker:** Jack Morris (Engram) · **Date:** 2026-08-12
- Long-tail skills (e.g., AMD GPU kernels) are rare in public data.
- Names for the idea: sleep-time compute, neural memory, runtime compute, studying.
- Can't train from scratch on private data; start from pre-trained models.
- Next-token training on context plateaus; use progressively harder tasks.
- **Keywords:** compute on context, neural memory

### What If Your Chip Design Team Moved Like a Single Body? ([video](https://www.youtube.com/watch?v=0I6aoPSRzVc))
- **Speaker:** Abduallah Mohamed (AIDAChip) · **Date:** 2026-08-22
- Not covered in Gemini's answer (title only).

### [From 15% to 90% GPU Utilization: Fix the Data Pipeline, Not the Model](https://www.youtube.com/watch?v=tNAV259UhCM)
- **Speaker:** not named in metadata · **Date:** 2026-10-10
- Match inferred (Gemini §7).
- Multimodal preprocessing (resizing, cropping) is CPU-heavy.
- GPUs starve while clusters have excess CPUs.
- Zero-copy retrieval and spread scheduling: +50% training throughput.
- Profile baselines as bottlenecks shift.
- **Keywords:** data pipeline, zero-copy

### [Same GPU, 50% More Output: Why the Operator Matters](https://www.youtube.com/watch?v=3axY1wz2OvA)
- **Speaker:** Oliver Kennon (SemiAnalysis) · **Date:** 2026-10-20
- Buying hardware buys potential; operations decide useful work.
- Compute is a commodity; efficiency depends on the operator.
- Ask who produces the required intelligence at the lowest total cost.
- **Keywords:** operator capability, TCO

### [Why Compute Still Trades in Group Chats](https://www.youtube.com/watch?v=GCse4OMzY8U)
- **Speakers:** Affaan Mustafa & Alejandro Soumah Fernandez (Jump Trading) · **Date:** 2026-10-23
- Compute deals are OTC "dark pools" in chat channels.
- Jevons paradox: cheaper tokens mean more total spend.
- Procurement sets startup runway, so VCs care.
- Prepayment facilities, derivatives and GPU-hour futures.
- **Keywords:** dark pools, Jevons paradox

### [Buying GPUs Should Work Like Buying Stocks](https://www.youtube.com/watch?v=laQ8wMysnkk)
- **Speaker:** Carmen Li (Compute Exchange) · **Date:** 2026-10-23
- A neutral marketplace that owns no hardware.
- Verifies hardware with DGX inference and MLPerf.
- Active secondary market from H100 to B200.
- CME partnership on compute indices for futures; KYC/KYB on clients.
- **Keywords:** GPU marketplace, compute futures

## Glossary
| Term | Definition |
|---|---|
| Compute multiplier | Gain equivalent to extra training compute |
| Distillation spectrum | Offline trace distillation → online continual learning |
| Jevons paradox | Cheaper resource → higher total consumption |
| Zero-copy | Avoiding redundant data copies in loading |
| Catastrophic forgetting | Losing old skills when learning new ones |

## Background and context
- **Catastrophic forgetting:** Wikipedia describes catastrophic interference as "the tendency of an artificial neural network to abruptly and drastically forget previously learned information upon learning new information" ([Wikipedia](https://en.wikipedia.org/wiki/Catastrophic_interference)). This is the risk continual-learning methods must avoid.

## References
- Videos linked above (8).
- https://en.wikipedia.org/wiki/Catastrophic_interference
- Gemini notebook `9362a8a5-7030-4ad6-af78-8d9d9a76ca58` (Nabat account)
- Index: [[README]]
