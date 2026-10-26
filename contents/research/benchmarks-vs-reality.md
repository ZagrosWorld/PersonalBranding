---
title: "Research: benchmarks vs reality, latest findings"
note: "[[notes/benchmarks-vs-reality]]"
date_researched: 2026-10-26
tags: [research, evals, benchmarks]
---

# Benchmarks vs reality: what newer research adds

Links checked 2026-10-26. arXiv and METR returned HTTP 200. openai.com returned 403 to my script (bot blocking), but the page content came through web search; open it in a browser before citing.

| # | Finding | Source | Date | Takeaway |
|---|---|---|---|---|
| 1 | OpenAI stopped reporting SWE-bench Verified. In an audit of 138 problems o3 didn't consistently solve, "59.4% of the 138 problems contained material issues in test design and/or problem description", and all frontier models tested could reproduce gold patches or problem specifics, i.e. had seen some tasks in training. Recommends SWE-bench Pro. | [OpenAI, *Why SWE-bench Verified no longer measures frontier coding capabilities*](https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/) | Feb 23, 2026 (per Samaritan Research's review) | Even the coding benchmark the video names has been retired by its own co-creator. |
| 2 | Chatbot Arena rankings are distorted by undisclosed private testing (27 private Meta variants before Llama 4) and unequal data access: Google and OpenAI received an estimated 19.2% and 20.4% of all arena data vs 29.7% for 83 open-weight models combined. | [Singh et al., *The Leaderboard Illusion*, arXiv 2504.20879](https://arxiv.org/abs/2504.20879) | Apr 29, 2025 (v2 May 12) | Leaderboards can be gamed. Rank is a hint, not proof. |
| 3 | Randomized trial: 16 experienced open-source developers on 246 real tasks took 19% longer with early-2025 AI tools, while believing they were faster (expected 24% faster; afterwards still estimated 20% faster). | [METR, *Measuring the Impact of Early-2025 AI on Experienced Open-Source Developer Productivity*](https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/) | Jul 10, 2025 | Strong benchmark scores and "it feels faster" didn't match measured outcomes. |
| 4 | METR later said it is changing its study design, and the 2025 result reflects early-2025 tools and setup. | [METR, *We are Changing our Developer Productivity Experiment Design*](https://metr.org/blog/2026-02-24-uplift-update/) | Feb 24, 2026 | When citing #3, say "early-2025 tools". Don't overstate it. |

Back to [[notes/benchmarks-vs-reality]] · [[posts/benchmarks-vs-reality]]
