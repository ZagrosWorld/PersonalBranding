---
tags: [ai-engineer, software-factory, lethal-trifecta, evals, internal-apps, uber, aiDotEngineer-2026]
source: https://www.youtube.com/@aiDotEngineer/videos
batch: 56
parent: Security, Privacy & Governance
videos: 8
notebook: e23ca94b-09b8-443b-be18-34a3ec5ce273
updated: 2026-11-04
---

# Trust in Software Factories

## TL;DR
- **Outcomes, not output.** Counting agent PRs or lines can hide defects and missing business value.
- **Uber's factory:** over 70% of PRs come from agents, built on six blocks: model gateway, MCP gateway, agentic devpods, a design agent, an autonomous coding agent (Minion), and maintenance loops.
- **WorkOS:** TARS (Slack/Linear/GitHub interface) and Horizon (orchestration in front of an MCP gateway), plus a company-wide "WOW" CLI and Claude Days so non-engineers ship internal apps.
- **The lethal trifecta** (private data + untrusted content + external communication) drives agents off laptops into managed cloud dev environments (Coder).
- **Evals as a team sport,** fed by production data; Gemini cites the April 2025 OpenAI sycophancy update as a regression evals would catch (Braintrust).
- **Legal trust is gradual:** Ironclad users test on contracts they know first.
- All 8 talks covered (3 inferred).

## Key ideas

### 1. Gateways as the factory spine
Model gateways stop PII leakage; MCP gateways manage tool tokens and auth. Related: [[Software Factories]], [[Managed Agents & Agent Factories]].

### 2. Remove one leg of the trifecta
Isolate data access, restrict egress, isolate workloads. Related: [[Sandboxing & Human-in-the-Loop]].

### 3. Production flywheel
Production traces feed eval datasets; clustering surfaces new failure modes. Related: [[Evaluating Shipped Agents]].

### 4. Democratized building
Preconfigured machines, shared skills and hackathons pair non-engineers with engineers.

### 5. Read-only and digital exhaust
Examine risk you can't eliminate; mine agent sessions as data.

```mermaid
flowchart LR
  REQ[Request: Slack / Linear / GitHub] --> ORCH[Orchestration: Horizon / Minion]
  ORCH --> MG[Model gateway: PII, attribution]
  ORCH --> MCPG[MCP gateway: tool auth]
  ORCH --> POD[Cloud devpod / CDE: no lethal trifecta]
  POD --> PR[PR + automated verification]
  PR --> HUM[Human reviewer]
  PR --> PROD[Production]
  PROD -->|traces, clusters| EV[Evals dataset]
  EV --> ORCH
```

## Shared themes and disagreements
- **Shared:**
  - Speed and volume aren't enough without verification, guardrails and evals.
  - Move from laptops to managed cloud environments and gateways.
  - Self-improvement from production and session data.
- **Disagreement: autonomy boundaries.** Uber pushes autonomous Minion pipelines and maintenance loops; Coder and Ironclad urge caution against over-permissioning and want strict human verification.

## Per-video notes
> Speakers and dates come from the metadata. Gemini spellings: "Simon Ellison" = Simon Willison, "Udai" = Uday Kiran Medisetty, "Amaya Bhavadkar" = Ameya Bhatawdekar. Gemini titled several sessions itself.

### [Cognitive Exhaust Fumes, or: Read-Only AI Is Underrated](https://www.youtube.com/watch?v=u0TOSBbAw7c)
- **Speaker:** Šimon Podhajský (Waypoint) · **Date:** 2026-04-08
- Match inferred (Gemini §6, unnamed "Digital Exhaust" speaker).
- Shell access and network requests mean no system is fully fireproof; data still reaches vendors.
- The worst security posture is the one you haven't examined.
- Digital exhaust is an underused dataset.
- **Keywords:** digital exhaust, read-only AI, risk

### [Your Agent Evolved. Your Evals Didn't.](https://www.youtube.com/watch?v=nxokqOq1imY)
- **Speaker:** Ameya Bhatawdekar (Braintrust) · **Date:** 2026-08-20
- Demos are easy; production quality through architecture shifts is hard.
- Static evals drift to partial coverage; keep them congruent with the architecture.
- Production flywheel: harvest production data into datasets.
- "Topics" cluster analysis surfaces unanticipated failure modes.
- **Keywords:** eval drift, production flywheel, clustering

### [Building Blocks for Uber's Software Factory](https://www.youtube.com/watch?v=17-YSUHo6Lk)
- **Speakers:** Uday Kiran Medisetty & Adam Huda (Uber) · **Date:** 2026-08-21
- Over 70% of PRs agent-generated; lines of code per engineer doubled year over year.
- Six blocks: model gateway, MCP gateway, agentic devpods (Kubernetes balloon pods), design agents, Minion, maintenance loops.
- Automated reviews and verification attached to PRs build reviewer confidence.
- **Keywords:** Uber, MCP gateway, devpods

### [From Tokenmaxxing to Trusted Throughput](https://www.youtube.com/watch?v=dSg0pu8d6qg)
- **Speaker:** Mingsheng Hong (Ironclad) · **Date:** 2026-08-29
- Match inferred (Gemini §8, unnamed Ironclad speaker).
- Trust is priority one; lawyers must verify outputs.
- Users try conversational search on familiar contracts before redlining.
- Internal trust among engineers and leaders follows the same stepwise path.
- **Keywords:** legal AI, gradual trust

### [No, That's Not a Software Factory](https://www.youtube.com/watch?v=HvboD89DyQ8)
- **Speaker:** Ryan Cooke (WorkOS) · **Date:** 2026-09-27
- Match inferred (Gemini §1 credits "Garrett (WorkOS)").
- Output vs. outcome trap: % of PRs can hide lack of value.
- TARS (interaction layer) and Horizon (orchestration before an MCP gateway).
- Evergreen memory of team responsibilities and company semantics.
- Self-improvement from sessions and telemetry; retire outdated skills.
- **Keywords:** TARS, Horizon, outcome metrics

### [Agentic Search vs Vector Search for Coding Agents: We Ran the Eval](https://www.youtube.com/watch?v=T3SS931wU0I)
- **Speaker:** Braintrust · **Date:** 2026-10-05
- Match inferred, low confidence (Gemini §7 is a general evals talk by "Jess", Braintrust).
- "Vibe-based" shipping causes unpredictable failures.
- An eval = dataset + task + scorers + experiment runner.
- Gemini cites the April 2025 OpenAI sycophancy regression.
- Cross-functional: engineers, PMs, SMEs, analysts.
- **Keywords:** eval anatomy, sycophancy

### [Let Anyone at Your Company Ship Internal Apps with AI](https://www.youtube.com/watch?v=HTzgC3FoYsI)
- **Speaker:** Garrett Galow (WorkOS) · **Date:** 2026-10-08
- Non-engineers want internal tools but hit friction and security overhead.
- Claude Days: non-engineers at the keyboard, paired with engineers.
- WOW CLI via MDM: Git, GitHub auth, Doppler secrets, scaffolding.
- Shared skills repo; automatic Slack app provisioning.
- **Keywords:** internal apps, WOW CLI, hackathons

### [The Lethal Trifecta Is Already on Your Laptops](https://www.youtube.com/watch?v=abw_m-DRi1k)
- **Speaker:** Michael Patterson (Coder) · **Date:** 2026-10-10
- 2025's agent surge brought incidents like deleted production databases.
- Lethal trifecta: private data, untrusted content, external communication.
- Coder: Terraform-configured remote dev environments isolate agents.
- Three pillars: control data access, restrict external comms, isolate workloads.
- **Keywords:** lethal trifecta, CDE, Coder

## Glossary
| Term | Definition |
|---|---|
| Software factory | Standardized pipeline where agents generate, test and ship changes |
| Lethal trifecta | Private data + untrusted content + external communication |
| Model gateway | Proxy enforcing PII rules and attribution for model calls |
| MCP gateway | Middleware controlling agent access to internal tools |
| Digital exhaust | Data trail from usage, logs and agent sessions |
| Sycophancy | Over-agreeable model behavior at the cost of truth |

## Background and context
- **Lethal trifecta:** Simon Willison (16 June 2025) lists access to private data, exposure to untrusted content, and the ability to externally communicate, warning that if an agent combines all three "an attacker can easily trick it into accessing your private data and sending it to that attacker" ([simonwillison.net](https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/)).

## References
- Videos linked above (8).
- https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/
- Gemini notebook `e23ca94b-09b8-443b-be18-34a3ec5ce273` (Nabat account)
- Index: [[README]]
