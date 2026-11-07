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

Coverage (audit 2026-11-07): all 565 caption segments, 0:01–18:56, read end to end from the saved JSON.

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

## Additional source detail (audit)
- **Format and people** ([0:01](https://youtu.be/XqF-IFHBCkM?t=1)–[3:20](https://youtu.be/XqF-IFHBCkM?t=200), [6:03](https://youtu.be/XqF-IFHBCkM?t=363)–[7:00](https://youtu.be/XqF-IFHBCkM?t=420)): a panel moderated by Prakhar (McKinsey, which ran the research with Sonar). Tariq is CEO of Sonar. Ali was previously CEO of Gitar, and "now we're actually part of Sonar". Before that he built Uber's developer platform organization, and earlier held platform roles at Google and Facebook.
- **Research outcomes** ([1:00](https://youtu.be/XqF-IFHBCkM?t=60)–[1:15](https://youtu.be/XqF-IFHBCkM?t=75)): organizations scaling AI in the SDLC see gains in PR throughput, PR cycle time and self-reported task productivity. No figures were given.
- **Tariq's process reference** ([4:25](https://youtu.be/XqF-IFHBCkM?t=265)–[4:45](https://youtu.be/XqF-IFHBCkM?t=285)): he points to his own earlier talk on the guide–verify–solve model, which Sonar applies internally.
- **Gitar's shift** ([7:05](https://youtu.be/XqF-IFHBCkM?t=425)–[7:50](https://youtu.be/XqF-IFHBCkM?t=470)): the company wasn't AI-first at the start. After switching, it saw both rising demand and much more output from a small team.
- **Platform metrics** ([8:30](https://youtu.be/XqF-IFHBCkM?t=510)–[9:20](https://youtu.be/XqF-IFHBCkM?t=560)): speed to production, throughput, quality, how often work loops "back to the beginning of my workflow", and engineer sentiment. He ranks sentiment "equally important if not the most important".
- **Orchestrated, not hands-off** ([11:20](https://youtu.be/XqF-IFHBCkM?t=680)–[12:00](https://youtu.be/XqF-IFHBCkM?t=720)): Tariq doesn't see a "completely hands-off" world. The question is how much to delegate and how much to control through specification and success criteria.
- **Critical-thinking advice** ([12:55](https://youtu.be/XqF-IFHBCkM?t=775)–[13:50](https://youtu.be/XqF-IFHBCkM?t=830)): this is what he tells his son, who is about to go to college. AI "never says I think the answer is this", so people must know "where to poke", as with an intern.
- **Large-company note** ([18:30](https://youtu.be/XqF-IFHBCkM?t=1110)–[18:40](https://youtu.be/XqF-IFHBCkM?t=1120)): some teams moving up the trust ladder "are actually in large companies".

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
