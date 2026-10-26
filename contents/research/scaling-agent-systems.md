---
title: "Research: Scaling agent systems, latest findings"
note: "[[notes/scaling-agent-systems]]"
date_researched: 2026-10-26
tags: [research, scaling, multi-agent, cost-per-decision]
---

# Scaling agent systems: what newer research adds

Links checked 2026-10-26 with curl. HTTP 200: metr.org, research.google, www.anthropic.com.

| # | Finding | Source | Date | Takeaway |
|---|---|---|---|---|
| 1 | Google Research and MIT tested single-agent and multi-agent architectures across benchmarks. Centralized coordination improved a parallelizable finance task by 80.9%, every multi-agent variant degraded sequential planning by 39-70%, and independent agents amplified errors by up to 17.2x versus 4.4x with an orchestrator. | [Kim et al., Towards a Science of Scaling Agent Systems (Google Research blog + arXiv 2512.08296)](https://research.google/blog/towards-a-science-of-scaling-agent-systems-when-and-why-agent-systems-work/) | Dec 2025 | More agents is not automatically better. Match the architecture to the task shape. |
| 2 | Anthropic reports its multi-agent Research system (Claude Opus 4 lead, Sonnet 4 subagents) beat single-agent Opus 4 by 90.2% on an internal research eval, but agents use about 4x the tokens of chat and multi-agent systems about 15x. | [Anthropic Engineering, How we built our multi-agent research system](https://www.anthropic.com/engineering/multi-agent-research-system) | Jun 13, 2025 | Multi-agent pays off only when the task is valuable enough to cover the token bill. |
| 3 | The length of tasks frontier agents complete with 50% reliability has doubled roughly every 7 months. | [METR, Measuring AI Ability to Complete Long Tasks](https://metr.org/blog/2025-03-19-measuring-ai-ability-to-complete-long-tasks/) | Mar 19, 2025 | Longer autonomous runs mean more decisions under uncertainty, so checkpoints matter more. |

The Google finding that sequential tasks degrade under multi-agent setups supports the video's 'embed when tightly coupled' rule.

Back to [[notes/scaling-agent-systems]] · [[posts/scaling-agent-systems]]
