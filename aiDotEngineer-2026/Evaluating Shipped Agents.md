---
tags: [ai-engineer, evals, tracing, llm-as-judge, healthcare-ai, swe-rebench, long-horizon, aiDotEngineer-2026]
source: https://www.youtube.com/@aiDotEngineer/videos
batch: 46
parent: Evals, Observability & Reliability
videos: 11
notebook: ca53934d-c311-4c1c-b3aa-a76f26e782df
updated: 2026-11-03
---

# Evaluating Shipped Agents

## TL;DR
- **Stop shipping on vibes.** Traces, not source code, are the source of truth for non-deterministic agents.
- **Three eval layers** (Arize): code checks, built-in LLM evals (e.g. faithfulness), and custom LLM judges validated by **meta-evaluation**. Write evals *before* features (eval-driven development).
- **Close the loop.** Every caught production failure becomes a regression test. Judge explanations go back into Claude Code to patch prompts and apps.
- **Healthcare can't A/B test** (Ufonia). Use a Waymo-style simulation gate ("Matrix") and clinical cost functions that heavily penalize missed red flags.
- **SWE-rebench** uses fresh tasks to avoid contamination and reports cost, tokens and pass@5 alongside accuracy.
- **Long horizons** need file-system scratchpads, self-search and archive tools (General Reasoning, Kelly Bench).
- 3 of 11 talks are uncovered (Cloudflare Eval++, Wandero, Exa GTM).

## Key ideas

### 1. Traces as truth
Agents branch, call tools and change state, so unit tests on code miss behavior. Related: [[Agent Observability]].

### 2. Layered evals plus meta-evals
Judges must themselves be checked against human labels. Related: [[LLM-as-Judge & Eval Basics]].

### 3. Automated improvement loops
Agents pull failure traces, analyze them, build datasets and test patches. Dashboards are exported as files that coding agents can crawl.

### 4. Pre-deployment simulation for irreversible domains
In healthcare, rollback cannot undo harm.

### 5. Fresh benchmarks and economics
Contamination-resistant monthly leaderboards, with price per problem. Related: [[LLM Benchmarking]].

### 6. Dual-consumer retrieval
Humans need precision and high signal; agents consume bulk tokens differently (Bridgewater Vault). Related: [[Is RAG Dead? Retrieval Basics]].

```mermaid
flowchart LR
  DEV[Write evals first] --> BUILD[Build agent]
  BUILD --> SIM{High-stakes?}
  SIM -->|yes| MX[Simulation gate - Matrix] --> PROD
  SIM -->|no| PROD[Production]
  PROD --> TR[Traces - Phoenix/AX]
  TR --> L1[Code evals] & L2[Built-in LLM evals] & L3[Custom LLM judge]
  L3 --> ME[Meta-eval vs human labels]
  L1 & L2 & ME --> FAIL[Failures]
  FAIL --> REG[Regression dataset]
  FAIL --> CC[Judge explanations → Claude Code patch]
  CC & REG --> DEV
```

## Shared themes and disagreements
- **Shared:**
  - Vibes are dead.
  - Traces are the source of truth.
  - Closed-loop automation with coding agents.
- **Disagreement: deployment playbook.** Ship fast with telemetry and rollback vs. healthcare's "you cannot A/B test on patients", which requires simulation before release.
- **Disagreement: public benchmarks vs. custom evals.** SWE-rebench and Kelly Bench track the frontier. Laurie Voss argues public benchmarks are contaminated and saturated, so teams need proprietary datasets built from their own traces.

## Per-video notes
> Speakers and dates come from the metadata. Gemini spellings: "Arise" = Arize, "Euphonia" = Ufonia, "Lori" = Laurie, "Changi Taylor / Genering" = Chengxi Taylor / General Reasoning, "Ibrahim" = Ibragim Badertdinov.

### [Fighting AI with AI](https://www.youtube.com/watch?v=L2r6vLlLgs8)
- **Speaker:** Lawrence Jones (Incident) · **Date:** 2026-05-17
- Match inferred, low confidence (Gemini section 4, "Scaling Eval Data Sets, Internal Tooling, and AI Runbooks", speaker unnamed).
- Use AI to curate eval datasets across hundreds of prompts and customer accounts.
- Turn debugging dashboards into local file systems that Claude Code or Codex can crawl.
- AI runbooks save weeks of manual investigation.
- **Keywords:** AI runbooks, internal tooling, eval datasets

### [SWE-rebench: Lessons from Evaluating Coding Agents](https://www.youtube.com/watch?v=wcUJWP6WpGM)
- **Speaker:** Ibragim Badertdinov (Nebius) · **Date:** 2026-06-04
- About 30 models evaluated monthly on fresh real-world tasks.
- Freshness prevents contamination.
- Each task has an issue description, an execution environment and unit-test verification.
- Reports tokens and price per problem, with pass@5 confidence intervals.
- **Keywords:** SWE-rebench, contamination, pass@5

### [Why Eval++ Is the Next Great Compute Primitive](https://www.youtube.com/watch?v=SKDJo2CopRs)
- **Speakers:** Sunil Pai & Matt Carey (Cloudflare) · **Date:** 2026-06-08
- Not covered in Gemini's answer (title only). Cloudflare Workers and Durable Objects are only mentioned in passing.

### [The Missing Layer After Launch](https://www.youtube.com/watch?v=kZsf_Sfm7RU)
- **Speaker:** Raphael Kalandadze (Wandero AI) · **Date:** 2026-07-04
- Not covered in Gemini's answer (title only).

### [Scaling to Long Horizons](https://www.youtube.com/watch?v=2bvtay8wGYI)
- **Speakers:** Ross Taylor & Chengxi Taylor (General Reasoning) · **Date:** 2026-07-31
- Long horizons are mainly a mindset and architecture problem.
- Humans consume tens of billions of tokens over years; context windows are tiny by comparison.
- File-system scratchpads, self-search over past trajectories, and archive tools.
- Kelly Bench: agents build ML models to bet on football over a one-year horizon.
- **Keywords:** long-horizon, scratchpad, Kelly Bench

### [Shipping AI to a Million Patients Without an A/B Test](https://www.youtube.com/watch?v=McknwOzbmyg)
- **Speaker:** Jared Joselowitz (Ufonia) · **Date:** 2026-08-19
- The clinical agent DORA is treated as a regulated medical device.
- "Ship to 5% and roll back" fails because harm is irreversible.
- Waymo-style simulation with "Matrix": synthetic edge cases, rare symptoms, transcription errors.
- Clinical cost function that optimizes sensitivity to red flags.
- **Keywords:** healthcare AI, simulation gate, DORA, sensitivity

### [Knowledge Systems: The New GTM Stack](https://www.youtube.com/watch?v=6pbQgnJ9Voc)
- **Speaker:** Jeffrey Wang (Exa) · **Date:** 2026-08-26
- Not covered in Gemini's answer (title only).

### [From Vibes to Production … 201](https://www.youtube.com/watch?v=F0TNSmbo5hE)
- **Speaker:** Laurie Voss (Arize AI) · **Date:** 2026-10-05
- Match inferred (Gemini: "Vibe Production: Closing the SDLC Loop").
- Traces at scale are the true behavior.
- Every online-eval failure becomes a permanent regression test.
- Proprietary failure datasets compound into a competitive edge.
- **Keywords:** regression evals, SDLC loop, Arize

### [From Vibes to Production … 101](https://www.youtube.com/watch?v=qZj7sqmidqA)
- **Speaker:** Laurie Voss (Arize AI) · **Date:** 2026-10-05
- Agents are harder to evaluate because of non-determinism and branching.
- Tracing with Phoenix/AX is the source of truth.
- Eval-driven development, like TDD.
- Code evals, built-in LLM evals and custom judges checked with meta-evaluation; judge feedback goes to Claude Code.
- **Keywords:** eval-driven development, Phoenix, meta-evaluation

### [Let Your Agent Cook: Using Skills to Evaluate and Improve Your App](https://www.youtube.com/watch?v=_zUp6y9bDU8)
- **Speaker:** Ankur Duggal (Arize AI) · **Date:** 2026-10-11
- Moving past vibe spot-checks.
- Failure modes: bad summaries (~44% in the example), fabrication, redundant tool calls, silent tool failures.
- Model regressions and input drift require monitoring.
- Agents automate observe → analyze → dataset → patch, using Claude-defined eval tables.
- **Keywords:** agent skills, self-improvement loop, failure modes

### [How Bridgewater Turned 100 Million Documents Into an Edge](https://www.youtube.com/watch?v=CLve4Nx_RwI)
- **Speakers:** Sam Green & Aaron Linsky (Bridgewater) · **Date:** 2026-10-24
- "The Vault" depends on data quality and robust connectors.
- Search serves two consumers: humans (precision, signal) and agents (bulk tokens, separate interfaces).
- **Keywords:** enterprise search, Vault, dual-consumer retrieval

## Glossary
| Term | Definition |
|---|---|
| Tracing | Step-level logs of an agent's inputs, reasoning, tool calls and outputs |
| LLM-as-a-judge | A model grades outputs against a rubric |
| Meta-evaluation | Validating judges against human labels |
| Eval-driven development | Defining evals before building, like TDD |
| Regression eval | Test derived from a past production failure |
| Simulation gate | Pre-release testing on synthetic hazards |
| Long-horizon task | Work spanning very long token and time budgets |

## Background and context
- **Arize Phoenix** is "Arize's open-source AI observability platform" with OpenTelemetry-based tracing, LLM evals, versioned datasets and experiments; Arize AX is the managed offering ([GitHub](https://github.com/Arize-ai/phoenix)).
- **SWE-rebench** (arXiv 2505.20411) argues that "static benchmarks quickly become outdated due to contamination issues". It builds an automated pipeline producing 21,000+ interactive Python SWE tasks from GitHub ([arXiv](https://arxiv.org/abs/2505.20411)).

## References
- Videos linked above (11).
- https://github.com/Arize-ai/phoenix
- https://arxiv.org/abs/2505.20411
- Gemini notebook `ca53934d-c311-4c1c-b3aa-a76f26e782df` (Nabat account)
- Index: [[README]]
