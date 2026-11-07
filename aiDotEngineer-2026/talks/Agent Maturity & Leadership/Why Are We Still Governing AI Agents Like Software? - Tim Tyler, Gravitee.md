---
title: "Why Are We Still Governing AI Agents Like Software?"
speaker: ["Tim Tyler"]
company: Gravitee
date: 2026-10-27
url: https://www.youtube.com/watch?v=h8jgniNJcbQ
batch: "Agent Maturity & Leadership"
format: talk (~18 min, slides, no Q&A in captions)
tags: [agent-governance, accountability, identity, least-privilege, oversight, recourse, guardian-agents]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Agent Maturity & Leadership]]

# Why Are We Still Governing AI Agents Like Software? — Tim Tyler (Gravitee)

Self-identified as Tim (full name "Tim Tyler" at close) with "Gravity" (= Gravitee per metadata), agent management. Caption issues: "Clyde" likely Claude; "AOTH" ≈ OAuth; "intense"/"tense" = intents; "209" near [9:07](https://youtu.be/h8jgniNJcbQ?t=547) likely mis-spoken/captioned for 409; "human OS" garbled. The framework is his company's; thresholds are illustrative. **Coverage:** all 499 available caption segments read (0:01–18:06); caption-free 0:01–0:13 (music), cause unknown, audio not checked. Slides not seen.

## TL;DR
- Opening gag: a job ad with no ID, shared passwords, working "24/7" unsupervised ([0:50](https://youtu.be/h8jgniNJcbQ?t=50)) — nobody would hire that, yet we deploy agents that way. Treat agents as "a digital workforce" ([1:24](https://youtu.be/h8jgniNJcbQ?t=84)), governed like employees: "agent accountability" ([2:17](https://youtu.be/h8jgniNJcbQ?t=137)) in "three stages" ([2:26](https://youtu.be/h8jgniNJcbQ?t=146)).
- Assignment: identity — "one unique ID" ([3:16](https://youtu.be/h8jgniNJcbQ?t=196)) in a shared registry (ID badge, "worst picture of your life", [3:08](https://youtu.be/h8jgniNJcbQ?t=188)); team context in and out — "a teammate and not a" "digital clone" ([4:12](https://youtu.be/h8jgniNJcbQ?t=252)–[4:15](https://youtu.be/h8jgniNJcbQ?t=255)); a named "sponsor who answers for you" ([4:39](https://youtu.be/h8jgniNJcbQ?t=279)) — "Sven" ([4:49](https://youtu.be/h8jgniNJcbQ?t=289)) owns purpose, cost, and gets the call (pool-lifeguard handoff story).
- Alignment: role = purpose, responsibilities, budget, success criteria, set at onboarding vs runtime "mission" ([7:10](https://youtu.be/h8jgniNJcbQ?t=430)) defined per call; authority — sponsor decides "which doors" ([7:54](https://youtu.be/h8jgniNJcbQ?t=474)); "lowest scope" ([8:22](https://youtu.be/h8jgniNJcbQ?t=502)): agent 203 (C,D) delegating to 409 ("D, E, and F", [8:55](https://youtu.be/h8jgniNJcbQ?t=535)) can only return D up the chain. "Never assume alignment" ([9:34](https://youtu.be/h8jgniNJcbQ?t=574)) inherited from models/context; outside agents like a "contractor" ([10:22](https://youtu.be/h8jgniNJcbQ?t=622)). Deterministic rules are "the floor" ([10:46](https://youtu.be/h8jgniNJcbQ?t=646)); intents are probabilistic.
- Administration: "behaving" ≠ succeeding ([11:55](https://youtu.be/h8jgniNJcbQ?t=715)); oversight as a "scorecard" ([12:30](https://youtu.be/h8jgniNJcbQ?t=750)) — e.g. rule "$40,000 invoices" limit ([12:42](https://youtu.be/h8jgniNJcbQ?t=762)) vs judged match accuracy; "rules are checked and" intents judged ([13:15](https://youtu.be/h8jgniNJcbQ?t=795)) with confidence. Agents "need micromanagers" ([13:38](https://youtu.be/h8jgniNJcbQ?t=818)) — "guardian agents" ([14:06](https://youtu.be/h8jgniNJcbQ?t=846)) at machine speed; quarterly review is "40,000, 400,000, 4 million" decisions too late ([14:14](https://youtu.be/h8jgniNJcbQ?t=854)).
- Recourse: correct → restrict → escalate → remove. Confidence steps: "90%" redact ([15:27](https://youtu.be/h8jgniNJcbQ?t=927)), "less than 50%" escalate to human ([15:35](https://youtu.be/h8jgniNJcbQ?t=935)), "below 20%" block ([15:39](https://youtu.be/h8jgniNJcbQ?t=939)); authority violations: restrict, suspend after "five times" a day ([16:03](https://youtu.be/h8jgniNJcbQ?t=963)), suspend agent if persistent. "zero trust" — start heavy, lighten with success ([16:12](https://youtu.be/h8jgniNJcbQ?t=972)). Sponsor acts as "coach" ([17:01](https://youtu.be/h8jgniNJcbQ?t=1021)). Framework at "agentaccountabilityframework.org" ([17:54](https://youtu.be/h8jgniNJcbQ?t=1074)).

## Architecture
```mermaid
flowchart TB
  ID[Assignment unique ID registry team context sponsor] --> AL[Alignment role mission authority least scope]
  AL --> AD[Administration oversight scorecard]
  AD --> GA[Guardian agents gateways guardrails]
  GA --> RC[Recourse redact escalate block suspend]
  RC --> SP[Sponsor coach adjusts rules]
  SP --> AL
```

## Evidence
- Conceptual framework; no deployment metrics. Thresholds are examples.

## Lessons
- Bind every agent to an identity and a human sponsor; delegate with intersection-of-scopes; translate probabilistic judgments into tiered deterministic actions.

## Quotes
- "rules are checked and" intents are judged ([13:15](https://youtu.be/h8jgniNJcbQ?t=795)) — partial.

## Q&A
None in captions.

## Our analysis: layered context for Mahdi
- Reliable AI: an HR-metaphor governance model easy to explain to non-engineers; complements Revlon/bank-error talk (batch 13).
- Software factories: sponsor + scorecard maps to ownership in factory stations.

## Key concepts
[[Agent accountability]] · [[Agent identity]] · [[Agent sponsor]] · [[Least privilege delegation]] · [[Guardian agents]] · [[Tiered recourse]]

## Open questions
- How is the intent-confidence score itself validated?

## References
- Talk: https://www.youtube.com/watch?v=h8jgniNJcbQ
- https://agentaccountabilityframework.org (as stated)
