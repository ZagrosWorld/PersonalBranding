---
title: "Why Your Enterprise Tech Stack Isn’t Ready for AI Agents"
speaker: [Christopher Lovejoy, Saul Howard]
company: Anthropic (Lovejoy, FDE; formerly Anterior) + Anterior (Howard, VP Engineering)
date: 2026-08-19
url: https://www.youtube.com/watch?v=mav15aW9lLM
batch: "Enterprise Readiness & Agent Costs"
format: talk (~19 min)
tags: [enterprise-poc, healthcare, audit-trail, event-sourcing, object-storage, zero-trust, lethal-trifecta, human-agent-equivalency, privacy-preserving-evals]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Enterprise Readiness & Agent Costs]]

# Why Your Enterprise Tech Stack Isn't Ready for AI Agents — Christopher Lovejoy & Saul Howard

## TL;DR
- The enterprise PoC trap: two engineers, four weeks, great metrics, and the CFO, CMO and sales are thrilled. Then production questions arrive. Where is the audit trail? How is PHI handled? Who approves decisions? Can untrusted data manipulate the model? Does it keep performing? How does it integrate with Epic or Salesforce? The talk covers the first four.
- **Immutable transaction ledger** (event sourcing): append-only, timestamped, complete, one log for all agents, which makes auditability "trivial". The trade-off is easy writes and harder reads (use caching or snapshots). Different interpretations later become just projections.
- **Schema-driven object storage beside orchestration:** events hold only *references* to immutable blobs of health data. Developers can debug the shape of what happened without seeing PHI. **Zero trust** means agents carry bearer tokens and access data at the point of use, which helps mitigate the **lethal trifecta** (prompt injection).
- **Human–agent equivalency:** widen "agent" to include humans. Any action an LLM can take, a human can take, so escalation can happen anywhere. Shared context is rendered as a prompt for LLMs or a UI for humans.
- **Evals emerge as a by-product:** replay from the ledger with a tweak to prompt, model or code; compare human vs agent on the same task; run on production data inside the customer environment without exposing it.
- Meta-lesson: don't bolt enterprise requirements onto the PoC. Start from production constraints and build back up to PoC accuracy.

## The problem
"everyone here is assuming that the the hard part is done, that the AI was was the challenging part" ([3:39](https://youtu.be/mav15aW9lLM?t=219)). An audit trail for SOC 2, HITRUST or HIPAA "has to contain a complete record of absolutely every action that the agent took", enough to justify decisions "in a court of law" ([5:46](https://youtu.be/mav15aW9lLM?t=346)).

## Solution architecture
```mermaid
flowchart LR
  AG[LLM agents] -->|append events| LED[(Immutable event ledger<br/>timestamped, unified)]
  HU[Human agents<br/>same action interface] -->|append events| LED
  LED -->|references only| OBJ[(Schema-driven immutable object storage<br/>PHI, in customer VPC)]
  AG -->|bearer token at point of use| OBJ
  LED --> PJ[Projections: audit view, state at time T]
  LED --> RP[Replay + tweak → eval]
  CTX[Shared context] --> PR[Prompt renderer] --> AG
  CTX --> UI[UI renderer] --> HU
  AG -.escalate any step.-> HU
```

## Numbers
- The PoC scenario is hypothetical: "allocate to engineers, you spend four weeks" (likely meaning two engineers). A piece of health data can be "over a megabyte". No production metrics.

## What failed / tried first
Bolting requirements onto a PoC gives "something very brittle, something very hard to uh uh externalize and to generalize" ([18:15](https://youtu.be/mav15aW9lLM?t=1095)). Offline eval sets drift or aren't representative ([15:07](https://youtu.be/mav15aW9lLM?t=907)).

## Lessons
- Choose what must be easy (audit, privacy, escalation), then accept the trade-offs.
- Separate "what happened" (events) from the data used (blobs) so observability doesn't need PHI access.
- Process-level isolation via tokens answers can the agent here also reach data over there?
- Patterns from finance, defense and big tech already exist; combine them.

## Quotes
- "auditability becomes trivial. It falls out of your data storage paradigm" ([7:21](https://youtu.be/mav15aW9lLM?t=441))
- "all of your views of the data are ephemeral computed projections of the event log" ([8:23](https://youtu.be/mav15aW9lLM?t=503))
- "any action that can be taken by an LLM could also be taken by a human" ([13:35](https://youtu.be/mav15aW9lLM?t=815))

## Tools and companies
Anthropic, Anterior (AI for US health insurers), Datadog (contrast with developer logs), SOC 2, HITRUST, HIPAA, Epic, Salesforce, and the lethal trifecta (Simon Willison's framing, not attributed by name in the talk).

## Q&A
None.

## Our analysis: layered context for Mahdi
- **Reliable AI:** the most complete enterprise architecture in the corpus; the ledger plus blob split is directly reusable.
- **Software factory:** human–agent equivalency means a human can always step into any factory step; it builds on the event-sourcing theme in [[Harness Engineering & Agent Surfaces]].
- **Personal brand:** the PoC to production questions narrative suits enterprise audiences.
- **Founder:** for a health or survival app with sensitive data, keep PII in object storage referenced from logs from day one.

## Key concepts
[[Immutable event ledger]] · [[Event sourcing]] · [[Zero trust for agents]] · [[Lethal trifecta]] · [[Human-agent equivalency]] · [[Privacy-preserving evals]]

## Open questions
- What did they do about untrusted-data manipulation and integrations? (deferred to after the talk)

## References
- Talk: https://www.youtube.com/watch?v=mav15aW9lLM
