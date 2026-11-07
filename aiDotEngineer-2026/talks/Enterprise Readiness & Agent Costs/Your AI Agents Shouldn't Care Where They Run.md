---
title: "Your AI Agents Shouldn't Care Where They Run"
speaker: [Nikhil Harithas]
company: Factory
date: 2026-11-03
url: https://www.youtube.com/watch?v=XIHZpZtYCzo
batch: "Enterprise Readiness & Agent Costs"
format: talk (~17 min)
tags: [compute-plane, open-compute, byoc, vpc, egress-only, relay, drivers, snapshots, fork, blackstone, droid]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Enterprise Readiness & Agent Costs]]

# Your AI Agents Shouldn't Care Where They Run — Nikhil Harithas (Factory)

Coverage (audit 2026-11-07): all 489 caption segments, 0:12–17:08, read end to end from the saved JSON.

## TL;DR
- He leads forward-deployed engineering at Factory, which he describes as part of the "sensory nervous system" of the engineering org. The case is **Blackstone** ("trillion dollars in assets"), where none of the defaults worked: no laptop agents, and bring-your-own compute, inference and identity, single-tenant.
- Use case: delegating from Slack or Jira to **Droid**, which returns a PR. The recurring questions are "who is an agent acting on behalf of and where does it run?" Borrowing user identity in sandboxes is "temporary"; agents are "slightly non-deterministic applications", so reuse established systems.
- The earlier BYOC (install the agent on a machine) left customers handling the compute lifecycle. The answer is **Open Compute** (to be open-sourced "in a few weeks"), a *compute plane* split out alongside the data and control planes.
- Flow: client (CLI, Slack, web) → Factory backend **compute gateway** → Open Compute controller in the customer VPC (via an existing outbound connection) → **driver** (EC2, Kubernetes/EKS, micro-VM, Daytona, Modal) → the sandbox's agent daemon opens an **outbound WebSocket to the relay** → messages are relayed. BYOK inference (e.g. Bedrock) stays in the VPC.
- **Egress-only:** customers fear ingress more than egress, and "once set up, we never need to make an inward connection".
- It manages **computers, not sessions**, which keeps it vendor-neutral. Primitives: pause, resume, destroy, start, templates, snapshots, **fork** (for sub-agent handoff), snapshots on S3, and hydration of secrets from the customer's store.
- Hard parts: lost acks, mid-session drops, routing bookkeeping and retries. AWS micro-VMs have an "8-hour session cap" while multi-day **Missions** need snapshot-and-swap rehydration. Private-preview distribution uses Terraform packages.
- The driver spec acts as its own test: give the spec to Droid and it builds a new driver ("a very good version of test driven and spectrum development", as captioned, likely spec-driven).

## The problem
Each customer wants a different compute substrate, and constraints change mid-engagement (Blackstone moved from a sandbox provider to EC2) ([3:52](https://youtu.be/XIHZpZtYCzo?t=232)).

## Solution architecture
```mermaid
sequenceDiagram
  participant C as Client (CLI/Slack/Web)
  participant B as Factory backend (compute gateway + relay)
  participant O as Open Compute controller (customer VPC)
  participant D as Driver (EC2/K8s/Daytona/Modal)
  participant S as Sandbox agent daemon
  C->>B: start session
  B->>O: create computer (over existing outbound link)
  O->>D: provision
  D->>S: boot from template/snapshot
  S->>B: outbound WebSocket to relay
  C->>B: hello world
  B->>S: relayed request
  S-->>B: responses (LLM via BYOK in VPC)
  B-->>C: relayed output
  Note over S,B: egress only, no inbound connections
```

## Additional source detail (audit)
- **Speaker** ([0:12](https://youtu.be/XIHZpZtYCzo?t=12)–[0:20](https://youtu.be/XIHZpZtYCzo?t=20)): Nikhil (as captioned), who leads forward-deployed engineering at Factory. The talk is "notes from the field".
- **Factory's pitch** ([1:50](https://youtu.be/XIHZpZtYCzo?t=110)–[2:05](https://youtu.be/XIHZpZtYCzo?t=125), [5:01](https://youtu.be/XIHZpZtYCzo?t=301)–[5:30](https://youtu.be/XIHZpZtYCzo?t=330)): "we bring autonomy to software engineering" with Droid agents composed into "software factories". The differentiator is a "custom fit suit" deployment on the customer's terms, which gives most on-prem advantages without porting the control layer.
- **Gateway abstraction** ([7:01](https://youtu.be/XIHZpZtYCzo?t=421)–[7:20](https://youtu.be/XIHZpZtYCzo?t=440)): the compute gateway can front Open Compute or a third-party sandbox provider.
- **BYOK scope** ([9:10](https://youtu.be/XIHZpZtYCzo?t=550)–[9:30](https://youtu.be/XIHZpZtYCzo?t=570)): BYOK is mostly relevant for "fairly mature engineering organizations" that already have a deal with a lab (for example via Bedrock).
- **Blast radius** ([10:01](https://youtu.be/XIHZpZtYCzo?t=601)–[10:15](https://youtu.be/XIHZpZtYCzo?t=615)): anything "too spicy for an agent to do" stays contained inside the customer's VPC.
- **Templates** ([12:01](https://youtu.be/XIHZpZtYCzo?t=721)–[12:30](https://youtu.be/XIHZpZtYCzo?t=750)): templates control what is installed and pin snapshots ("what sha") of build and container requirements. The slide shows the compute-gateway call spec that integrators convert to.
- **Close** ([16:50](https://youtu.be/XIHZpZtYCzo?t=1010)–[17:02](https://youtu.be/XIHZpZtYCzo?t=1022)): no Q&A.

## Numbers (speaker claims)
- Blackstone, about $1T in assets ([0:44](https://youtu.be/XIHZpZtYCzo?t=44)); micro-VM 8-hour cap ([15:18](https://youtu.be/XIHZpZtYCzo?t=918)); Missions run "multiple days". "pretty significant success" is not quantified.

## What failed / tried first
BYOC agent install without lifecycle management ([4:23](https://youtu.be/XIHZpZtYCzo?t=263)); dependence on a single sandbox provider.

## Lessons
- Abstract compute behind drivers, with egress-only connectivity.
- Use fork and snapshot as first-class operations for swarms.
- Keep the abstraction free of product-specific session concepts so customers will host it.
- Long-term: enterprises will want sovereignty over the whole stack (evals, models, compute, product).

## Quotes
- "agents can't just keep borrowing your identity" ([2:47](https://youtu.be/XIHZpZtYCzo?t=167))
- "this is a project to manage computers and not sessions" ([13:14](https://youtu.be/XIHZpZtYCzo?t=794))

## Tools and companies
Factory (Droid, Missions), Blackstone, Open Compute, AWS EC2/EKS/micro-VMs/Bedrock, Kubernetes, Daytona, Modal, Terraform, S3, Slack, Jira.

## Q&A
None.

## Our analysis: layered context for Mahdi
- **Reliable AI:** the egress-only relay pattern is enterprise-acceptable and contrasts with run-as-user in [[Tethered - Our Agents Are Us]], which keeps user identity.
- **Software factory:** fork plus snapshot is what our subagent swarm on the shared box lacks.
- **Personal brand:** "compute plane" is a crisp new concept.
- **Founder:** an FDE-driven product strategy built on notes from the field.

## Key concepts
[[Compute plane]] · [[Egress-only relay]] · [[Compute drivers]] · [[Sandbox fork and snapshot]] · [[Spec-as-test]]

## Open questions
- Has Open Compute been open-sourced since the talk (2026-11-03)? Not verified.

## References
- Talk: https://www.youtube.com/watch?v=XIHZpZtYCzo
