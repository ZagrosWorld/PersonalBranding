---
title: "We Let Our Financial Planners Write the Agents"
speaker: [Matthew Ragone]
company: Range
date: 2026-10-12
url: https://www.youtube.com/watch?v=gpmze-6ueGU
batch: "GTM & Event-Driven Agents"
format: talk (~9 min)
tags: [skills, domain-experts, no-code, regulated, financial-planning, human-review, skill-ownership, claude]
transcript: youtube-transcript-api (timestamped)
---
Up: [[GTM & Event-Driven Agents]]

# We Let Our Financial Planners Write the Agents — Matthew Ragone (Range)

## TL;DR
- The speaker is a certified financial planner, not an engineer. Range's planners write the agents (skills) they use every day.
- A planner's constraint is not typing speed: "we can only be in one place at a time". Agents draft a cash flow or insurance analysis for one client while the planner is on a call with another.
- The agent never sends anything; a planner reviews every recommendation.
- The skill recipe has five steps: **pick, teach, pack, test, ship**. None of them needs code.
- After six months they have 24 skills, 17 of them in planning, and adoption spread to sales, product and marketing "without a mandate".

## The problem
Using a chatbot to polish messages saved minutes, but "I was still doing all of the work manually" ([1:04](https://youtu.be/gpmze-6ueGU?t=64)). The agent has to work "where the work lives" and know "how range does it", not generic planning ([2:39](https://youtu.be/gpmze-6ueGU?t=159)).

## Solution architecture: the five-step skill build
```mermaid
flowchart LR
  P[1. Pick: frequent workflow you can judge at a glance] --> T[2. Teach: walk real cases, narrate judgment]
  T --> K[3. Pack: skill = steps + questions to ask + limits]
  K --> X[4. Test: 5-10 runs on real cases, fix, rerun]
  X --> S[5. Ship: owner keeps it current + reviewer who isn't the author]
  S --> D[Agent drafts during client calls]
  D --> R[Planner reviews every recommendation -> client]
```
- Pick: start with low-complexity, high-manual-effort work, which at Range meant cash flow analysis and insurance reviews ([3:43](https://youtu.be/gpmze-6ueGU?t=223)).
- Teach: "That narration is the whole game" ([4:15](https://youtu.be/gpmze-6ueGU?t=255)).
- Pack: list the questions the skill must ask before it starts and the limits it must respect. The big limit: "it never sends anything to a client" ([4:47](https://youtu.be/gpmze-6ueGU?t=287)).
- Ship: "a skill that was right in March can be wrong by December" ([6:20](https://youtu.be/gpmze-6ueGU?t=380)).

## Numbers (speaker claims)
| Claim | Value | Source |
|---|---|---|
| Skills after six months | "24 skills across the company and 17 of them are in planning" | [6:50](https://youtu.be/gpmze-6ueGU?t=410) |
| Test runs before sharing | "five or 10 times on real cases" | [5:49](https://youtu.be/gpmze-6ueGU?t=349) |
| Time in | "Six months in" | [6:50](https://youtu.be/gpmze-6ueGU?t=410) |

## What failed / tried first
- Using AI as a chatbot for rewriting (faster, but still manual).
- The instinct to automate the flashiest, most complex work first.
- Skipping testing, which leads to "cleaning up after you hand a halfbaked skill" to the team.

## Lessons
- The people who do the work should build its skills; skills got "a lot more specific".
- Peer review of skills reuses the existing habit of peer-reviewing plans.
- "the bottleneck has moved": drafting is settled, and the open questions are who writes down the firm's method, who tests it and who owns it ([7:54](https://youtu.be/gpmze-6ueGU?t=474)).
- In regulated work, the human review step "is not optional".

## Quotes
- "A planner's constraint was never typing speed" ([1:35](https://youtu.be/gpmze-6ueGU?t=95))
- "The agent doesn't send anything. A planner reviews every single recommendation before a client sees it." ([2:07](https://youtu.be/gpmze-6ueGU?t=127))
- "you don't grade your own work" ([6:20](https://youtu.be/gpmze-6ueGU?t=380))

## Tools and companies
Range (wealth management), Claude (skills), and "pastub" as heard (probably a past-plan document; unclear).

## Q&A
None.

## Our analysis: layered context for Mahdi
- **Reliable AI:** an owner, a non-author reviewer and 5–10 real-case runs make up a lightweight governance model for skills.
- **Software factory:** domain experts as skill authors widen the factory beyond engineering. See [[Agent Skills]].
- **Personal brand:** pick, teach, pack, test, ship is easy to teach.
- **Founder (health app):** let clinicians or coaches write the skills; the agent drafts and the human sends.

## Key concepts
[[Agent skills]] · [[Domain-expert authoring]] · [[Skill ownership]] · [[Human review gate]] · [[Narrated judgment]]

## Open questions
- What are the time savings per analysis? (not stated)
- How are skill versions tracked as tax rules change? (only "owner keeps it current")

## References
- Talk: https://www.youtube.com/watch?v=gpmze-6ueGU
