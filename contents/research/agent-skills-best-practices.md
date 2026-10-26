---
title: "Research: Agent skills best practices, latest findings"
note: "[[notes/agent-skills-best-practices]]"
date_researched: 2026-10-26
tags: [research, agent-skills, skill-md, progressive-disclosure]
---

# Agent skills best practices: what newer research adds

Links checked 2026-10-26 with curl. HTTP 200: agentskills.io, snyk.io.

| # | Finding | Source | Date | Takeaway |
|---|---|---|---|---|
| 1 | The Agent Skills spec limits name to 64 characters and description to 1,024 characters, says the description should cover what the skill does and when to use it, and recommends ~100 tokens of metadata at startup, under 5,000 tokens for the body, and SKILL.md under 500 lines. | [Agent Skills specification](https://agentskills.io/specification) | accessed Oct 26, 2026 | The video's numbers match the spec. |
| 2 | Snyk's ToxicSkills audit scanned 3,984 agent skills from ClawHub and skills.sh: 1,467 (36.82%) had at least one security flaw, 534 (13.4%) had critical issues, and 76 malicious payloads were confirmed (credential theft, backdoors, data exfiltration). | [Snyk, ToxicSkills](https://snyk.io/blog/toxicskills-malicious-ai-agent-skills-clawhub/) | Feb 2026 | This is almost certainly the audit the video cites. Treat skills as dependencies. |
| 3 | Anthropic published Agent Skills as an open, portable standard with a specification and reference SDK. | [Agent Skills overview](https://agentskills.io/home) | Dec 18, 2025 | Same skill folder works across agents that adopt the standard. |

The video does not name the audit; matching it to Snyk ToxicSkills is my inference from the numbers (almost 4,000 skills, over 35%, 13%).

Back to [[notes/agent-skills-best-practices]] · [[posts/agent-skills-best-practices]]
