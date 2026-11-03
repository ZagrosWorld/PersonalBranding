---
tags: [ai-engineer, agents, keynotes, monzo, stripe, aiDotEngineer-2026]
source: https://www.youtube.com/@aiDotEngineer/videos
batch: 23
parent: Agents in Production
videos: 6
notebook: 7225babf-8f11-499d-a9b0-6820da43e915
updated: 2026-11-03
---

# AIE Code Summit Keynotes

## TL;DR
- Agents succeed on strong platforms.
- AI companies go global and hybrid-priced early.
- One-shot SaaS clones lack polish.

## Key ideas
1. **Platform.** Related: [[Coding Workflows & Production Access]].
2. **Pricing.** Related: [[Agent Payments & Commerce]].

```mermaid
flowchart LR
  P[Platform: CI, staging, monitoring] --> A[In-house agent] --> PR[Merged PRs]
```

## Per-video notes
> Speakers and dates come from YouTube metadata. Gemini garbled names ("Borvick", "Nil Farajj Par"); metadata used.

### [Welcome to AIE CODE](https://www.youtube.com/watch?v=mdEh4lBO_R0)
- **Speaker:** Jed Borovik, Google DeepMind · **Date:** 2026-01-05
- Frames applied AI coding as the most important problem, citing Hamming's "You and Your Research".
- **Keywords:** opening

### [Please… Enough with the Sloppy, One-Shot SaaS Replacements](https://www.youtube.com/watch?v=oixzVKMAXG0)
- **Speaker:** Mahmoud Abdelwahab, Railway · **Date:** 2026-10-12
- One-shot apps work but aren't polished; agents miss table-stakes UX unless steered.
- Solid abstractions matter more than stack choice.
- **Keywords:** polish

### [Building AIE: Open Q&A and Feedback Session with swyx](https://www.youtube.com/watch?v=snTZtttfL70)
- **Speaker:** not named in metadata · **Date:** 2026-10-12
- Open feedback on pacing, global events and tracks; focus stays on practical tooling.
- **Keywords:** community

### [Inside the AI Economy: What Stripe's Data Reveals](https://www.youtube.com/watch?v=T3wRyXg_yVg)
- **Speaker:** Nilofer Rajpurkar, Stripe · **Date:** 2026-10-12
- Stripe data: AI companies sell globally from year one.
- Hybrid pricing: subscription plus usage credits.
- **Keywords:** AI economy

### [A Bank Built Its Own Coding Agent. It Took Off](https://www.youtube.com/watch?v=adfw3xJBx1o)
- **Speaker:** Felippe Felisola Caso & Francesco Galletta, Monzo · **Date:** 2026-10-20
- Monzo's in-house agent authors >10% of merged PRs and ~1,800 tasks/day.
- Success from many small platform multipliers.
- **Keywords:** in-house agent

### [One Day, $1,000 in Tokens: An AI War Room for Legacy Code](https://www.youtube.com/watch?v=DouK81O8R3o)
- **Speaker:** Ford Prior, GEICO · **Date:** 2026-10-21
- GEICO "AI war room": humans, driver, enterprise MCPs and agent fleets on legacy claims code.
- **Keywords:** legacy modernization

## Shared themes and disagreements
- Shared: platform maturity enables autonomy.
- Tension: build vs. buy SaaS.

## Glossary
| Term | Definition |
|---|---|
| War room | Humans plus agent fleets working live together |

## Background and context
- MCP is described as an open-source standard for connecting AI applications to external systems ([MCP intro](https://modelcontextprotocol.io/docs/getting-started/intro)).

## References
- Videos: [mdEh4lBO_R0](https://www.youtube.com/watch?v=mdEh4lBO_R0) · [oixzVKMAXG0](https://www.youtube.com/watch?v=oixzVKMAXG0) · [snTZtttfL70](https://www.youtube.com/watch?v=snTZtttfL70) · [T3wRyXg_yVg](https://www.youtube.com/watch?v=T3wRyXg_yVg) · [adfw3xJBx1o](https://www.youtube.com/watch?v=adfw3xJBx1o) · [DouK81O8R3o](https://www.youtube.com/watch?v=DouK81O8R3o)
- https://modelcontextprotocol.io/docs/getting-started/intro
- Gemini notebook `7225babf-8f11-499d-a9b0-6820da43e915`
- Index: [[README]]
