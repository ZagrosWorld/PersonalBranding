---
tags: [ai-engineer, small-models, agentic-inference, computer-use, gpu-security, rlm, aiDotEngineer-2026]
source: https://www.youtube.com/@aiDotEngineer/videos
batch: 62
parent: Inference, Infra & Hardware
videos: 12
notebook: 0190411c-d895-401e-b760-3954f3c37909
updated: 2026-11-04
---

# Small Models & Agent Computers

## TL;DR
- **Small and open models plus orchestration** can rival monolithic frontier models. Heterogeneous recursion (Qwen 3 VL 8B with Kimi K2.5) beat GPT-5.2 and Gemini 2.5 on video web arenas.
- **Agentic inference** optimizes end-to-end task latency over minutes or hours, not per-token speed (FriendliAI, whose founders built Orca and continuous batching).
- **"Rent to learn, own to earn":** long-horizon agent loops waste tokens on endpoints that don't know the workflow's shape.
- **The web won't grow APIs.** Yutori's Navigator is vision-first ("pixels in") and runs JavaScript in browser sandboxes.
- **Shared GPUs leak.** Timing across GPU-wide memory barriers bypasses MIG and reveals model architecture with 97% accuracy and decode speed with 99.3%.
- 10 of 12 talks covered (7 inferred), 2 skipped.

## Key ideas

### 1. Heterogeneous intelligence
Decompose tasks and route each piece to a different model. Related: [[Open Models & Language Choice]].

### 2. Own your inference
Use continuous batching, dedicated endpoints and BYOG. Related: [[Frontier AI at Home]].

### 3. Computers for agents
Vision-only computer use, sandboxes, and background sub-agents. Related: [[OpenAI Codex & Computer Use]], [[Agent Sandboxes & Harnesses]].

### 4. Long context via recursion
RLMs instead of context stuffing. Related: [[Agent Context Limits & Speed]].

### 5. Multi-tenant GPU risk
Side channels need placement controls. Related: [[Agentic & Code Security]].

```mermaid
flowchart LR
  TASK[Agent task] --> DEC[Decompose]
  DEC --> VIS[Vision model: Qwen 3 VL 8B]
  DEC --> TXT[Text model: Kimi K2.5]
  VIS & TXT --> RLM[Recursive LM loop]
  RLM --> INF[Agentic inference cloud: continuous batching]
  INF --> GPU[Shared GPU]
  GPU -. timing side channel .-> ATT[Co-tenant attacker]
  TASK --> CU[Vision-first computer use] --> SBX[Browser sandbox + JS]
```

## Shared themes and disagreements
- **Shared:**
  - Open-weight 7–8B models with smart orchestration.
  - Production agents need specialized inference, context management and caching.
  - Interfaces are visual: pixels, screenshots, scanned PDFs.
- **Disagreement: rent vs. own.** Managed serverless endpoints and neoclouds offer fast iteration; others argue profitability requires owned infrastructure.
- **Disagreement: APIs vs. vision.** MCP and standardized APIs on one side, raw visual navigation for the long tail of the web on the other.

## Per-video notes
> Speakers and dates come from the metadata. Gemini spellings: "Brian Sabbrzac" = Branislav Brzak, "Friendly AI" = FriendliAI, "Dadra" = Dhruv Batra, "M. Trajin" = Thiyagarajan Maruthavanan, "SAI" = Superlinked's engine name as transcribed.

### [The Small Model Infrastructure Nobody Built (So We Did)](https://www.youtube.com/watch?v=qdh_x-uRs9g)
- **Speaker:** Filip Makraduli (Superlinked) · **Date:** 2026-05-05
- Open-source inference engine for small models in search and document processing.
- Tested with Chroma, Qdrant, Weaviate and LanceDB ("LensDB" in Gemini).
- Hot-swaps models on one GPU with LRU eviction.
- Routing, autoscaling via Prometheus and KEDA, and Helm charts.
- **Keywords:** small models, hot-swap, KEDA

### [Give Your Agent a Computer](https://www.youtube.com/watch?v=wflNENRSUb4)
- **Speaker:** Nico Albanese (Vercel) · **Date:** 2026-05-12
- Match inferred (Gemini §10).
- Background sub-agents used by 23 people at Vercel; 350+ PRs closed.
- Cache read ratio of about 90–91% across millions of tokens.
- Resumable streams; sub-agents search off the main thread and return summaries.
- **Keywords:** sub-agents, resumable streams

### [Scaling the Next Paradigm of Heterogeneous Intelligence](https://www.youtube.com/watch?v=WRBNDpUhsJQ)
- **Speaker:** Adrian Bertagnoli (Callosum) · **Date:** 2026-05-24
- Match inferred (Gemini §8).
- Heterogeneous recursion fights context rot in RLMs.
- A mix of open and closed models beats monolithic models on video web arenas.
- Qwen 3 VL 8B Instruct plus Kimi K2.5 shifts the Pareto frontier.
- **Keywords:** heterogeneous recursion, mixture of models

### [Stop Renting Your Cognitive Infrastructure](https://www.youtube.com/watch?v=Bck7ABCZRZI)
- **Speaker:** Thiyagarajan Maruthavanan (Kalmantic Labs) · **Date:** 2026-07-18
- Match inferred (Gemini §5).
- Endpoints unaware of workflow shape waste tokens in multi-step loops.
- An API-key theft incident caused a cost spike.
- Contrasts Jensen Huang's token factory with Satya Nadella's unmetered local intelligence.
- "If you want to learn, you can rent; but if you want to earn, you have to own."
- **Keywords:** infraeconomics, own vs. rent

### [Computer-use models will agentify the web, not APIs](https://www.youtube.com/watch?v=Ki980nV0__0)
- **Speaker:** Dhruv Batra (Yutori) · **Date:** 2026-08-14
- Expecting clean APIs or MCP servers across the long tail is "delusional".
- Real portals (e.g., school-district RFPs) use scanned PDFs, JPEGs and legacy forms.
- Vision-first, modeled on human consumption.
- Navigator model: visual UI understanding plus on-demand JavaScript in sandboxes.
- **Keywords:** Navigator, vision-first

### [The Half Life of Agent Infrastructure](https://www.youtube.com/watch?v=sM1iYgz93HI)
- **Speaker:** Ben Kus (Box) · **Date:** 2026-08-29
- Match inferred (Gemini §1; low confidence).
- The shift from custom fine-tuning to frontier APIs, open weights and adaptive runtimes.
- Graph-based workflows: LLMs traverse structured node networks.
- Protocols (HTTP, iOS, Android) are stable while the AI stack churns.
- Workflows are structured stateful paths, not single-shot prompts.
- **Keywords:** agent graphs, stack churn

### [It's Tokens All The Way Down: How RLMs are Different](https://www.youtube.com/watch?v=xo68uCibfm8)
- **Speaker:** Kevin Madura (AlixPartners) · **Date:** 2026-09-09
- Match inferred (Gemini §4).
- RLMs handle arbitrarily long inputs instead of rigid context windows.
- DSPy builds tables of contents and structured summaries.
- Some needle tasks need constant (O(1)) information despite prompt size.
- Beats context stuffing on long-context benchmarks.
- **Keywords:** RLM, DSPy, long context

### [The Frontier AI Inference Cloud for Agents](https://www.youtube.com/watch?v=Hvb2LfMH58c)
- **Speaker:** Byung-Gon (Gon) Chun (FriendliAI) · **Date:** 2026-09-19
- Seoul National University roots: Orca and continuous batching.
- Agentic inference optimizes end-to-end task latency.
- Powers Kilo Code and LG enterprise apps.
- Model APIs, dedicated endpoints with SLAs, and BYOG.
- **Keywords:** agentic inference, continuous batching

### Stop Renting Intelligence: The Train-to-Deploy Loop for Specialized AI ([video](https://www.youtube.com/watch?v=13YZ1EB9hjU))
- **Speaker:** Fireworks AI · **Date:** 2026-10-11
- Not covered in Gemini's answer (title only).

### [The Autonomous Computer: Infrastructure for Computer Use Agents](https://www.youtube.com/watch?v=tyFPqtyOK5w)
- **Speaker:** Ang Li (Simular) · **Date:** 2026-10-11
- Match inferred (Gemini §3).
- Neuro-symbolic: symbolic code execution plus neural networks.
- Vision-only computer use without accessibility trees.
- Manager/worker layers mixing a large model with an open 7B model.
- Physical/cloud computer hybrids bring local machines into agent fleets.
- **Keywords:** neuro-symbolic, computer use

### Same Model, Different Speed: Why Your Inference Provider Matters ([video](https://www.youtube.com/watch?v=_naLJOqVOEI))
- **Speaker:** FriendliAI · **Date:** 2026-10-11
- Not covered in Gemini's answer (title only).

### [Your GPU Neighbor Can Hear Your Model](https://www.youtube.com/watch?v=SacJfmp33vM)
- **Speaker:** Branislav Brzak (Stealthium) · **Date:** 2026-10-12
- Co-tenants on H100s infer model identity, depth and workload from timing.
- GPU-wide memory barriers touch every L2 partition, bypassing MIG isolation.
- 97% accuracy on architecture/depth, 99.3% on decode speed, with no root access.
- Recommends placement controls and monitoring for probing.
- **Keywords:** side channel, MIG

## Glossary
| Term | Definition |
|---|---|
| Continuous batching | Iteration-level batching of requests (Orca) |
| RLM | Recursive language model that processes context recursively |
| Heterogeneous recursion | Recursion that routes sub-tasks to different models |
| MIG | Multi-Instance GPU partitioning |
| BYOG | Bring your own GPU |

## Background and context
- **Orca (OSDI '22):** the paper by Yu et al. (with Byung-Gon Chun, FriendliAI and Seoul National University) proposes "iteration-level scheduling … at the granularity of iteration (instead of request)" plus "selective batching" ([USENIX](https://www.usenix.org/conference/osdi22/presentation/yu)).

## References
- Videos linked above (12).
- https://www.usenix.org/conference/osdi22/presentation/yu
- Gemini notebook `0190411c-d895-401e-b760-3954f3c37909` (Nabat account)
- Index: [[README]]
