---
title: "Loophole: Adversarial Agents To Stress Test Your Morality"
speaker: [Brendan Rappazzo]
company: Morgan Stanley (personal open-source project, not Morgan Stanley's)
date: 2026-09-14
url: https://www.youtube.com/watch?v=hOWU0KPUp1k
batch: "GTM & Event-Driven Agents"
format: talk (~16 min)
tags: [adversarial-agents, red-teaming, constitutions, system-prompts, synthetic-case-law, legal-codification, simulation, hill-climbing]
transcript: youtube-transcript-api (timestamped)
---
Up: [[GTM & Event-Driven Agents]]

# Loophole: Adversarial Agents To Stress Test Your Morality — Brendan Rappazzo

Coverage (audit 2026-11-07): all 404 caption segments, 0:12–16:44, read end to end from the saved JSON.

## TL;DR
- Loophole is an open-source terminal game. You state your morals in natural language, one agent codifies them into a legal system, and two adversarial agents attack it. One looks for **loopholes** (immoral but legal), the other for **overreach** (moral but illegal).
- A judge agent auto-patches pure translation errors as a git-style diff. Real contradictions or gaps in your morals are raised to you to decide. This is "synthetic case law generation".
- Three branches extend it:
  1. Adversarial **system-prompt / constitution** building for chatbots (he compares it to GEPA, heard as "GEA").
  2. Personal **contracts vs terms of service**.
  3. A **US Senate simulator** that hill-climbs a bill's wording towards more votes. A Medicare bill went from roughly a 50-50 vote to passing with 52.

## The problem
Translating nuanced morals into rules is hard. Enumerating them case by case is "cognitively prohibitive" ([1:45](https://youtu.be/hOWU0KPUp1k?t=105)), so rules end up too general. The origin was a DNA question: which forensic uses of his 23andMe data would he accept?

## Solution architecture
```mermaid
flowchart LR
  U[User morals, natural language] --> C[Codifier agent -> legal code]
  C --> L[Loophole agent: immoral but legal]
  C --> O[Overreach agent: moral but illegal]
  L & O --> J{Judge agent}
  J -- translation error --> AP[Auto-patch: git-style diff]
  J -- contradiction or underspecified --> HU[User decides]
  AP & HU --> C
```
- Example loophole: an insurer trains a model "not on your DNA but on artifacts of the DNA". It was auto-patched ([6:25](https://youtu.be/hOWU0KPUp1k?t=385)).
- Example overreach: a researcher finds a rare but treatable disorder but may not disclose it. This was raised to the user ([6:57](https://youtu.be/hOWU0KPUp1k?t=417)).
- Senate branch: Claude built each senator's moral system from voting history, codified it, then simulated votes and their reasoning ([12:08](https://youtu.be/hOWU0KPUp1k?t=728)).
- Constituent branch: NVIDIA's USA personas dataset, 500 personas per state, used to measure how well a bill fits people's morals and to optimise the bill ([14:45](https://youtu.be/hOWU0KPUp1k?t=885)).

## Additional source detail (audit)
- **Speaker** ([0:12](https://youtu.be/hOWU0KPUp1k?t=12)): a machine learning researcher at Morgan Stanley. Loophole is a personal open-source project that "has nothing to do with Morgan Stanley".
- **Case-law framing** ([2:30](https://youtu.be/hOWU0KPUp1k?t=150)–[3:20](https://youtu.be/hOWU0KPUp1k?t=200)): English common law leans on case law because nuanced boundaries are hard to write down, so smart judging interprets the law (up to the Supreme Court). Loophole generates synthetic case law. He adds that political disagreements are often fights over shared core values instead of explorations of nuance.
- **Output shape** ([5:30](https://youtu.be/hOWU0KPUp1k?t=330)–[6:10](https://youtu.be/hOWU0KPUp1k?t=370)): the codified system is written in legalese, with a preamble, articles and sections. Each patch, automatic or user-decided, is shown as a git-style diff.
- **Contract branch, more fully** ([9:00](https://youtu.be/hOWU0KPUp1k?t=540)–[11:00](https://youtu.be/hOWU0KPUp1k?t=660)): with a big company's terms of service (Apple's, for example) you can't negotiate, but you are better informed. Between peers, for example cross-border contracted work, both sides stress-test their codes and surface disagreements before signing, without a central authority.
- **Civic uses** ([10:20](https://youtu.be/hOWU0KPUp1k?t=620)–[11:50](https://youtu.be/hOWU0KPUp1k?t=710)): voters could run any new bill or politician's positions against their own code. Legislators could stress-test bills against a simulated chamber before submitting. He acknowledges privacy and logistics issues but sets them aside.
- **Senate optimizer** ([13:10](https://youtu.be/hOWU0KPUp1k?t=790)–[14:10](https://youtu.be/hOWU0KPUp1k?t=850)): it keeps the bill's core tenets, patches language per senator, and rank-orders the changes needed to maximize votes so the user picks the trade-offs.
- **Close** ([15:50](https://youtu.be/hOWU0KPUp1k?t=950)–[16:40](https://youtu.be/hOWU0KPUp1k?t=1000)): QR codes for the Senate simulator and his website (with the GitHub repo); contributors welcome.

## Numbers (speaker claims)
| Claim | Value | Source |
|---|---|---|
| Senate hill-climb | started "at like a 5050 vote", passed "with um 52 votes" | [13:08](https://youtu.be/hOWU0KPUp1k?t=788) |
| Personas per state | "500 personas per state" | [14:45](https://youtu.be/hOWU0KPUp1k?t=885) |
These are simulations by LLM, not real votes.

## What failed / tried first
Opting out of all DNA uses, which was too blunt. Rules that are too general, because perfect translation creates "weird corner cases".

## Lessons
- Pairing two opposite adversaries (under-reach and over-reach) plus a judge is a general pattern for stress-testing any specification.
- Separate fixable translation errors from real value conflicts, and send only the conflicts to the human.
- The loop ends when the agents can't find any more contradictions, which gives a usable stopping rule.
- A simulation turns fuzzy domains into "its own verifiable domain or loop" you can hill-climb ([13:08](https://youtu.be/hOWU0KPUp1k?t=788)).

## Quotes
- "one way to think of what a legal system is in our society is really just a way that we are trying to c codify our own moral beliefs" ([1:45](https://youtu.be/hOWU0KPUp1k?t=105))
- "it was by far the most viral post I've had" ([7:28](https://youtu.be/hOWU0KPUp1k?t=448))
- "the agents won't be able to find any more contradictions" ([15:16](https://youtu.be/hOWU0KPUp1k?t=916))

## Tools and companies
Loophole (GitHub, open source), Claude, NVIDIA USA personas dataset, 23andMe, GEPA (named as an analogy), Twitter/X.

## Q&A
None.

## Our analysis: layered context for Mahdi
- **Reliable AI:** using loophole and overreach agents on your system prompt is a cheap red-team for agent guardrails. See [[Guardrails & Compliance]].
- **Software factory:** the same loop works for specs: one agent finds behaviour the spec allows but shouldn't, another finds behaviour it forbids but should allow.
- **Personal brand:** a viral side project is proof that playful demos build reach.
- **Founder (health app):** stress-test the health app's safety policy (e.g. never give dosage advice) with overreach agents, so it doesn't refuse legitimate questions.
- **Caution:** simulated senators and personas are model outputs. Treat them as a sketch, not as evidence.

## Key concepts
[[Adversarial agents]] · [[Synthetic case law]] · [[Loophole vs overreach]] · [[Constitution generation]] · [[Simulation hill-climbing]]

## Open questions
- How faithful are the persona and senator simulations? (not evaluated)
- How does the auto-patching avoid drifting from the user's intent? (not covered)

## References
- Talk: https://www.youtube.com/watch?v=hOWU0KPUp1k
