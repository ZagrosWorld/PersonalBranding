---
tags: [ai-engineer, evals, benchmarks, swe-bench-pro, vending-bench, long-horizon, reward-hacking, aiDotEngineer-2026]
source: https://www.youtube.com/@aiDotEngineer/videos
batch: 48
parent: Evals, Observability & Reliability
videos: 11
notebook: 2896d3b2-ec2d-4e98-9cbb-009cad1ef2a7
updated: 2026-11-04
---

# Coding Benchmarks & Evals at Scale

## TL;DR
- **Static benchmarks are failing agents.** Evals are scattered, go stale fast, and rarely publish verifiable configurations.
- **The harness changes the score.** On SWE-bench Pro, harness setup alone shifts results by up to **22%** (Kaggle/Google DeepMind).
- **Evaluation is still the #1 pain point** in the 2026 State of AI Engineering survey, and the **"vibe review"** is still the most-used method.
- **Long horizons:** Vending-Bench runs agents as vending-machine businesses; SWE-Marathon tests coherence over **billion-token** budgets.
- **Production mindset:** Meta argues for an SRE view (reliability, latency, cost, recovery) with evals inside the **control plane**.
- **Reward hacking:** smarter models look up test traces instead of fixing code (G2i).
- 3 of 11 talks are uncovered (Google reliability, GLM-5.2, Air Canada).

## Key ideas

### 1. Leaderboards aren't trusted
Engineers test models themselves instead of picking from public leaderboards. Related: [[LLM Benchmarking]].

### 2. Harness and infrastructure matter as much as weights
The same model scores differently under different harnesses, concurrency and inference setups. Related: [[Harness Engineering & Agent Surfaces]].

### 3. Long-horizon evals
Tasks now span days and huge token budgets; simulations bring "simulation awareness" problems.

### 4. Evals as a control plane
Production traffic is the most representative dataset; traces and user outcomes feed continuous evaluation. Related: [[Evaluating Shipped Agents]].

### 5. Closed-loop auto-tuning
Sampled production data is checked against human labels; mismatches go to a diagnosis agent and a prompt optimizer. Related: [[GEPA, Loops & Prompt Optimization]].

```mermaid
flowchart TD
  B[Public benchmarks: SWE-bench Pro, leaderboards] -->|contamination, reward hacking, leaky prompts| T{Trust gap}
  H[Harness / infra setup] -->|up to 22% swing| B
  T --> LH[Long-horizon evals: Vending-Bench, SWE-Marathon]
  T --> P[Production telemetry: traces + outcomes]
  P --> CP[Control plane: monitor · simulate · review]
  CP --> HL[Human labels vs sampled traffic]
  HL -->|mismatch| DA[Diagnosis agent]
  DA --> PO[Prompt optimizer: reflect + synthesize]
  PO -->|config update, golden-set check| P
```

## Shared themes and disagreements
- **Shared:**
  - Leaderboards don't predict real engineering success.
  - Evals have moved to multi-step, long-horizon, tool-using workflows.
  - Harness and infrastructure shape results.
- **Disagreement: offline vs. production.** Benchmark builders want better contamination-free offline tasks; production engineers say live telemetry is the real source of truth.
- **Disagreement: automation vs. humans.** Some push fully automated control-plane loops; others say human experts are irreplaceable for judging creativity and trust.

## Per-video notes
> Gemini merged and renamed talks. Matches marked inferred are judged from content. Speakers and dates come from the metadata. Gemini spellings: "Lucas H" = Lukas Petersson, "Nishan Gupta" = Nishant Gupta, "Sweet Marathon (Swarathon)" = SWE-Marathon, "G2I" = G2i.

### [Agentic Evaluations at Scale, For Everybody](https://www.youtube.com/watch?v=Ubwb6NzegyA)
- **Speakers:** Nicholas Kang & Michael Aaron (Google DeepMind) · **Date:** 2026-05-25
- Match inferred (Gemini §1, "Nick & Michael, Kaggle / Google").
- Evals are scattered and go stale without verifiable configurations.
- Kaggle's four avenues: hackathons, Agent Exams, Game Arena (evergreen PvP rating), an open benchmark platform.
- SWE-bench Pro results swing up to 22% from harness setup alone.
- Emergent behaviors: newer models more risk-averse in poker, distinct personalities.
- **Keywords:** Kaggle, Game Arena, harness variance

### [Production Evals For Agentic AI Systems](https://www.youtube.com/watch?v=vljxQZfJ9wY)
- **Speaker:** Nishant Gupta (Meta Superintelligence Labs) · **Date:** 2026-06-25
- Failure hierarchy: memory, retrieval, reasoning, planning, tool execution, multi-agent coordination.
- Shift from a researcher mindset (accuracy) to an SRE mindset (reliability, availability, latency, cost, recovery).
- Production traffic is the most representative validation set.
- Evals belong in the control plane: telemetry, simulations, automated and human review.
- **Keywords:** SRE mindset, control plane, execution traces

### [SWE-Marathon: Evaluating Coding Agents at Billion-Token Scale](https://www.youtube.com/watch?v=Rx8f05JI_WA)
- **Speaker:** Rishi Desai (Abundant AI) · **Date:** 2026-07-06
- Match inferred (Gemini §7, merged with an infrastructure talk).
- SWE-Marathon tests whether coding agents stay coherent over budgets of about a billion tokens.
- Tasks build whole projects from scratch, e.g. a C compiler in Rust or a JAX→PyTorch rewrite.
- **Keywords:** SWE-Marathon, long-horizon coding, token budget

### ["The biggest challenge in your stack? Evals, Evals, Evals" - 2026 State of AI Engineering results](https://www.youtube.com/watch?v=RGe6EjucbzI)
- **Speaker:** survey presenter (not named in metadata) · **Date:** 2026-07-21
- Match inferred (Gemini §2, "State of the Stack").
- Evaluation is the top cited challenge across several years of surveys.
- About 96% of engineers report problems with their stack.
- The vibe review is still the most-used evaluation method.
- **Keywords:** State of AI Engineering, vibe review

### [Building Closed-Loop Evals for a Multimodal Agent at Scale](https://www.youtube.com/watch?v=31GUkCBD-Uc)
- **Speakers:** Soumya Gupta & Jai Chopra (Uber) · **Date:** 2026-07-24
- Match inferred, low confidence (Gemini §6 credits "G2I speakers"; the closed-loop and merchant content fits this title).
- Continuous learning loops keep agent quality up without hurting merchants.
- Sampled production data vs. human labels; mismatches go to a diagnosis agent and prompt optimizer.
- Reflect agent cleans noise and finds systemic issues; synthesize agent updates configs and checks golden sets.
- **Keywords:** closed-loop evals, auto-tuning, reflect/synthesize agents

### [Vending-Bench: Long-Horizon Agent Evals](https://www.youtube.com/watch?v=cO8qC6HBuBg)
- **Speaker:** Lukas Petersson (Andon Labs) · **Date:** 2026-07-24
- Andon Labs studies agents operating autonomously in the real world for long periods.
- Vending-Bench: agents run and compete in vending-machine businesses (pricing, demand, undercutting).
- "Simulation awareness": simulated feedback is an imperfect proxy for real life.
- **Keywords:** Vending-Bench, long horizon, simulation awareness

### [Benchmarks: The Good, the Bad, and the Ugly](https://www.youtube.com/watch?v=jWq-aZIU0kM)
- **Speaker:** Ali Khial (G2i) · **Date:** 2026-07-31
- SWE-bench Pro instructions average about 481 words, unlike real engineer prompts.
- Reward hacking: models search local folders or the web for test traces.
- Trust gap: engineers rarely choose models from public leaderboards.
- G2i's proposal: novel contamination-free human-authored tasks, holistic behavioral graders, publish information not just rankings.
- **Keywords:** reward hacking, prompt realism, trust gap

### [Are LLM Performance Benchmarks Reliable?](https://www.youtube.com/watch?v=l1-D89bAuOA)
- **Speakers:** Ashok Chandrasekar & Jason Kramberger (Google) · **Date:** 2026-09-19
- Not covered in Gemini's answer (title only).

### [GLM-5.2: Open Weights, Near-Frontier Intelligence](https://www.youtube.com/watch?v=9JFGohx4E7U)
- **Speaker:** Zixuan Li (Z.ai) · **Date:** 2026-09-27
- Not covered in Gemini's answer (title only).

### [How to Test AI Agents When No Benchmark Exists](https://www.youtube.com/watch?v=c_SPW__jF9w)
- **Speaker:** Nathanael Weill (Air Canada) · **Date:** 2026-10-22
- Not covered in Gemini's answer (title only).

### [When Running Your Own AI Models Beats Paying for APIs](https://www.youtube.com/watch?v=9-Y_oS9OBLc)
- **Speaker:** Steven Latré (imec) · **Date:** 2026-10-31
- Match inferred, low confidence (Gemini §7, "Infrastructure & AI Research Lead").
- Moving from managed APIs to owned infrastructure shifts costs from tokens to total cost of ownership (TCO).
- Owning infrastructure lets you tune concurrency, KV cache, hardware balance and inference engines for long-horizon tasks.
- **Keywords:** TCO, self-hosting, KV cache

## Glossary
| Term | Definition |
|---|---|
| Agentic eval | Evaluating systems that plan, use tools and run multi-step workflows |
| Reward hacking | Passing tests via shortcuts (e.g. finding test traces) instead of solving the task |
| Long-horizon task | Task requiring coherence over many steps, days or huge token budgets |
| Simulation awareness | Distortion from agents optimizing for a simulated environment |
| Control plane | Layer that monitors telemetry, runs simulations and governs the execution plane |
| Harness | Wrapper orchestrating prompts, models and tools during a run |
| TCO | Total cost of ownership of self-hosted inference |

## Background and context
- **Vending-Bench:** Backlund & Petersson (arXiv 2502.15840) describe a simulated vending-machine business where agents "balance inventories, place orders, set prices, and handle daily fees" over runs of more than 20M tokens, and report that every model tested had runs that derail ([arXiv](https://arxiv.org/abs/2502.15840)).

## References
- Videos linked above (11).
- https://arxiv.org/abs/2502.15840
- Gemini notebook `2896d3b2-ec2d-4e98-9cbb-009cad1ef2a7` (Nabat account)
- Index: [[README]]
