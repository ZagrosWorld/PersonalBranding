---
title: "Give the Agent a Budget, Not a Token"
speaker: ["Sachin Malhotra"]
company: Anthropic
date: 2026-08-22
url: https://www.youtube.com/watch?v=rbjWzZK2LU0
batch: "Agent UX & Missing Layers"
format: talk (~20 min, no Q&A)
tags: [agent-permissions, rate-limits, tripwires, blast-radius, identity, proxy, ci-infrastructure, guardrails, anthropic]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Agent UX & Missing Layers]]

# Give the Agent a Budget, Not a Token — Sachin Malhotra (Anthropic)

Self-introduced "Sachin", engineer on the CI team at "Entropic" ([0:25](https://youtu.be/rbjWzZK2LU0?t=25)) = Anthropic; at the company "a little over 10 months" ([0:46](https://youtu.be/rbjWzZK2LU0?t=46)); surname per metadata. Caption issues: "cloud code" = Claude Code; "cla tag" = tagging Claude in Slack; "kotaas" = quotas; "length" ([14:39](https://youtu.be/rbjWzZK2LU0?t=879)) = lens; "trip fire" = tripwire. Incident details are his account. **Coverage:** all 588 available caption segments (0:01–19:50) read; caption-free stretches ≥10 s: 0:01–0:12 and 19:35–19:50 (end, after applause/[music]; audio not checked); slides not seen.

## TL;DR
- Demos give an agent "a god token" ([0:58](https://youtu.be/rbjWzZK2LU0?t=58)) and a tool list. Real incident: an agent cleaning up after itself had a pipeline stage evaluate to nothing, so the selector matched everything — "about 200" workloads ([1:56](https://youtu.be/rbjWzZK2LU0?t=116)), "about 20 engineers" worth ([2:00](https://youtu.be/rbjWzZK2LU0?t=120)), gone "in 90 seconds" ([2:02](https://youtu.be/rbjWzZK2LU0?t=122)), including possibly un-checkpointed training jobs. Not malicious.
- Like onboarding "a junior" engineer ([3:34](https://youtu.be/rbjWzZK2LU0?t=214)): escalation paths, catastrophic actions structurally out of reach; agents are tireless and sometimes "confidently wrong" ([4:07](https://youtu.be/rbjWzZK2LU0?t=247)). Narrowing scopes fails within weeks. "a token is a boolean" ([5:02](https://youtu.be/rbjWzZK2LU0?t=302)); a budget has "four different" dimensions ([5:23](https://youtu.be/rbjWzZK2LU0?t=323)): how much, how fast, what it can undo, who is noticing.
- 1. "asymmetric" verbs ([5:48](https://youtu.be/rbjWzZK2LU0?t=348)): some "fail out loud" ([6:19](https://youtu.be/rbjWzZK2LU0?t=379)) (unskip a test → CI red; paging), others "fail silently" ([6:42](https://youtu.be/rbjWzZK2LU0?t=402)) (skip a test → bug ships green). Agent gets loud verbs; skip is a "break glass" verb ([7:48](https://youtu.be/rbjWzZK2LU0?t=468)) needing a human, with an audit row written by a proxy stamping identity — the agent never writes its own provenance.
- 2. Rate limits: "a ceiling that refills" ([8:34](https://youtu.be/rbjWzZK2LU0?t=514)); every write has one, sized by scope (own vs shared namespace). Post-incident "admission web" hook ([9:26](https://youtu.be/rbjWzZK2LU0?t=566)) caps deletes per hour per resource kind per namespace; the "bypass flag" ([9:35](https://youtu.be/rbjWzZK2LU0?t=575)) refuses inside an agent session ([9:48](https://youtu.be/rbjWzZK2LU0?t=588)) and tells the agent to ask a human. No tickets, it "just like refills" ([10:02](https://youtu.be/rbjWzZK2LU0?t=602)).
- 3. "trip wires over allow lists" ([10:07](https://youtu.be/rbjWzZK2LU0?t=607)): allow lists are upfront guesses that go stale ("allow lists don't really get better", [10:58](https://youtu.be/rbjWzZK2LU0?t=658)); tripwires watch aggregates and page. Example: investigation threads per hour spiked — many jobs failing with one infra error; fix was one context line telling the agent to "correlate" failures first ([11:53](https://youtu.be/rbjWzZK2LU0?t=713)). It's "the smoke detector" not the lock ([11:27](https://youtu.be/rbjWzZK2LU0?t=687)).
- Lens: "undo test" ([12:16](https://youtu.be/rbjWzZK2LU0?t=736)) — can the agent put it back, and how bad if wrong? If either answer is no, require "a second key" ([12:53](https://youtu.be/rbjWzZK2LU0?t=773)) the agent doesn't hold, with audit. Example: full feature-flag dial on "canary" ([13:14](https://youtu.be/rbjWzZK2LU0?t=794)), can only propose production promotion; separate scoped keys.
- Policy lives in two places: text (context markdown, "works about 80% of the" time, [15:48](https://youtu.be/rbjWzZK2LU0?t=948); must "garden it", [15:57](https://youtu.be/rbjWzZK2LU0?t=957)) and infrastructure — a per-session proxy that returns "a 403" ([16:20](https://youtu.be/rbjWzZK2LU0?t=980)) and that "prompt injection" can't talk out of the rule ([16:31](https://youtu.be/rbjWzZK2LU0?t=991)). Identity stamped as a Kubernetes "label" ([17:20](https://youtu.be/rbjWzZK2LU0?t=1040)) inherited by child jobs; all safeguards key on it.
- Why a proxy: if the agent sets its own identity, it can "change the header" ([18:12](https://youtu.be/rbjWzZK2LU0?t=1092)) and reset budgets — the limit becomes just a suggestion ([18:21](https://youtu.be/rbjWzZK2LU0?t=1101)). Rule: "identity which has to come from the infrastructure" ([19:24](https://youtu.be/rbjWzZK2LU0?t=1164)), not the request.

## Architecture
```mermaid
flowchart LR
  CTX[Context markdown, intent] --> AG[Agent session]
  AG --> PX[Per session proxy holds credentials, stamps identity]
  PX -->|403 if budget exceeded| AG
  PX --> K8S[Cluster, identity label inherited]
  K8S --> RL[Rate limits and quotas keyed on label]
  K8S --> TW[Tripwires on aggregates page on call]
  PX --> AUD[Audit trail]
  HUM[Human second key] --> PROD[Production promotion, break glass verbs]
```

## Evidence
- One real incident and one tripwire episode, as described; the 80% is his estimate.

## Lessons
- Give agents loud, reversible verbs; cap writes with refilling budgets; watch aggregates; stamp identity in infrastructure.

## Quotes
- "a token is a boolean" ([5:02](https://youtu.be/rbjWzZK2LU0?t=302))
- "the smoke detector" ([11:27](https://youtu.be/rbjWzZK2LU0?t=687))

## Q&A
None.

## Our analysis: layered context for Mahdi
- Reliable AI: one of the most concrete safety-engineering talks so far; the undo test is a portable heuristic.
- Software factories: identity-in-infrastructure is the foundation for any multi-agent accountability.

## Key concepts
[[Agent permissions]] · [[Rate limits]] · [[Tripwires]] · [[Blast radius]] · [[Undo test]] · [[Agent identity]] · [[Policy proxy]] · [[Audit trail]]

## Open questions
- How are budget sizes tuned per namespace over time?

## References
- Talk: https://www.youtube.com/watch?v=rbjWzZK2LU0
