---
tags: [mcp, registries, gateways, a2a, governance, ai-engineer, aiDotEngineer-2026]
source: https://www.youtube.com/@aiDotEngineer/videos
batch: 75
parent: MCP & Tool Integration
videos: 6
notebook: ecff96a8-4d61-4a31-b065-928da4ea3e93
updated: 2026-11-04
---

# MCP Registries, Gateways & Future

## TL;DR
- **Sprawl vs. control:** building is decentralized, but the infrastructure boundary (registries, auth, gateways) is central.
- **Amplifon's AmplifAI:** three linked registries (MCP, A2A, use cases) with lineage and impact analysis. Governance comes for free from template repos and CI/CD that publish server.json and agent cards.
- **"Gateways are all you need" (Anthropic):** one root of trust for observability, access and exfiltration defense, so teams like legal can build their own servers.
- **Bending public servers:** deterministic guardrails on Playwright outputs and runtime tool composition (Baz).
- **Open ecosystem:** HF inference providers, Hermes Agent, a `traces` dataset type for fine-tuning on sessions, GGUF locally.
- 4 of 6 talks covered (1 inferred), 2 skipped.

## Key ideas

### 1. Registries
Agent cards, lineage and impact analysis. Related: [[Building & Securing MCP Servers]].

### 2. Gateways
Auth, routing and observability in one layer; harness decoupled from data. Related: [[Guardrails & Compliance]].

### 3. Tool resilience
Wrap and filter third-party tools.

### 4. Learning from traces
Fine-tune on real agent sessions. Related: [[RL & Post-Training]].

```mermaid
flowchart LR
  C[Clients / harnesses] --> GW[MCP gateway: authn, authz, routing, observability]
  GW --> S1[Legal MCP server]
  GW --> S2[Internal MCP servers]
  REG[Registries: MCP, A2A, use cases] -.lineage.-> GW
  CI[Template repo + CI/CD] -->|server.json, agent card| REG
```

## Shared themes and disagreements
- **Shared:**
  - Decentralized building, central control.
  - Metadata and traceability.
- **Disagreement: registries vs. gateways.** Amplifon centers multi-registry catalogs; Anthropic makes the gateway the core primitive.

## Per-video notes
> Speakers and dates come from the metadata. Gemini spellings: "Karan Sath" = Karan Sampath, "Nimrod Hower (Buzz)" = Nimrod Hauser (Baz).

### [Bending a Public MCP Server Without Breaking It — Nimrod Hauser, Baz](https://www.youtube.com/watch?v=U00AOI1eJUE)
- **Speaker:** not named in the metadata · **Date:** 2026-04-07
- Agents hallucinate parameters and URLs (404s).
- Deterministic guardrails keep Playwright snapshots in set directories.
- Runtime composition, e.g. an evidence-snapshot tool.
- **Keywords:** guardrails, tool composition

### [One Registry to Rule them All](https://www.youtube.com/watch?v=VXfRt_H-V08)
- **Speakers:** Sonny Merla, Mauro Luchetti, & Mattia Redaelli, Quantyca · **Date:** 2026-04-10
- Teams across continents built siloed connections.
- MCP, A2A and use-case registries.
- Lineage traces outage impact.
- Templates and CI/CD publish metadata automatically.
- **Keywords:** registry, agent cards

### The Future of MCP ([video](https://www.youtube.com/watch?v=v3Fr2JR47KA))
- **Speaker:** David Soria Parra, Anthropic · **Date:** 2026-04-19
- Not covered in Gemini's answer (title only).

### [Gateways are All You Need](https://www.youtube.com/watch?v=CD6R4Wf3jnY)
- **Speaker:** Karan Sampath, Anthropic · **Date:** 2026-04-27
- Three-headed hydra: observability, access, exfiltration.
- The gateway as root of trust.
- Domain teams own business logic only.
- Decouple the harness from the data layer.
- **Keywords:** gateway, root of trust

### [Self-Training Agents: Hermes Agent, HF Traces, Skills, MCP & Finetuning](https://www.youtube.com/watch?v=OV56RddyFuU)
- **Speaker:** Merve Noyan, Hugging Face · **Date:** 2026-05-13
- Match inferred (Gemini §4).
- HF inference providers route across Groq and Cerebras.
- Hermes Agent: memory plus Slack/WhatsApp integration.
- `traces` dataset repos for fine-tuning.
- GGUF with llama.cpp, LM Studio, Jan.
- **Keywords:** Hermes, traces

### Combine Skills and MCP to Close the Context Gap ([video](https://www.youtube.com/watch?v=JT3OzDKrucU))
- **Speaker:** Pedro Rodrigues, Supabase · **Date:** 2026-05-15
- Not covered in Gemini's answer (title only).

## Glossary
| Term | Definition |
|---|---|
| MCP gateway | Central proxy for auth, routing and observability |
| A2A | Agent-to-agent protocol |
| Agent card | Metadata describing an agent |
| Lineage | Dependency trace from asset to use case |
| GGUF | Local model file format |

## Background and context
- MCP is described as an open-source standard for connecting AI applications to external systems ([source](https://modelcontextprotocol.io/introduction)).

## References
- Videos linked above (6).
- https://modelcontextprotocol.io/introduction
- Gemini notebook `ecff96a8-4d61-4a31-b065-928da4ea3e93` (Nabat account)
- Index: [[README]]
