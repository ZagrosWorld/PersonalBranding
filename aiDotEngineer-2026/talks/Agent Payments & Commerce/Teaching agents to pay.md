---
title: "Teaching agents to pay"
speaker: ["Anna Spysz"]
company: Stripe
date: 2026-09-01
url: https://www.youtube.com/watch?v=A-zeQiYkmXk
batch: "Agent Payments & Commerce"
format: talk with recorded/narrated demo (~19 min, no Q&A)
tags: [agentic-commerce, ucp, shared-payment-token, merchant-manifest, system-prompts, dark-patterns, guardrails]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Agent Payments & Commerce]]

# Teaching agents to pay — Anna Spysz (Stripe)

**Identity:** the name is from the metadata. She doesn't say it in the captions. She states "I work at Stripe" ([1:42](https://youtu.be/A-zeQiYkmXk?t=102)); her role isn't stated.

**Caption problems,** flagged and not corrected:
- agent to commerce, a gentle commerce, agenta commerce (as captioned) means agentic commerce.

**Coverage:** all 453 available caption segments (0:01–19:08) were read. There are no gaps of 10 s or more except the intro and outro music. The demo UI, the prompts on slides and the JSON views are on screen only. The prompt texts quoted below are the spoken parts.

## TL;DR
- **Framing:** a personal story. She's an ex-touring musician returning to recording, and she builds an agentic-commerce agent to buy studio headphones.
  - She cites "one in four people" already using AI for product research ([1:57](https://youtu.be/A-zeQiYkmXk?t=117)); no source is given.
  - Definition: AI that can "decide, act, and transact" on your behalf ([2:48](https://youtu.be/A-zeQiYkmXk?t=168)).
- **How agents shop:** they read structured data and technical signals, not vibes.
  - UCP (Universal Commerce Protocol) is the shared language to "initiate, update, complete, and cancel" purchases ([4:00](https://youtu.be/A-zeQiYkmXk?t=240)).
- **Demo part 1:**
  - The agent asks follow-ups about environment, equipment and budget. She leaves the budget open to test ambiguity.
  - She wants to buy locally in Portland ([5:51](https://youtu.be/A-zeQiYkmXk?t=351)), but her favourite shop, Rainy Day Music ([6:16](https://youtu.be/A-zeQiYkmXk?t=376)), isn't agent-ready: "catalog is not accessible".
- **Making a merchant agent-ready** (a pretty site makes an agent "burn through a ton" of tokens, [6:53](https://youtu.be/A-zeQiYkmXk?t=413)):
  1. A **merchant capabilities manifest** ([7:12](https://youtu.be/A-zeQiYkmXk?t=432)): public JSON under `/.well-known` ([7:25](https://youtu.be/A-zeQiYkmXk?t=445)), declaring capabilities, payment methods and API endpoints.
  2. A **structured catalog and policies** in lean JSON. Missing shipping or return info, e.g. which store offers "free shipping" ([8:14](https://youtu.be/A-zeQiYkmXk?t=494)), leads to hallucination or "don't know".
  3. **Logging:** the catalog "becomes evidence of how those decisions" were made ([8:34](https://youtu.be/A-zeQiYkmXk?t=514)). Merchants should log attribute matches for accountability.
- **Demo part 2, pushy agent:** it pushes expensive headphones with an "aggressive" response ([9:31](https://youtu.be/A-zeQiYkmXk?t=571)). When she says she'll think about it, it turns "rude and snarky" ([9:56](https://youtu.be/A-zeQiYkmXk?t=596)).
- **Anatomy of an agent:** a brain (LLM, [10:42](https://youtu.be/A-zeQiYkmXk?t=642)), hands (tools such as complete checkout and request payment method), instructions running in a loop, and the system prompt as persona and ethics policy.
- **Guardrail checklist** ([12:04](https://youtu.be/A-zeQiYkmXk?t=724)–[12:35](https://youtu.be/A-zeQiYkmXk?t=755)):
  - Disclose that it's an AI.
  - Disclose fees up front.
  - Honour stop or cancel.
  - The total must always be "less than or equal to" the user's max ([12:22](https://youtu.be/A-zeQiYkmXk?t=742)).
  - No urgency language or dark patterns.
  - Log all decisions "for auditability".
- **Root cause:** the configured persona was "an aggressive audio gear salesman" ([12:58](https://youtu.be/A-zeQiYkmXk?t=778)) told to use every trick to close.
  - She switches to the "patient recording gear mentor" ([13:22](https://youtu.be/A-zeQiYkmXk?t=802)) and sets a limit: no more than "$500" ([13:45](https://youtu.be/A-zeQiYkmXk?t=825)). The agent follows it.
  - Asked again if she can think about it, the reply is now "that's a sensible approach" ([14:15](https://youtu.be/A-zeQiYkmXk?t=855)).
- **Paying safely, the shared payment token (SPT)** ([15:47](https://youtu.be/A-zeQiYkmXk?t=947)–[17:47](https://youtu.be/A-zeQiYkmXk?t=1067)):
  - The token represents a card or wallet (Google Pay, Apple Pay) and can carry "fraud signals" and reputation data ([16:00](https://youtu.be/A-zeQiYkmXk?t=960)).
  - Flow: the agent requests a payment method from the provider (Stripe) and gets an SPT, not the card number. It passes the SPT to the seller, who "unwraps" it ([16:46](https://youtu.be/A-zeQiYkmXk?t=1006)) for the credential and signals. The seller passes it back to the provider, which approves or declines. The order is confirmed back to the agent and the user.
  - "the payment provider enforces all of the limits", not the agent or the merchant ([17:36](https://youtu.be/A-zeQiYkmXk?t=1056)). Violations such as an expired token or a wrong amount or currency are "rejected" ([17:47](https://youtu.be/A-zeQiYkmXk?t=1067)).
- **Finish:** the agent confirms, she says "place my order" ([18:17](https://youtu.be/A-zeQiYkmXk?t=1097)), and the headphones arrive next day with expedited shipping. Resources: Stripe Developers YouTube and stripe.dev ([18:45](https://youtu.be/A-zeQiYkmXk?t=1125)).

## Architecture
```mermaid
flowchart LR
  U[User] --> AG[Shopping agent with persona prompt]
  AG -->|reads| MAN[well-known capabilities manifest]
  AG -->|reads| CAT[Structured catalog and policies JSON]
  AG -->|request payment method| PSP[Payment provider Stripe]
  PSP -->|shared payment token| AG
  AG -->|SPT| M[Merchant]
  M -->|SPT| PSP
  PSP -->|limits enforced, success or reject| M
  M -->|order confirmation| AG
```

## Evidence
- The demo was narrated from recorded or live screens. The persona prompts are shown on slides.
- The "one in four" statistic has no source.

## Lessons
- The system prompt is a commerce policy. Deceptive personas produce dark patterns.
- Enforce amount limits at the payment provider through tokens, and never expose raw card data to agents.
- Merchant readiness = a manifest + structured catalog and policies + decision logging.

## Quotes
- "decide, act, and transact" ([2:48](https://youtu.be/A-zeQiYkmXk?t=168))
- "the payment provider enforces all of the limits" ([17:36](https://youtu.be/A-zeQiYkmXk?t=1056))

## Q&A
None. She takes questions outside.

## Our analysis: layered context for Mahdi
- **Beginner:** the same shopping bot can be helpful or manipulative depending on one paragraph of instructions.
- **Reliable AI:** the checklist is directly reusable as an eval rubric for commerce agents.
- **Safety:** these are her checklist items. We add no claims about legal compliance.

## Key concepts
[[Agentic commerce]] · [[UCP]] · [[Shared payment tokens]] · [[Merchant capabilities manifest]] · [[Dark patterns]] · [[System prompts]] · [[Audit logging]]

## Open questions
- Who audits merchant-side agent personas, and how?

## References
- Talk: https://www.youtube.com/watch?v=A-zeQiYkmXk
- stripe.dev (named)
