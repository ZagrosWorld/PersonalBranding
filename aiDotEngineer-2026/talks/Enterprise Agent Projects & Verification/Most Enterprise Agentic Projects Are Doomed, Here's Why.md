---
title: "Most Enterprise Agentic Projects Are Doomed, Here's Why"
speaker: ["Jess Grogan-Avignon", "Jack Wang"]
company: Accenture
date: 2026-05-28
url: https://www.youtube.com/watch?v=AGkzpxMdPn8
batch: "Enterprise Agent Projects & Verification"
format: talk (~20 min)
tags: [enterprise-scaffolding, governance-as-code, portfolio-bets, hypothesis-driven-delivery, progressive-autonomy, exposure-ladder, feedback-moat]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Enterprise Agent Projects & Verification]]

# Most Enterprise Agentic Projects Are Doomed, Here's Why — Jess Grogan-Avignon & Jack Wang (Accenture)

Coverage (audit 2026-11-07): all 537 caption segments, 0:07–20:24, read end to end from the saved JSON. No Q&A in the recording.

## TL;DR
- Large enterprises (telecoms, utilities, government, healthcare) built a human-speed "scaffold" of control and governance, and that scaffold is now the drag. They cite their research: only "12%" of companies are "AI achievers", while the rest are stuck piloting (an "80%" figure is spoken, but its context is unclear in the captions).
- Five tensions:
  1. **Speed:** an app built in about 2 weeks took 12 months to reach production because five teams had to align. "Every single human process needs to become adaptable, executable code."
  2. **Value:** business cases assume scope, value and cost are knowable, but with AI you learn them by doing. The "CFO needs to think like a VC" and back a portfolio.
  3. **Delivery:** agentic delivery is the data scientists' world. Hypothesis-driven loops build statistical confidence.
  4. **Trust:** a trust account with deposits and withdrawals. An **exposure ladder** runs shadow → advisory → controlled autonomy (narrow scope, kill switches) → wider autonomy, with each step gated by evidence.
  5. **Moat:** "transactional memory" (CRM, ERP, SOPs) is "a floor, not a fortress". "Living memory" from customer interactions is the moat, and "Feedback is the only moat."
- Prescription: "Bet like a VC, upgrade for machine speed, and engineer for trust with the feedback loop from day one."

## The problem
The enterprise operating system is "designed for human and running at a human speed" ([3:15](https://youtu.be/AGkzpxMdPn8?t=195)). A decision made in an afternoon elsewhere can take an enterprise "6 months or more".

## Solution architecture
```mermaid
flowchart LR
  S[Shadow mode: agent beside humans, compare] --> A[Advisory: agent recommends, human approves]
  A --> C[Controlled autonomy: narrow low-risk, limits, kill switch]
  C --> W[Wider autonomy]
  EV[Evidence on outcomes] -.gates each step.-> A & C & W
  W --> FB[Living memory: corrections, edge cases] --> S
```

## Additional source detail (audit)
- Their 12-month-to-production story is likened to Google search with three teams reviewing results, a legal sign-off, then a two-week quarter-end change freeze ([4:45](https://youtu.be/AGkzpxMdPn8?t=285)–[5:11](https://youtu.be/AGkzpxMdPn8?t=311)).
- Coding agents turn PMs, designers and domain experts into builders, so review and deployment become the bottleneck. "The real tech debt" is years of underinvestment in engineering automation and CI/CD ([5:11](https://youtu.be/AGkzpxMdPn8?t=311)–[6:20](https://youtu.be/AGkzpxMdPn8?t=380)).
- On value, the reframed question is "what is the cost of not doing this?" Emergent successes cited: Cursor's user base, Claude Code, Walmart's trend scanner and generative designer, and a JP Morgan internal tool that was productized ([8:15](https://youtu.be/AGkzpxMdPn8?t=495)–[9:20](https://youtu.be/AGkzpxMdPn8?t=560)).
- On trust: "no one cross-checks their Google results anymore", and AI is on the same path but "not there yet" ([13:20](https://youtu.be/AGkzpxMdPn8?t=800)–[13:50](https://youtu.be/AGkzpxMdPn8?t=830)).
- Closing recommendations ([18:27](https://youtu.be/AGkzpxMdPn8?t=1107)–[20:00](https://youtu.be/AGkzpxMdPn8?t=1200)):
  1. Start now and measure in confidence: hypotheses, not requirements, in small experiment–iterate–evaluate loops.
  2. Make finance a transformation partner, with a portfolio of bets.
  3. Make governance speed the CTO's top engineering problem.
  4. For CEOs: the winners "learn to learn" through feedback loops.

## Numbers (speaker claims)
- 12% are AI achievers ([1:10](https://youtu.be/AGkzpxMdPn8?t=70)), and achievers see "about 50% higher revenue growth" ([7:58](https://youtu.be/AGkzpxMdPn8?t=478)).
- The 2-week build vs 12 months to production ([4:19](https://youtu.be/AGkzpxMdPn8?t=259)).
- GitHub stats as cited: 1 billion commits in 2025, about 275 million a week this year, "on track for 14 billion" (secondhand) ([5:22](https://youtu.be/AGkzpxMdPn8?t=322)).

## What failed / tried first
- Templated AI gateway configuration with a manual review on every change, which they eventually automated.
- Upfront "utopian design" and demands for guaranteed performance.
- Milestoning agents like fixed programs.

## Lessons
- Make governance speed the CTO's top engineering problem.
- Hire for comfort with ambiguity and for translating statistics into stakeholder confidence.
- Every feature should produce a feedback signal or act on one.

## Quotes
- "Feedback is not the option. Feedback is the only moat." ([18:21](https://youtu.be/AGkzpxMdPn8?t=1101))
- "It's a floor, not a fortress." ([17:18](https://youtu.be/AGkzpxMdPn8?t=1038))
- "engineer for trust, not just for completion" ([16:16](https://youtu.be/AGkzpxMdPn8?t=976))

## Tools and companies
Accenture, Octopus, Klarna, Shein, Temu, Walmart (trend scanner and generative designer), JP Morgan (internal tool turned into a product), Cursor, Claude Code, GitHub.

## Q&A
None.

## Our analysis: layered context for Mahdi
- **Reliable AI:** the exposure ladder matches the trust ladder in the Sonar/McKinsey panel (batch 6) and the progressive rollout in [[Enterprise Readiness & Agent Costs]].
- **Software factory:** governance as code is the factory's approval layer.
- **Personal brand:** "Bet like a VC" makes a strong post hook.
- **Founder:** living memory, our users' corrections, is the defensible asset.

## Key concepts
[[Exposure ladder]] · [[Governance as code]] · [[Portfolio AI bets]] · [[Hypothesis-driven delivery]] · [[Living memory moat]]

## Open questions
- What is the source and sample for the 12% and 50% figures? (named only as "our research")

## References
- Talk: https://www.youtube.com/watch?v=AGkzpxMdPn8
