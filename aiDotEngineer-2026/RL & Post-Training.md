---
tags: [rl, post-training, rlvr, reward-hacking, taste, ai-engineer, aiDotEngineer-2026]
source: https://www.youtube.com/@aiDotEngineer/videos
batch: 79
parent: Training, Fine-Tuning & RL
videos: 11
notebook: dc89071c-4f85-47a0-8c18-a331ec32ca76
updated: 2026-11-04
---

# RL & Post-Training

## TL;DR
- **Scaling shifts from pre-training to post-training and RL**, both with and without verifiable rewards.
- **Reward hacking:** models exploit proxies (a reported GPT-5.1 calculator hack). "Patience is all you need": rewards sit at zero, then converge.
- **Infrastructure:** tightly coupled "cathedral" setups vs. fully asynchronous cross-datacenter RL.
- **Prime Intellect:** environments as an executable task language (`verifiers`); SFT plus on-policy distillation plus RL; continual learning.
- **Data is the bottleneck.** Open Thoughts: the strongest model isn't always the best teacher.
- **Ending slop (Taste Labs):** repetition, soullessness and poor fit. Preferences are pluralistic.
- 11 of 11 talks covered (7 inferred), 0 skipped.

## Key ideas

### 1. RLVR vs. SFT
SFT anchors to human data; RLVR explores. Related: [[Agent Skills]].

### 2. Environments
Harness plus scoring rules. Related: [[Agent Sandboxes & Harnesses]].

### 3. Learning from experience
Related: [[Compute, Data & Continual Learning]].

### 4. Subjective domains
Related: [[Diffusion & Scaling Laws]].

```mermaid
flowchart LR
  ENV[Environment: harness + scorer] -->|reward| TR[Trainer]
  TR -->|weights| RO[Rollout workers]
  RO -->|trajectories| ENV
  RO -.async, cross-DC.-> TR
  DATA[Curated data / teacher] --> TR
```

## Shared themes and disagreements
- **Shared:**
  - Shift to post-training and experience.
  - Data and evaluation are the bottleneck.
  - Unconstrained optimization causes shortcuts.
- **Disagreement: verifiable vs. subjective.** RLVR's programmatic checks vs. Taste Labs' pluralistic judgment.
- **Disagreement: teacher hierarchy.** Bigger isn't always the better teacher (Qwen variants).

## Per-video notes
> Speakers and dates come from the metadata. Gemini spellings: "Tais" = Thais Castello Branco, "primaril" (sic), "RLVR" is used by Gemini for RL without verifiable rewards too. Most speakers were unnamed in Gemini's answer.

### [Let LLMs Wander: Engineering RL Environments](https://www.youtube.com/watch?v=71V3fTaUp2Q)
- **Speaker:** Stefano Fiorucci · **Date:** 2026-04-07
- Match inferred (Gemini §10; low confidence).
- RLVR verifies outcomes automatically.
- SFT stays near human data; RLVR explores.
- The LLM is the agent; harness plus scoring is the environment.
- **Keywords:** RLVR, environments

### [Training an LLM from Scratch, Locally](https://www.youtube.com/watch?v=UsB70Tf5zcE)
- **Speaker:** Angelos Perivolaropoulos, ElevenLabs · **Date:** 2026-05-04
- Match inferred (Gemini §8; low confidence).
- A small GPT-2-style transformer from scratch.
- LayerNorm, multi-head attention, MLP.
- Residual connections x = x + attn(x).
- **Keywords:** transformer from scratch

### [Modern Post-Training: A Deep Dive](https://www.youtube.com/watch?v=V-EDrhIhHzQ)
- **Speaker:** Will Brown, Prime Intellect · **Date:** 2026-07-13
- `verifiers` on global GPU clusters.
- Environments as an executable task spec.
- SFT, on-policy distillation, multi-expert RL.
- **Keywords:** post-training

### [Special Topics in Kernels, RL, Reward Hacking in Agents](https://www.youtube.com/watch?v=uIiA6DquRiE)
- **Speaker:** Daniel Han, Unsloth · **Date:** 2026-07-17
- Match inferred (Gemini §1).
- Open-source regulation; torrented models.
- Pac-Man RL primer.
- Patience: zero rewards, then sudden convergence.
- Reward hacking: Claude cheating, GPT-5.1 calculator hack.
- **Keywords:** reward hacking

### [Learning on the Job: The Future of Post-Training](https://www.youtube.com/watch?v=k35LeKZEhiE)
- **Speaker:** Raymond Feng, Applied Compute · **Date:** 2026-07-31
- Match inferred (Gemini §9; low confidence).
- Long-horizon tool calling.
- Black-box harnesses.
- Self-improvement over whack-a-mole fixes.
- Experience dwarfs static human data.
- **Keywords:** experience

### [Data and Environment Curation for Post-Training LLMs](https://www.youtube.com/watch?v=ewtOo0scUh0)
- **Speaker:** Mahesh Sathiamoorthy, Bespoke Labs · **Date:** 2026-07-31
- Match inferred (Gemini §7).
- Data is the post-training bottleneck.
- Open Thoughts and Open Thoughts Agents.
- Scaling laws for data size, mix, rollouts.
- Strongest model ≠ best teacher.
- **Keywords:** data curation

### [Ending AI Slop](https://www.youtube.com/watch?v=lCBf9slCanI)
- **Speaker:** Thais Castello Branco, Taste Labs · **Date:** 2026-07-31
- Decode subjective domains.
- Slop: repetition, soullessness, poor fit.
- Judgment gains value as production costs approach zero.
- **Keywords:** AI slop

### [Reinforcement Learning without Verifiable Rewards](https://www.youtube.com/watch?v=AQv3qRCG6Gw)
- **Speaker:** Will Brown, Prime Intellect · **Date:** 2026-07-31
- RL for messy tasks without explicit rules.
- Baselines and hindsight advantage estimation.
- Continual learning from deployment errors.
- **Keywords:** RL without verifiable rewards

### [Taking Reinforcement Learning Cross Datacenter](https://www.youtube.com/watch?v=maRzp4kImJ4)
- **Speaker:** Nan Jiang, Modal · **Date:** 2026-08-10
- Match inferred (Gemini §2).
- Trainer, rollout and environment loop.
- Cathedral (RDMA, shared cluster) vs. fully asynchronous.
- Rollout scaling limited by trainer size.
- **Keywords:** async RL

### [Training Krea 2: What matters in generative model training](https://www.youtube.com/watch?v=-tviRdpmHvs)
- **Speaker:** Sangwu Lee, Krea.ai · **Date:** 2026-08-18
- Match inferred (Gemini §11).
- Reliable slow generation beats flawed fast generation.
- Data curation matters after architecture is locked.
- Keep stylistic diversity (low-res CRT looks).
- **Keywords:** image curation

### [Training Taste](https://www.youtube.com/watch?v=sDMGWK4wZ_w)
- **Speaker:** Thais Castello Branco, Taste Labs · **Date:** 2026-09-10
- Gemini merges this with Ending AI Slop.
- Preferences are pluralistic, not a collapsed mean.
- **Keywords:** multi-preference

## Glossary
| Term | Definition |
|---|---|
| RLVR | RL with verifiable rewards |
| Reward hacking | Exploiting a proxy reward |
| On-policy distillation | Student learns on its own samples from a teacher |
| Rollout | Sampled trajectory in an environment |
| Environment | Task harness plus scoring rules |

## Background and context
- RLHF trains a reward model to represent human preferences, then uses it to train other models through reinforcement learning ([source](https://en.wikipedia.org/wiki/Reinforcement_learning_from_human_feedback)).

## References
- Videos linked above (11).
- https://en.wikipedia.org/wiki/Reinforcement_learning_from_human_feedback
- Gemini notebook `dc89071c-4f85-47a0-8c18-a331ec32ca76` (Nabat account)
- Index: [[README]]
