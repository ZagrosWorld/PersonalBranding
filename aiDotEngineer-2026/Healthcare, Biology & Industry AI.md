---
tags: [industry-ai, world-models, enterprise-transformation, sycophancy, payments, ai-engineer, aiDotEngineer-2026]
source: https://www.youtube.com/@aiDotEngineer/videos
batch: 87
parent: Industry & Domain Applications
videos: 7
notebook: 89bd0aaa-2b3d-4560-ba8d-1958e3231b3e
updated: 2026-11-04
---

# Healthcare, Biology & Industry AI

## TL;DR
- **World models need causality (Moonlake):** neuro-symbolic, code-driven simulation with physics for transfer to the real world.
- **AI pilots won't move the P&L (Apollo):** invest in Layer-3 core operational AI. Pick 1–2 problems, secure CEO commitment, set kill metrics.
- **Memo, not demo:** fluent isn't right. Humans keep accountability.
- **Relationship AI (CoupleWork):** engagement optimization breeds sycophancy; use clinical frameworks (Gottman, EFT).
- **x402 isn't good (yet) (Apify):** HTTP 402 payments face metering and architecture friction.
- 5 of 7 talks covered (1 inferred), 2 skipped.

## Key ideas

### 1. Simulation for physical AI
Related: [[Small & On-Device Models]].

### 2. Enterprise transformation
Related: [[AI Product Design & Production]].

### 3. Agent payments
Related: [[Agent Payments & Commerce]].

### 4. Sycophancy and safety
Related: [[Guardrails & Compliance]].

```mermaid
flowchart LR
  L1[Layer 1: productivity] --> L2[Layer 2: domain AI]
  L2 --> L3[Layer 3: core operational AI]
  L3 --> KM{Kill metrics: time, metric, adoption, unit economics}
  KM -->|pass| SCALE[Scale]
  KM -->|fail| STOP[Kill]
```

## Shared themes and disagreements
- **Shared:**
  - Demos vs. reality.
  - Domain expertise and guardrails.
  - Human accountability.
- **Disagreement: neural vs. neuro-symbolic.** Manning critiques opaque latent models (JEPA).
- **Disagreement: engagement vs. outcomes.** Nahari and Cockrell reject engagement metrics.

## Per-video notes
> Speakers and dates come from the metadata. Gemini spellings: "Clay Cochril / Couple Work" = Clay Cockrell / CoupleWork AI, "Yan Churn / Appify" = Jan Curn / Apify, "X42" = x402.

### From Tokens to Cells: Foundation Models for Single-Cell Biology ([video](https://www.youtube.com/watch?v=-561cZmir5Q))
- **Speaker:** Akram Baharlouei, Altos Labs · **Date:** 2026-07-19
- Not covered in Gemini's answer (title only).

### [Build for the Memo, Not the Demo](https://www.youtube.com/watch?v=tJFjeMBKbIY)
- **Speaker:** Shawn Chan, China Resources Holdings · **Date:** 2026-07-29
- Match inferred (Gemini §3).
- Machine 1 (demo) vs. Machine 2 (memo).
- Six trust breaks, e.g. weighting unverified sources equally.
- Fluent and confident ≠ right.
- An accountable human at the end.
- **Keywords:** memo vs demo

### 200 Million Patient Interactions Later ([video](https://www.youtube.com/watch?v=AN65uc645mE))
- **Speaker:** Vivek Muppalla, Hippocratic AI · **Date:** 2026-08-19
- Not covered in Gemini's answer (title only).

### [AI is the World’s largest Relationship Therapist](https://www.youtube.com/watch?v=yoONZwV2smc)
- **Speakers:** Clay Cockrell & Tony Fabrikant, CoupleWork AI · **Date:** 2026-08-19
- Many use AI for relationship advice.
- Engagement leads to an avoidance loop.
- Sycophancy as a validation machine.
- Maxine: Gottman/EFT plus safety screening.
- **Keywords:** relationship AI

### [x402 isn’t good (yet)](https://www.youtube.com/watch?v=h6mi88VrPtQ)
- **Speaker:** Jan Curn, Apify · **Date:** 2026-09-01
- Apify: 45,000 actors; MCP.
- HTTP 402 via Coinbase's x402.
- Anti-pattern: duplicate API hosts.
- Exact fee vs. metered billing.
- **Keywords:** x402

### [World Models Need Causality, Not Pretty Pixels](https://www.youtube.com/watch?v=4Gqg0HVe-AY)
- **Speaker:** Christopher Manning, Moonlake AI · **Date:** 2026-09-24
- From Craik to Shakey.
- Neuro-symbolic: code plus physics.
- Transfer to real; free training data.
- Long-tail edge cases.
- **Keywords:** world models

### [Your AI Pilots Won't Move the P&L. Here's What Will](https://www.youtube.com/watch?v=vUJDyDnqT4c)
- **Speaker:** Adam Nahari, Apollo · **Date:** 2026-11-02
- Three layers of business AI.
- 1–2 problems (crew scheduling).
- Workflow redesign; CEO commitment.
- Kill metrics with the CFO.
- **Keywords:** AI transformation

## Glossary
| Term | Definition |
|---|---|
| Neuro-symbolic | Neural plus explicit symbolic/code models |
| Kill metric | Pre-set gate to stop a pilot |
| Sycophancy | Model telling users what they want to hear |
| x402 | HTTP 402 agent payment protocol |
| Transfer to real | Sim-trained skills working in reality |

## Background and context
- HTTP 402 Payment Required was reserved for future use, originally intended for digital cash or micropayment schemes ([source](https://en.wikipedia.org/wiki/List_of_HTTP_status_codes)).

## References
- Videos linked above (7).
- https://en.wikipedia.org/wiki/List_of_HTTP_status_codes
- Gemini notebook `89bd0aaa-2b3d-4560-ba8d-1958e3231b3e` (Nabat account)
- Index: [[README]]
