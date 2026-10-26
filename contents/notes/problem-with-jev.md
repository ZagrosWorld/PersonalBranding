---
title: "Note: Trusting AI decisions"
source: "[[sources/problem-with-jev]]"
video: https://www.youtube.com/watch?v=_yO_Q7qo0HQ
channel: IBM Technology
category: "[[book/chapters/09-trust-and-decision-models]]"
pillars: [evals-and-reliability, demo-vs-production]
tags: [jev, observability, audit-trail, zero-trust, data-poisoning, confidence-vs-evidence, human-in-the-loop]
---

# Confidence isn't evidence: treat AI decision models as untrusted components

#jev #observability #audittrail #zerotrust #datapoisoning #confidencevsevidence #humanintheloop

**Chapter:** [[book/chapters/09-trust-and-decision-models]] · **Pillars:** evals and reliability, demo vs production
**Related:** [[notes/what-is-jev]] · [[notes/secure-agents]] · [[notes/multi-agent-systems]] · [[research/problem-with-jev]] · [[posts/problem-with-jev]]

## Summary
A security view of Jev. LLMs at least give you text to inspect, challenge or have another model review. Jev gives a structured decision and a probability ('contain host, 97%'), but confidence is not evidence and not proof. The input and the model are part of the attack surface: altered logs, manipulated metadata, poisoned training data or a weak workflow can produce a confidently wrong decision. Incident response needs observability: what came in, what changed, which rules fired, what data was used, and why. TypeSafe's own advice helps: break one big question into smaller ones (was this activity authorized?), giving more observable steps. The subtle risk is a compromised model that drifts, say 1% more likely to approve the bad thing, while trust grows. Answer: treat the AI as untrusted and surround it with controls: input validation, independent signals, log audits, drift and anomaly detection, human escalation with independent verification, and never let Jev be the only thing that knows what happened.

## Key ideas
- **LLMs give text to inspect; decision models give a number.** Different observability problem.
- **Confidence ≠ evidence ≠ proof.**
- **Garbage in, confident garbage out:** inputs and model are attack surface.
- **Decompose the question** into smaller verifiable steps.
- **Silent drift:** 1% more approvals of the bad thing, hidden by growing trust.
- **Zero trust for AI:** untrusted component, independent controls, human escalation.
- **'Verify, then trust.'**

## Diagrams
```mermaid
flowchart LR
  IN[Inputs: logs, metadata] --> V[Input validation + independent signals]
  V --> J[Jev decision + probability]
  J --> A[Audit log + drift detection]
  A --> R{High risk?}
  R -->|yes| H[Human + independent verification]
  R -->|no| ACT[Act]
```

## Notable quotes
- "Confidence isn't necessarily evidence" [▶ 3:27](https://www.youtube.com/watch?v=_yO_Q7qo0HQ&t=207s)
- "confident garbage out" [▶ 5:19](https://www.youtube.com/watch?v=_yO_Q7qo0HQ&t=319s)
- "I would treat the AI itself as an untrusted component" [▶ 10:42](https://www.youtube.com/watch?v=_yO_Q7qo0HQ&t=642s)
- "Verify. Then trust" [▶ 8:26](https://www.youtube.com/watch?v=_yO_Q7qo0HQ&t=506s)

## Mahdi's angle (needs [FILL])
- For AI-driven actions in your org, could you reconstruct why a decision was made? [FILL]

Source: [[sources/problem-with-jev]] · Back to [[book/outline]]
