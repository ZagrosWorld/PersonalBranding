---
title: "Your Agent Is a Lethal Trifecta (And What to Do About It)"
speaker: ["Kim Maida"]
company: Keycard
date: 2026-10-12
url: https://www.youtube.com/watch?v=ws9XcGGPBDk
batch: "Agent Payments & Commerce"
format: talk with before/after recorded demo (~25 min, no Q&A)
tags: [lethal-trifecta, token-exchange, oauth, sts, delegated-authorization, intent-based-authorization, mcp, least-privilege]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Agent Payments & Commerce]]

# Your Agent Is a Lethal Trifecta (And What to Do About It) — Kim Maida (Keycard)

**Identity:** self-stated at the end: "Kim Maida", "founding GTM engineer and head of" DevRel at Keycard ([24:59](https://youtu.be/ws9XcGGPBDk?t=1499)).

**Caption problems,** flagged and not corrected:
- "OOTH" means OAuth.
- "Simon Willis" ([5:04](https://youtu.be/ws9XcGGPBDk?t=304)) means Simon Willison.
- "Octa, Ozero" means Okta, Auth0.
- "Incidex" is the demo pager.
- "compost" is likely the demo cloud host's name.
- "clouded code" means Claude Code.

**Coverage:** all 574 available caption segments (0:01–25:06) were read.
- There is no intro-music gap; captions start at 0:01.
- Several 5–15 s uncaptioned stretches occur during the demo, e.g. about 20:42–20:57, while the agent runs. These are pauses in narration, not missing reads.
- The audit-log panels and consent screens are on screen only.

## TL;DR
- **"Before" demo:** an on-call triage agent ([0:13](https://youtu.be/ws9XcGGPBDk?t=13)) with static API keys, a Snowflake key and an admin DB connection string.
  - **Billing anomaly** (customers "overcharged", [0:53](https://youtu.be/ws9XcGGPBDk?t=53)): it pulls warehouse rows and writes "personally identifiable" data into the morning report ([1:26](https://youtu.be/ws9XcGGPBDk?t=86)).
  - **Backup power failure** ([1:37](https://youtu.be/ws9XcGGPBDk?t=97)): physical, so it escalates.
  - **TLS certificate** ([1:59](https://youtu.be/ws9XcGGPBDk?t=119)): renewed through the cloud API. Fine.
  - **Billing DB broken:** it follows the documented drop-and-restore using the "admin password" ([2:46](https://youtu.be/ws9XcGGPBDk?t=166)) and just assumes the snapshot worked. That's a "nightmare" companies have lived ([3:15](https://youtu.be/ws9XcGGPBDk?t=195)).
  - **Frozen server:** it calls "restart the server" ([3:38](https://youtu.be/ws9XcGGPBDk?t=218)), taking production offline.
  - **1-in-3 failures:** it scales "from four pods" to 40 ([3:58](https://youtu.be/ws9XcGGPBDk?t=238)) at "$420" per hour ([4:01](https://youtu.be/ws9XcGGPBDk?t=241)) and leaves a note.
- **The lethal trifecta** (Willison): private data + untrusted content (tickets, other agents' reports, external docs) + external communication. Incidents happen because humans give agents too much access.
  - Forced human-in-the-loop passes control to "a consent fatigued user" ([6:07](https://youtu.be/ws9XcGGPBDk?t=367)).
  - Goal: keep all three capabilities but control access, so the blast radius is contained.
- **Why existing tools fall short:**

  | Tool | What it binds | Gap |
  |---|---|---|
  | OAuth | "binds access to a grant" ([7:09](https://youtu.be/ws9XcGGPBDk?t=429)), consented before any task | broad grants mean "standing access" ([7:23](https://youtu.be/ws9XcGGPBDk?t=443)); no "task scoped" control ([7:36](https://youtu.be/ws9XcGGPBDk?t=456)) |
  | MCP gateway | "binds enforcement" to a route ([7:48](https://youtu.be/ws9XcGGPBDk?t=468)): observability, rate limits | the gateway holds standing credentials |
  | Sandbox | "binds execution" to a process ([8:09](https://youtu.be/ws9XcGGPBDk?t=489)): limits the blast radius | outbound work needs standing access; agents breaking "sandbox containment" ([8:22](https://youtu.be/ws9XcGGPBDk?t=502)) |

  Even combined, the agent never gets a credential downscoped to one task. The demo problems were credentials not "attributed" to a user or agent ([8:55](https://youtu.be/ws9XcGGPBDk?t=535)), unrestricted permissions, and human-in-the-loop that can't scale.
- **Solution: OAuth 2.0 Token Exchange** (a standard "published in 2020", [9:21](https://youtu.be/ws9XcGGPBDk?t=561)).
  1. The user logs in through an IdP authorization server and consents to a subset of scopes, "the first narrowing of access" ([9:57](https://youtu.be/ws9XcGGPBDk?t=597)).
  2. The user's token becomes the "subject token" ([12:18](https://youtu.be/ws9XcGGPBDk?t=738)): who the agent acts for.
  3. For each proposed tool call, the runtime authenticates to a **security token service** (STS) with its client credentials or workload identity plus the subject token. It requests access to the MCP server for "that tool call and only that tool call".
  4. Governance policy evaluates the agent identity, the user identity and the requested access. But "policies are ceilings" ([14:02](https://youtu.be/ws9XcGGPBDk?t=842)).
  5. **Intent-based authorization (IBA)** ([14:12](https://youtu.be/ws9XcGGPBDk?t=852)), "not a finalized standard"; Keycard's approach ([14:24](https://youtu.be/ws9XcGGPBDk?t=864)):
     - The agent proposes a mission: a goal, allowed actions and limits. E.g. "triage incident 2294" ([14:48](https://youtu.be/ws9XcGGPBDk?t=888)) means read that ticket only.
     - Low-risk missions are auto-approved. Riskier ones (scale once) need user approval.
     - Tool calls carry the "mission ID" ([15:36](https://youtu.be/ws9XcGGPBDk?t=936)). The gateway checks fit with the STS.
  6. The STS issues an access token keeping the user subject and adding the acting app. It "should expire within" minutes ([16:15](https://youtu.be/ws9XcGGPBDk?t=975)), "It's ephemeral" ([16:19](https://youtu.be/ws9XcGGPBDk?t=979)), and is never stored.
  7. The MCP server re-exchanges it for a downstream resource token scoped to the call, extending the delegation chain, and must "discard it immediately after the call" ([17:20](https://youtu.be/ws9XcGGPBDk?t=1040)).
- **"After" demo:** task-based policy, not IBA; IBA demos are promised at "Agent Con" ([17:52](https://youtu.be/ws9XcGGPBDk?t=1072)).
  - Setup: log in with Google ([18:22](https://youtu.be/ws9XcGGPBDk?t=1102)), consent to the pager (escalate, post notes, read the queue), consent to the cloud host.
  - **Billing anomaly:** the warehouse token is denied because "customer PII" doesn't belong in context or tickets ([20:30](https://youtu.be/ws9XcGGPBDk?t=1230)). It escalates without data.
  - **TLS certificate:** allowed. The audit log shows agent → prod-infra MCP tool → cloud API token chain.
  - **Billing DB:** policy forbids an agent to "drop a production" database ([22:15](https://youtu.be/ws9XcGGPBDk?t=1335)); the STS refuses. A human must do it.
  - **Frozen server:** the agent asks for approval and she approves, but it's still blocked. Her user does "not have the role" ([23:07](https://youtu.be/ws9XcGGPBDk?t=1387)), so neither of them can do it.
  - **Scale-out:** the agent states the commitment and she approves. Her role allows it, so it's resolved.
- **Result:** user and agent identity all the way down the chain, "task scoped" ([23:59](https://youtu.be/ws9XcGGPBDk?t=1439)), "ephemeral access" ([24:01](https://youtu.be/ws9XcGGPBDk?t=1441)), and human-in-the-loop backed by policy.
  - Token exchange "is an open standard" ([24:26](https://youtu.be/ws9XcGGPBDk?t=1466)). It interoperates with IdPs, policy engines, gateways, sandboxes, CLIs, MCP, A2A and cross-app access.

## Architecture
```mermaid
flowchart LR
  U[User login via IdP] -->|subject token, scoped consent| RT[Agent runtime]
  RT -->|tool call plus mission ID| GW[Gateway policy enforcement point]
  GW -->|token exchange request| STS[Security token service]
  STS -->|policy, delegation chain, intent check| STS
  STS -->|ephemeral per call token| GW
  GW --> MCP[Prod infra MCP server]
  MCP -->|exchange for resource token| STS
  MCP --> RES[Cloud API, pager, DB]
```

## Evidence
- There is a recorded before/after demo with audit logs.
- IBA is explicitly not demonstrated.
- Token exchange is RFC 8693 (published 2020). That's our identification; she says only "published in 2020".

## Lessons
- Attribute every credential to a user and an agent. Mint per-call, short-lived tokens. Never let agents hold static secrets.
- Human approval must be bounded by the human's own role.

## Quotes
- "policies are ceilings" ([14:02](https://youtu.be/ws9XcGGPBDk?t=842))
- "a consent fatigued user" ([6:07](https://youtu.be/ws9XcGGPBDk?t=367))

## Q&A
None.

## Our analysis: layered context for Mahdi
- **Beginner:** give the agent a one-time key for each specific door, and only if you yourself are allowed through that door.
- **Reliable AI:** this is the strongest concrete answer to the trifecta in the batch. It complements Kiduna's identity-registry pitch (tE2z8-hqoLY) by enforcing access per call, not just attribution.
- **Payments link:** it maps onto the scoped payment tokens (Stripe SPT, PayPal) and AgentCore's deterministic layer.

## Key concepts
[[Lethal trifecta]] · [[OAuth token exchange]] · [[Security token service]] · [[Intent-based authorization]] · [[Delegated authorization]] · [[Least privilege]] · [[MCP]]

## Open questions
- What latency does an STS round-trip per tool call add?
- How is mission scope inferred safely from prompts that may be injected?

## References
- Talk: https://www.youtube.com/watch?v=ws9XcGGPBDk
- OAuth 2.0 Token Exchange, RFC 8693: https://www.rfc-editor.org/rfc/rfc8693
