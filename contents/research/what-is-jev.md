---
title: "Research: Jev: System One decisions, latest findings"
note: "[[notes/what-is-jev]]"
date_researched: 2026-10-26
tags: [research, jev, system-one, calibration]
---

# Jev: System One decisions: what newer research adds

Links checked 2026-10-26 with curl. HTTP 200: arxiv.org, osf.io, typesafe.ai.

| # | Finding | Source | Date | Takeaway |
|---|---|---|---|---|
| 1 | TypeSafe describes Jev as a System One model that returns typed decisions with calibrated probabilities instead of text, and claims 193.6x faster and 444.6x cheaper on its own workflow evals, which it says are on the higher end of real-world gains. | [TypeSafe, Introducing System One Models & Jev](https://typesafe.ai/blog/introducing-system-one-models-and-jev) | 2026 | Vendor claims on vendor evals. Benchmark on your own decisions before relying on them. |
| 2 | OpenAI researchers argue that hallucinations persist partly because training and evaluation reward guessing over admitting uncertainty, since accuracy-only scoring gives no credit for abstaining. | [Kalai et al., Why Language Models Hallucinate (arXiv 2509.04664)](https://arxiv.org/abs/2509.04664) | Sep 4, 2025 | Calibration has to be rewarded explicitly; it does not come for free. |
| 3 | In a field experiment with 1,372 participants across 9,593 trials, people accepted wrong AI answers 79.8% of the time, versus 92.7% for correct ones. | [Shaw & Nave, cognitive surrender (OSF preprint mirror)](https://osf.io/preprints/psyarxiv/yk25n_v1) | 2026 | Calibrated scores only help if the workflow routes uncertain cases to someone who will actually check them. |

TypeSafe has published little about Jev's architecture (the video says so too). RLCD details come from the vendor.

Back to [[notes/what-is-jev]] · [[posts/what-is-jev]]
