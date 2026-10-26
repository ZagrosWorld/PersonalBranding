---
title: "Research: Multi-agent verification, latest findings"
note: "[[notes/multi-agent-systems]]"
date_researched: 2026-10-26
tags: [research, multi-agent, verification, red-teaming]
---

# Multi-agent verification: what newer research adds

Links checked 2026-10-26 with curl. HTTP 200: research.google, www.anthropic.com.

| # | Finding | Source | Date | Takeaway |
|---|---|---|---|---|
| 1 | Anthropic reports its multi-agent Research system (Claude Opus 4 lead, Sonnet 4 subagents) beat single-agent Opus 4 by 90.2% on an internal research eval, but agents use about 4x the tokens of chat and multi-agent systems about 15x. | [Anthropic Engineering, How we built our multi-agent research system](https://www.anthropic.com/engineering/multi-agent-research-system) | Jun 13, 2025 | Multi-agent pays off only when the task is valuable enough to cover the token bill. |
| 2 | Google Research and MIT tested single-agent and multi-agent architectures across benchmarks. Centralized coordination improved a parallelizable finance task by 80.9%, every multi-agent variant degraded sequential planning by 39-70%, and independent agents amplified errors by up to 17.2x versus 4.4x with an orchestrator. | [Kim et al., Towards a Science of Scaling Agent Systems (Google Research blog + arXiv 2512.08296)](https://research.google/blog/towards-a-science-of-scaling-agent-systems-when-and-why-agent-systems-work/) | Dec 2025 | More agents is not automatically better. Match the architecture to the task shape. |

Transcript caption errors: 'four I principle' = four-eyes principle; 'lunar model' = lunar module; 'crayons accepted' is a mis-caption. The video's Apollo details are as told by the speaker; check before quoting specifics.

Back to [[notes/multi-agent-systems]] · [[posts/multi-agent-systems]]
