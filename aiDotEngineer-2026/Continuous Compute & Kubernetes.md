---
tags: [ai-engineer, kubernetes, keda, serverless-gpu, acp, model-compression, aiDotEngineer-2026]
source: https://www.youtube.com/@aiDotEngineer/videos
batch: 60
parent: Inference, Infra & Hardware
videos: 6
notebook: 6e9c064a-7866-444f-9e36-cde547c68335
updated: 2026-11-04
---

# Continuous Compute & Kubernetes

## TL;DR
- **CI/CD is too slow for agents.** Human PRs and slow CI serialize work; stateful, low-latency environments run validator agents continuously without restarting from scratch.
- **ACP vs. MCP:** MCP gives models tools; the Agent Client Protocol standardizes agent ↔ editor interaction (e.g., Zed). acpx handles 300–500 PRs a day on Kubernetes pods (OpenClaw).
- **Hugging Face Hub scale:** 14M+ users, 3M public models, 1M datasets; MongoDB Atlas with read secondaries and a hidden analytics node, sharding next; HPA → **KEDA** plus Cast AI node autoscaling; P99 focus.
- **State of the art is a Pareto frontier,** not one model; quantization, pruning, step caching and distillation cut cost (Pruna).
- **Ship to GPUs without Docker:** RunPod Flash (`flash dev`, `flash deploy`) replaces 15-minute build-push loops; serverless scales to zero.
- All 6 talks covered (1 inferred).

## Key ideas

### 1. Continuous inner loops
Agent validators replace serialized human review. Related: [[Parallel & Long-Running Agents]].

### 2. Full-computer workspaces
Agents get pods or microVM sandboxes. Related: [[Agent Sandboxes & Harnesses]].

### 3. Event-driven autoscaling
Scale on queue depth, not CPU alone.

### 4. Efficiency as a constraint
Compression and Pareto benchmarking. Related: [[LLM Benchmarking]].

### 5. Zero-config deployment
Python-first serverless GPU workflows.

```mermaid
flowchart LR
  AG[Coding agents] -->|ACP| ED[Editors / clients]
  AG --> POD[K8s pods / sandboxes: stateful]
  POD --> VAL[Validator agents: security, API conformance]
  VAL --> MERGE[Continuous merge]
  APP[Python app] -->|flash deploy| SRV[Serverless GPU endpoints]
  SRV --> Q[Request queue] --> KEDA[KEDA autoscale] --> NODES[Cast AI nodes]
  MODEL[Model] --> COMP[Quantize · prune · cache · distill] --> SRV
```

## Shared themes and disagreements
- **Shared:**
  - Slow loops are dying in both development and deployment.
  - Extreme scale needs advanced Kubernetes (KEDA, Cast AI, sharding).
  - Efficiency is first-class, from distillation to runaway agent compute.
- **Disagreement: static vs. dynamic infra.** Platform engineers favor microservice patterns (sharded DBs, HPA/KEDA); agent engineers want heavy, stateful, disposable pods.

## Per-video notes
> Speakers and dates come from the metadata. Gemini spellings: "Puna" = Pruna, "Ar Borutki" = Arek Borucki, "Dean Kinyanola" = Dean Quiñanola, "OpenCloud" = OpenClaw, "Audrey" = Audry Hsu.

### [CI/CD Is Dead, Agents Need Continuous Compute and Computers](https://www.youtube.com/watch?v=VktrqzQgytY)
- **Speakers:** Hugo Santos & Madison Faulkner · **Date:** 2026-05-13
- Match inferred (Gemini §4, "Vincent's team").
- Human PRs and slow CI become serialization bottlenecks.
- Validator agents run in stateful, low-latency environments.
- Avoid restarting candidate paths from scratch to limit resource blowup.
- **Keywords:** continuous compute, validator agents

### [Scaling Agents on Kubernetes with acpx and ACP](https://www.youtube.com/watch?v=VaS2h-dY1-4)
- **Speaker:** Onur Solmaz (OpenClaw) · **Date:** 2026-05-21
- ACP standardizes agent ↔ client/editor interaction, unlike MCP's tools.
- acpx workflow engine for 300–500 PRs a day: repro, refactor judgment, review.
- Full Kubernetes pods or sandboxes (like OpenHands, Firecracker) for agents.
- **Keywords:** ACP, acpx, PR firehose

### [20 days of compute vs 7 hours](https://www.youtube.com/watch?v=hqHC6Z_lXyo)
- **Speaker:** Bertrand Charpentier (Pruna) · **Date:** 2026-06-01
- Evals are expensive (e.g., 26k image generations).
- State of the art is a Pareto frontier of quality vs. latency/price.
- Per-module quantization, pruning, step caching and distillation (50 steps down to a few).
- Performance models on 1–5 s endpoints plus open-source compression packages.
- **Keywords:** Pareto frontier, compression

### [Under 5 minutes to a deployed LLM endpoint](https://www.youtube.com/watch?v=ILdE7FaAjVA)
- **Speaker:** Audry Hsu (RunPod) · **Date:** 2026-06-07
- Pods, serverless endpoints, multi-node clusters, model hub.
- Serverless scales to zero for bursty inference.
- Telemetry on queue wait, cold start and execution time.
- **Keywords:** serverless GPU, cold start

### [Serving 2 Million Models Without Melting](https://www.youtube.com/watch?v=lyL5QhgIOxc)
- **Speaker:** Arek Borucki (Hugging Face) · **Date:** 2026-07-28
- 14M+ users, 3M public models, 1M datasets; 150x model growth.
- MongoDB Atlas: primary, read secondaries, hidden analytics node; sharding upcoming.
- P99 latency is critical for retention.
- HPA → KEDA on request queues, Cast AI for nodes.
- **Keywords:** Hugging Face Hub, KEDA, P99

### [AI Apps in a Flash: Ship to GPUs Without Docker](https://www.youtube.com/watch?v=XczFLWEntiE)
- **Speaker:** Dean Quiñanola (Runpod) · **Date:** 2026-10-11
- Docker build-push-run loops take about 15 minutes per iteration.
- Flash SDK: plain Python, `flash dev` local FastAPI server, instant GPU endpoints.
- `flash deploy` ships without manual container work.
- **Keywords:** RunPod Flash, serverless deploy

## Glossary
| Term | Definition |
|---|---|
| ACP | Agent Client Protocol for agent ↔ editor interaction |
| KEDA | Kubernetes event-driven autoscaler |
| Pareto frontier | Optimal quality vs. cost/latency tradeoff curve |
| Cold start | Delay while a serverless worker loads weights |
| Quantization / distillation | Lower precision / train a smaller student model |

## Background and context
- **KEDA:** the project site says KEDA lets you "drive the scaling of any container in Kubernetes based on the number of events needing to be processed" and "works alongside standard Kubernetes components like the Horizontal Pod Autoscaler" ([keda.sh](https://keda.sh/)).

## References
- Videos linked above (6).
- https://keda.sh/
- Gemini notebook `6e9c064a-7866-444f-9e36-cde547c68335` (Nabat account)
- Index: [[README]]
