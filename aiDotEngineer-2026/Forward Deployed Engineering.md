---
tags: [ai-engineer, forward-deployed-engineering, fde, enterprise-ai, software-factory, aiDotEngineer-2026]
source: https://www.youtube.com/@aiDotEngineer/videos
batch: 65
parent: Inference, Infra & Hardware
videos: 12
notebook: a8b51ef1-39f3-4133-a171-e5cb9d75f2c6
updated: 2026-11-04
---

# Forward Deployed Engineering

## TL;DR
- **FDE started at Palantir around 2008** and is now the growth engine for AI companies such as Sierra, Cognition, Decagon, Factory, Ramp and Anthropic.
- **Code is about 20% of the problem.** The bottlenecks are ground truth, legacy systems of record (SAP, NetSuite, Dynamics, Salesforce), testing, deployment and accountability for outcomes.
- **"Residents get the truth":** you can't survey your way to customer problems. FDEs must be physically present.
- **FDEs are the feedback loop:** recurring customer asks become product features. At Decagon, FDE *is* product engineering.
- **When software is as cheap to make as to run,** distribution and development merge into per-user divergent software (Sky Valley).
- 10 of 12 talks covered (2 inferred), 2 skipped.

## Key ideas

### 1. Outcome ownership
FDEs are accountable for customer ROI (25–75% department-wide). Related: [[Enterprise Agent Projects & Verification]].

### 2. Ground truth over demos
Map messy workflows in person, with human-in-the-loop for high-risk steps. Related: [[Sandboxing & Human-in-the-Loop]].

### 3. Custom vs. general
Gravel roads paved later, or one-click self-assembly.

### 4. Software factories
Signal-to-deploy without human interruption. Related: [[Software Factories]], [[Trust in Software Factories]].

### 5. The talent paradox
Top engineering depth plus EQ and consulting skills.

```mermaid
flowchart LR
  CUST[Customer environment] -->|embedded FDE| MAP[Map workflows & systems of record]
  MAP --> DEPLOY[Deploy agent + HITL]
  DEPLOY --> OUT[Measured outcomes / ROI]
  DEPLOY --> REQ[Recurring requests]
  REQ --> PROD[Core product roadmap]
  PROD --> DEPLOY
```

## Shared themes and disagreements
- **Shared:**
  - Ground truth requires presence.
  - FDE is the product feedback loop.
  - Talent is scarce.
  - Value moves from code to outcomes.
- **Disagreement: org structure.** Decagon makes FDE identical to product engineering; others keep platform vs. Delta/FDE boundaries.
- **Disagreement: bespoke vs. self-assembly.** Palantir's "gravel roads" vs. newer agent companies avoiding custom debt.

## Per-video notes
> Speakers and dates come from the metadata. Gemini spellings: "Veric" = Varick Agents, "Voss" = Vasuman Moza, "Differ" = Iris ten Teije's company as transcribed (metadata: Sky Valley Ambient Computing), "Gia" = Jia Wu, "Ripling" = Rippling.

### [The Pipeline Is Dead](https://www.youtube.com/watch?v=bRnoEpoK5m4)
- **Speaker:** Iris ten Teije (Sky Valley Ambient Computing) · **Date:** 2026-07-06
- CI, container images and app-store review assume one frozen artifact for everyone.
- "One version for everyone" was an economic compromise, not a law.
- When making software is as cheap as running it, distribution and development merge.
- Stem plus immutable divergences, graph queries instead of version numbers, and testing at scale.
- **Keywords:** immutable divergences, personalized software

### You Didn't Ship a Bug. You Just Wrote It for a Human. ([video](https://www.youtube.com/watch?v=lMCxVorb9wM))
- **Speaker:** Ravi Madabhushi (Scalekit) · **Date:** 2026-07-19
- Not covered in Gemini's answer (title only).

### [How Forward Deployed Engineering is done at Factory](https://www.youtube.com/watch?v=wpOA-UXynoM)
- **Speaker:** Eno Reyes (Factory) · **Date:** 2026-07-28
- Droid: autonomous software engineering agents for enterprises.
- FDEs carry information from customer engineering leaders into the roadmap.
- Software factory: AI at every stage until signal-to-deploy runs without humans.
- Droid runs air-gapped (finance, healthcare, government, submarines); DevEx engineers and technical PMs fit the FDE role well.
- **Keywords:** Droid, software factory

### [AI tools for Forward Deployed Engineering](https://www.youtube.com/watch?v=l0FLhNqBOic)
- **Speaker:** Vasuman Moza (Varick Agents) · **Date:** 2026-07-28
- Map current human workflows and redesign them with AI.
- HITL for high-risk steps on top of NetSuite, Dynamics, SAP and Salesforce.
- Hard to hire: top-1% AI skills plus EQ.
- An internal "AI FDE" tool augments humans; targets 25–75% ROI.
- **Keywords:** systems of record, AI FDE

### [How Forward Deployed Engineering is done at Cognition](https://www.youtube.com/watch?v=RVxym6mmIns)
- **Speaker:** Jia Wu (Cognition) · **Date:** 2026-07-28
- Devin's path from 2024 skepticism to maturity.
- Maximize the overlap of product capabilities and customer problems.
- Code is 20%; testing, review, deploy and maintenance are the rest.
- Avoid "token maxing"; FDEs spent months in Brazil for one customer.
- **Keywords:** Devin, token maxing

### [How Forward Deployed Engineering is done at Ramp](https://www.youtube.com/watch?v=ITMXwI6QL6A)
- **Speaker:** Leo Mehr (Ramp) · **Date:** 2026-07-28
- Friday-night scenario: sales asks for an SAP S/4HANA integration to close a logo.
- The reflex is to investigate the real urgency before building custom code.
- **Keywords:** saying yes, integration debt

### [The Dirty Secret of Forward Deployed Engineering](https://www.youtube.com/watch?v=Byv311hdoHE)
- **Speaker:** Natalie Meurer (Sierra) · **Date:** 2026-07-28
- History from Palantir's 2008 on-prem DevOps roots.
- FDE job descriptions demand unrealistic combinations of skills.
- Accountability is tied to customer outcomes; agent engineering is FDE with guarantees and outcome pricing.
- "Forward deployed engineering is dead, and long live forward deployed engineering."
- **Keywords:** outcome-based pricing

### [How Forward Deployed Engineering is done at Decagon](https://www.youtube.com/watch?v=7wu2hsRfvV0)
- **Speaker:** Sunny Rekhi (Decagon) · **Date:** 2026-07-28
- 24/7 AI customer-service agent for voice and digital.
- Grew from 50 to 500 people in a year; Fortune 20 vs. mid-market.
- FDEs configure workflows and turn recurring asks into product.
- FDE equals product engineering: same bar, reporting and roster; domain squads.
- **Keywords:** FDE = product engineering

### [How Forward Deployed Engineering is done at Kepler](https://www.youtube.com/watch?v=1OMHGsUZiqA)
- **Speaker:** Vinoo Ganesh (Kepler) · **Date:** 2026-07-28
- Match inferred (Gemini §6, "Basil, ex-Palantir"; low confidence).
- Military roots at Palantir (Project Frontline); about 350 FDEs trained.
- You can't survey your way to understanding; "Residents get the truth."
- Unify organizational language to cut integration friction.
- **Keywords:** Palantir doctrine, Echo/Delta

### [Forward Deployed Engineering 101](https://www.youtube.com/watch?v=KwhgfwOSToQ)
- **Speaker:** Kevin Bai (Anthropic, ex-Palantir & Rippling) · **Date:** 2026-07-28
- Scaled Rippling's FDE team from 1 to 25.
- Matrix of what is sold vs. who buys.
- Leaders care about business outcomes, not data details.
- When you need FDEs; bespoke code vs. platform features.
- **Keywords:** FDE 101, sold vs. buyer matrix

### Computer Use at the Edge of the Statistical Precipice ([video](https://www.youtube.com/watch?v=CTLa_p6iOiY))
- **Speaker:** Pierluca D'Oro (Programma Labs) · **Date:** 2026-08-14
- Not covered in Gemini's answer (title only).

### [The Signal Layer: What to Build When Anything Can Be Built](https://www.youtube.com/watch?v=1KOdiGgMtpY)
- **Speaker:** Lena Hall (Akamai) · **Date:** 2026-08-29
- Match inferred (Gemini §9; low confidence).
- Hamming: work on important problems with actionable attacks.
- Average prompts give average output and automate your own irrelevance.
- Bring your point of view; the model was never in the room.
- Source distortion between intent, machine and user.
- **Keywords:** taste, signal

## Glossary
| Term | Definition |
|---|---|
| FDE | Engineer embedded with customers who owns deployment outcomes |
| Token maxing | Spending tokens on agents without direction |
| Echo / Delta | Palantir domain-expert / builder teams |
| Immutable divergence | Per-user change off a software stem |
| Software factory | AI pipeline from signal to deploy |

## Background and context
- **FDE origins:** Wikipedia says the role "was popularized by Palantir Technologies, which used this title for staff by 2009", and that Anthropic, OpenAI, AWS, Microsoft and Google Cloud "announced new divisions oriented around forward-deployed engineering in 2026" ([Wikipedia](https://en.wikipedia.org/wiki/Forward_deployed_engineer)).

## References
- Videos linked above (12).
- https://en.wikipedia.org/wiki/Forward_deployed_engineer
- Gemini notebook `a8b51ef1-39f3-4133-a171-e5cb9d75f2c6` (Nabat account)
- Index: [[README]]
