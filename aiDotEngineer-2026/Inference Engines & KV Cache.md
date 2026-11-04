---
tags: [ai-engineer, inference, kv-cache, disaggregation, routing, compute-markets, robotics, aiDotEngineer-2026]
source: https://www.youtube.com/@aiDotEngineer/videos
batch: 63
parent: Inference, Infra & Hardware
videos: 9
notebook: 362903bf-b2aa-4bbf-bc5a-b2d54df34cdb
updated: 2026-11-04
---

# Inference Engines & KV Cache

## TL;DR
- **Inference engineering is a discipline.** The recent shift is toward NVFP4 weight quantization rather than KV-cache compression like TurboQuant, plus KV-aware routing, CPU offload and KV sharing via NCCL and NVIDIA Dynamo (Baseten).
- **Prefill is compute-bound; decode is memory-bandwidth-bound.** Engines (vLLM, SGLang, TensorRT-LLM) handle kernel selection, batch construction and queues (Modal). P/D disaggregation splits the two phases onto separate hardware (Red Hat).
- **Everything is entangled.** Routing changes cache hit rates, which changes batches, utilization and autoscaling, so there should be one inference control plane.
- **Load balancers grew from engine-signal feedback loops into explicit control/data planes** that penalize outlier engines and manage retries (OpenAI).
- **Compute needs markets:** physically settled forwards keep startups alive (SF Compute). Robotics lacks an "internet of robot data" and bets on omni-bodied brains (Skild AI).
- 8 of 9 talks covered (1 inferred), 1 skipped.

## Key ideas

### 1. KV cache as the central resource
Route by cache, offload it, share it and compact it. Related: [[Frontier AI at Home]].

### 2. Engine anatomy
Prefill vs. decode, batching and kernels. Related: [[Small Models & Agent Computers]].

### 3. Control planes
Unify routing, batching, caching, scheduling and reliability. Related: [[Continuous Compute & Kubernetes]].

### 4. Latency–cost–throughput triad
A CAP-like trade-off moved by batch size and speculative decoding.

### 5. Sovereignty and markets
Personal clouds (Zo) and open compute exchanges push against consolidation.

```mermaid
flowchart LR
  GW[Gateway ingress] --> RT[KV-aware router]
  RT --> CACHE{Prefix cache hit?}
  CACHE -->|yes| DEC[Decode pool: memory-bound]
  CACHE -->|no| PRE[Prefill pool: compute-bound]
  PRE -->|KV transfer: NCCL / Dynamo| DEC
  DEC --> OFF[KV offload to CPU]
  CP[Control plane] -. penalize outliers, retries .-> RT
```

## Shared themes and disagreements
- **Shared:**
  - Bottlenecks moved to inference efficiency, memory bandwidth and KV capacity.
  - Layers can't be tuned in isolation.
  - Sovereign and open alternatives to SaaS lock-in and GPU oligopoly.
- **Disagreement: compression vs. offloading.** Aggressive math compression (TurboQuant, KV compaction) vs. routing, NVFP4 and distributed offload.
- **Disagreement: robotics bottleneck.** Historically hardware; now argued to be generalized intelligence.

## Per-video notes
> Speakers and dates come from the metadata. Gemini spellings: "Lou and Chenu" = Qianru Lao & Lu Zhang, "Euchen" = Yuchen Fama, "Omnio-bodied" = omni-bodied, "Turboquant" = TurboQuant.

### Infra behind Krea 2: How to train and serve at scale ([video](https://www.youtube.com/watch?v=byn9PURoBNY))
- **Speaker:** Gabriel Jorge Menezes (Krea.ai) · **Date:** 2026-08-18
- Not covered in Gemini's answer (title only).

### [KV Cache-Aware Routing and P/D Disaggregation on Kubernetes](https://www.youtube.com/watch?v=YXowceUKYJI)
- **Speakers:** Yuchen Fama & Ashish Kamra (Red Hat) · **Date:** 2026-08-27
- Inference behavior and challenges in the agentic era.
- KV cache utilization and management strategies.
- Mechanics and benchmarks of prefill-decode disaggregation.
- Open coding models such as GLM 5.2.
- **Keywords:** P/D disaggregation, KV routing

### [Everyone Gets A Software Company](https://www.youtube.com/watch?v=Qr15lGAGKpo)
- **Speaker:** Benjamin Guo (Zo Computer) · **Date:** 2026-09-03
- Users are "peasants" paying rent to SaaS that locks in data.
- Zo: a sovereign personal cloud for data, sites, bookkeeping and agents.
- Used by chefs, recruiters and caterers.
- Envisions agents interacting directly, without website/API middlemen.
- **Keywords:** personal cloud, sovereignty

### [What's New in Inference Engineering](https://www.youtube.com/watch?v=75ckHC2LU_0)
- **Speaker:** Philip Kiely (Baseten) · **Date:** 2026-09-19
- Post-February 2026 updates: NVFP4 weight quantization over KV-distribution compression.
- KV-aware routing, CPU offload, and KV sharing via NCCL and NVIDIA Dynamo.
- KV compaction: query vectors against the full cache give a compact, differentiable memory.
- Speculative decoding and cross-modality quantization.
- **Keywords:** NVFP4, KV compaction

### [Routing LLM Inference in Production: From Engine Signals to Policy](https://www.youtube.com/watch?v=sOB3HSiG8vo)
- **Speakers:** Qianru Lao & Lu Zhang (OpenAI) · **Date:** 2026-09-19
- From engine-signal feedback loops to explicit control and data planes.
- Coordinated routing and caching cut global network overhead.
- Outlier engines are penalized so they can recover or be replaced.
- Retry policy is managed to avoid cascading failures.
- **Keywords:** load balancing, control plane

### [Operating Distributed Inference Systems at Scale](https://www.youtube.com/watch?v=7c9FSUVcXR0)
- **Speakers:** Nishant Gupta & Naman Ahuja (Meta) · **Date:** 2026-09-19
- Match inferred (Gemini §7).
- Routing changes cache hits, batch composition, utilization and autoscaling.
- Prompt lifecycle: gateway → routing → cache lookup → execution.
- Latency/cost/throughput triad, like CAP.
- A dedicated inference control plane.
- **Keywords:** entanglement, triad

### [Robotics Has Been Stuck for 70 Years](https://www.youtube.com/watch?v=jFHteJjRl8A)
- **Speaker:** Deepak Pathak (Skild AI) · **Date:** 2026-09-24
- Leader-follower teleoperation dates to 1957–1968.
- Moravec's paradox explains why manipulation is still hard.
- There's no internet-scale robot dataset; teleop doesn't scale.
- Omni-bodied brain adapts with human egocentric video and little robot data.
- **Keywords:** omni-bodied, Moravec's paradox

### [What Is an Inference Engine, Anyway?](https://www.youtube.com/watch?v=woIYJYd_etI)
- **Speaker:** Charles Frye (Modal) · **Date:** 2026-10-06
- Looks past API wrappers into vLLM, SGLang and TensorRT-LLM.
- LLM vs. image/video vs. document-extraction workloads.
- Compute-heavy prefill vs. memory-bound decode.
- Kernel selection, dynamic batching and queue management.
- **Keywords:** inference engine, prefill/decode

### [Why AI Startups Will Disappear Without Compute Markets](https://www.youtube.com/watch?v=Wk2bUUGFC_o)
- **Speaker:** Evan Conrad (San Francisco Compute) · **Date:** 2026-10-22
- AI margins differ from SaaS; cloud price swings drive over-provisioning or failure.
- Physically settled forwards: the operator runs both hardware and market.
- Compared with an electrical grid for compute.
- Liquid markets prevent consolidation.
- **Keywords:** compute forwards, market

## Glossary
| Term | Definition |
|---|---|
| P/D disaggregation | Prefill and decode on separate instances |
| KV compaction | Compressing the KV cache into a compact memory in one pass |
| NVFP4 | NVIDIA 4-bit floating-point format |
| Control plane | Layer setting routing/scheduling policy over engines |
| Physically settled forward | Contract for future compute delivered on real hardware |

## Background and context
- **vLLM:** its README lists "Efficient management of attention key and value memory with PagedAttention" and "Continuous batching of incoming requests, chunked prefill, prefix caching" ([GitHub](https://github.com/vllm-project/vllm)).

## References
- Videos linked above (9).
- https://github.com/vllm-project/vllm
- Gemini notebook `362903bf-b2aa-4bbf-bc5a-b2d54df34cdb` (Nabat account)
- Index: [[README]]
