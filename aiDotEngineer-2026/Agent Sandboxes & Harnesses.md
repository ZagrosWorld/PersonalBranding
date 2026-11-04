---
tags: [ai-engineer, sandboxes, microvm, harness, e2b, docker, governance, aiDotEngineer-2026]
source: https://www.youtube.com/@aiDotEngineer/videos
batch: 55
parent: Security, Privacy & Governance
videos: 8
notebook: 363d8188-3f9e-41d2-890d-c409f4c8a538
updated: 2026-11-04
---

# Agent Sandboxes & Harnesses

## TL;DR
- **A harness grounds a black-box model** in a stable environment for reliability whatever model you rent (IBM).
- **Sandbox at the microVM boundary:** Docker `SBX` and E2B argue that app-layer harnesses alone fail because "agents find their way around it".
- **E2B:** spin-up under 100 ms, memory and filesystem snapshots for pause/resume, template-based starts.
- **Secret masking:** Docker intercepts network requests so keys never reach untrusted code; delegation chains record which human authorized what.
- **Persistence matters:** a computer without durable disk is a closed laptop that lost everything.
- **Classic SDLC still matters:** CI/CD, security checks and registries are about 80% of safe agent deployment (Accenture/Datadog).
- **Executive mandate:** what may the agent do, who owns it, what evidence does it record, what triggers escalation?
- 1 of 8 talks uncovered (Lance Martin, Anthropic).

## Key ideas

### 1. Harness as control layer
Keeps agents on the rails and cuts wasted compute. Related: [[Harness Engineering & Agent Surfaces]].

### 2. MicroVM isolation
Own kernel and filesystem per sandbox; stronger than containers, still fast. Related: [[Sandboxing & Human-in-the-Loop]].

### 3. State and snapshots
Durable disk plus snapshotting for long multi-step work. Related: [[Parallel & Long-Running Agents]].

### 4. Sandbox over tools
Code mode reduces turns and enables long-horizon behavior (Arize).

### 5. Governance before day one
Trust is engineered before launch, not hoped for after.

```mermaid
flowchart TD
  M[Rented model] --> H[Harness: bounds, feedback, evals]
  H --> SB[MicroVM sandbox: own kernel + FS]
  SB --> SNAP[(Snapshots: memory + disk)]
  SB --> PX[Egress proxy: secret masking]
  PX --> NET[External APIs]
  SB --> POL[Policies: Cedar, k8s network policies]
  POL --> AUD[Delegation chain / audit]
  AUD --> EXEC[Exec mandate: permit, owner, evidence, escalation]
```

## Shared themes and disagreements
- **Shared:**
  - Raw models can't have un-sandboxed access to hosts, prod databases or networks.
  - Infrastructure (microVMs, network policies, CI/CD, persistence) beats prompt tricks.
  - Ownership, audit trails and escalation triggers are mandatory.
- **Disagreement: harness vs. hypervisor.** App-layer harnesses vs. enforcement at the microVM boundary.
- **Disagreement: scope of autonomy.** Developer-productivity sessions favor open sandboxed execution; enterprise frameworks want tightly mandated, verifiable outputs.

## Per-video notes
> Speakers and dates come from the metadata. Gemini spellings: "Tis" = Tejas Kumar, "Arise" = Arize AI, "Michelle Grant" = Michele Grant.

### [Harnesses in AI: A Deep Dive](https://www.youtube.com/watch?v=C_GG5g38vLU)
- **Speaker:** Tejas Kumar (IBM) · **Date:** 2026-05-17
- An agentic harness grounds black-box models for reliability, unlike the ML "test suite" sense.
- Most devs rent models (e.g., Claude Pro), so harnesses control variables and waste.
- Analogies: climbing and dog-walking harnesses.
- Demo: a computer-use harness on Hacker News with GPT-3.5 Turbo.
- **Keywords:** harness, reliability, cost control

### [From fork() to Fleet: Designing an Agent Sandbox Cloud](https://www.youtube.com/watch?v=OqM67QG_Ikk)
- **Speaker:** Abhishek Bhardwaj (OpenAI) · **Date:** 2026-07-13
- Match inferred (Gemini §6, unidentified cloud platform lead).
- Three pillars: runtime, persistence, compute.
- Stateless agent computers lose everything, so durable storage is mandatory.
- Use microVMs from day one.
- **Keywords:** sandbox cloud, persistence, microVM

### [Claude for Long-Horizon Tasks](https://www.youtube.com/watch?v=9QebvrrY3KY)
- **Speaker:** Lance Martin (Anthropic) · **Date:** 2026-07-22
- Not covered in Gemini's answer (title only).

### [YOLO Mode, Safely: MicroVM Sandboxes for Any Agent](https://www.youtube.com/watch?v=OE_lLNCNfQo)
- **Speaker:** Rowan Christmas (Docker) · **Date:** 2026-10-03
- Gemini names a "Docker Product Manager".
- `SBX` microVMs with their own kernels and filesystems protect hosts (e.g., from dropped prod DBs).
- Network interception swaps placeholders so secrets never reach untrusted code.
- Agent identity and delegation chains; Cedar policies for guardrails and capability degradation.
- **Keywords:** Docker SBX, secret masking, Cedar

### [How I Learned to Stop Worrying and Love the Sandbox](https://www.youtube.com/watch?v=fz6-NS7qpZc)
- **Speaker:** Matt Brockman (E2B) · **Date:** 2026-10-05
- Sub-100 ms spin-up for many concurrent workloads.
- Memory and filesystem snapshots let agents pause and resume seamlessly.
- Templates start pre-configured processes instead of rebuilding images.
- Programmatic and browser access per sandbox for CPU/RAM monitoring; capture-the-flag format.
- **Keywords:** E2B, snapshots, templates

### [Build a Platform and Watch It Burn](https://www.youtube.com/watch?v=1tpqdglI3T0)
- **Speakers:** Michael Forrester (Accenture) & Whitney Lee (Datadog) · **Date:** 2026-10-11
- Unleashes an agent on an internal developer platform.
- CI/CD, security checks and artifact registries are about 80% of what safe deployment needs.
- Kubernetes network policies and container boundaries stop exfiltration and filesystem snooping.
- Deploy only if bounded, economically worth it, and producing verifiable output (Terraform, Python).
- **Keywords:** IDP, network policies, verifiable output

### [The Agent Works. Does Anyone Trust It?](https://www.youtube.com/watch?v=-a2oTS9J67U)
- **Speaker:** Michele Grant (Leading at Scale) · **Date:** 2026-10-13
- From M&A integrations: trust is engineered before day one.
- Moving to operations shifts testing to business-value verification within risk appetite.
- Four questions: permissions, owner, evidence, escalation trigger.
- **Keywords:** enterprise trust, governance, risk appetite

### [Stop Giving Your Agent Tools. Give It a Sandbox](https://www.youtube.com/watch?v=dAoOYFx7ZYw)
- **Speaker:** Mikyo King (Arize AI) · **Date:** 2026-10-27
- Code mode significantly cuts conversational turns.
- Bring any model to keep costs low.
- Sandboxes plus eval harnesses unlock emergent, long-horizon behavior.
- Hill-climb evals on failure scenarios.
- **Keywords:** code mode, hill climbing, model agnostic

## Glossary
| Term | Definition |
|---|---|
| AI harness | Control and test layer grounding a model in a stable environment |
| MicroVM | Lightweight VM with its own kernel; stronger isolation than containers, fast start |
| Snapshotting | Capturing memory and filesystem state to pause and resume |
| Delegation chain | Audit trail linking an agent action to the authorizing human |
| IDP | Internal developer platform with self-service tooling and pipelines |
| Code mode | Agents act by writing code, cutting turns |

## Background and context
- **MicroVMs:** Firecracker's site describes open-source virtualization "purpose-built for creating and managing secure, multi-tenant container and function-based services", running workloads in microVMs "that provide enhanced security and workload isolation over traditional VMs, while enabling the speed and resource efficiency of containers" ([Firecracker](https://firecracker-microvm.github.io/)).

## References
- Videos linked above (8).
- https://firecracker-microvm.github.io/
- Gemini notebook `363d8188-3f9e-41d2-890d-c409f4c8a538` (Nabat account)
- Index: [[README]]
