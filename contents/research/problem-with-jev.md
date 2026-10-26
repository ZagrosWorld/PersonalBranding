---
title: "Research: Trusting AI decisions, latest findings"
note: "[[notes/problem-with-jev]]"
date_researched: 2026-10-26
tags: [research, jev, observability, audit-trail]
---

# Trusting AI decisions: what newer research adds

Links checked 2026-10-26 with curl. HTTP 200: arxiv.org, genai.owasp.org, research.google, typesafe.ai.

| # | Finding | Source | Date | Takeaway |
|---|---|---|---|---|
| 1 | TypeSafe describes Jev as a System One model that returns typed decisions with calibrated probabilities instead of text, and claims 193.6x faster and 444.6x cheaper on its own workflow evals, which it says are on the higher end of real-world gains. | [TypeSafe, Introducing System One Models & Jev](https://typesafe.ai/blog/introducing-system-one-models-and-jev) | 2026 | Vendor claims on vendor evals. Benchmark on your own decisions before relying on them. |
| 2 | OWASP GenAI Security Project published a Top 10 for Agentic Applications for 2026, a risk list specific to autonomous, tool-using agents. | [OWASP GenAI Security Project](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/) | Dec 2025 | Use it as the checklist your security review will use. Confirm the item names on the page before quoting. |
| 3 | Google Research found independent multi-agent systems amplified errors up to 17.2x, versus 4.4x with an orchestrator. | [Google Research, Towards a science of scaling agent systems](https://research.google/blog/towards-a-science-of-scaling-agent-systems-when-and-why-agent-systems-work/) | Dec 2025 | Fast decisions chained without checkpoints spread errors; independent checks contain them. |
| 4 | OpenAI researchers argue that hallucinations persist partly because training and evaluation reward guessing over admitting uncertainty, since accuracy-only scoring gives no credit for abstaining. | [Kalai et al., Why Language Models Hallucinate (arXiv 2509.04664)](https://arxiv.org/abs/2509.04664) | Sep 4, 2025 | Calibration has to be rewarded explicitly; it does not come for free. |

The opening is a Magic 8-Ball bit. Speaker refers to 'my friend Martin' who made the What Is Jev video.

Back to [[notes/problem-with-jev]] · [[posts/problem-with-jev]]
