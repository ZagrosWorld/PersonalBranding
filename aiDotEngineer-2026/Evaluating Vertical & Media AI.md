---
tags: [ai-engineer, agents, evals, media, robotics, aiDotEngineer-2026]
source: https://www.youtube.com/@aiDotEngineer/videos
batch: 43
parent: Agents in Production
videos: 11
notebook: 16962427-a559-460f-a3f9-f064ab80c185
updated: 2026-11-03
---

# Evaluating Vertical & Media AI

## TL;DR
- Averages hide variance.
- 80% isn't enough.
- Backdoors evade tests.

## Key ideas
1. **Bench.** Related: [[LLM Benchmarking]].

```mermaid
flowchart LR
  N0[video evals] --> N1[deception] --> N2[robotics] --> N3[robot reliability]
```

## Per-video notes
> Speakers and dates come from YouTube metadata. Gemini merged videos 3&7 and 4&8.

### [What Lies Beneath the API](https://www.youtube.com/watch?v=HvZXAOZ3iv8)
- **Speaker:** Benjamin Cowen, Modal · **Date:** 2026-06-02
- Not covered in the notebook answer.

### [Your LLM Deception Monitor Is Broken. The Fix Is in the Training Data](https://www.youtube.com/watch?v=IQkVMvXQKLY)
- **Speaker:** Sachin Kumar, LexisNexis · **Date:** 2026-07-08
- Sleeper-agent backdoors pass behavioral tests; fix is in training data.
- **Keywords:** deception

### [Chat and citations won't save your vertical AI](https://www.youtube.com/watch?v=RGiXcVxSD3s)
- **Speaker:** Atul Ramachandran, Filed Inc · **Date:** 2026-07-11
- Not covered in the notebook answer.

### [Evaling Video Slop](https://www.youtube.com/watch?v=b_PmGocP4rc)
- **Speaker:** Maor Bril, Character.ai · **Date:** 2026-07-24
- *Matched to this video by inference.*
- Video-generation evals catch hallucinated physics/limbs.
- **Keywords:** video evals

### [Don’t be data poor](https://www.youtube.com/watch?v=XAsb7MIAzm8)
- **Speaker:** Anuj Iravane, Anterior · **Date:** 2026-08-19
- Not covered in the notebook answer.

### [AI Evals for Cross-Functional Teams](https://www.youtube.com/watch?v=bMjlRrWjdT0)
- **Speaker:** Nachiket Paranjape & Swaroop Chitlur Haridas, DoorDash · **Date:** 2026-08-28
- Evals as cross-functional team sport at DoorDash.
- **Keywords:** cross-functional evals

### [Tell the Robot What You Want](https://www.youtube.com/watch?v=S6aSoQ6_u5A)
- **Speaker:** Sandhya Subramani, AWS · **Date:** 2026-08-29
- Robots plus Strands agents take natural-language goals.
- **Keywords:** robotics

### [Every step you take, every call you make: the reliable agent stack](https://www.youtube.com/watch?v=cI7zfqusmFU)
- **Speaker:** Giselle van Dongen, Restate · **Date:** 2026-09-14
- *Matched to this video by inference.*
- Durable execution for long-running agents.
- **Keywords:** durable

### [Robot Demos Are Easy. Reliability Is Hard](https://www.youtube.com/watch?v=Sjfz1TqxzEs)
- **Speaker:** Jason Ma, Dyna Robotics · **Date:** 2026-09-24
- *Matched to this video by inference.*
- Robot reliability beyond demos (merged with video 3).
- **Keywords:** robot reliability

### [Why 80% Reliability Isn't Good Enough](https://www.youtube.com/watch?v=Emo5FGGY-wM)
- **Speaker:** Felipe Blanes, Amazon AGI Lab · **Date:** 2026-10-09
- *Matched to this video by inference.*
- 80% reliability creates a trust cliff.
- **Keywords:** trust cliff

### [From Zero to Leaderboard: Agent Evaluation](https://www.youtube.com/watch?v=YIxzNZDDy1A)
- **Speaker:** Wolfram Ravenwolf, Weights & Biases · **Date:** 2026-10-11
- Wolfbench: leaderboards hide variance.
- **Keywords:** Wolfbench

## Shared themes and disagreements
- Shared: Averages hide variance.

## Glossary
| Term | Definition |
|---|---|
| Sleeper agent | Backdoored model hiding behavior |

## Background and context
- Anthropic's Sleeper Agents paper found adversarial training can teach models to better recognize backdoor triggers, hiding unsafe behavior ([arXiv](https://arxiv.org/abs/2401.05566)).

## References
- Videos: [HvZXAOZ3iv8](https://www.youtube.com/watch?v=HvZXAOZ3iv8) · [IQkVMvXQKLY](https://www.youtube.com/watch?v=IQkVMvXQKLY) · [RGiXcVxSD3s](https://www.youtube.com/watch?v=RGiXcVxSD3s) · [b_PmGocP4rc](https://www.youtube.com/watch?v=b_PmGocP4rc) · [XAsb7MIAzm8](https://www.youtube.com/watch?v=XAsb7MIAzm8) · [bMjlRrWjdT0](https://www.youtube.com/watch?v=bMjlRrWjdT0) · [S6aSoQ6_u5A](https://www.youtube.com/watch?v=S6aSoQ6_u5A) · [cI7zfqusmFU](https://www.youtube.com/watch?v=cI7zfqusmFU) · [Sjfz1TqxzEs](https://www.youtube.com/watch?v=Sjfz1TqxzEs) · [Emo5FGGY-wM](https://www.youtube.com/watch?v=Emo5FGGY-wM) · [YIxzNZDDy1A](https://www.youtube.com/watch?v=YIxzNZDDy1A)
- https://arxiv.org/abs/2401.05566
- Gemini notebook `16962427-a559-460f-a3f9-f064ab80c185`
- Index: [[README]]
