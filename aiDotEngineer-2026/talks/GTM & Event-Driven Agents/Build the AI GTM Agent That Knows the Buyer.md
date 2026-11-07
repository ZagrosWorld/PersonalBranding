---
title: "Build the AI GTM Agent That Knows the Buyer"
speaker: [Dr. Sajjan Kanukolanu]
company: Position2 (Position Squared)
date: 2026-07-19
url: https://www.youtube.com/watch?v=ltv-L5oMPIs
batch: "GTM & Event-Driven Agents"
format: talk + dashboard demo (~26 min)
tags: [gtm, b2b, buyer-intelligence, context-graph, visitor-identification, icp, knowledge-base, routing, linkedin-signals, alert-fatigue]
transcript: youtube-transcript-api (timestamped)
---
Up: [[GTM & Event-Driven Agents]]

# Build the AI GTM Agent That Knows the Buyer — Dr. Sajjan Kanukolanu (Position²)

## TL;DR
- B2B buyers arrive late-stage, so a chat window that asks "How can I help you?" moves you backwards.
- Bolting AI onto old GTM stacks fails. Three problems have to be solved together: AI that knows the buyer, integration of signals, and an AI-core architecture.
- There are three layers:
  - **Signals**: CRM, enrichment of anonymous visitors, LinkedIn engagement and job changes.
  - **Buyer intelligence**: knowledge base, ICP scoring, context builder, routing logic.
  - **Action**: personalised chat, rep alerts, CRM context updates, sequence triggers.
- A per-buyer **context graph** links person → account → buying committee → deal.
- The agents form a chain: multi-source identification → enrichment → ICP filter agent (checks the KB) → match agent (checks the CRM) → action agent (Slack alert with a draft email, email, LinkedIn).
- What breaks: ICP drift, alert fatigue, the identity ceiling, and human approval friction.

## The problem
"by the time the buyer reaches you, the decision is mostly made" ([0:00](https://youtu.be/ltv-L5oMPIs?t=0)). Generic chat openers are "questions that actually move you backwards" ([5:15](https://youtu.be/ltv-L5oMPIs?t=315)).

## Solution architecture
```mermaid
flowchart LR
  V[Anonymous visit] --> ID[Identification: several tools, consolidate + dedupe]
  ID --> EN[Enrichment]
  EN --> ICP[ICP filter agent<br/>vs knowledge base: industry, geo, size, persona]
  ICP -->|qualified accounts| MA[Match agent vs CRM<br/>warm / hot?]
  MA --> AA[Action agent per person or buying committee]
  AA --> SL[Slack alert + draft email for rep]
  AA --> EM[Email sequence]
  AA --> LI[LinkedIn outreach]
  AA --> CH[Personalised chat: name, resume last conversation]
  KB[(Knowledge base: product, ICPs, personas, playbooks)] --> ICP
  CG[(Context graph: person - account - committee - deal)] --> MA & AA
  OUT[Wins / losses / replies] -.flywheel.-> KB
```
- Social signals: when an exec sponsor moves to a company that's not on your list, add that company and make them your champion there ([7:21](https://youtu.be/ltv-L5oMPIs?t=441)).
- Why the context graph matters: "without it, you don't know which account is a priority" ([12:38](https://youtu.be/ltv-L5oMPIs?t=758)).
- "These tools change all the time for us, but not necessarily the architecture" ([14:14](https://youtu.be/ltv-L5oMPIs?t=854)).

## Numbers (speaker / cited claims)
| Claim | Value | Source |
|---|---|---|
| Position² scale (as of June 2026) | "75-plus AI agents", "18-plus vertical knowledge bases", "800-plus runs per month" | [0:32](https://youtu.be/ltv-L5oMPIs?t=32) |
| Buyers using GenAI for research | "94%" (attributed to "Forrester 2026 research") | [3:40](https://youtu.be/ltv-L5oMPIs?t=220) |
| Prefer a rep-free experience | "67%" | [4:11](https://youtu.be/ltv-L5oMPIs?t=251) |
| Deals to the pre-contact list | "80%" | [4:11](https://youtu.be/ltv-L5oMPIs?t=251) |
| Buying time spent with vendors | "only 17%" | [4:11](https://youtu.be/ltv-L5oMPIs?t=251) |
| Demo: identified visitors | "about 3,000 odd people" from "about 280 different accounts" | [18:18](https://youtu.be/ltv-L5oMPIs?t=1098) |
| Demo: LinkedIn | "about 100 people" from "73 different companies", "eight different posts" | [19:53](https://youtu.be/ltv-L5oMPIs?t=1193) |
| Identity ceiling | company identification about 70%+; individual "only about 15 to 20%" | [22:28](https://youtu.be/ltv-L5oMPIs?t=1348) |
| Edit-time threshold | over "30 seconds" per AI draft means "a dead initiative" | [24:01](https://youtu.be/ltv-L5oMPIs?t=1441) |
Only the 94% figure is explicitly attributed to Forrester; the sources of the 67%, 80% and 17% figures are not stated. We have not verified any of them.

## What failed / tried first
Bolting AI onto existing GTM workflows, and generic chatbot greetings.

## Lessons (speaker's four pitfalls and four takeaways)
- **ICP drift:** retrain agents "every quarter" with closed-won and closed-lost data.
- **Alert fatigue:** if everything is hot, reps stop trusting the system.
- **Identity ceiling:** plan outreach around about 15–20% individual identification, and keep testing vendors.
- **Human bottleneck:** make approval one click.
- **Takeaways:** start with identity; score fit and intent separately; keep the policy engine auditable and adjustable by GTM staff; let the flywheel compound.

## Quotes
- "many GTM teams try to bolt AI onto their existing stack or existing processes and workflows. And therein lies the problem." ([1:04](https://youtu.be/ltv-L5oMPIs?t=64))
- "If everything is flagged as hot to a sales rep, they would stop acting" ([21:57](https://youtu.be/ltv-L5oMPIs?t=1317))
- "every send, every reply, and every closed deal should make the model smarter" ([25:33](https://youtu.be/ltv-L5oMPIs?t=1533))

## Tools and companies
Position² "Intelligence" platform, HubSpot, LinkedIn, Slack, CRM, enrichment and de-anonymisation vendors (not named), Forrester.

## Q&A
None.

## Our analysis: layered context for Mahdi
- **Reliable AI:** score fit and intent separately, plus an auditable policy engine, is good decision hygiene for any routing agent.
- **Software factory:** the chain identify → filter (KB) → match (CRM) → act is an agent pipeline where each stage can be tested; it rhymes with Cloudflare's draft → verify → tone ([[How AI Agents Let GTM Teams Scale]]).
- **Personal brand:** track LinkedIn engagement signals on your own posts the same way, as a feedback loop.
- **Founder:** startup GTM should plan around the identity ceiling; most visitors stay anonymous.
- **Caution:** visitor de-anonymisation has privacy and consent implications (GDPR) that the talk doesn't address.

## Key concepts
[[Buyer intelligence]] · [[Context graph]] · [[ICP drift]] · [[Alert fatigue]] · [[Identity ceiling]] · [[GTM flywheel]]

## Open questions
- What are the conversion results from the system? (not stated)
- What privacy and consent handling is used for de-anonymisation? (not covered)

## References
- Talk: https://www.youtube.com/watch?v=ltv-L5oMPIs
