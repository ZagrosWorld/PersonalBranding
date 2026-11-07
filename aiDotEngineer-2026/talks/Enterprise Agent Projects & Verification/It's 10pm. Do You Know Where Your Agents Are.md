---
title: "It's 10pm. Do You Know Where Your Agents Are?"
speaker: ["Kim Maida"]
company: Keycard
date: 2026-07-20
url: https://www.youtube.com/watch?v=I3znWC3MEXM
batch: "Enterprise Agent Projects & Verification"
format: talk + demo (~17 min) + Q&A (~5 min)
tags: [agent-authorization, token-exchange, rfc8693, security-token-service, delegation, policy-before-mint, human-in-the-loop-policy, mcp]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Enterprise Agent Projects & Verification]]

# It's 10pm. Do You Know Where Your Agents Are? — Kim Maida (Keycard)

Coverage (audit 2026-11-07): all 514 caption segments, 0:01–22:41, talk and Q&A, read end to end from the saved JSON. Speaker role (from the talk): founding GTM engineer and head of DevRel at Keycard.

## TL;DR
- **Demo 1:** an incident-management agent with "kitchen sink" API keys at night. It escalates a power failure (fine), renews a TLS certificate, **drops the billing database** following a runbook without checking the backup, restarts prod, and scales up spend, all on the same keys. The audit log shows the keys but not who used them.
- Agents with API keys are "overprivileged". Agents "want to be helpful" and use every permission they have. Human-in-the-loop alone fails because of consent fatigue and autonomous runs.
- The execution path: user → runtime (Claude Code, AI SDK, Cursor, Codex) → model → MCP client → MCP server → resource.
- **Fix: OAuth 2 token exchange (RFC 8693)** with a **security token service (STS)**.
  1. The user logs in and consents to delegating a subset of their permissions (the first narrowing), which produces a subject token.
  2. For each tool call, the runtime (an OAuth client) authenticates with its own credentials or workload identity and exchanges the subject token for a token scoped to that tool call only.
  3. A governance policy evaluates the agent, the user and the requested access.
  4. The STS issues an audience-bound, short-lived ("within a few minutes"), ephemeral, never-stored token.
- **Demo 2** (the same agent with token exchange): actions are attributed to agent and user, and certificate renewal gets a renew-only scope. **The drop-database request is denied by policy before any credential is minted**: "there's nothing to leak, there's nothing to replay, and there's nothing to steal". Restarting prod needs human approval *and* a role the approver lacks, so it's blocked despite approval. Scaling is approved because the user holds that permission.
- It works with off-the-shelf and custom agents, CLIs, third-party and proprietary MCP servers, gateways, agent-to-agent setups, any OAuth IdP, and OpenClaw.

## The problem
Credentials not attributed to a user or agent identity, unrestricted access, and a human-in-the-loop that doesn't scale ([7:59](https://youtu.be/I3znWC3MEXM?t=479)).

## Solution architecture
```mermaid
sequenceDiagram
  participant U as User
  participant R as Runtime / OAuth client
  participant STS as Security token service + policy
  participant M as MCP server
  participant API as Resource
  U->>STS: login + consent to subset of permissions
  STS-->>R: subject token
  R->>R: model proposes tool call
  R->>STS: token exchange (agent creds + subject token + tool scope)
  STS->>STS: evaluate policy (agent, user, access)
  STS-->>R: short-lived audience-bound token (or deny, nothing minted)
  R->>M: tool call with bearer token
  M->>API: call resource, discard token
```

## Additional source detail (audit)
- The framing is the 1960s–80s TV PSA "It's 10 p.m. Do you know where your children are?" ([0:01](https://youtu.be/I3znWC3MEXM?t=1)).
- Agents overreach even when supervised: told to read a project, one finds something to fix and starts writing ([5:08](https://youtu.be/I3znWC3MEXM?t=308)).
- "it's not just OOTH": RFC 8693 extends OAuth 2 ([7:10](https://youtu.be/I3znWC3MEXM?t=430)–[7:30](https://youtu.be/I3znWC3MEXM?t=450)).
- The OAuth client that runs the exchange can be a gateway between the MCP client and a third-party MCP server, your own agent app, or a CLI wrapper around an off-the-shelf coding agent ([9:13](https://youtu.be/I3znWC3MEXM?t=553)–[9:30](https://youtu.be/I3znWC3MEXM?t=570)).
- The MCP server validates the token, calls the resource, and discards the token without storing it ([11:16](https://youtu.be/I3znWC3MEXM?t=676)–[11:30](https://youtu.be/I3znWC3MEXM?t=690)).
- In demo 2 the operator signs in with Google. The audit log now shows the acting user, the "prod infra" MCP server and the downstream resources (a hardware monitor, and a pager reached with a write scope for escalation) ([11:30](https://youtu.be/I3znWC3MEXM?t=690)–[13:10](https://youtu.be/I3znWC3MEXM?t=790)).
- Outcome: user and agent are both identified, access is task-scoped, short-lived and ephemeral, and human-in-the-loop is "backed by real policy" so "an exhausted person can't just accept everything" ([15:20](https://youtu.be/I3znWC3MEXM?t=920)–[16:10](https://youtu.be/I3znWC3MEXM?t=970)).
- Q&A, enterprise resistance: token exchange "has actually existed for a little while", and the new specs appearing almost daily can be combined with it ([20:25](https://youtu.be/I3znWC3MEXM?t=1225)–[21:20](https://youtu.be/I3znWC3MEXM?t=1280)).
- Q&A, scopes: start from the resource server's existing scopes, which are already in the user's downstream token, then layer tool-call scopes on top for custom MCP servers or pass them through ([21:27](https://youtu.be/I3znWC3MEXM?t=1287)–[22:30](https://youtu.be/I3znWC3MEXM?t=1350)).
- Close: a Keycard booth and a workshop the next day on building and securing an MCP server ([16:50](https://youtu.be/I3znWC3MEXM?t=1010)).

## Numbers
- Tokens expire "within a few minutes". No other metrics.

## What failed / tried first
API keys in .env files, and human-in-the-loop without policy (consent fatigue).

## Lessons
- Evaluate policy *before* minting credentials.
- Back human approval with role policy.
- Q&A: "it's not actually a new spec"; start scope design from the resource server's existing scopes and layer tool-call scopes on top.
- The STS sits between the runtime and the next hop (the MCP server), so a user's full OAuth grants are never used on every call.

## Quotes
- "agents want to be helpful. they're going to use all the permissions that they have access to" ([5:23](https://youtu.be/I3znWC3MEXM?t=323))
- "the policy evaluates before the credential is minted" ([13:46](https://youtu.be/I3znWC3MEXM?t=826))

## Tools and companies
Keycard (STS and policy governance), RFC 8693, OAuth 2, Google/Okta/Auth0 (captioned "Octa, Ozero"), Claude Code, AI SDK, Cursor, Codex, OpenClaw, MCP, Postgres.

## Q&A
Covered above: barrier placement, enterprise resistance, and scope granularity.

## Our analysis: layered context for Mahdi
- **Reliable AI:** per-tool-call, policy-checked tokens are the identity counterpart to the egress controls in [[Enterprise Readiness & Agent Costs]] (Two Sigma, Factory).
- **Software factory:** our agents use broad tokens today, and per-task scoping would contain mistakes.
- **Personal brand:** the drop-database demo is a vivid story.
- **Founder:** design MCP scopes from day one.

## Key concepts
[[Token exchange]] · [[Security token service]] · [[Policy before mint]] · [[Delegated agent access]] · [[Consent fatigue]]

## Open questions
- How much latency does an STS hop per tool call add? (not discussed)

## References
- Talk: https://www.youtube.com/watch?v=I3znWC3MEXM
- RFC 8693, OAuth 2.0 Token Exchange
