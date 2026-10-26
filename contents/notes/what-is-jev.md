---
title: "Note: Jev: System One decisions"
source: "[[sources/what-is-jev]]"
video: https://www.youtube.com/watch?v=YGgNBcIgI4s
channel: IBM Technology
category: "[[book/chapters/09-trust-and-decision-models]]"
pillars: [business-first-ai, evals-and-reliability]
tags: [jev, system-one, calibration, classification, thresholds, rlcd, guardrails]
---

# Jev and System One models: calibrated decisions instead of generated text

#jev #systemone #calibration #classification #thresholds #rlcd #guardrails

**Chapter:** [[book/chapters/09-trust-and-decision-models]] · **Pillars:** business first ai, evals and reliability
**Related:** [[notes/problem-with-jev]] · [[notes/multi-agent-systems]] · [[notes/five-ai-myths]] · [[research/what-is-jev]] · [[posts/what-is-jev]]

## Summary
Jev, from TypeSafe, answers questions by picking from supplied options and returning a probability for each, without generating text. It is a 'System One' model in Kahneman's sense: fast judgment calls, not step-by-step reasoning. Example: a 'charged twice' support email gets three questions in one request (refund yes/no, which team, urgency), answered all at once, e.g. refund 0.9, billing 0.85. RLHF can teach models to sound confident even when wrong; RLVR rewards correct final answers but not knowing how sure to be. Jev uses RLCD (reinforcement learning for calibrated decisions), rewarded when probabilities match outcomes: 80% should be right about 80% of the time. Calibrated scores enable thresholds: above 0.9 auto-route, 0.1-0.9 send to a human, below 0.1 ignore; raise the threshold as mistakes get costlier. Limits: text only, weak at math and counting, vulnerable to hidden instructions. Best paired with an LLM for System Two work.

## Key ideas
- **System One vs System Two** applied to AI: quick judgments vs deliberate reasoning.
- **Output = probabilities over your options,** never free text.
- **Multiple questions in one request,** answered at once: faster and cheaper than token-by-token JSON.
- **RLHF → sounds confident; RLVR → right answers; RLCD → calibrated confidence.**
- **Thresholds turn calibration into routing:** auto, human review, ignore.
- **Pair it with an LLM:** Jev classifies, the LLM writes the reply.
- **Jevons paradox:** cheap judgment may end up in every database row and log line.

## Diagrams
```mermaid
flowchart LR
  E[Support email] --> J[Jev: refund? team? urgency?]
  J --> P{p refund}
  P -->|>0.9| Q[Refund queue]
  P -->|0.1-0.9| H[Human review]
  P -->|<0.1| N[No action]
  Q --> L[LLM drafts reply]
```

## Notable quotes
- "it's an AI model that doesn't actually write any text" [▶ 0:08](https://www.youtube.com/watch?v=YGgNBcIgI4s&t=8s)
- "that's calibration" [▶ 10:27](https://www.youtube.com/watch?v=YGgNBcIgI4s&t=627s)

## Mahdi's angle (needs [FILL])
- Which yes/no decisions in your product run through a full LLM today? [FILL]

Source: [[sources/what-is-jev]] · Back to [[book/outline]]
