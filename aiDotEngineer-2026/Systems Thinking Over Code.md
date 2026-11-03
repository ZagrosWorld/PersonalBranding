---
tags: [ai-engineer, agents, systems-thinking, verification, aiDotEngineer-2026]
source: https://www.youtube.com/@aiDotEngineer/videos
batch: 30
parent: Agents in Production
videos: 11
notebook: 7048f84f-d439-4328-9044-23c2d9c57091
updated: 2026-11-03
---

# Systems Thinking Over Code

## TL;DR
- Design the system, not the code.
- Human review caps throughput.
- Proofs give guarantees reviews can't.

## Key ideas
1. **Review.** Related: [[AI Code Review]].
2. **Verification.** Related: [[Verifiable AI in Finance & Biology]].

```mermaid
flowchart LR
  Spec[Human spec] --> Code[Agent code] --> Proof[Machine proof] --> Ship
```

## Per-video notes
> Speakers and dates come from YouTube metadata. Gemini covered 4 of 11 videos.

### [Building pi in a World of Slop](https://www.youtube.com/watch?v=RjfbvDXpFls)
- **Speaker:** Mario Zechner · **Date:** 2026-04-16
- Not covered in the notebook answer.

### [Build Systems, Not Code](https://www.youtube.com/watch?v=ZD9-4fW2HhM)
- **Speaker:** Angie Jones, Agentic AI Foundation · **Date:** 2026-06-25
- Not covered in the notebook answer.

### [Understanding is the new bottleneck](https://www.youtube.com/watch?v=WkBPX-oDMnA)
- **Speaker:** Geoffrey Litt, Notion · **Date:** 2026-07-10
- Understanding prevents cognitive debt; explainer docs, quizzes, microworlds.
- **Keywords:** understanding

### [State of the Union: Why Local, Why Now](https://www.youtube.com/watch?v=KB41dTlX1Uc)
- **Speaker:** NVIDIA, Osmantic, Roboflow, EXO Labs, @matthew_berman · **Date:** 2026-07-11
- Not covered in the notebook answer.

### [From Writing Code to Designing Systems: How the Developer Role is Changing — Chris Noring, Microsoft](https://www.youtube.com/watch?v=GdvKNwMcfd0)
- **Speaker:** not named in metadata · **Date:** 2026-07-11
- Agents need designed paths, boundaries and error handling, not just goals.
- **Keywords:** systems design

### [Forward Deployed Engineering at Cursor](https://www.youtube.com/watch?v=APqXGyCoGW4)
- **Speaker:** Pauline Brunet · **Date:** 2026-07-14
- Not covered in the notebook answer.

### [Your Code Has Bugs. Lean4 Has Proofs: Formal Verification for Engineers](https://www.youtube.com/watch?v=lRa9sPaMyy4)
- **Speaker:** Varun Pant, AWS · **Date:** 2026-08-28
- LLM judges and reviews can't guarantee correctness; humans own specs, machines produce code and proofs.
- **Keywords:** formal verification

### [The Death of the Code Review: What the Data Actually Says](https://www.youtube.com/watch?v=_mi3alkqy4s)
- **Speaker:** Laurie Voss, Arize AI · **Date:** 2026-09-30
- Gemini: agent users write 741% more code but ship 30% more; review ~450 LOC/hour caps throughput.
- **Keywords:** review bottleneck

### [AI Writes More PRs. Who Validates Them?](https://www.youtube.com/watch?v=uuwDWRbxoYo)
- **Speaker:** Ali-Reza Adl-Tabatabai, Sonar · **Date:** 2026-10-09
- Not covered in the notebook answer.

### [AI Writes the Code. So What's Left for Engineers?](https://www.youtube.com/watch?v=kspZP5BgkEU)
- **Speaker:** Laurie Voss, Arize AI · **Date:** 2026-10-24
- Not covered in the notebook answer.

### [How Revolut Cut AI Coding Costs 90% With Self-Hosted Open Models](https://www.youtube.com/watch?v=Ok6QdZHCcI8)
- **Speaker:** David Abitbol, Revolut · **Date:** 2026-10-29
- Not covered in the notebook answer.

## Shared themes and disagreements
- Tension: kill code review vs. keep understanding.

## Glossary
| Term | Definition |
|---|---|
| Cognitive debt | Lost understanding of code you own |

## Background and context
- Lean presents itself as a proof assistant capable of handling frontier research mathematics ([lean-lang.org](https://lean-lang.org/)).

## References
- Videos: [RjfbvDXpFls](https://www.youtube.com/watch?v=RjfbvDXpFls) · [ZD9-4fW2HhM](https://www.youtube.com/watch?v=ZD9-4fW2HhM) · [WkBPX-oDMnA](https://www.youtube.com/watch?v=WkBPX-oDMnA) · [KB41dTlX1Uc](https://www.youtube.com/watch?v=KB41dTlX1Uc) · [GdvKNwMcfd0](https://www.youtube.com/watch?v=GdvKNwMcfd0) · [APqXGyCoGW4](https://www.youtube.com/watch?v=APqXGyCoGW4) · [lRa9sPaMyy4](https://www.youtube.com/watch?v=lRa9sPaMyy4) · [_mi3alkqy4s](https://www.youtube.com/watch?v=_mi3alkqy4s) · [uuwDWRbxoYo](https://www.youtube.com/watch?v=uuwDWRbxoYo) · [kspZP5BgkEU](https://www.youtube.com/watch?v=kspZP5BgkEU) · [Ok6QdZHCcI8](https://www.youtube.com/watch?v=Ok6QdZHCcI8)
- https://lean-lang.org/
- Gemini notebook `7048f84f-d439-4328-9044-23c2d9c57091`
- Index: [[README]]
