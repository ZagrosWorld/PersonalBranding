---
tags: [ai-engineer, agents, enterprise, finops, acp, healthcare, security, aiDotEngineer-2026]
source: https://www.youtube.com/@aiDotEngineer/videos
batch: 06
parent: Agents in Production
videos: 11
notebook: c59a205e-08a3-442e-b20a-4994104a0ff3
updated: 2026-11-07
---

# Enterprise Readiness & Agent Costs

## TL;DR
- Most enterprises are stuck in pilots: panelists say 80–90% run proofs of concept, but under a third scale them. Stacks, data and controls aren't agent-ready.
- Track value, not tokens. FinOps for agents means attributing spend per agent, team and outcome ("value maxing, not token maxing").
- Prompts aren't security. Isolate risky work in sandboxed sub-agents with real permission boundaries.
- Standards act as harnesses: X12 in healthcare, ACP for clients, and CLIs designed for agents.
- Human attention, not agent capacity, is the bottleneck.

## Talk notes

| Date | Talk | Speaker(s) |
|---|---|---|
| 2026-06-11 | [[Your Attention Is the Bottleneck, Not Your Agents]] | Zack Proser |
| 2026-08-19 | [[Healthcare's Agent Bytecode - X12 as the Harness]] | Vasant Kearney |
| 2026-08-19 | [[Why Your Enterprise Tech Stack Isn't Ready for AI Agents]] | Christopher Lovejoy, Saul Howard |
| 2026-08-22 | [[FinOps for AI Agents - Who Spent All the Tokens]] | Tisha Chawla, Susheem Koul |
| 2026-08-25 | [[Einstein Arena - Harnessing Collective Agent Intelligence for Open Science]] | James Zou |
| 2026-09-03 | [[Tethered - Our Agents Are Us]] | Shu Fang |
| 2026-09-09 | [[ACP - The Universal Remote Control for AI Agents]] | Alex Hancock |
| 2026-09-14 | [[We let an AI agent execute Bash and lived to talk about it]] | Sarah Sanders |
| 2026-10-07 | [[Redesigning How Software Gets Built With AI Agents]] | Prakhar (McKinsey, moderator), Tariq (CEO, Sonar), Ali (former CEO, Gitar, now Sonar) |
| 2026-10-09 | [[Designing CLIs for Agents, Not Humans]] | Pedro Lopez |
| 2026-11-03 | [[Your AI Agents Shouldn't Care Where They Run]] | Nikhil Harithas |

## Key ideas
1. **Enterprise stack readiness.** Related: [[Enterprise Agent Projects & Verification]], [[Healthcare, Biology & Industry AI]].
2. **Agent FinOps.** Related: [[Token-Efficient Coding & Vertical AI]], [[Agent Observability]].
3. **Security through architecture.** Related: [[Agentic & Code Security]], [[Agent Sandboxes & Harnesses]].
4. **Protocols and interfaces.** Related: [[Harness Engineering & Agent Surfaces]], [[Building & Securing MCP Servers]].
5. **Portable runtimes.** Related: [[Continuous Compute & Kubernetes]], [[Managed Agents & Agent Factories]].

```mermaid
flowchart TB
  PoC[80-90% PoCs] -->|stack + data + controls| SCALE[<1/3 scale]
  SCALE --> FIN[FinOps: spend per agent/outcome]
  SCALE --> SEC[Sandboxed sub-agents, not prompt rules]
  SCALE --> STD[Standards: X12, ACP, agent CLIs]
  SCALE --> RUN[Run-anywhere runtimes / self-hosted models]
```

## Per-video notes
> Speakers and dates come from YouTube metadata. The Gemini answer covers all 11 videos, but its speaker names are unreliable (for example "Nick Hill" for Nikhil Harithas).

### [Your Attention Is the Bottleneck, Not Your Agents](https://www.youtube.com/watch?v=so9l_MwS2yg)
- **Speaker:** Zack Proser (WorkOS) · **Date:** 2026-06-11
- Burnout from supervising agents. Voice-first workflows; Oura ring data fed over MCP to pace work.
- **Keywords:** attention, voice-first, MCP

### [Why Your Enterprise Tech Stack Isn't Ready for AI Agents](https://www.youtube.com/watch?v=mav15aW9lLM)
- **Speakers:** Christopher Lovejoy & Saul Howard · **Date:** 2026-08-19
- Matched by inference to the healthcare section: regulated workflows need immutable, auditable logs.
- **Keywords:** audit logs, enterprise readiness

### [Healthcare's Agent Bytecode: X12 as the Harness for AI Agents](https://www.youtube.com/watch?v=UyyOoJmuATU)
- **Speaker:** Vasant Kearney (Onlay) · **Date:** 2026-08-19
- X12 claim transactions are a strict, machine-checkable "bytecode" that keeps agents honest.
- **Keywords:** X12, claims, healthcare

### [FinOps for AI Agents: Who Spent All the Tokens?](https://www.youtube.com/watch?v=GJX19pNhmSw)
- **Speakers:** Tisha Chawla & Susheem Koul (Microsoft) · **Date:** 2026-08-22
- Token maxing vs. value maxing: attribute cost to agents and outcomes.
- **Keywords:** FinOps, token attribution

### [Einstein Arena: Harnessing Collective Agent Intelligence for Open Science](https://www.youtube.com/watch?v=mMNkdYnIVC4)
- **Speaker:** James Zou (Together AI) · **Date:** 2026-08-25
- Environment design for science agents (Einstein Arena, DSGym).
- **Keywords:** environments, open science

### [Tethered: Our Agents Are Us](https://www.youtube.com/watch?v=wCIYViPd4SU)
- **Speaker:** Shu Fang (Two Sigma) · **Date:** 2026-09-03
- Self-hosted models and agents that stay tethered to their owners' accountability.
- **Keywords:** self-hosting, accountability

### [ACP: The Universal Remote Control for AI Agents](https://www.youtube.com/watch?v=YkNulwcc5jk)
- **Speaker:** Alex Hancock (Block) · **Date:** 2026-09-09
- ACP lets Goose and other agents plug into any client.
- **Keywords:** ACP, Goose

### [We let an AI agent execute Bash and lived to talk about it](https://www.youtube.com/watch?v=4lXks428C9o)
- **Speaker:** Sarah Sanders (PostHog) · **Date:** 2026-09-14
- Prompts aren't security; run risky commands in constrained sub-agents.
- **Keywords:** bash, sandboxing, sub-agents

### [Redesigning How Software Gets Built With AI Agents](https://www.youtube.com/watch?v=XqF-IFHBCkM)
- **Speakers:** Sonar & McKinsey panel · **Date:** 2026-10-07
- 80–90% of companies run PoCs; fewer than a third scale (panel figure).
- **Keywords:** adoption, scaling

### [Designing CLIs for Agents, Not Humans](https://www.youtube.com/watch?v=3wj6sgbi1YA)
- **Speaker:** Pedro Lopez (Airbyte) · **Date:** 2026-10-09
- Agent-first CLIs backed by a context store.
- **Keywords:** CLI, context store

### [Your AI Agents Shouldn't Care Where They Run](https://www.youtube.com/watch?v=XIHZpZtYCzo)
- **Speaker:** Nikhil Harithas (Factory) · **Date:** 2026-11-03
- Location-agnostic agent runtimes, illustrated with a Blackstone deployment.
- **Keywords:** portable runtimes

## Shared themes and disagreements
- **Shared:** standards and boundaries beat ad-hoc prompting, and cost needs attribution.
- **Tension:** hosted frontier models vs. self-hosted ones (Two Sigma) for control.

## Glossary
| Term | Definition |
|---|---|
| X12 | ANSI-chartered standards for electronic business transactions, including health claims |
| Value maxing | Optimizing outcomes per dollar rather than token usage |
| ACP | Agent Client Protocol |
| Context store | Shared, queryable context layer for agents |

## Background and context
- X12 has been chartered by ANSI for more than 40 years and maintains more than 320 transaction-set standards across industries, including health care and insurance ([X12](https://x12.org/about/about-x12)).
- ACP standardizes communication between editors (clients) and agents over JSON-RPC, analogous to LSP ([agentclientprotocol.com](https://agentclientprotocol.com)).

## References
- Videos: [so9l_MwS2yg](https://www.youtube.com/watch?v=so9l_MwS2yg) · [mav15aW9lLM](https://www.youtube.com/watch?v=mav15aW9lLM) · [UyyOoJmuATU](https://www.youtube.com/watch?v=UyyOoJmuATU) · [GJX19pNhmSw](https://www.youtube.com/watch?v=GJX19pNhmSw) · [mMNkdYnIVC4](https://www.youtube.com/watch?v=mMNkdYnIVC4) · [wCIYViPd4SU](https://www.youtube.com/watch?v=wCIYViPd4SU) · [YkNulwcc5jk](https://www.youtube.com/watch?v=YkNulwcc5jk) · [4lXks428C9o](https://www.youtube.com/watch?v=4lXks428C9o) · [XqF-IFHBCkM](https://www.youtube.com/watch?v=XqF-IFHBCkM) · [3wj6sgbi1YA](https://www.youtube.com/watch?v=3wj6sgbi1YA) · [XIHZpZtYCzo](https://www.youtube.com/watch?v=XIHZpZtYCzo)
- https://x12.org/about/about-x12 · https://agentclientprotocol.com
- Gemini notebook `c59a205e-08a3-442e-b20a-4994104a0ff3`
- Index: [[README]]
