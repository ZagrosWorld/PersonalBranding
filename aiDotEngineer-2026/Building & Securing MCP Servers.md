---
tags: [mcp, security, oauth, context-engines, ai-engineer, aiDotEngineer-2026]
source: https://www.youtube.com/@aiDotEngineer/videos
batch: 73
parent: MCP & Tool Integration
videos: 10
notebook: 1a57ffe1-1700-4bed-89cc-294a2afc2e6c
updated: 2026-11-04
---

# Building & Securing MCP Servers

## TL;DR
- **Naive REST wrappers fail.** Curate for outcomes over operations (FastMCP).
- **The security cliff:** moving from stdio to Streamable HTTP needs OAuth 2.1, TLS, rate limits, schema-validated inputs and server-side secrets. Stdio collapses under concurrency (Lenses).
- **Enterprise identity:** separate the resource server from the authorization server and use SSO-issued tokens, centralized visibility, and fewer consent screens.
- **Access isn't understanding.** Context engines prevent doom loops and cut time and tokens.
- **Fix the harness, not the protocol:** 100+ tools burn about a third of context. Apify's mcpc CLI hides MCP behind bash.
- 7 of 10 talks covered (3 inferred), 3 skipped.

## Key ideas

### 1. Design = security
Shrink the attack surface, constrain inputs, return only what's needed. Related: [[Guardrails & Compliance]].

### 2. Transport and auth
Streamable HTTP with OAuth for production.

### 3. Context economy
Tool bloat vs. CLI wrappers. Related: [[Agent Context Management & Simulation]].

### 4. Code execution as a primitive
Running untrusted code went from CVE to core architecture. Related: [[Agent Sandboxes & Harnesses]].

```mermaid
flowchart LR
  A[Agent] -->|Streamable HTTP + OAuth| G[MCP server]
  IdP[Enterprise IdP / SSO] -->|ID + refresh tokens| AS[Authorization server]
  AS --> G
  G -->|schema-validated args| API[Backend]
  V[Vault] -.secrets server-side.-> G
  CE[Context engine] -.org knowledge.-> A
```

## Shared themes and disagreements
- **Shared:**
  - The naive-wrapper antipattern.
  - Stdio's production gap.
  - Scarce token budgets.
- **Disagreement: protocol vs. harness.** Critics prefer CLIs and APIs; proponents blame harness design.
- **Disagreement: local vs. remote.** Security teams want central remote servers; developers like stdio.

## Per-video notes
> Speakers and dates come from the metadata. Gemini spellings: "Tunay & Jeremy Fren" = Tun Shwe (Lenses), "Han Chern/Appify" = Jan Čurn/Apify, "MCPC" = mcpc, "Matt (Cloudflare)" = Matt Carey (affiliation as stated by Gemini).

### [Your MCP Server is Bad (and you should feel bad)](https://www.youtube.com/watch?v=96G7FLab8xc)
- **Speaker:** Jeremiah Lowin, Prefect · **Date:** 2026-01-12
- FastMCP is the de facto high-level interface.
- Outcomes over operations: curate for agents.
- Security cliff from stdio to HTTP.
- Validate args with JSON Schema; keep secrets out of context.
- **Keywords:** FastMCP, outcomes

### [Your Insecure MCP Server Won't Survive Production — Tun Shwe, Lenses](https://www.youtube.com/watch?v=BurJvbqFr4c)
- **Speaker:** not named in the metadata · **Date:** 2026-04-08
- Bad design means bad security.
- Five principles: small attack surface, constrained inputs, docs as defense, minimal returns, small blast radius.
- Stdio fails load tests under concurrency.
- Streamable HTTP for scaling and governance.
- **Keywords:** Streamable HTTP, blast radius

### [MCP = Mega Context Problem](https://www.youtube.com/watch?v=YBYUvGOuotE)
- **Speaker:** Matt Carey · **Date:** 2026-04-25
- Match inferred (Gemini §7; low confidence).
- Giving agents hands for external APIs.
- Running untrusted code was once a CVE and is now core.
- Rebuild sandboxing primitives for agent execution.
- **Keywords:** code execution, sandbox

### [One Login to Rule Them All: Cross-App Access for MCP](https://www.youtube.com/watch?v=EmhRyw6xeT0)
- **Speaker:** Garrett Galow, WorkOS · **Date:** 2026-04-28
- Match inferred (Gemini §3).
- MCP's isolated-app assumption breaks Okta/Entra models.
- Repeated consent screens cause friction.
- Split resource and authorization servers; SSO tokens.
- Central visibility of servers in use.
- **Keywords:** cross-app access, SSO

### [Mergeable by default: Building the context engine to save time and tokens](https://www.youtube.com/watch?v=5ID22ACI7IM)
- **Speaker:** Peter Werry, Unblocked · **Date:** 2026-05-03
- Match inferred (Gemini §4).
- Access does not equal understanding.
- Doom loops without context engines.
- Big windows find needles but repeat past mistakes.
- Context engines cut time and tokens.
- **Keywords:** context engine, doom loop

### Beyond Code Coverage: Functionality Testing with Playwright MCP ([video](https://www.youtube.com/watch?v=FWEInOtngmM))
- **Speaker:** Marlene Mhangami, Microsoft · **Date:** 2026-05-16
- Not covered in Gemini's answer (title only).

### Building Agent Interfaces: Lessons from Chrome DevTools (MCP) for Agents ([video](https://www.youtube.com/watch?v=_B4Pv9ttFgY))
- **Speaker:** Michael Hablich, Google · **Date:** 2026-06-05
- Not covered in Gemini's answer (title only).

### [Building the Engine While Flying the Plane: Launching the Figma MCP Server](https://www.youtube.com/watch?v=ZIYYsAzaLlA)
- **Speaker:** Jesse Lumarie, Figma · **Date:** 2026-08-28
- First server built in about three months.
- Local Node/Electron bridge with server events.
- Moved to remote Streamable HTTP as OAuth matured in 2025.
- Exposes resources and help articles; dogfooding drove growth.
- **Keywords:** Figma MCP, remote

### [MCP Doesn't Suck. Your Agent Does.](https://www.youtube.com/watch?v=pAnLpiAG6Es)
- **Speaker:** Jan Čurn, Apify · **Date:** 2026-10-02
- Criticism reflects harness design.
- 100+ tools waste about a third of context.
- Sub-agents isolate context but credentials can linger.
- mcpc: a universal CLI client behind bash.
- **Keywords:** mcpc, tool bloat

### Why We Deleted Our MCP Server and Rebuilt It ([video](https://www.youtube.com/watch?v=jJQoVkd5yLg))
- **Speaker:** Abhi Arya, Reducto · **Date:** 2026-10-08
- Not covered in Gemini's answer (title only).

## Glossary
| Term | Definition |
|---|---|
| Streamable HTTP | Remote MCP transport |
| stdio | Local process transport |
| Doom loop | Repeated agent failure cycle |
| Context engine | Structured org/code knowledge for agents |
| Cross-app access | Enterprise SSO-based MCP authorization |

## Background and context
- MCP lets AI applications like Claude or ChatGPT connect to data sources, tools and workflows to access information and perform tasks ([source](https://modelcontextprotocol.io/introduction)).

## References
- Videos linked above (10).
- https://modelcontextprotocol.io/introduction
- Gemini notebook `1a57ffe1-1700-4bed-89cc-294a2afc2e6c` (Nabat account)
- Index: [[README]]
