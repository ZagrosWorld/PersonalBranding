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

Coverage (audit 2026-11-07): all 501 caption segments, 0:01–18:57, read end to end from the saved JSON.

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

## Additional source detail (audit)
- **Speakers** ([0:01](https://youtu.be/mav15aW9lLM?t=1)–[0:30](https://youtu.be/mav15aW9lLM?t=30)): Christopher Lovejoy, member of technical staff at Anthropic working as a forward-deployed engineer embedded in enterprises (previously at Anterior). Saul (as captioned), VP of engineering at Anterior, a New York company selling agentic AI to US health insurers.
- **Scope** ([1:03](https://youtu.be/mav15aW9lLM?t=63)–[1:40](https://youtu.be/mav15aW9lLM?t=100)): the lessons carry over to finance, defense and government, "anywhere where process is so important and has to be followed".
- **PoC architecture sketch** ([2:30](https://youtu.be/mav15aW9lLM?t=150)–[3:20](https://youtu.be/mav15aW9lLM?t=200)): the PoC pulls data from the application layer, control plane, data plane or data lake and the model provider, mixing offline and online pulls, without "true integrations". That is why the audit trail is hard afterwards.
- **Health data shape** ([9:05](https://youtu.be/mav15aW9lLM?t=545)–[10:20](https://youtu.be/mav15aW9lLM?t=620)): complex, not strictly hierarchical, mixed structured and unstructured, large, under strict RBAC for humans and agents. Some customers won't let data leave their own environment ("on-prem VPC"), so access is indirect.
- **Escalation triggers** ([13:05](https://youtu.be/mav15aW9lLM?t=785)–[13:30](https://youtu.be/mav15aW9lLM?t=810)): escalation can't be predicted in advance. It might come from the AI being unsure, or from rules such as a treatment above a certain threshold needing approval. Humans can't take in context the way LLMs can, which is why context gets rendered separately.
- **Out-of-scope items** ([5:00](https://youtu.be/mav15aW9lLM?t=300)–[5:10](https://youtu.be/mav15aW9lLM?t=310)): performance monitoring and integrations (Epic, Salesforce) were left for hallway conversations.
- **Close**: no Q&A.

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
