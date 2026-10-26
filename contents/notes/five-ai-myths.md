---
title: "Note: 5 AI myths"
source: "[[sources/five-ai-myths]]"
video: https://www.youtube.com/watch?v=OWPRU_Pc4Ng
channel: IBM Technology
category: "[[book/chapters/01-what-agents-are]]"
pillars: [demo-vs-production, evals-and-reliability]
tags: [ai-myths, hallucinations, sycophancy, chain-of-thought, long-context, agents]
---

# 5 AI myths and what is actually true

#aimyths #hallucinations #sycophancy #chainofthought #longcontext #agents

**Chapter:** [[book/chapters/01-what-agents-are]] · **Pillars:** demo vs production, evals and reliability
**Related:** [[notes/power-of-ai-agents]] · [[notes/context-engineering-failure-modes]] (long context limits) · [[notes/benchmarks-vs-reality]] (measure, don't assume) · [[research/five-ai-myths]] · [[posts/five-ai-myths]]

## Summary
Asking a chatbot "are you sure?" does not make it recheck; it may just flip its answer to please you. The video then takes apart five myths. (1) Models hallucinate frequently: less true now, thanks to tool use, refusal calibration and reasoning, though not solved. (2) You can watch AI think: the reasoning trace is narration, not a faithful view of the computation. (3) Training is where compute goes: inference is now the growing share. (4) Big context windows let you offload data: finding one fact works, connecting many facts across a long window does not. (5) Agents can run fully autonomously: small per-step errors compound, so humans or verifiers still need to check.

## Key ideas
- **Sycophancy:** "are you sure" reads as doubt, so the model may change a correct answer to match you.
- **Hallucinations reduced, not solved:** tool use (search, database lookups), refusal calibration (saying "I can't verify this"), extended thinking. Speaker's figure: top frontier models hallucinate "something like three percent of the time".
- **Faithfulness:** how far the visible reasoning trace causally matches the model's actual computation. Traces can be post hoc rationalization.
- **Inference share rising:** speaker cites about one third of AI compute in 2023, about half in 2025, analysts projecting about two thirds by the end of this year. Reasoning models can use 10 to 100x more tokens per query.
- **Long context:** single needle at 1M tokens is near perfect; multi-needle tests like MRCR can drop 30 to 60 points between 200K and 1M tokens.
- **Compounding errors:** 95% per step over 20 steps is about 36%; over 50 steps about 8%. Fixes: human in the loop, verifier models.
- The myths either used to be true or may become true later. Check again next year.

## Diagrams
```mermaid
flowchart LR
  S["Step reliability 95%"] --> A["1 step: 95%"] --> B["20 steps: ~36%"] --> C["50 steps: ~8%"]
  B -.fix.-> H[Human check-in]
  B -.fix.-> V[Verifier model]
```

```mermaid
flowchart TB
  M1[Hallucinate frequently] --> T1[Reduced by tools, refusal, reasoning]
  M2[You can watch AI think] --> T2[Trace is narration]
  M3[Training eats compute] --> T3[Inference share rising]
  M4[Context = database] --> T4[Multi-fact recall drops]
  M5[Agents fully autonomous] --> T5[Errors compound]
```

## Notable quotes
- "So the chatbot may read are you sure as a signal of doubt and it will change its position to match that." [▶ 0:24](https://www.youtube.com/watch?v=OWPRU_Pc4Ng&t=24s)
- "What you can watch is the model's narration of thinking." [▶ 5:49](https://www.youtube.com/watch?v=OWPRU_Pc4Ng&t=349s)
- "performance can drop 30 to 60 points between 200,000 and one million tokens." [▶ 10:11](https://www.youtube.com/watch?v=OWPRU_Pc4Ng&t=611s)
- "So today the common fix is something called human in the loop." [▶ 12:55](https://www.youtube.com/watch?v=OWPRU_Pc4Ng&t=775s)

## Mahdi's angle (needs [FILL])
- Where do you put a human check-in or verifier in your agents, and why there? [FILL: real example]
- Have you seen a model flip a correct answer under pushback in your product? [FILL]

Source: [[sources/five-ai-myths]] · Back to [[book/outline]]
