---
title: "Let's integrate AI Agents in Event-Sourced Systems"
speaker: [Divakar Kumar]
company: FlyersSoft
date: 2026-07-29
url: https://www.youtube.com/watch?v=o6U_2vd967Y
batch: "GTM & Event-Driven Agents"
format: talk + POC demo (~21 min)
tags: [event-sourcing, ddd, bounded-contexts, saga-orchestration, cdc, projections, fraud-detection, fan-out-agents, verdict-agent, latency-sla]
transcript: youtube-transcript-api (timestamped)
---
Up: [[GTM & Event-Driven Agents]]

# Let's integrate AI Agents in Event-Sourced Systems — Divakar Kumar (FlyersSoft)

Coverage (audit 2026-11-07): all 561 caption segments, 0:01–21:36, read end to end from the saved JSON.

## TL;DR
- The problem is real-time fraud detection. The speaker's own laptop purchase (about $3,500) was declined twice, and customer service couldn't explain why.
- Tier 1, the existing rule engine plus a vendor ML risk score, stays in place. **Tier 2 agents handle only the "gray zone"** between the approve and block thresholds.
- Data sits in DDD bounded contexts (transaction, accounts/KYC, device, payment). Events flow via CDC (Cosmos DB change feed) and a message broker into worker processes, then into a **projection / semantic layer** (materialized view) that the agent tools read.
- Inside the saga orchestrator, a **fan-out** to a risk-analyzer agent and a behavior-analyzer agent feeds a third **verdict agent**. The verdict is published as an event and the saga continues.
- Constraints: short-term in-memory memory because of a "sub 500 milliseconds" SLA, and explicit loop-stop metrics.

## The problem
Static rules are hard to maintain as fraudsters adapt, and both rules and ML lack enough real-time, cross-domain context. "few of the transaction like goes under the gray zone area" ([4:41](https://youtu.be/o6U_2vd967Y?t=281)). Bounded contexts don't share data directly.

## Solution architecture
```mermaid
flowchart LR
  subgraph Contexts[Bounded contexts]
    TX[Transaction<br/>event-sourced, Cosmos DB]
    AC[Accounts: KYC, age]
    DV[Device: fingerprints, IP, location]
    PY[Payment: chargebacks]
  end
  TX -->|change feed / CDC| W[Worker processes]
  AC & DV & PY -->|message broker| W
  W --> SL[(Projection / semantic layer<br/>materialized view)]
  E[TransactionCreated event] --> O[Saga orchestrator]
  O --> T1[Tier 1: rules + ML risk score]
  T1 -- gray zone --> T2
  subgraph T2[Tier 2 agentic]
    RA[Risk analyzer<br/>fraud history, device trust, business rules]
    BA[Behavior analyzer<br/>transaction patterns]
    RA & BA --> VA[Verdict agent]
  end
  SL --> RA & BA
  VA -->|verdict event| MB[Message broker] --> PY
```
- Event sourcing: "we are not mutating the state, but instead like we are appending all the events" ([9:18](https://youtu.be/o6U_2vd967Y?t=558)). Read models cover timelines, customer information and a fraud-indicator risk view.
- Other teams don't use event sourcing, so they integrate through broker events instead ([10:21](https://youtu.be/o6U_2vd967Y?t=621)).
- Why a third agent: using metrics alone in the verdict "is again going back to the same criteria" as rules, with "many false positive cases" ([15:00](https://youtu.be/o6U_2vd967Y?t=900)).
- The POC demo used synthetic data. The serverless DB was slow to wake, so the final verdict wasn't shown live ([20:24](https://youtu.be/o6U_2vd967Y?t=1224)).

## Additional source detail (audit)
- **The decline story** ([1:02](https://youtu.be/o6U_2vd967Y?t=62)–[2:40](https://youtu.be/o6U_2vd967Y?t=160)): he waited for a sale, and two attempts failed. Before the third, customer service called to verify, but couldn't say why the transaction was blocked. Either the rule engine or the ML engine had decided, perhaps based on a threshold over his transaction history. The speaker himself raises the obvious objection, that agents are non-deterministic too. His answer: the earlier systems lacked real-time, cross-domain context.
- **Vendor ML** ([4:05](https://youtu.be/o6U_2vd967Y?t=245)–[4:40](https://youtu.be/o6U_2vd967Y?t=280)): they shared transaction history and features with a third-party provider, which trained a model that returns a risk score used to approve or block.
- **Transaction-context events** ([8:20](https://youtu.be/o6U_2vd967Y?t=500)–[9:00](https://youtu.be/o6U_2vd967Y?t=540)): `TransactionCreated` is the domain event that starts everything. Integration events from other contexts include transaction rejected, payment approved and payment rejected.
- **Agent anatomy** ([11:05](https://youtu.be/o6U_2vd967Y?t=665)–[13:10](https://youtu.be/o6U_2vd967Y?t=790)): a language model (not necessarily large: an SLM or open model works), tools (external APIs or application-layer methods) and memory. The agent decomposes the task and loops until the goal is reached or a metric threshold breaks the loop, to avoid infinite loops.
- **Tool detail** ([15:20](https://youtu.be/o6U_2vd967Y?t=920)–[17:40](https://youtu.be/o6U_2vd967Y?t=1060)): the risk analyzer uses fraud history and device-trust tools over the semantic layer, plus business-rule tools migrated from the old rule engine. The behavior analyzer has two transaction-pattern plugins. The projection holds denormalized counts, average amounts and recent transactions; device trust score, location history and IPs; account status, KYC status and account age; and recent payments.
- **Verdict options** ([14:43](https://youtu.be/o6U_2vd967Y?t=883)–[15:00](https://youtu.be/o6U_2vd967Y?t=900)): a metric, an `if` in application code, or another agent. They chose an agent because metrics recreated rule-engine false positives.
- **Portability** ([18:20](https://youtu.be/o6U_2vd967Y?t=1100)–[18:45](https://youtu.be/o6U_2vd967Y?t=1125)): any event store works, relational or NoSQL. What matters is building the semantic layer.

## Numbers (speaker claims)
| Claim | Value | Source |
|---|---|---|
| Laptop price | "around like $3,500" | [1:02](https://youtu.be/o6U_2vd967Y?t=62) |
| Latency SLA | "sub 500 milliseconds" | [12:24](https://youtu.be/o6U_2vd967Y?t=744) |
| Rule engine age | "like uh 5 years before" | [3:06](https://youtu.be/o6U_2vd967Y?t=186) |
No fraud precision or recall results are given.

## What failed / tried first
- The static rule engine (maintenance burden).
- The vendor ML model (thresholds leave a gray zone and give no explanation).
- A metric-only verdict (false positives).

## Lessons
- Add agents *beside* existing systems for the uncertain slice only; don't replace what works.
- Agents need context. Build a denormalized semantic layer from domain events rather than giving agents direct cross-context access.
- Use short-term memory when latency SLAs are tight.
- Define explicit stop conditions to avoid infinite loops.
- Publish agent decisions as events so the saga and audit trail stay intact.

## Quotes
- "the real value that you could bring out of these AI agents is like when you start to apply these into your business workflows" ([0:32](https://youtu.be/o6U_2vd967Y?t=32))
- "our thought process is not to exclude the systems that we already had" ([5:14](https://youtu.be/o6U_2vd967Y?t=314))
- "you should be really careful on avoiding this infinite loop" ([12:56](https://youtu.be/o6U_2vd967Y?t=776))

## Tools and companies
Cosmos DB (event store, change feed), message broker, saga orchestration, DDD, SLMs or open models as an option, FlyersSoft.

## Q&A
None (offline).

## Our analysis: layered context for Mahdi
- **Reliable AI:** tier 1 deterministic, tier 2 agent for the gray zone is a low-risk adoption pattern. Explainability was the original pain, and the talk doesn't show how verdicts are explained to customer service.
- **Software factory:** events into projections into agent tools is a clean way to feed agents in event-driven systems. Pairs with [[Brains vs Hands - How to Run AI Agents Safely in Production]].
- **Personal brand:** a bridge from DDD and event sourcing to agents appeals to backend architects.
- **Founder:** health-app risk flags can use the same tiering: rules first, an agent only for ambiguous cases, a human for the final call.
- **Caution:** whether a three-LLM fan-out fits inside a 500 ms budget isn't demonstrated.

## Key concepts
[[Event sourcing]] · [[Bounded context]] · [[Saga orchestration]] · [[Projection layer]] · [[Gray-zone routing]] · [[Fan-out agents]] · [[Verdict agent]]

## Open questions
- What is the measured latency and accuracy of Tier 2? (not stated)
- How is each verdict explained? (not covered)

## References
- Talk: https://www.youtube.com/watch?v=o6U_2vd967Y
