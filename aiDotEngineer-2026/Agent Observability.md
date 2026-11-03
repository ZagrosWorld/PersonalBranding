---
tags: [ai-engineer, agents, observability, aiDotEngineer-2026]
source: https://www.youtube.com/@aiDotEngineer/videos
batch: 44
parent: Agents in Production
videos: 11
notebook: f36c8866-3bcd-4aaf-a25d-ab4cef80d298
updated: 2026-11-03
---

# Agent Observability

## TL;DR
- Trace everything.
- Vendor-neutral telemetry.
- Test with chaos.

## Key ideas
1. **Evals.** Related: [[Eval Platforms & Agent o11y]].

```mermaid
flowchart LR
  N0[Microsoft] --> N1[deepset] --> N2[Boundary] --> N3[security]
```

## Per-video notes
> Speakers and dates come from YouTube metadata. Gemini covered 7 videos; others marked uncovered. (inferred) = inferred mapping.

### [Everything You Need To Know About Agent Observability](https://www.youtube.com/watch?v=-aM2EDTiaMs)
- **Speaker:** Danny Gollapalli & Zubin Koticha, Raindrop · **Date:** 2026-05-07
- Not covered in the notebook answer.

### [Malleable Evals: Why Are We Evaluating Adaptive Systems with Static Tests?](https://www.youtube.com/watch?v=4VhbYlfC7Gs)
- **Speaker:** Vincent Koc, OpenClaw · **Date:** 2026-05-12
- *Matched to this video by inference.*
- Agentic CI and chaos testing.
- **Keywords:** chaos

### [Building a Chess Coach](https://www.youtube.com/watch?v=FlzpEGHNVKQ)
- **Speaker:** Anant Dole and Asbjorn Steinskog, Take Take Take · **Date:** 2026-05-13
- Chess agents.
- **Keywords:** chess

### [Mind the Gap (In your Agent Observability)](https://www.youtube.com/watch?v=iOXM3zE-2dk)
- **Speaker:** Amy Boyd & Nitya Narasimhan, Microsoft · **Date:** 2026-05-14
- Microsoft agent observability.
- **Keywords:** Microsoft

### [What Breaks When You Build AI Under Sovereignty Constraints](https://www.youtube.com/watch?v=x2bH0RKPgdc)
- **Speaker:** Bilge Yücel, deepset GmbH · **Date:** 2026-05-19
- deepset tracing.
- **Keywords:** deepset

### [The Miranda Hypothesis: How Hamilton Poisoned Persona Evals](https://www.youtube.com/watch?v=IJXjTLPzvAU)
- **Speaker:** Jacob E. Thomas, Results Gen · **Date:** 2026-06-25
- Not covered in the notebook answer.

### [fighting slop with slop](https://www.youtube.com/watch?v=AMiyLItEtLA)
- **Speaker:** Vaibhav Gupta, Boundary · **Date:** 2026-07-30
- Boundary.
- **Keywords:** Boundary

### [Teaching AI to Find Real Vulnerabilities](https://www.youtube.com/watch?v=ZFxh7sqbUZo)
- **Speaker:** Prof. David Brumley, Bugcrowd · **Date:** 2026-08-01
- Brumley on security observability.
- **Keywords:** security

### [What It Actually Takes to Build a Software Factory](https://www.youtube.com/watch?v=vGCJ7diEtrw)
- **Speaker:** Tereza Tížková, Factory · **Date:** 2026-09-27
- Not covered in the notebook answer.

### [1,368 AI Failures and What They Teach About Evals](https://www.youtube.com/watch?v=mMw3arwQsL0)
- **Speaker:** Vishal Srivastava, New York Life & Tanmay Sah · **Date:** 2026-10-22
- Not covered in the notebook answer.

### [Why AI Writing Still Reads Like Slop](https://www.youtube.com/watch?v=_dTF3NpPzGo)
- **Speaker:** Louis-François Bouchard, Towards AI · **Date:** 2026-10-22
- Slop writing detection.
- **Keywords:** slop

## Shared themes and disagreements
- Shared: Trace everything.

## Glossary
| Term | Definition |
|---|---|
| OTel | Vendor-neutral telemetry |

## Background and context
- OpenTelemetry is a vendor-neutral observability framework ([opentelemetry.io](https://opentelemetry.io/)).

## References
- Videos: [-aM2EDTiaMs](https://www.youtube.com/watch?v=-aM2EDTiaMs) · [4VhbYlfC7Gs](https://www.youtube.com/watch?v=4VhbYlfC7Gs) · [FlzpEGHNVKQ](https://www.youtube.com/watch?v=FlzpEGHNVKQ) · [iOXM3zE-2dk](https://www.youtube.com/watch?v=iOXM3zE-2dk) · [x2bH0RKPgdc](https://www.youtube.com/watch?v=x2bH0RKPgdc) · [IJXjTLPzvAU](https://www.youtube.com/watch?v=IJXjTLPzvAU) · [AMiyLItEtLA](https://www.youtube.com/watch?v=AMiyLItEtLA) · [ZFxh7sqbUZo](https://www.youtube.com/watch?v=ZFxh7sqbUZo) · [vGCJ7diEtrw](https://www.youtube.com/watch?v=vGCJ7diEtrw) · [mMw3arwQsL0](https://www.youtube.com/watch?v=mMw3arwQsL0) · [_dTF3NpPzGo](https://www.youtube.com/watch?v=_dTF3NpPzGo)
- https://opentelemetry.io/
- Gemini notebook `f36c8866-3bcd-4aaf-a25d-ab4cef80d298`
- Index: [[README]]
