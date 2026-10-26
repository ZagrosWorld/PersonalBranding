---
title: "Note: Multi-agent verification"
source: "[[sources/multi-agent-systems]]"
video: https://www.youtube.com/watch?v=kYkZI3oj2W4
channel: IBM Technology
category: "[[book/chapters/06-multi-agent-and-scale]]"
pillars: [evals-and-reliability, demo-vs-production]
tags: [multi-agent, verification, red-teaming, hallucination, high-stakes-ai, mission-control]
---

# One brain isn't enough: build verification into the architecture

#multiagent #verification #redteaming #hallucination #highstakesai #missioncontrol

**Chapter:** [[book/chapters/06-multi-agent-and-scale]] · **Pillars:** evals and reliability, demo vs production
**Related:** [[notes/scaling-agent-systems]] · [[notes/agent-operating-system]] · [[notes/problem-with-jev]] · [[research/multi-agent-systems]] · [[posts/multi-agent-systems]]

## Summary
Single agents answer wrong with the same confidence as right; they have no internal uncertainty meter. Humans solved this long ago with second opinions, tumor boards, the four-eyes principle and co-pilots. The model is NASA Mission Control during Apollo 11: specialists per system, a go/no-go poll, and Jack Garman in the back room recognizing the 1202 alarm as safe. The AI version: a generator agent drafts, a verifier cross-checks facts, an adversary agent red-teams. Agreement earns confidence; disagreement is a signal to dig deeper or escalate to a human. Use it only where being wrong means lawsuits, patient harm or regulatory violations; keep low-stakes apps single-agent.

## Key ideas
- **Single agents hallucinate confidence:** same conviction for wrong and right answers.
- **Institutional precedent:** second opinions, tumor boards, four-eyes principle, co-pilots and checklists.
- **Mission Control pattern:** specialists, go/no-go poll, one no-go pauses everything.
- **Three roles:** generator, verifier, adversary (red team).
- **Disagreement is a signal:** dig deeper or escalate to a human.
- **Decision test:** what happens when your AI is wrong? Mild inconvenience → single agent. Harm or legal exposure → verification.

## Diagrams
```mermaid
flowchart LR
  Q[Question] --> G[Generator agent] --> V[Verifier agent]
  G --> A[Adversary agent]
  V --> D{Agree?}
  A --> D
  D -->|yes| S[Ship with earned confidence]
  D -->|no| H[Escalate to human]
```

## Notable quotes
- "confidence without verification isn't a feature" [▶ 0:29](https://www.youtube.com/watch?v=kYkZI3oj2W4&t=29s)
- "trust comes from verification, not confidence" [▶ 3:45](https://www.youtube.com/watch?v=kYkZI3oj2W4&t=225s)
- "One brain has blind spots" [▶ 10:20](https://www.youtube.com/watch?v=kYkZI3oj2W4&t=620s)

## Mahdi's angle (needs [FILL])
- Where in your product would a wrong answer mean a 2 a.m. call? [FILL]

Source: [[sources/multi-agent-systems]] · Back to [[book/outline]]
