---
tags: [ai-engineer, production-agents, control-plane, agent-payments, application-layer, aiDotEngineer-2026]
source: https://www.youtube.com/@aiDotEngineer/videos
batch: 66
parent: Inference, Infra & Hardware
videos: 12
notebook: a7ebd354-066f-4ec8-b0f2-5a6d71eb479a
updated: 2026-11-04
---

# Deploying AI Apps at Scale

## TL;DR
- **The bottleneck is reliability, not intelligence.** Long-running, stateful, probabilistic agents run on infrastructure built for short-lived deterministic web services (the "great mismatch", Meta).
- **Models propose, policy approves, gateways enforce.** An agent control plane becomes the operating system for agents.
- **Payments must be deterministic:** discovery can be non-deterministic, but authorization, rate limits and holds run synchronously on the hot path before spend. Stripe uses shared payment tokens and the machine payments protocol.
- **Agents are both builders and users of software,** which makes previously uneconomic software viable. Vercel's stack includes Chat SDK and Just Bash.
- **Buy the business:** acquiring trusted service firms bypasses legacy adoption friction (Long Lake).
- 6 of 12 talks covered, 6 skipped.

## Key ideas

### 1. Deterministic shells around probabilistic cores
Related: [[Agent Runtimes & Architecture]], [[Guardrails & Compliance]].

### 2. Production observability and governance
Automated tests caught dozens of PII breaches. Related: [[Agent Observability]].

### 3. Agentic payments
Pre-flight authorization like banking. Related: [[Agent Payments & Commerce]].

### 4. The new application layer
Sandboxed interpreters, with the harness separated from generated code. Related: [[Agent Sandboxes & Harnesses]].

### 5. AI via M&A
Own customer relationships and accountability.

```mermaid
flowchart LR
  LLM[Model: proposes] --> POL[Policy engine: approves]
  POL --> GW[Execution gateway: enforces]
  GW --> PAY{Payment?}
  PAY -->|sync pre-flight: auth, limits, holds| RAIL[Shared payment token / MPP]
  PAY -->|no| TOOL[Sandboxed tool / Just Bash]
  CP[Agent control plane: state, retries, tracing] -.-> LLM & GW
```

## Shared themes and disagreements
- **Shared:**
  - The focus moves from intelligence to reliability.
  - Isolate probabilistic planning from deterministic execution.
  - Infrastructure is the differentiator as models commoditize.
- **Disagreement: software vs. services.** Ubl builds cloud-native tools; Naidu says tools hit a wall in traditional industries and acquires services firms.
- **Disagreement: emphasis.** Developer primitives (sandboxes, SDKs) vs. ledgers, decision waterfalls and payment gateways.

## Per-video notes
> Speakers and dates come from the metadata. Gemini spellings: "Sandy" = Sandipan Bhaumik, "Dishant Gupta" = Nishant Gupta, "Pratik" = Prathik Naidu, "VO3.1 Light" = Veo 3.1 Lite (as transcribed).

### [The New Application Layer](https://www.youtube.com/watch?v=XKup1pj-34M)
- **Speaker:** Malte Ubl (Vercel) · **Date:** 2026-04-20
- Agents become both builders and users of software.
- Vibe-coding stack: Chat SDK and Just Bash (fast-starting TypeScript sandbox interpreter).
- Agents expand the software market by making cost-prohibitive software viable.
- Separate harness execution from generated code.
- **Keywords:** application layer, Just Bash

### [Build & deploy AI-powered apps](https://www.youtube.com/watch?v=G_bHFmEAarM)
- **Speaker:** Paige Bailey (Google DeepMind) · **Date:** 2026-04-29
- Demo tour, including Genie 3 world models.
- AI Studio full stack: databases, OAuth, one-click Cloud Run; Gemma 4; low-cost Veo 3.1 video.
- Live video, YouTube URLs and Drive files go into Gemini with Search grounding.
- Open-source Pupper robot on Raspberry Pi with Gemini object detection.
- **Keywords:** AI Studio, Gemma 4, Genie 3

### Lessons from Trillion Token Deployments at Fortune 500s ([video](https://www.youtube.com/watch?v=X6NShR2ccOg))
- **Speaker:** Alessandro Cappelli (Adaptive ML) · **Date:** 2026-05-12
- Not covered in Gemini's answer (title only).

### [Building safe Payment Infrastructure for the autonomous economy](https://www.youtube.com/watch?v=KLSuFPj2ld0)
- **Speaker:** Steve Kaliski (Stripe) · **Date:** 2026-06-06
- Agents and robots spend and receive money.
- Discovery is non-deterministic; credentials and checkout are deterministic.
- Shared payment tokens, machine payments protocol, spend limits.
- Authorization, rate limits and holds run synchronously before consumption.
- **Keywords:** machine payments, hot-path authorization

### [The Production AI Playbook: Deploying Agents at Enterprise Scale](https://www.youtube.com/watch?v=ObTPqBGsEbA)
- **Speaker:** Sandipan Bhaumik (Databricks) · **Date:** 2026-06-18
- A playbook from B2B and regulated industries.
- The observability gap between demo and production erodes ROI and trust.
- Governance: automated testing caught dozens of PII breaches.
- Multi-agent state management and fault tolerance.
- **Keywords:** observability gap, governance

### [Deterministic Infra for Non-Deterministic AI Agents](https://www.youtube.com/watch?v=APh1Vx0oLmQ)
- **Speaker:** Nishant Gupta (Meta Superintelligence Labs) · **Date:** 2026-06-28
- Reliability, not intelligence, is the challenge.
- "Great mismatch": stateful agents on web-service infrastructure.
- Models propose, policy approves, gateways enforce.
- The agent control plane as an OS.
- **Keywords:** control plane, great mismatch

### WTF Is the Context Layer? The Missing Infrastructure for Production Agents ([video](https://www.youtube.com/watch?v=8G_1-3IO4ZQ))
- **Speaker:** Prukalpa Sankar · **Date:** 2026-07-14
- Not covered in Gemini's answer (title only).

### How Web Data Infrastructure Powers the Next Generation of AI ([video](https://www.youtube.com/watch?v=1UmZHb_E_SM))
- **Speaker:** Patricija Žemaitytė (Oxylabs) · **Date:** 2026-08-14
- Not covered in Gemini's answer (title only).

### Building GTM AI Agents: Lessons from Deploying to 6,000 Users ([video](https://www.youtube.com/watch?v=DrTdD-ttjCY))
- **Speaker:** Sait Izmit (Snowflake) · **Date:** 2026-08-26
- Not covered in Gemini's answer (title only).

### Every AI Company Is Accidentally Building a Bank ([video](https://www.youtube.com/watch?v=cf2IhzqeQH4))
- **Speaker:** Dor Sasson (Stigg) · **Date:** 2026-10-07
- Not covered in Gemini's answer (title only).

### Your AI Isn't the Problem. Your Infrastructure Is. ([video](https://www.youtube.com/watch?v=Wb2v9Phhnns))
- **Speaker:** Jiachen Jiang (Coder) · **Date:** 2026-10-14
- Not covered in Gemini's answer (title only).

### [Buy, Build, Deploy: Using M&A to Drive AI Transformation](https://www.youtube.com/watch?v=J7n3WJnFTto)
- **Speaker:** Prathik Naidu (Long Lake) · **Date:** 2026-10-19
- Selling narrow agents into 20-year-old systems and security reviews is hard.
- Acquire trusted service businesses end to end.
- Intelligence is cheap; judgment, accountability and relationships are not.
- Immediate P&L impact and higher revenue per employee.
- **Keywords:** AI roll-up, services

## Glossary
| Term | Definition |
|---|---|
| Agent control plane | Scheduling, policy, memory and monitoring layer for agents |
| Observability gap | Demo vs. production behavior difference |
| Machine payments protocol | Agents settle payments during tool calls |
| Decision waterfall | Synchronous checks of permissions, limits and plan before acting |
| Shared payment token | Scoped credential agents use instead of raw card data |

## Background and context
- **Agentic Commerce Protocol:** its site calls ACP "an open standard for programmatic commerce flows between buyers, AI agents, and businesses", open source under Apache 2.0, with businesses remaining "the merchant of record" ([agenticcommerce.dev](https://www.agenticcommerce.dev/)).

## References
- Videos linked above (12).
- https://www.agenticcommerce.dev/
- Gemini notebook `a7ebd354-066f-4ec8-b0f2-5a6d71eb479a` (Nabat account)
- Index: [[README]]
