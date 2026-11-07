---
title: "From Agent Traces to Agent Simulations"
speaker: ["Rustem Feyzkhanov"]
company: Snorkel AI
date: 2026-07-24
url: https://www.youtube.com/watch?v=Ib5t2RLtxvM
batch: "Agent Context Management & Simulation"
format: "talk (~20 min, slides, Q&A of 4 questions)"
tags: [benchmarks, simulation-environments, oracle, verifiers, harbor-format, release-gates, vendor-talk]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Agent Context Management & Simulation]]

# From Agent Traces to Agent Simulations — Rustem Feyzkhanov (Snorkel AI)

Captions say "My name is Rustam", leading the "AI platform" team at Snorkel ([0:26](https://youtu.be/Ib5t2RLtxvM?t=26), [0:28](https://youtu.be/Ib5t2RLtxvM?t=28)); metadata spells it Rustem Feyzkhanov. Snorkel describes itself as a "data as a service" company selling benchmarks ([1:21](https://youtu.be/Ib5t2RLtxvM?t=81)), so this is a vendor perspective. Captions write "hardness" for harness, "SweepBench" for SWE-bench, "Co- Bench" (unclear), "small plan model" (likely small language model) and "a rise" for Arize. **Coverage:** all 554 available caption segments read (0:01–20:21). Caption-free stretches: 0:01–0:12 and 20:03–20:21 (music in the surrounding captions); cause unknown, not audio-checked.

## TL;DR
- Every "company needs a benchmark" ([0:47](https://youtu.be/Ib5t2RLtxvM?t=47)). It must be "close to production" ([0:54](https://youtu.be/Ib5t2RLtxvM?t=54)) and continuously fed from traces. Snorkel runs "millions" of simulations a month ([1:31](https://youtu.be/Ib5t2RLtxvM?t=91)).
- Traces find failures, but A/B tests are not "repeatable" ([2:29](https://youtu.be/Ib5t2RLtxvM?t=149)); you "never fully compare apples to apples" ([2:35](https://youtu.be/Ib5t2RLtxvM?t=155)).
  - Offline simulation compares configurations on success plus "cost, latency, and retries" ([2:57](https://youtu.be/Ib5t2RLtxvM?t=177)).
  - Public benchmarks like "SweepBench" ([3:14](https://youtu.be/Ib5t2RLtxvM?t=194)) are domain-specific.
  - Test the full stack: model, "thinking level" ([4:47](https://youtu.be/Ib5t2RLtxvM?t=287)), prompts, harness, skills.
- Uses: debug and release, a "release gate" ([5:32](https://youtu.be/Ib5t2RLtxvM?t=332)), and optimization or training, e.g. fine-tuning a "small plan" model ([5:58](https://youtu.be/Ib5t2RLtxvM?t=358)). A "trifecta" ([6:06](https://youtu.be/Ib5t2RLtxvM?t=366)).
- Task anatomy: input, environment interaction, output plus "final state" ([6:52](https://youtu.be/Ib5t2RLtxvM?t=412)), verifiers, metrics. An "Oracle" solution ([7:08](https://youtu.be/Ib5t2RLtxvM?t=428)) proves the task is solvable.
  - "Harbor" format ([7:39](https://youtu.be/Ib5t2RLtxvM?t=459)), from the Terminal-Bench team: "instruction.md" ([7:52](https://youtu.be/Ib5t2RLtxvM?t=472)) plus the environment (Dockerfile or Compose) are visible to the agent; the oracle and verifiers are hidden; plus metadata.
- The environment must be a "mini" production ([8:30](https://youtu.be/Ib5t2RLtxvM?t=510)). "simulate the user" with an LLM ([8:56](https://youtu.be/Ib5t2RLtxvM?t=536)). Use "sidecars" ([9:36](https://youtu.be/Ib5t2RLtxvM?t=576)) for APIs, DBs and MCP (mocks are allowed), and "multi-step" stages for long horizons ([9:57](https://youtu.be/Ib5t2RLtxvM?t=597)) with early stopping.
- Verifiers check state, trace and artifacts: deterministic checks, LLM, "harness as a judge" or agent-as-judge ([11:17](https://youtu.be/Ib5t2RLtxvM?t=677)), and SMEs for discrepancies.
- Benchmark failure modes: agents "reward hack" ([12:12](https://youtu.be/Ib5t2RLtxvM?t=732)), verifiers "too broad" ([12:21](https://youtu.be/Ib5t2RLtxvM?t=741)) or wrong, high variance. Hence "benchmark is software" ([13:09](https://youtu.be/Ib5t2RLtxvM?t=789)) with its own CI: deps "pinned" ([13:21](https://youtu.be/Ib5t2RLtxvM?t=801)), the oracle passes, agent runs tag "simple, medium, or hard" ([13:44](https://youtu.be/Ib5t2RLtxvM?t=824)).
- Fix in the right layer, not only with "Never do this" prompts ([14:36](https://youtu.be/Ib5t2RLtxvM?t=876)): harness for context overload, skills for procedures, structured output for schemas.
- "two loops" ([15:12](https://youtu.be/Ib5t2RLtxvM?t=912)): failures from observability expand the benchmark, and simulation gates releases.

## Q&A
- Split: a held-out set, e.g. "80/20" ([17:33](https://youtu.be/Ib5t2RLtxvM?t=1053)).
- Coverage: "bread and butter" cases plus edge cases ([18:28](https://youtu.be/Ib5t2RLtxvM?t=1108)).
- Handcrafted vs generated: much can be automated; build the environment once.
- SME use: focus on "disagreement" between agent and verifiers ([19:43](https://youtu.be/Ib5t2RLtxvM?t=1183)).

## Architecture
```mermaid
flowchart LR
  PT[Production traces] --> TC[Task construction]
  TC --> ENV[Docker env sidecars simulated user]
  ENV --> AG[Agent config under test]
  AG --> VER[Verifiers state trace artifacts]
  OR[Oracle solution] --> VER
  VER --> M[Success cost latency retries]
  M --> GATE[Release gate]
  GATE --> PROD[Production]
  PROD --> PT
```

## Evidence
- Methodology talk; the fine-tuning case study is only referenced via their website.

## Lessons
- Prove solvability with an oracle. Treat benchmarks as code with CI. Place fixes where they belong.

## Quotes
- "benchmark is software" ([13:09](https://youtu.be/Ib5t2RLtxvM?t=789))

## Our analysis: layered context for Mahdi
- **Reliable AI:** the oracle and benchmark-CI ideas are strong and transferable. The commercial interest in the everyone-needs-a-benchmark message should be kept in mind.
- Links to the Microsoft replay (batch 16) and Medic fixtures talks.

## Key concepts (prospective pages)
[[Simulation environments]] · [[Oracle solution]] · [[Harbor task format]] · [[Benchmark CI]] · [[Simulated users]] · [[Release gates]]

## Open questions
- How do they keep sidecar mocks faithful as production APIs change?

## References
- Talk: https://www.youtube.com/watch?v=Ib5t2RLtxvM
