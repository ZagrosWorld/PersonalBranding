---
tags: [ai-engineer, agents, open-models, routing, evals, aiDotEngineer-2026]
source: https://www.youtube.com/@aiDotEngineer/videos
batch: 29
parent: Agents in Production
videos: 11
notebook: 0ba5eb3b-8d05-4ed5-b059-740d6d791d53
updated: 2026-11-03
---

# Open Models & Language Choice

## TL;DR
- Small open models plus routing cut costs.
- Expertise needs continual learning.
- Real-world benchmarks over leaderboards.

## Key ideas
1. **Models.** Related: [[Small & On-Device Models]].
2. **Evals.** Related: [[LLM Benchmarking]].

```mermaid
flowchart LR
  Req --> R{Router} -->|bulk| Small[Open model]
  R -->|hard| Big[Frontier model]
```

## Per-video notes
> Speakers and dates come from YouTube metadata. Gemini named "Metronome" and "Jack"; mappings to Stripe and Featherless are inferred. Four videos uncovered.

### [Gemma, DeepMind's Family of Open Models — Omar Sanseviero, Google DeepMind](https://www.youtube.com/watch?v=_gVFUEdhCyI)
- **Speaker:** not named in metadata · **Date:** 2026-04-20
- Gemma 4 open models run on phones to workstations; multimodal and 140+ languages.
- **Keywords:** Gemma

### [Why Rust is the Ideal Language for Vibe-Coding](https://www.youtube.com/watch?v=ugUeZ8-b-u0)
- **Speaker:** Daniel Szoke, Sentry · **Date:** 2026-05-27
- Not covered in the notebook answer.

### [Your agent is blindfolded — Johan Lajili, Poolside AI](https://www.youtube.com/watch?v=iRcX54EO5g8)
- **Speaker:** not named in metadata · **Date:** 2026-07-08
- Not covered in the notebook answer.

### [Intelligence + Continual Learning = Expertise](https://www.youtube.com/watch?v=I6aiEf3aEFQ)
- **Speaker:** Yu Su, NeoCognition · **Date:** 2026-08-12
- Intelligence vs. expertise: expertise is situated competence in micro-worlds.
- **Keywords:** continual learning

### [Bringing agents onto the world wide web](https://www.youtube.com/watch?v=GqoNrUz8hEU)
- **Speaker:** Paul Klein IV, Browserbase · **Date:** 2026-08-14
- Not covered in the notebook answer.

### [How to avoid disaster when vibe-coding a billing engine](https://www.youtube.com/watch?v=mJqwmmOx4WA)
- **Speaker:** Andrew Garvin, Stripe · **Date:** 2026-08-28
- *Matched to this video by inference.*
- Coding agents can run away with spend; billing/metering needs controls (Gemini names Metronome).
- **Keywords:** billing

### [Get Out of the Model's Way](https://www.youtube.com/watch?v=buHC7bQE1X4)
- **Speaker:** Kevin Hou, Google Antigravity · **Date:** 2026-09-27
- Not covered in the notebook answer.

### [How VS Code Went from Monthly to Weekly Releases with AI](https://www.youtube.com/watch?v=I2LL_wd89-A)
- **Speaker:** Harald Kirschner · **Date:** 2026-10-03
- VS Code moved from monthly to weekly releases with AI workflows and visual regression checks.
- **Keywords:** release velocity

### [The AI Bill Is Too Damn High: Tokenomics 101](https://www.youtube.com/watch?v=Ti-BmGU1_mQ)
- **Speaker:** Eugene Cheah, Featherless AI · **Date:** 2026-10-17
- *Matched to this video by inference.*
- Measure usage first; route bulk traffic to cheaper models and escalate when needed.
- **Keywords:** tokenomics

### [Why Frontier Models Fail as Buy-Side Analysts](https://www.youtube.com/watch?v=aVbRSIQO2dE)
- **Speaker:** Janie Gu, Google DeepMind & Suyeol Yun, LinqAlpha · **Date:** 2026-10-25
- DeepMind and Kaggle build real-world workflow benchmarks, with grants for creators.
- **Keywords:** benchmarks

### [78% Wanted This AI Feature. Almost Nobody Used It](https://www.youtube.com/watch?v=CvmZtAPmAW4)
- **Speaker:** Supriya Subudhi, Bumble · **Date:** 2026-10-31
- A positive AI A/B test is a start, not the end.
- **Keywords:** experimentation

## Shared themes and disagreements
- Shared: cost discipline.

## Glossary
| Term | Definition |
|---|---|
| Model routing | Sending requests to models by difficulty |

## Background and context
- Google DeepMind calls Gemma its "most capable open models" ([DeepMind: Gemma](https://deepmind.google/models/gemma/)).

## References
- Videos: [_gVFUEdhCyI](https://www.youtube.com/watch?v=_gVFUEdhCyI) · [ugUeZ8-b-u0](https://www.youtube.com/watch?v=ugUeZ8-b-u0) · [iRcX54EO5g8](https://www.youtube.com/watch?v=iRcX54EO5g8) · [I6aiEf3aEFQ](https://www.youtube.com/watch?v=I6aiEf3aEFQ) · [GqoNrUz8hEU](https://www.youtube.com/watch?v=GqoNrUz8hEU) · [mJqwmmOx4WA](https://www.youtube.com/watch?v=mJqwmmOx4WA) · [buHC7bQE1X4](https://www.youtube.com/watch?v=buHC7bQE1X4) · [I2LL_wd89-A](https://www.youtube.com/watch?v=I2LL_wd89-A) · [Ti-BmGU1_mQ](https://www.youtube.com/watch?v=Ti-BmGU1_mQ) · [aVbRSIQO2dE](https://www.youtube.com/watch?v=aVbRSIQO2dE) · [CvmZtAPmAW4](https://www.youtube.com/watch?v=CvmZtAPmAW4)
- https://deepmind.google/models/gemma/
- Gemini notebook `0ba5eb3b-8d05-4ed5-b059-740d6d791d53`
- Index: [[README]]
