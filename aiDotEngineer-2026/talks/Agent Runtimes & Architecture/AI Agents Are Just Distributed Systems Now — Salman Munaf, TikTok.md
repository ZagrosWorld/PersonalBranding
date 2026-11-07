---
title: "AI Agents Are Just Distributed Systems Now"
speaker: ["Salman Munaf"]
company: TikTok
date: 2026-08-29
url: https://www.youtube.com/watch?v=hD9-V56FNRI
batch: "Agent Runtimes & Architecture"
format: talk (~19 min, slides, no demo or Q&A in captions)
tags: [distributed-systems, idempotency, compensation, circuit-breakers, memory-as-cache, scoped-credentials, observability, tool-contracts]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Agent Runtimes & Architecture]]

# AI Agents Are Just Distributed Systems Now — Salman Munaf (TikTok)

Speaker does not state name or company in captions; both per metadata. Caption issues: "replicate"/"replet" ([1:14](https://youtu.be/hD9-V56FNRI?t=74)) = Replit; "item potency" ([8:38](https://youtu.be/hD9-V56FNRI?t=518)) = idempotency; "provenence" ([11:46](https://youtu.be/hD9-V56FNRI?t=706)) = provenance; "jet thread" ≈ chat thread; "readr access" ≈ read/write. The incidents (Replit database deletion, Air Canada refund chatbot, [1:20](https://youtu.be/hD9-V56FNRI?t=80)) are referenced briefly, details not given. **Coverage:** all 385 available caption segments (0:01–19:46) read; caption-free 0:01–0:12 (intro) and 19:28–19:46 (end), cause unknown, audio not checked. Slides not seen. No Q&A captioned.

## TL;DR
- LLMs moved from "text in text out" ([0:27](https://youtu.be/hD9-V56FNRI?t=27)) to agents that cause "side effects" ([3:10](https://youtu.be/hD9-V56FNRI?t=190)) — agents are distributed systems. Incidents (Replit agent deleting a production database; Air Canada chatbot wrong refund) could be prevented with backups, "scoped authority" ([1:53](https://youtu.be/hD9-V56FNRI?t=113)) and authoritative "source of truth" retrieval ([2:06](https://youtu.be/hD9-V56FNRI?t=126)).
- The AI is a "probabilistic coordinator" ([3:40](https://youtu.be/hD9-V56FNRI?t=220)) of multi-step workflows, so it needs "deterministic controls" ([4:21](https://youtu.be/hD9-V56FNRI?t=261)).
- Loop: plan → act → observe → persist → decide; each step crosses a boundary. "persist every step" ([6:03](https://youtu.be/hD9-V56FNRI?t=363)); define compensating transactions ([6:37](https://youtu.be/hD9-V56FNRI?t=397)), e.g. for a wrong customer email.
- Remote calls: network delays, "timeouts" ([7:16](https://youtu.be/hD9-V56FNRI?t=436)), duplicates, server success with client error. A timed-out "refund customer" call ([8:06](https://youtu.be/hD9-V56FNRI?t=486)) "means unknown" ([8:29](https://youtu.be/hD9-V56FNRI?t=509)) — use request IDs, "item potency" (idempotency) keys ([8:38](https://youtu.be/hD9-V56FNRI?t=518)), "status lookup" ([8:49](https://youtu.be/hD9-V56FNRI?t=529)).
- Prevent "retry storms" ([9:43](https://youtu.be/hD9-V56FNRI?t=583)): "max turns" budget, spend, max parallel calls ([9:49](https://youtu.be/hD9-V56FNRI?t=589)), "exponential" backoff ([10:02](https://youtu.be/hD9-V56FNRI?t=602)), compensation.
- Context that influences action is state. Short-term memory (thread, [11:05](https://youtu.be/hD9-V56FNRI?t=665)) vs long-term (files, prompts, DBs, cache, [11:21](https://youtu.be/hD9-V56FNRI?t=681)); decide "the source of truth" on conflict ([11:29](https://youtu.be/hD9-V56FNRI?t=689)); "treat memory as a cache" ([11:38](https://youtu.be/hD9-V56FNRI?t=698)) with invalidation and "provenence" ([11:46](https://youtu.be/hD9-V56FNRI?t=706)).
- Multi-step failures across systems (ticket updated, email sent, CRM failed) need compensation, e.g. an "apology" email ([13:07](https://youtu.be/hD9-V56FNRI?t=787)). "circuit breakers" ([13:40](https://youtu.be/hD9-V56FNRI?t=820)); "rate limits and budgets" ([14:16](https://youtu.be/hD9-V56FNRI?t=856)).
- Permissions: scoped credentials, separate read/write, an "allow list" of tools ([15:41](https://youtu.be/hD9-V56FNRI?t=941)); "A harmless model can" become dangerous with unsafe operations ([15:43](https://youtu.be/hD9-V56FNRI?t=943)). Approvals bound to action, timestamp, actor and "expiration" ([16:03](https://youtu.be/hD9-V56FNRI?t=963)) — a "$30" approval must not cover $300 ([16:10](https://youtu.be/hD9-V56FNRI?t=970)–[16:13](https://youtu.be/hD9-V56FNRI?t=973)).
- Observability: "logs are not enough" ([16:41](https://youtu.be/hD9-V56FNRI?t=1001)); trace model, prompt, tool calls, responses, errors, retrieved context, writes, approvals.
- Smarter models can't "eliminate network failures" ([17:56](https://youtu.be/hD9-V56FNRI?t=1076)), stale data or adversarial input. Need "tool contracts" ([18:14](https://youtu.be/hD9-V56FNRI?t=1094)) with schemas and idempotency, source-of-truth rules, retry policies, permissions, traces, recovery. Ask "what the system lets it do when it" is wrong ([19:23](https://youtu.be/hD9-V56FNRI?t=1163)).

## Architecture
```mermaid
flowchart LR
  P[Plan] --> A[Act via tool contract]
  A --> I[Idempotency key and status lookup]
  I --> EXT[External API or DB]
  EXT --> O[Observe partial results]
  O --> S[Persist step and trace]
  S --> D[Decide next]
  D --> P
  CB[Circuit breaker, budgets, backoff] --> A
  M[Memory as cache with provenance] --> P
  C[Compensation actions] --> EXT
```

## Evidence
- Principles talk; incidents cited without detail; no metrics.

## Lessons
- Treat every tool call as an unreliable remote call: idempotent, budgeted, traced and compensable.

## Quotes
- "It means unknown." ([8:29](https://youtu.be/hD9-V56FNRI?t=509))
- "logs are not enough." ([16:41](https://youtu.be/hD9-V56FNRI?t=1001))

## Q&A
None in captions.

## Our analysis: layered context for Mahdi
- Software factories: the clearest classic-engineering checklist in the batch; complements Rémi Louf's event-log runtime.
- Librarian lens: memory-as-cache with provenance is authority-file discipline.

## Key concepts
[[Idempotency]] · [[Compensating transactions]] · [[Circuit breakers]] · [[Memory as cache]] · [[Scoped approvals]] · [[Tool contracts]] · [[Probabilistic coordinator]]

## Open questions
- How do agents reliably choose compensation actions for irreversible side effects?

## References
- Talk: https://www.youtube.com/watch?v=hD9-V56FNRI
