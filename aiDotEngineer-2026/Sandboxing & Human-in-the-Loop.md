---
tags: [ai-engineer, sandboxing, isolates, authorization, tailscale, temporal, harbor, n8n, aiDotEngineer-2026]
source: https://www.youtube.com/@aiDotEngineer/videos
batch: 53
parent: Security, Privacy & Governance
videos: 11
notebook: 0173a0d0-95b3-4653-982b-b2305181187f
updated: 2026-11-04
---

# Sandboxing & Human-in-the-Loop

## TL;DR
- **Treat AI-generated code as untrusted** code from an anonymous contributor (Cloudflare). Three threats: hallucinations (bad imports, infinite loops), overhelpful models leaking secrets, and direct or indirect prompt injection.
- **Pick the right sandbox:** V8 isolates for fast constrained tool calls, full Linux containers for running apps. Never share sandboxes between users; default-deny capabilities.
- **The network can be the sandbox** (Tailscale): move identity to the network layer with WireGuard and OIDC-tagged ephemeral runners, so no raw API keys sit inside the sandbox.
- **Tool calls made safety real** (Erik Meijer): danger starts when agents get "claws"; machine-written code calls for automated provers.
- **Intent-based authorization:** an unbudgeted booking agent made 200 API calls an hour and got its user banned from Resy (Keycard, JPMorgan Chase, AAuth).
- **Reliability:** Temporal treats bad model output as a failed activity with retries and saved state; Harbor says "everything is a rollout".
- 3 of 11 talks uncovered (Snapchat, Omni Analytics, Runlayer).

## Key ideas

### 1. Isolation boundaries
Boundary plus verified permissions and identities is what makes a sandbox. Related: [[Parallel & Long-Running Agents]].

### 2. Keys out of the sandbox
Network-level identity replaces embedded API keys or OAuth tokens that agents can leak.

### 3. Runtime authorization
Coarse MCP tools defeat static policies; decide per call from intent, with a separate supervising agent. Related: [[Guardrails & Compliance]].

### 4. Durable execution
Crashes shouldn't wipe in-process memory, token spend or fund reservations. Related: [[Evaluating Vertical & Media AI]].

### 5. Humans in visual workflows
n8n canvases give visibility and control over what an agent does.

```mermaid
flowchart TD
  AG[Agent writes or calls code] --> T{Task type}
  T -->|fast tool call| ISO[V8 isolate]
  T -->|run an app| CT[Linux container]
  ISO & CT --> CAP[Default deny · per-user sandbox]
  CAP --> NET[Network identity: WireGuard + OIDC tags, no raw keys]
  NET --> AUTH{Intent-based authorization per call}
  AUTH -->|over budget / risky| HUMAN[Human approval]
  AUTH -->|ok| API[External APIs]
  API --> DUR[Durable workflow: retries, persisted state]
  DUR --> EVAL[Rollouts for evals / RL]
```

## Shared themes and disagreements
- **Shared:**
  - Goal-seeking agents with raw credentials or standing access are dangerous.
  - Rigid boundaries: containers, isolates, network identity, runtime authorization.
  - Production needs durable execution and empirical rollouts.
- **Disagreement: proofs vs. sandboxes.** Some argue for formal verification and provers (Lean, Isabelle); practical engineers say alignment isn't enough without hard sandboxing, egress proxies and network boundaries.
- **Disagreement: where keys live.** Some embed keys in sandboxes or rely on OAuth; network-layer advocates strip keys entirely and route via OIDC tags.

## Per-video notes
> Gemini left most speakers unnamed. Matches marked inferred are judged from content. Speakers and dates come from the metadata. Gemini spellings: "NADN" = n8n, "Shai" = Shy Ruparel, "Logits Institute" = Laude Institute, "Philip" = Philipp Schmid, "Dick Hart" = Dick Hardt, "Resi" = Resy.

### [Why, and how you need to sandbox AI-Generated Code?](https://www.youtube.com/watch?v=AHtGAgQ0Q_Q)
- **Speaker:** Harshil Agrawal (Cloudflare) · **Date:** 2026-04-08
- Match inferred (Gemini §1, unnamed sandboxing talk).
- AI code is untrusted: LLMs are text predictors without security awareness.
- Threats: hallucinations, overhelpful secret handling, prompt injection.
- V8 isolates for constrained tool calls; full containers for running apps.
- No sandbox sharing between users; capability-based, default-deny security.
- **Keywords:** V8 isolates, containers, capability security

### [Human-in-the-Loop Automation with n8n](https://www.youtube.com/watch?v=tDArkCqjA-c)
- **Speaker:** Liam McGarrigle · **Date:** 2026-05-02
- Match inferred (Gemini §8, "NADN Workshop").
- Visibility and control: see what the agent does, track errors, tweak live.
- JSON workflows paste straight onto the canvas.
- Control flow, e.g. routing personal vs. business contacts into Salesforce.
- Chat interfaces with JavaScript expressions in curly braces.
- **Keywords:** n8n, workflow canvas, human-in-the-loop

### [What if the network was the sandbox?](https://www.youtube.com/watch?v=BM2JX9hqsVQ)
- **Speaker:** Remy Guercio (Tailscale) · **Date:** 2026-06-01
- A sandbox is a boundary plus verified permissions and identities.
- Embedded API keys and OAuth tokens can be exfiltrated by looping agents.
- WireGuard and Tailscale move identity and access to the network layer (Gemini mentions Aperture).
- GitHub Actions runners join a tailnet with federated OIDC tags, so no stored keys.
- **Keywords:** Tailscale, WireGuard, OIDC

### [Develop at Idea Velocity](https://www.youtube.com/watch?v=9arM9b7JgOo)
- **Speaker:** Jeffrey Lee-Chan (Snapchat) · **Date:** 2026-07-11
- Not covered in Gemini's answer (title only).

### ["I've never seen anything scarier than an LLM with tool calls."](https://www.youtube.com/watch?v=-CnA2lGfymY)
- **Speaker:** Erik Meijer · **Date:** 2026-07-13
- Match inferred (Gemini §2, unnamed; the quote matches the title).
- Tool calls in GPT-4 (June 2023) moved AI safety from philosophy to real danger.
- Labs use formal methods and provers (Lean, Isabelle, PVS), though alignment can still be bypassed.
- Text alone "drips off the body"; tool-calling "claws" act in the world.
- Machine-generated agent code needs automated proofs, not human conventions.
- **Keywords:** tool calls, formal verification, Lean

### [Everything Is a Rollout](https://www.youtube.com/watch?v=jRCpXUjz4CI)
- **Speakers:** Alex Shaw & Ryan Marten (Terminal-Bench, Harbor, Laude Institute) · **Date:** 2026-07-24
- Compares agent evaluation now to software tooling in 2018.
- Harbor: an eval and RL-environment framework built on "everything is a rollout".
- Manage agent performance with empirical evals across dimensions, including headless product use and internal automation.
- **Keywords:** Harbor, rollouts, RL environments

### [Why AI Agents Should Have Their Own Sandbox](https://www.youtube.com/watch?v=oWTEiYpxl80)
- **Speaker:** Philipp Schmid (Google DeepMind) · **Date:** 2026-10-07
- Match inferred, low confidence (Gemini §4 covers only product updates, not sandboxing).
- Gemini and open Gemma model updates.
- Nano Banana Light (about 4 cents per image) and Omni Flash on the Interactions API.
- Keep basics short; focus on interactive demos.
- **Keywords:** Gemini API, AI Studio, Interactions API

### [An AI Agent Got Its User Banned From Resy](https://www.youtube.com/watch?v=IavxrdVnwXM)
- **Speakers:** Keycard, JPMorgan Chase & AAuth panel (Gemini: Ally How, Ian, Michael Davis, Dick Hardt) · **Date:** 2026-10-17
- Regulated finance puts security first; runtime authorization is essential.
- Coarse MCP tools and APIs make static policies hard, so intent context drives runtime decisions.
- A reservation agent with no budget made 200 API calls an hour and got the account banned.
- Separate supervising agents and policy enforcement from the working agent.
- **Keywords:** intent-based auth, runtime authorization, budgets

### [Don't Trust Your AI Agents. Test Them Like a Scientist](https://www.youtube.com/watch?v=A3FL_zTQKU0)
- **Speaker:** Stephanie Jarmak (Omni Analytics) · **Date:** 2026-10-23
- Not covered in Gemini's answer (title only).

### [300 Agents, 60 People: How We Secured Our Own AI Agents](https://www.youtube.com/watch?v=BgLdvF7Qkh8)
- **Speaker:** Aiden Sochowski (Runlayer) · **Date:** 2026-10-27
- Not covered in Gemini's answer (title only).

### [We Trust AI Agents That Break Every Day](https://www.youtube.com/watch?v=mJ7q8CuVmbw)
- **Speaker:** Shy Ruparel (Temporal) · **Date:** 2026-10-29
- Cites KPMG's 2025 agentic AI report: $3 trillion in productivity gains; 94% of fintech sees AI as core operations.
- 62% of fintech teams lose time or revenue to timeouts, deploy errors or worker crashes.
- Crashes wipe in-process memory, token spend and fund reservations.
- Temporal handles retries and state persistence; bad model output is just a failed activity.
- **Keywords:** Temporal, durable execution, retries

## Glossary
| Term | Definition |
|---|---|
| V8 isolate | Lightweight sandboxed JS context sharing a process, no full OS |
| Capability-based security | Default deny; grant only explicit minimal capabilities |
| Tailnet | Tailscale's WireGuard-based private network |
| OIDC tag | Federated identity claim used to admit ephemeral machines |
| Intent-based authorization | Deciding each tool call from the agent's stated goal and context |
| Rollout | One full agent trajectory in an environment |
| Durable execution | Workflows that persist state and resume after crashes |

## Background and context
- **Isolates:** Cloudflare's "How Workers works" docs say V8 "orchestrates isolates: lightweight contexts that provide your code with variables it can access and a safe environment to be executed within", and that one could "consider an isolate a sandbox" ([Cloudflare docs](https://developers.cloudflare.com/workers/reference/how-workers-works/)).

## References
- Videos linked above (11).
- https://developers.cloudflare.com/workers/reference/how-workers-works/
- Gemini notebook `0173a0d0-95b3-4653-982b-b2305181187f` (Nabat account)
- Index: [[README]]
