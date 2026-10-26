---
title: "Research: Pocock skills workflow, latest findings"
note: "[[notes/mattpocock-skills-workflow]]"
date_researched: 2026-10-26
tags: [research, agent-skills, ai-coding-workflow, specs-and-tickets]
---

# Pocock skills workflow: what newer research adds

Links checked 2026-10-26 with curl. HTTP 200: agentskills.io, metr.org, research.trychroma.com, vercel.com.

| # | Finding | Source | Date | Takeaway |
|---|---|---|---|---|
| 1 | Vercel released the skills CLI (npx skills add) and the skills.sh directory and leaderboard, with installs across agents including claude-code, codex, cursor, gemini-cli and github-copilot. | [Vercel changelog](https://vercel.com/changelog/introducing-skills-the-open-agent-skills-ecosystem) | Jan 20, 2026 | The installer the video uses; skills are portable across harnesses. |
| 2 | The Agent Skills specification defines a skill as a folder with a SKILL.md file (name and description frontmatter plus instructions), loaded with progressive disclosure. | [agentskills.io](https://agentskills.io/specification) | 2025-26 | Why 38 installed skills can cost little context until one is invoked. |
| 3 | Chroma tested 18 LLMs and found performance consistently degrades as input length grows, even on simple tasks; on LongMemEval, focused prompts of about 300 tokens beat full prompts of about 113k tokens across all models. | [Chroma, Context Rot](https://research.trychroma.com/context-rot) | Jul 14, 2025 | Independent support for Matt's 'smart zone': keep each session small and focused. |
| 4 | In METR's randomized controlled trial, 16 experienced open-source developers took 19% longer to finish tasks when allowed to use early-2025 AI tools, though they expected to be 24% faster. | [METR](https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/) | Jul 10, 2025 | Tools alone do not make a codebase fast to work in; the codebase and the feedback loops matter. |

Matt says the repo has 162,000 stars and 7.5M downloads, and that the skills use about 660 tokens of context; these are his claims and are not verified here. The 140k 'smart zone' is his rule of thumb, not a measured threshold; Chroma's study supports the general effect only.

Back to [[notes/mattpocock-skills-workflow]] · [[posts/mattpocock-skills-workflow]]
