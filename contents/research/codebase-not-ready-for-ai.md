---
title: "Research: Codebase not ready for AI, latest findings"
note: "[[notes/codebase-not-ready-for-ai]]"
date_researched: 2026-10-26
tags: [research, deep-modules, codebase-architecture, ai-coding]
---

# Codebase not ready for AI: what newer research adds

Links checked 2026-10-26 with curl. HTTP 200: dora.dev, metr.org, www.gitclear.com. Not 200 to my script: doi.org (202); content confirmed via web search, open in a browser before citing.

| # | Finding | Source | Date | Takeaway |
|---|---|---|---|---|
| 1 | GitClear's analysis of 211 million changed lines (2020-2024) found refactoring-related 'moved' lines fell from 25% of changed lines in 2021 to under 10% in 2024, while copy/pasted lines rose from 8.3% to 12.3%. | [GitClear, AI Copilot Code Quality 2025](https://www.gitclear.com/ai_assistant_code_quality_2025_research) | 2025 | Measured evidence of the entropy Matt describes: more cloning, less reuse. |
| 2 | In METR's randomized controlled trial, 16 experienced open-source developers took 19% longer to finish tasks when allowed to use early-2025 AI tools, though they expected to be 24% faster. | [METR](https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/) | Jul 10, 2025 | Tools alone do not make a codebase fast to work in; the codebase and the feedback loops matter. |
| 3 | The 2025 DORA State of AI-assisted Software Development report describes AI's primary role as an amplifier of an organization's existing strengths and weaknesses. | [DORA / Google Cloud](https://dora.dev/research/2025/dora-report/) | 2025 | A messy codebase gets messier faster; a well-structured one gets more out of AI. |
| 4 | A field study of 78 developers across 7 projects (3,148 hours) found about 58% of developer time goes to program comprehension. | [Xia et al., IEEE Transactions on Software Engineering](https://doi.org/10.1109/tse.2017.2734091) | 2018 (background) | Older background study: navigability was already the main cost for humans; agents re-read the code every session. |

Matt plugs his AI Hero newsletter and Effect. The Xia et al. study is older background, not a 2025-26 finding.

Back to [[notes/codebase-not-ready-for-ai]] · [[posts/codebase-not-ready-for-ai]]
