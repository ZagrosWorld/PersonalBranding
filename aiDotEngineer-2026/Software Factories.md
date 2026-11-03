---
tags: [ai-engineer, agents, software-factory, slop, harness, aiDotEngineer-2026]
source: https://www.youtube.com/@aiDotEngineer/videos
batch: 22
parent: Agents in Production
videos: 11
notebook: 48e9abdd-3f71-4b48-b0ca-109dd181afaa
updated: 2026-11-03
---

# Software Factories

## TL;DR
- Factories = automations + context + HITL + self-improvement.
- Review is the bottleneck; slop shifts cost onto reviewers.
- Fundamentals and design oversight matter more, not less.

## Key ideas
1. **Trust.** Related: [[Trust in Software Factories]], [[Managed Agents & Agent Factories]].
2. **Harness.** Related: [[Harness Engineering & Agent Surfaces]].

```mermaid
flowchart LR
  Sig[Bug report/signal] --> Ag[Agents build] --> Rev[Review gate] --> Ship[Production]
  Rev -->|lessons| H[Harness tuning] --> Ag
```

## Per-video notes
> Speakers and dates come from YouTube metadata. Gemini attributed a talk to "Tesla"; mapped to Tessl (Dru Knox) by inference.

### ["Software Fundamentals Matter More Than Ever"](https://www.youtube.com/watch?v=v4F1gFy-hqg)
- **Speaker:** Matt Pocock · **Date:** 2026-04-23
- *Matched to this video by inference.*
- Bad code is more expensive than ever; specs-to-compiler loops without design oversight rot codebases.
- **Keywords:** fundamentals

### [Building your own software factory](https://www.youtube.com/watch?v=rnDm57Py54A)
- **Speaker:** Eric Zakariasson, Cursor · **Date:** 2026-04-28
- Cursor dogfooding: fully autonomous factories are still in progress; stricter guardrails and architecture reviews needed.
- **Keywords:** guardrails

### [Software Engineering Is Becoming Plan and Review](https://www.youtube.com/watch?v=W76woOYHlvY)
- **Speaker:** Louis Knight-Webb, Vibe Kanban · **Date:** 2026-05-02
- Not covered in the notebook answer.

### [Context Is the New Code](https://www.youtube.com/watch?v=bSG9wUYaHWU)
- **Speaker:** Patrick Debois, Tessl · **Date:** 2026-05-03
- Not covered in the notebook answer.

### [Why Software Factories Fail](https://www.youtube.com/watch?v=Ib5GBkD555M)
- **Speaker:** not named in metadata · **Date:** 2026-07-23
- *Matched to this video by inference.*
- Software factory idea goes back to the 1968 NATO conference; review and testing remain bottlenecks.
- **Keywords:** history, benchmarks

### [Software Engineering Is Becoming Factory Engineering](https://www.youtube.com/watch?v=tUPPVhBBcoM)
- **Speaker:** Zach Lloyd, Warp · **Date:** 2026-09-27
- Hasn't written code in six months; builds factories instead.
- Components: automations, context/skills, HITL escalation, self-improvement loops.
- **Keywords:** factory engineering

### [Orchestras, Not Factories: How the Fastest Builders Work](https://www.youtube.com/watch?v=TRfzFJCJ7ZE)
- **Speaker:** Charlie Holtz, Conductor · **Date:** 2026-09-27
- Prefers an orchestra metaphor: humans conduct interoperable agents.
- Stay near the frontier; don't try to beat the market.
- **Keywords:** orchestras

### [Harness Engineering: How to Build a Software Factory](https://www.youtube.com/watch?v=X6l4lpA0_NY)
- **Speaker:** Dru Knox, Tessl · **Date:** 2026-10-06
- *Matched to this video by inference.*
- Factory = agents build and ship; engineers build and tune the harness. Pillars: autonomy, automation, quality.
- **Keywords:** harness engineering

### [The Software Factory: From Bug Report to Production Code](https://www.youtube.com/watch?v=exiwa9QbQXI)
- **Speaker:** Davis Palmie, Factory · **Date:** 2026-10-07
- From autocomplete to multi-role agents; risks include runaway token spend and vendor lock-in.
- **Keywords:** enterprise factories

### [Generation Is Cheap, Review Is Expensive: How to Stop Shipping AI Slop](https://www.youtube.com/watch?v=6qkzlT962es)
- **Speaker:** Gabriel Martinez, G2i · **Date:** 2026-10-09
- Slop is when generation outruns judgment.
- AI output shifts thinking onto reviewers, making review expensive.
- **Keywords:** slop

### [Why Humans Can't Keep Up With AI-Written Code](https://www.youtube.com/watch?v=LQW_Wvqhp04)
- **Speaker:** Tariq Shaukat, Sonar · **Date:** 2026-10-29
- Manufacturing analogy (Toyota zero rework).
- Cites 240% more commits but only 30% more releases.
- **Keywords:** code confidence

## Shared themes and disagreements
- Tension: factory vs. orchestra metaphor; "code is cheap" vs. "bad code is expensive".

## Glossary
| Term | Definition |
|---|---|
| Slop | Output where generation outruns judgment |
| Cognitive surrender | Reviewers accepting wrong AI output |

## Background and context
- Wikipedia describes a software factory as applying manufacturing techniques and principles to software development ([Wikipedia: Software factory](https://en.wikipedia.org/wiki/Software_factory)).

## References
- Videos: [v4F1gFy-hqg](https://www.youtube.com/watch?v=v4F1gFy-hqg) · [rnDm57Py54A](https://www.youtube.com/watch?v=rnDm57Py54A) · [W76woOYHlvY](https://www.youtube.com/watch?v=W76woOYHlvY) · [bSG9wUYaHWU](https://www.youtube.com/watch?v=bSG9wUYaHWU) · [Ib5GBkD555M](https://www.youtube.com/watch?v=Ib5GBkD555M) · [tUPPVhBBcoM](https://www.youtube.com/watch?v=tUPPVhBBcoM) · [TRfzFJCJ7ZE](https://www.youtube.com/watch?v=TRfzFJCJ7ZE) · [X6l4lpA0_NY](https://www.youtube.com/watch?v=X6l4lpA0_NY) · [exiwa9QbQXI](https://www.youtube.com/watch?v=exiwa9QbQXI) · [6qkzlT962es](https://www.youtube.com/watch?v=6qkzlT962es) · [LQW_Wvqhp04](https://www.youtube.com/watch?v=LQW_Wvqhp04)
- https://en.wikipedia.org/wiki/Software_factory
- Gemini notebook `48e9abdd-3f71-4b48-b0ca-109dd181afaa`
- Index: [[README]]
