---
title: "How We Built an Agent That Improves Itself"
speaker: ["Zubin Aysola"]
company: Weights & Biases (CoreWeave)
date: 2026-09-26
url: https://www.youtube.com/watch?v=XyV6bSMyq-I
batch: "Managed Agents & Agent Factories"
format: talk with live demo (~17 min, no Q&A in captions)
tags: [self-improving-agent, offline-online-parity, simulation-envs, eval-flywheel, weave, yaml-variants]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Managed Agents & Agent Factories]]

# How We Built an Agent That Improves Itself — Zubin Aysola (Weights & Biases)

Self-introduced ("Zuben Isola" in captions); name per metadata. He builds the W&B agent (captioned "Arya", spelling unverified), released "to general availability" that Monday ([0:25](https://youtu.be/XyV6bSMyq-I?t=25)). W&B is presented as part of CoreWeave. This is a vendor talk. Caption issues: "sim tore gap" is the sim-to-real gap, "Nurups" is NeurIPS, "emails" is evals, "womb" is W&B, and WBF/WBAF is the "weights and biases agent factory". The 66% score is spoken without task detail. **Coverage:** all 563 available caption segments (0:16–17:04) read. One caption-free stretch at 16:46–17:04 (outro music); cause unknown, audio not checked. Demo screens were not seen.

## TL;DR
- **Core problem:** benchmarks, evals, agents and configs are all "covariant" ([1:41](https://youtu.be/XyV6bSMyq-I?t=101)). You need measurement in both production and offline, like the RL "sim" to real gap ([1:59](https://youtu.be/XyV6bSMyq-I?t=119)).
- **Tooling:** "weave" ([2:09](https://youtu.be/XyV6bSMyq-I?t=129)) traces both offline "simulation environments" ([2:22](https://youtu.be/XyV6bSMyq-I?t=142)) and production in the same format. Production traces get pulled into offline evals "in weave" ([4:01](https://youtu.be/XyV6bSMyq-I?t=241)) to hill-climb.
- **Live demo:** the agent is prompted to do auto-research on itself. It launches eval jobs on its own codebase artifact, reviews production traces, and adds tasks. Nightly CI over "the last seven weeks" ([4:52](https://youtu.be/XyV6bSMyq-I?t=292)) shows "about like 66%" on some tasks ([5:05](https://youtu.be/XyV6bSMyq-I?t=305)). CI once broke, and the agent fixed itself.
- **Approach:** mostly "prompt engineer" and skills rather than RL ([5:28](https://youtu.be/XyV6bSMyq-I?t=328)). The agent is "bite-wise identical" (byte-wise) between production and sim ([5:46](https://youtu.be/XyV6bSMyq-I?t=346)), with a "4-hour sync" job to prevent drift ([6:03](https://youtu.be/XyV6bSMyq-I?t=363)). Thesis: generate "a ton of traces" ([6:46](https://youtu.be/XyV6bSMyq-I?t=406)) and then mine them.
- **Model-agnostic stack** (compaction, context, UI payloads): "YAML define different configurations" ([7:42](https://youtu.be/XyV6bSMyq-I?t=462)) to run many parallel variants. It is "better to run more" experiments ([7:55](https://youtu.be/XyV6bSMyq-I?t=475)).
- **Sandbox is unconstrained**, so emergent behaviour is possible. For example, the agent built its own sandbox to run "a bunch of parallel" self-research loops ([8:32](https://youtu.be/XyV6bSMyq-I?t=512)).
- **Sim DAG:** YAML config → hydrate live data → environment setup (expensive, parallelized) → "rehydrate" hot-patched runtime config ([9:22](https://youtu.be/XyV6bSMyq-I?t=562)) → run → score → teardown.
- **Scoring:** "normatively" (pass/fail, [10:16](https://youtu.be/XyV6bSMyq-I?t=616)) and "relativistically" (A/B styles, e.g. asks clarifying questions vs not, [10:20](https://youtu.be/XyV6bSMyq-I?t=620)). Tasks are YAML start/end states, as single text prompts or multi-turn simulations with an LLM user "persona" ([11:35](https://youtu.be/XyV6bSMyq-I?t=695)). There are "886 tasks" by level ([11:45](https://youtu.be/XyV6bSMyq-I?t=705)), reviewed by the product team. Every production miss, or success, becomes a task.
- **Demo result:** a production trace became a "WBF regression task" ([13:30](https://youtu.be/XyV6bSMyq-I?t=810)). The diagnosis was that `weave.log` was not being called properly in the sandbox ([13:41](https://youtu.be/XyV6bSMyq-I?t=821)). The candidate variant added a prompt or skill fix and was compared with prod.
- **Caveat:** auto mode doesn't absolve you of thinking. He hasn't written code by hand in "maybe eight" months ([14:50](https://youtu.be/XyV6bSMyq-I?t=890)). Other demos showed training on "H200's" ([15:17](https://youtu.be/XyV6bSMyq-I?t=917)).

## Architecture
```mermaid
flowchart LR
  PR[Prod agent traces in Weave] --> TK[New YAML task]
  TK --> DAG[Hydrate env rehydrate run score teardown]
  V[YAML agent variants] --> DAG
  DAG --> W[Weave offline traces and scores]
  W --> AG[Agent reviews rollouts proposes variant]
  AG --> V
  SY[4 hour sync prod to research] --> DAG
  W --> REL[Promote better variant to prod]
```

## Evidence
- The 886-task suite, a seven-week CI history, and roughly 66% on some tasks. No further breakdown was given.

## Lessons
- Keep the production and offline agent byte-identical, with a sync job, so that offline hill-climbing transfers.

## Quotes
- "benchmarks, evaluations, the agents, and how you configure them are all covariant" ([1:41](https://youtu.be/XyV6bSMyq-I?t=101)). Partial; check the phrasing in the source.

## Q&A
None in captions.

## Our analysis: layered context for Mahdi
- **Software factories:** this is an explicit "agent factory" (WBAF) for producing agent variants. It is close to Mutagent's loop, but with production/offline parity.
- **Reliable AI:** drift between evals and production is named as a first-class concern.

## Key concepts (prospective pages)
[[Self-improving agents]] · [[Offline online parity]] · [[Simulation environments]] · [[Eval flywheel]] · [[Agent variants]] · [[Relative scoring]]

## Open questions
- How do they keep the agent from hill-climbing into its own task set (self-referential overfitting)?

## References
- Talk: https://www.youtube.com/watch?v=XyV6bSMyq-I
