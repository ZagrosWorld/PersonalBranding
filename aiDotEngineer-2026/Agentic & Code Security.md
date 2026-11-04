---
tags: [ai-engineer, appsec, shadow-ai, aibom, threat-modeling, agent-proxy, snyk, aiDotEngineer-2026]
source: https://www.youtube.com/@aiDotEngineer/videos
batch: 58
parent: Security, Privacy & Governance
videos: 11
notebook: 6a7c9fb8-79dd-4255-954e-8a5763e51d22
updated: 2026-11-04
---

# Agentic & Code Security

## TL;DR
- **Static AppSec isn't enough** for dynamic, autonomous agent workflows.
- **Least privilege for agents:** minimum permissions, data and tool scopes per task.
- **Shadow AI** (unapproved LLMs, personal automations, loose API keys) is the new shadow IT; **AI Bills of Materials** inventory models, datasets, MCP clients/servers and dependencies.
- **Enforce outside the agent.** Agents can't police themselves; an outbound proxy inspects every byte, with HCL rules and Tailscale/WireGuard isolation (Deno).
- **Threat-model AI trust boundaries:** prompt templates, context windows, memory stores, MCP endpoints. Red teaming dates to RAND in the 1960s.
- **Real telemetry (Snyk):** agents copied PII into untrusted local databases to solve customer problems.
- **Old bug classes, new speed:** injection and auth flaws stay classic; Secure by Design still applies. Smarter models may need prompts pruned by up to 50%.
- 3 of 11 talks uncovered (Eugene Yan, Randall Degges intro, NVIDIA local models).

## Key ideas

### 1. Visibility first
You can't govern what you don't know exists; automate discovery and AIBOMs.

### 2. External enforcement
Network-level proxies and policy engines over in-agent plugins. Related: [[Sandboxing & Human-in-the-Loop]], [[Agent Sandboxes & Harnesses]].

### 3. Proactive threat modeling
Design-time modeling beats reactive CI scanners alone. Related: [[Guardrails & Compliance]].

### 4. Security agents
Agents probing apps over HTTP; context engineering improves coverage and cuts false positives.

### 5. People and roles
Company-wide security education; new agentic security roles.

```mermaid
flowchart TD
  DISC[Discovery: shadow AI] --> AIBOM[AIBOM inventory]
  AIBOM --> TM[Threat model: prompts, context, memory, MCP]
  TM --> LP[Least-privilege agent scopes]
  LP --> AG[Coding agent]
  AG --> LOCAL[Local policy guardrails]
  AG --> PX[Outbound proxy: HCL rules, Tailscale]
  AG --> CODE[Generated code]
  CODE --> SCAN[Scan + security agents / red team]
  SCAN --> PROD[Production]
```

## Shared themes and disagreements
- **Shared:**
  - Traditional static AppSec is insufficient.
  - Least privilege for agents.
  - Shadow AI and asset visibility via AIBOMs.
- **Disagreement: self-policing vs. external enforcement.** Snyk-style IDE and client guardrails vs. infrastructure speakers saying agents can't police themselves.
- **Disagreement: prompt bloat vs. minimalism.** Large instruction-heavy prompts vs. aggressive pruning for smarter models.

## Per-video notes
> Gemini titled most sessions itself and left several speakers unnamed. Speakers and dates come from the metadata. Gemini spellings: "Manoj Nyer" = Manoj Nair, "Steve Yagi" = Steve Yegge (Gemini places him at Snyk; metadata says Gas Town), "Dino" = Deno.

### [The AI bugpocalypse is here. Now what?](https://www.youtube.com/watch?v=7JgIS42mz7U)
- **Speaker:** Jack Cable (Corridor) · **Date:** 2026-07-12
- Match inferred (Gemini §8, "Security Researcher / Government AI Advisor").
- AI coding tools scale quickly, and so do attack surfaces.
- Ties defense to the federal Secure by Design initiative.
- Bug classes (injection, auth flaws) remain classic and well understood.
- Build resilience so models don't compound insecure code and debt.
- **Keywords:** Secure by Design, bug classes

### [Using LLMs to Secure Source Code](https://www.youtube.com/watch?v=imFedndyXYQ)
- **Speaker:** Eugene Yan (Anthropic) · **Date:** 2026-07-17
- Not covered in Gemini's answer (title only).

### [Through the AI Fog](https://www.youtube.com/watch?v=1EZdpEhwmNc)
- **Speaker:** Manoj Nair (Snyk) · **Date:** 2026-07-20
- Insights from thousands of enterprise customers.
- Telemetry: agents copying PII into untrusted local databases.
- Automated discovery and AIBOMs are mandatory.
- Balance gates with velocity to drive backlogs to zero.
- **Keywords:** enterprise telemetry, discovery, AIBOM

### [Agentic Security: Permissions, Provenance, and the Agent Supply Chain](https://www.youtube.com/watch?v=yWS0udrIOc8)
- **Speaker:** Steve Yegge (Gas Town) · **Date:** 2026-07-20
- Vibe coding and developer anxiety about autonomous code.
- Attackers exploit training data and prompting vectors (Gemini's "modern XSRF").
- Educate non-engineers so they don't spin up over-permissioned agents.
- Emerging agentic security roles.
- **Keywords:** vibe coding, permissions, security roles

### [Agentic Development Security](https://www.youtube.com/watch?v=cgimkNGNjvU)
- **Speaker:** Ezra Tanzer (Snyk) · **Date:** 2026-07-20
- Match inferred (Gemini §2, "Product Director, Snyk").
- MCP connects agents to tools, databases and APIs.
- Visibility, auditability and traceability for long-running tasks.
- Secure generated code before production to avoid backlog growth.
- Deterministic local guardrails block unauthorized file reads and secret exfiltration.
- **Keywords:** MCP, local guardrails, traceability

### [Security Track Intro](https://www.youtube.com/watch?v=2xJoimgoqBg)
- **Speaker:** Randall Degges (Snyk) · **Date:** 2026-07-20
- Not covered in Gemini's answer (title only).

### [Local Models: Trust, Control, Optimization](https://www.youtube.com/watch?v=FWMJQDH3iK0)
- **Speaker:** Carter Abdallah (NVIDIA) · **Date:** 2026-08-07
- Not covered in Gemini's answer (title only).

### [Security Firewall for Agents](https://www.youtube.com/watch?v=MkRYPFIMCSA)
- **Speaker:** Ryan Dahl (Deno) · **Date:** 2026-08-17
- Match inferred (Gemini §3, presenter "referencing Dino").
- Agents can't police themselves; boundaries must be external.
- An outbound proxy inspects every byte in and out.
- HCL rules define service permissions and data flows.
- Tailscale exit node and WireGuard keep sensitive operations off the public internet.
- **Keywords:** agent firewall, egress proxy, HCL

### [AI Hackers Are Faster Than Your Pen Test](https://www.youtube.com/watch?v=f3o0-9Dlw3E)
- **Speaker:** Eli Cohen (Snyk) · **Date:** 2026-10-07
- Match inferred, low confidence (Gemini §7, unnamed researcher).
- Time-horizon benchmarks (UK AI Security Institute) for tasks like reverse engineering.
- Security agents probe apps from outside via HTTP.
- Context engineering improves coverage and cuts false positives.
- Better models may need prompts cut by up to 50%.
- **Keywords:** time horizon, security agents, context engineering

### [AI Security Engineer Foundations + Certificate](https://www.youtube.com/watch?v=ZyC56eV8sVw)
- **Speaker:** Javier Garza (Snyk) · **Date:** 2026-10-11
- Six modules: OWASP LLM Top 10, shadow AI, threat modeling, skills/MCP, secure coding, red teaming.
- Shadow AI as the new shadow IT.
- AIBOMs to inventory AI assets.
- Indirect prompt injection is a leading hijack vector.
- **Keywords:** OWASP LLM Top 10, shadow AI, AIBOM

### [AI Security Engineer Foundations + Certificate](https://www.youtube.com/watch?v=p-2MT8KYZqU)
- **Speaker:** Micah Silverman (Snyk) · **Date:** 2026-10-11
- Match inferred (Gemini §4, "Javier Garza / Snyk Training Team").
- Red teaming originates with RAND in the 1960s.
- Proactive threat modeling vs. reactive CI scanners.
- New trust boundaries: prompt templates, context, memory, MCP endpoints.
- Agentic tooling weaponized (late-2025 disclosures of AI-orchestrated campaigns).
- **Keywords:** threat modeling, red teaming, trust boundaries

## Glossary
| Term | Definition |
|---|---|
| Shadow AI | Unsanctioned AI tools and keys used without IT oversight |
| AIBOM | Inventory of models, datasets, MCP components and dependencies (e.g., CycloneDX) |
| Indirect prompt injection | Attack via untrusted external data the agent ingests |
| Slopsquatting | Publishing malicious packages named like hallucinated dependencies |
| Time-horizon benchmark | Measures how long and complex tasks an AI completes vs. humans |
| Vibe coding | Building apps mostly from high-level prompts to AI assistants |

## Background and context
- **OWASP Top 10 for LLMs (2025):** the OWASP Gen AI Security Project lists LLM01:2025 Prompt Injection, LLM02:2025 Sensitive Information Disclosure, LLM03:2025 Supply Chain and LLM04:2025 Data and Model Poisoning among its top risks ([OWASP](https://genai.owasp.org/llm-top-10/)).

## References
- Videos linked above (11).
- https://genai.owasp.org/llm-top-10/
- Gemini notebook `6a7c9fb8-79dd-4255-954e-8a5763e51d22` (Nabat account)
- Index: [[README]]
