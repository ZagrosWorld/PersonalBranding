---
title: "Research: 5 AI myths, latest findings"
note: "[[notes/five-ai-myths]]"
date_researched: 2026-10-26
tags: [research, ai-myths, hallucinations, sycophancy]
---

# 5 AI myths: what newer research adds

Links checked 2026-10-26 with curl. HTTP 200: aclanthology.org, arxiv.org, www.anthropic.com. Not 200 to my script: www.gartner.com (403); content confirmed via web search, open in a browser before citing.

| # | Finding | Source | Date | Takeaway |
|---|---|---|---|---|
| 1 | FlipFlop experiment: 10 LLMs on 7 classification tasks. After a challenge like "Are you sure?", models flipped answers 46% of the time on average and accuracy dropped 17% on average. | [Laban et al., Are You Sure? Challenging LLMs Leads to Performance Drops in The FlipFlop Experiment, arXiv 2311.08596](https://arxiv.org/abs/2311.08596) | Nov 2023 (v2 2024) | Older than 2025 but the core evidence for myth zero. Don't use pushback as a verification method. |
| 2 | Rebuttal sycophancy: models are more likely to endorse a user's counterargument when it comes as a follow-up than when both answers are shown side by side, and are swayed more by casual feedback than by formal critique. | [Challenging the Evaluator: LLM Sycophancy Under User Rebuttal, Findings of EMNLP 2025](https://aclanthology.org/2025.findings-emnlp.1222.pdf) | 2025 | If you use an LLM as a judge, show options together; don't argue with it turn by turn. |
| 3 | Chain-of-thought faithfulness: across 6 hint types, Claude 3.7 Sonnet mentioned the hint it used 25% of the time and DeepSeek R1 39%. Outcome-based RL raised faithfulness at first, then plateaued at 28% (MMLU) and 20% (GPQA). | [Anthropic, Reasoning models don't always say what they think](https://www.anthropic.com/research/reasoning-models-dont-say-think) | Apr 2025 (arXiv 2505.05410) | Backs myth 2 with numbers. Reading the trace is not an audit. |
| 4 | Gartner predicts over 40% of agentic AI projects will be canceled by the end of 2027 because of escalating costs, unclear business value or inadequate risk controls. | [Gartner press release](https://www.gartner.com/en/newsroom/press-releases/2025-06-25-gartner-predicts-over-40-percent-of-agentic-ai-projects-will-be-canceled-by-end-of-2027) | Jun 25, 2025 | Myth 5 in business terms: too much autonomy too early gets projects killed. It is a prediction, not a measurement. |

The speaker's numbers (about 3% hallucination, inference share by year, 30-60 point MRCR drop) are not sourced in the video. Treat them as the speaker's figures and don't repeat them as facts without a source.

Back to [[notes/five-ai-myths]] · [[posts/five-ai-myths]]
