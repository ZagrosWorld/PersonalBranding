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
