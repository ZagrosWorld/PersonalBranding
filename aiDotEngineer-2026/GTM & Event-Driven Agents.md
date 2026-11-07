---
tags: [ai-engineer, agents, gtm, event-driven, agent-auth, evals, aiDotEngineer-2026]
source: https://www.youtube.com/@aiDotEngineer/videos
batch: 03
parent: Agents in Production
videos: 11
notebook: 27bbd96c-9aca-4cbc-a310-5f5ae0693084
updated: 2026-11-07
---

# GTM & Event-Driven Agents

## TL;DR
- In go-to-market (GTM), AI has to be the core of the architecture, not bolted on. Buyers now research with GenAI before ever talking to a vendor.
- Production agents need cages: gates, permission ceilings, scoped tokens and human escalation, not unbounded autonomy.
- Measure agents like employees: containment rate alone misleads, and performance drifts, so re-test continuously.
- Agents are becoming users of your app. Identity assertions (ID-JAG) and agent-scoped tokens replace sign-up forms and raw API keys.
- Moving agents from laptops into CI/CD (GitHub Actions + OpenTelemetry) makes cost and behavior observable.

## Talk notes
> 11 talks · all 11 transcripts fetched; each talk has a deep note in `talks/GTM & Event-Driven Agents/`.

| Talk | Speaker | Note |
|---|---|---|
| Build the AI GTM Agent That Knows the Buyer | Dr. Sajjan Kanukolanu, Position2 (Position Squared) | [[Build the AI GTM Agent That Knows the Buyer]] |
| Let's integrate AI Agents in Event-Sourced Systems | Divakar Kumar, FlyersSoft | [[Let's integrate AI Agents in Event-Sourced Systems]] |
| How AI Agents Let GTM Teams Scale | Justin Joyce, Cloudflare | [[How AI Agents Let GTM Teams Scale]] |
| Tribal Dungeons of Global Shipping: AI Agents at Global Scale | Dmitry Buykin, Maersk | [[Tribal Dungeons of Global Shipping - AI Agents at Global Scale]] |
| Loophole: Adversarial Agents To Stress Test Your Morality | Brendan Rappazzo, Morgan Stanley | [[Loophole - Adversarial Agents To Stress Test Your Morality]] |
| Brains vs Hands: How to Run AI Agents Safely in Production | Viren Baraiya | [[Brains vs Hands - How to Run AI Agents Safely in Production]] |
| From Your Laptop to the Pipeline: Scaling Custom Agents with GitHub Copilot | Jose Palafox, GitHub | [[From Your Laptop to the Pipeline - Scaling Custom Agents with GitHub Copilot]] |
| We Let Our Financial Planners Write the Agents | Matthew Ragone, Range | [[We Let Our Financial Planners Write the Agents]] |
| Containment Is Lying to You: Measuring AI Agents Like Employees | Druid AI | [[Containment Is Lying to You - Measuring AI Agents Like Employees]] |
| AI Agents Cut 3-Day Portfolio Builds to Minutes | Jack McDonald, Apollo & Michael Manapat, Rowspace | [[AI Agents Cut 3-Day Portfolio Builds to Minutes]] |
| How to Let AI Agents Sign Up for Your App Safely | Isabelle Williams, WorkOS | [[How to Let AI Agents Sign Up for Your App Safely]] |

## Key ideas

### 1. Event-driven, AI-core GTM
Message brokers and multi-agent coordination (two agents test hypotheses, a third decides) keep data, account and agent layers in sync. Related: [[Durable Agents & Workflows]], [[Multi-Agent Architectures]].

### 2. Harnesses as cages
"The harness isn't there to give the agent more room; it's there to make dumb mistakes impossible." Classifiers, gates and HITL reviews act as hard limits. Related: [[Sandboxing & Human-in-the-Loop]], [[Guardrails & Compliance]], [[Harness Engineering & Agent Surfaces]].

### 3. Measuring agents like employees
Druid's 6-pillar reference model splits into configured and runtime groups, backed by governance. Agents drift, so re-test weekly on live traffic. Related: [[Evaluating Shipped Agents]], [[Agent Observability]].

### 4. Agents as users
Agents use identity assertions and scoped, revocable agent tokens, with audit trails. Related: [[Identity & AI UX]], [[Auth, Pricing & Securing OpenClaw]].

### 5. Adversarial agents for norms
One agent codifies your morals into law. Adversaries hunt for loopholes (immoral but legal) and overreach (moral but illegal). A judge auto-patches minor issues and escalates deep ones to you. Related: [[Eval Pitfalls & Model Behavior]].

```mermaid
flowchart TB
  U[Human / buyer] -->|delegates| AG[Agent]
  AG -->|ID-JAG / scoped token| APP[Your app API]
  AG --> H{Harness cage}
  H -->|gate pass| T[Composed internal tools]
  H -->|exception| HITL[Human review]
  T --> EV[(Event bus / broker)]
  EV --> AG
  AG --> OT[OpenTelemetry: cost, drift]
  OT --> M[Weekly re-test vs live traffic]
```

## Per-video notes
> Speakers and dates come from YouTube metadata. The Gemini answer covered 6 of the 11 videos; the rest are marked as such.

### [Build the AI GTM Agent That Knows the Buyer](https://www.youtube.com/watch?v=ltv-L5oMPIs)
- **Speaker:** Dr. Sajjan Kanukolanu (Position2) · **Date:** 2026-07-19
- GTM can't scale with AI bolted on; the architecture must have AI at its core.
- 94% of buyers use GenAI for research before contacting a vendor (speaker's figure), so they arrive late in the funnel.
- Data, account and agent layers have to stay synchronized.
- Message brokers plus multi-agent hypothesis evaluation handle sales and service workflows.
- **Keywords:** GTM, event-driven architecture, multi-agent

### [Let's integrate AI Agents in Event-Sourced Systems](https://www.youtube.com/watch?v=o6U_2vd967Y)
- **Speaker:** Divakar Kumar (FlyersSoft) · **Date:** 2026-07-29
- Not covered in the notebook answer.
- **Keywords:** event sourcing, agents

### [How AI Agents Let GTM Teams Scale](https://www.youtube.com/watch?v=Qw_tC68KKes)
- **Speaker:** Justin Joyce (Cloudflare) · **Date:** 2026-08-26
- Not covered in the notebook answer. Cloudflare is only listed as a mentioned company.
- **Keywords:** GTM, Cloudflare

### [Tribal Dungeons of Global Shipping: AI Agents at Global Scale](https://www.youtube.com/watch?v=dQ-_i1tZiws)
- **Speaker:** Dmitry Buykin (Maersk) · **Date:** 2026-08-29
- Turn tribal knowledge and screenshot-based SOPs into machine-executable preconditions, decision trees and identifiers.
- The harness makes dumb mistakes impossible: classifiers, gates and HITL are hard cages.
- Five moves: make work representable, execution bounded, behavior observable, correction cheap and improvement compound.
- Combine repeated sequences into composite tools so rollouts across hundreds of countries are safe. Avoid open MCP servers with thousands of unvetted tools.
- **Keywords:** SOPs, harness, composite tools, shipping ops

### [Loophole: Adversarial Agents To Stress Test Your Morality](https://www.youtube.com/watch?v=hOWU0KPUp1k)
- **Speaker:** Brendan Rappazzo (Morgan Stanley) · **Date:** 2026-09-14
- An open-source game: an agent codifies your morals into law, and adversaries search for loopholes and overreach.
- A judge agent auto-patches small inconsistencies and escalates contradictions to the human.
- Uses: personal data-privacy contracts, auditing terms of service (e.g. against Apple's ToS), simulating legislatures to stress-test bills.
- **Keywords:** adversarial agents, legal codification, auto-patching

### [Brains vs Hands: How to Run AI Agents Safely in Production](https://www.youtube.com/watch?v=NaOkR3VSfR4)
- **Speaker:** Viren Baraiya · **Date:** 2026-10-08
- Not covered in the notebook answer.
- **Keywords:** production safety, orchestration

### [From Your Laptop to the Pipeline: Scaling Custom Agents with GitHub Copilot](https://www.youtube.com/watch?v=b9UhZkKjX_A)
- **Speaker:** not named in metadata (GitHub) · **Date:** 2026-10-10
- Copilot surfaces: IDE, CLI (with remote steering from mobile), and an SDK for embedding agents in Slack or Teams.
- Agents are shared across teams through versioned repos that act as marketplaces.
- Running agents in GitHub Actions with OpenTelemetry fixes cost and observability gaps.
- Pipeline jobs handle maintenance, dedup, docs, PRDs and token-cost tracking (e.g. P90 cost spikes).
- **Keywords:** GitHub Copilot, CI/CD, OpenTelemetry, agent marketplace

### [We Let Our Financial Planners Write the Agents](https://www.youtube.com/watch?v=gpmze-6ueGU)
- **Speaker:** Matthew Ragone (Range) · **Date:** 2026-10-12
- Not covered in the notebook answer.
- **Keywords:** domain-expert-authored agents, fintech

### [Containment Is Lying to You: Measuring AI Agents Like Employees](https://www.youtube.com/watch?v=PwCSYy-oGsM)
- **Speakers:** Druid AI (Gemini names them "Michael" and co-founder "Dan"; unverified) · **Date:** 2026-10-12
- A 6-pillar reference model (configured vs. runtime groups, with governance on top).
- Agents drift, so re-test weekly on live traffic.
- Measure the work taken off employees' plates, not just containment.
- Druid's 2026 benchmark report gives containment by industry: financial services 80%, healthcare 87%, HR & IT 93%, higher education 99% (speaker figures).
- **Keywords:** containment rate, drift, benchmarks

### [AI Agents Cut 3-Day Portfolio Builds to Minutes](https://www.youtube.com/watch?v=BOWYujhIQuo)
- **Speakers:** Jack McDonald (Apollo) & Michael Manapat (Rowspace) · **Date:** 2026-10-16
- Not covered in the notebook answer.
- **Keywords:** finance agents, portfolio construction

### [How to Let AI Agents Sign Up for Your App Safely](https://www.youtube.com/watch?v=uTrY8slys0w)
- **Speaker:** Isabelle Williams (WorkOS) · **Date:** 2026-10-23
- Personal and corporate agents handle discovery, onboarding and tasks for users.
- Identity assertions (ID-JAG) skip PLG sign-up friction.
- Use scoped agent tokens instead of raw user tokens or API keys (WorkOS Agent Auth).
- Enterprise apps need permission ceilings, auditability and instant revocation.
- **Keywords:** ID-JAG, agent auth, PLG, revocation

## Shared themes and disagreements
- **Shared:** guardrails and cages, observability of cost and drift, and agent-first interfaces.
- **Disagreement:** universal MCP tool catalogs vs. tightly scoped internal tools (Maersk). Also autonomous CI agents vs. HITL-heavy finance and shipping workflows.

## Glossary
| Term | Definition |
|---|---|
| Containment rate | Share of interactions an agent finishes without human escalation |
| Drift | Agent performance degrading on changing live traffic |
| ID-JAG | Identity Assertion JWT Authorization Grant (IETF OAuth draft) |
| Tribal knowledge | Undocumented operational know-how that has to become an executable SOP |
| Adversarial agent framework | Agents with opposing goals stress-testing rules |
| OpenTelemetry | Vendor-neutral framework for traces, metrics and logs |

## Background and context
- **ID-JAG:** the IETF OAuth WG draft lets an app use an identity assertion to get an access token for a third-party API through the IdP the resource server already trusts for SSO, built on Token Exchange (RFC 8693) and the JWT grant profile (RFC 7523). It is informally called Cross-App Access (XAA) ([IETF draft-ietf-oauth-identity-assertion-authz-grant](https://datatracker.ietf.org/doc/draft-ietf-oauth-identity-assertion-authz-grant/)).
- The draft includes an appendix use case, "AI Agent using External Tools", and keeps the resource authorization server in control of which scopes it grants ([IETF draft](https://datatracker.ietf.org/doc/draft-ietf-oauth-identity-assertion-authz-grant/)).
- **OpenTelemetry** is an open-source, vendor-agnostic framework for generating, exporting and collecting traces, metrics and logs. It is a CNCF project formed by merging OpenTracing and OpenCensus ([opentelemetry.io](https://opentelemetry.io/docs/what-is-opentelemetry/)).

## References
- Videos: [ltv-L5oMPIs](https://www.youtube.com/watch?v=ltv-L5oMPIs) · [o6U_2vd967Y](https://www.youtube.com/watch?v=o6U_2vd967Y) · [Qw_tC68KKes](https://www.youtube.com/watch?v=Qw_tC68KKes) · [dQ-_i1tZiws](https://www.youtube.com/watch?v=dQ-_i1tZiws) · [hOWU0KPUp1k](https://www.youtube.com/watch?v=hOWU0KPUp1k) · [NaOkR3VSfR4](https://www.youtube.com/watch?v=NaOkR3VSfR4) · [b9UhZkKjX_A](https://www.youtube.com/watch?v=b9UhZkKjX_A) · [gpmze-6ueGU](https://www.youtube.com/watch?v=gpmze-6ueGU) · [PwCSYy-oGsM](https://www.youtube.com/watch?v=PwCSYy-oGsM) · [BOWYujhIQuo](https://www.youtube.com/watch?v=BOWYujhIQuo) · [uTrY8slys0w](https://www.youtube.com/watch?v=uTrY8slys0w)
- https://datatracker.ietf.org/doc/draft-ietf-oauth-identity-assertion-authz-grant/
- https://opentelemetry.io/docs/what-is-opentelemetry/
- Gemini notebook `27bbd96c-9aca-4cbc-a310-5f5ae0693084`
- Index: [[README]]
