---
title: "Research: Deslop a codebase, latest findings"
note: "[[notes/deslop-a-codebase]]"
date_researched: 2026-10-26
tags: [research, software-entropy, deep-modules, refactoring]
---

# Deslop a codebase: what newer research adds

Links checked 2026-10-26 with curl. HTTP 200: dora.dev, metr.org, www.gitclear.com.

| # | Finding | Source | Date | Takeaway |
|---|---|---|---|---|
| 1 | GitClear's analysis of 211 million changed lines (2020-2024) found refactoring-related 'moved' lines fell from 25% of changed lines in 2021 to under 10% in 2024, while copy/pasted lines rose from 8.3% to 12.3%. | [GitClear, AI Copilot Code Quality 2025](https://www.gitclear.com/ai_assistant_code_quality_2025_research) | 2025 | Measured evidence of the entropy Matt describes: more cloning, less reuse. |
| 2 | The 2025 DORA State of AI-assisted Software Development report describes AI's primary role as an amplifier of an organization's existing strengths and weaknesses. | [DORA / Google Cloud](https://dora.dev/research/2025/dora-report/) | 2025 | A messy codebase gets messier faster; a well-structured one gets more out of AI. |
| 3 | In METR's randomized controlled trial, 16 experienced open-source developers took 19% longer to finish tasks when allowed to use early-2025 AI tools, though they expected to be 24% faster. | [METR](https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/) | Jul 10, 2025 | Tools alone do not make a codebase fast to work in; the codebase and the feedback loops matter. |

Matt says his skills repo has 41.5K stars in this video; that is his claim and not verified here. He also promotes his newsletter and Sandcastle.

Back to [[notes/deslop-a-codebase]] · [[posts/deslop-a-codebase]]
