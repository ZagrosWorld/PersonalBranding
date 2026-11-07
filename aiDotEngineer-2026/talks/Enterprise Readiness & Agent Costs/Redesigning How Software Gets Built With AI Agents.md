---
title: "Redesigning How Software Gets Built With AI Agents"
speaker: ["Prakhar (McKinsey, moderator)", "Tariq (CEO, Sonar)", "Ali (former CEO, Gitar, now Sonar)"]
company: Sonar & McKinsey (panel)
date: 2026-10-07
url: https://www.youtube.com/watch?v=XqF-IFHBCkM
batch: "Enterprise Readiness & Agent Costs"
format: panel (~19 min)
tags: [sdlc-redesign, operating-model, maturity-horizons, lighthouse-teams, platform-teams, trust-ladder, generalists, explicit-knowledge]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Enterprise Readiness & Agent Costs]]

# Redesigning How Software Gets Built With AI Agents — Sonar & McKinsey Panel

The metadata names only "Sonar & McKinsey Panel". The transcript gives first names only: moderator Prakhar (McKinsey, implied by the joint research), Tariq (CEO of Sonar) and Ali (previously CEO of Gitar, captioned "Gitai/Gitarr/Guitar", now part of Sonar, formerly at Uber, Google and Facebook). Surnames are not stated and are not added here.

## TL;DR
- McKinsey research claim: "80-90%" of companies say they've deployed AI or agents, but "less than a third" see scaled business impact.
- Maturity: most are at **Horizon 2** (human-guided, validated agents on SDLC tasks); few are at **Horizon 3** (end-to-end automated with human oversight).
- Three scaling factors: **redesign the workflow** end to end (not the traditional SDLC), **tooling** (agents, harnesses, context layers), and the most overlooked, **people**. Roles are blurring, and those who remodel the operating model see "10x productivity" (moderator's claim).
- Tariq (Sonar, an open-source project started 18 years ago): be clear about value, not token-maxing. Use a deliberate guide–verify–solve process. **Lighthouse teams** helped, but role-modeling alone didn't spread adoption, so the change in thinking is the missing link. Example: PRD agents generating evals for output verification.
- Ali: large companies have a structural advantage in **platform teams**. Baseline metrics (throughput, quality, rework, sentiment) come first; automate whole workflows, not tool slots; protect developer flow and automate grunt work.
- Future skills: make implicit company knowledge **explicit**; **critical thinking**, because AI gives "very high conviction plausible output" (he credits Twitter); "the era of the generalist".
- **Trust ladder** (seen with Gitar users): reviews and CI failure analysis → blocking rules → trying auto-fix → auto-fix until green → auto-approve low-risk paths or types → auto-merge with conflict fixing. Ali predicts more teams on this path "within the next year".

## The problem
POCs don't scale. The skeptics' stance ("agents will do the task, but we don't need to touch anything else") gradually turned around ([2:36](https://youtu.be/XqF-IFHBCkM?t=156)).

## Solution architecture
```mermaid
flowchart LR
  R[Review + CI failure analysis] --> B[Block on critical findings]
  B --> AF[Auto-fix experiments]
  AF --> G[Iterate fixes until green]
  G --> AA[Auto-approve non-critical paths]
  AA --> AM[Auto-merge + conflict fixes]
  P[Precision observed over time] -.unlocks each step.-> B & AF & G & AA & AM
```

## Numbers (speaker claims)
- 80–90% deployed vs under a third scaled ([0:31](https://youtu.be/XqF-IFHBCkM?t=31)); "10x productivity" (aspirational); Gitar team of "five, six people"; Sonar open source "18 years ago". PR throughput and cycle-time gains are mentioned without figures.

## What failed / tried first
Expecting other teams to follow lighthouse teams quickly "that's not actually the case" ([5:39](https://youtu.be/XqF-IFHBCkM?t=339)). Siloed role identities ("I'm a front-end person") create resistance to small teams.

## Lessons
- Measure before adding agents.
- Earn autonomy one rung at a time, based on observed precision.
- Write down tacit standards so agents can follow them.

## Quotes
- "AI always gives you very high conviction plausible output" ([12:56](https://youtu.be/XqF-IFHBCkM?t=776))
- "this is the era of the generalist" ([14:28](https://youtu.be/XqF-IFHBCkM?t=868))
- "it's that precision that gives them the trust" ([15:29](https://youtu.be/XqF-IFHBCkM?t=929))

## Tools and companies
McKinsey, Sonar, Gitar, Uber, Google, Facebook, Anthropic (captioned "Tropic", mentioning "fable models"; unclear and not interpreted further).

## Q&A
The panel ran out of time before audience Q&A.

## Our analysis: layered context for Mahdi
- **Reliable AI:** the trust ladder is a practical autonomy rollout, and it matches the preview → enforce progression in [[FinOps for AI Agents - Who Spent All the Tokens]].
- **Software factory:** explicit tacit knowledge is the factory's spec layer.
- **Personal brand:** Horizon framing and "era of the generalist" suit LinkedIn-style posts.
- **Founder:** as a solo generalist, climb the auto-merge ladder for low-risk paths.

## Key concepts
[[Trust ladder for agent autonomy]] · [[Lighthouse teams]] · [[Platform teams]] · [[Explicit tacit knowledge]] · [[Era of the generalist]]

## Open questions
- What methodology sits behind the 80–90% and one-third figures? (not described)

## References
- Talk: https://www.youtube.com/watch?v=XqF-IFHBCkM
