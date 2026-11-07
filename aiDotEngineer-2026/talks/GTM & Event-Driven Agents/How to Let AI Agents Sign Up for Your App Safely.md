---
title: "How to Let AI Agents Sign Up for Your App Safely"
speaker: [Isabelle Williams]
company: WorkOS
date: 2026-10-23
url: https://www.youtube.com/watch?v=uTrY8slys0w
batch: "GTM & Event-Driven Agents"
format: talk + demos (~18 min)
tags: [agent-auth, auth-md, id-jag, oauth, agent-tokens, scoped-permissions, revocation, plg, workos, mcp]
transcript: youtube-transcript-api (timestamped)
---
Up: [[GTM & Event-Driven Agents]]

# How to Let AI Agents Sign Up for Your App Safely — Isabelle Williams (WorkOS)

Coverage (audit 2026-11-07): all 487 caption segments, 0:01–18:28, read end to end from the saved JSON.

## TL;DR
- "your next user is an agent". Personal agents will handle discovery, sign-up and the path to the "aha moment".
- **Let agents in:** `auth.md` (heard as "off.md"), an open protocol and a markdown file you host. It tells agents how to get access, create an account and call your API; your app still enforces access.
- **Connect agents to real users**, two ways:
  1. **Claim flow:** anonymous limited actions → claim token → the user signs in and enters a one-time code → OAuth access token. This causes sign-up friction.
  2. **ID-JAG:** the agent provider signs an identity assertion (name, verified email, audience = your app); your auth server verifies it and decides on the account and scopes. No manual steps.
- **Limit and revoke:** issue **agent tokens**, never the user's token. Their scopes are the intersection of the user's permissions and the agent blueprint's ceiling, the subject is the agent ID, and they can be revoked separately.

## The problem
Product-led growth assumed a human signing up; with agents, a link → sign-up → code → email-verify flow "is where you lose your user" ([4:37](https://youtu.be/uTrY8slys0w?t=277)). Corporate travel adds compliance and money risk, so an agent must not "go rogue".

## Solution architecture
```mermaid
sequenceDiagram
  participant U as User
  participant A as Agent
  participant P as Agent provider (issuer)
  participant AS as App auth server (Waypoint)
  participant API as App API
  A->>AS: discover via auth.md / OAuth metadata
  A->>U: consent to share name + verified email?
  U-->>A: yes
  A->>P: request ID-JAG (aud = Waypoint)
  P-->>A: signed ID-JAG
  A->>AS: present ID-JAG
  AS->>AS: verify signature, create/link account, choose scopes
  AS-->>A: access token
  A->>API: call on behalf of user
  Note over AS,API: In-app agents get agent tokens:<br/>scopes = user perms ∩ blueprint ceiling, sub = agent ID, revocable
```
- ID-JAG = "Identity Assertion Joined Authorization Grant … a spec in the IETF", the same base as Anthropic's enterprise-managed authorization in the MCP spec and Okta's cross-app access ([7:14](https://youtu.be/uTrY8slys0w?t=434)).
- Demo 1: the agent harness, logged in as a new user "Sam Rivera", rejects tools that need a browser sign-up or an API key, picks the app that allows agent sign-up, asks consent (plus an elevated scope for dinner bookings), and creates the account and itinerary hands-free ([9:54](https://youtu.be/uTrY8slys0w?t=594)).
- Demo 2: the fund agent moves "$70" to cover Alex's "$250 shortfall" but can't change the budget. The user "Jordan" raises it to 2,000 with her own token, then the agent finishes the rebalance ([16:08](https://youtu.be/uTrY8slys0w?t=968)).

## Additional source detail (audit)
- **Setup** ([0:01](https://youtu.be/uTrY8slys0w?t=1)–[1:02](https://youtu.be/uTrY8slys0w?t=62)): the speaker is a product manager at WorkOS. Waypoint is a travel app she "live coded with Cursor", with individual and company-travel tiers. She mentions "Muse and Instinct" (as captioned) among recent personal agents. The demo captions alternate between "Waypoint" and "Waygo".
- **Claim-flow detail** ([4:05](https://youtu.be/uTrY8slys0w?t=245)–[5:00](https://youtu.be/uTrY8slys0w?t=300)): anonymous actions return an access token plus a claim token. When the user wants ownership, the agent gives them a link and a one-time code. The user signs up or in at Waypoint and enters the code, and OAuth then issues an access token on the user's behalf.
- **ID-JAG anatomy** ([8:05](https://youtu.be/uTrY8slys0w?t=485)–[8:50](https://youtu.be/uTrY8slys0w?t=530)): the header carries type ID-JAG, the signing algorithm and the key. The payload carries the issuer (the agent provider), the user's name, email and whether the email was verified, the audience (Waypoint) with a Waypoint-known client ID, and the validity window. It's signed with the issuer's key, and Waypoint decides whether to trust it, create or link the account, and which scopes to grant.
- **Demo 1 outcome** ([10:20](https://youtu.be/uTrY8slys0w?t=620)–[11:30](https://youtu.be/uTrY8slys0w?t=690)): other tools were blocked (one needed a browser sign-up, TripIt needed an API key). The result was an itinerary plus a dinner booking at "Quality Bistro" and a shareable link, all "without any interaction on my part".
- **Why move funds** ([12:20](https://youtu.be/uTrY8slys0w?t=740)–[13:20](https://youtu.be/uTrY8slys0w?t=800)): one traveller flies from San Francisco (expensive) and another takes the train from Boston, so funds shift within budget and approval rules. Jordan alone can approve budgets and rules.
- **Read-only agent** ([12:40](https://youtu.be/uTrY8slys0w?t=760), [14:40](https://youtu.be/uTrY8slys0w?t=880)–[15:25](https://youtu.be/uTrY8slys0w?t=925)): a chatbot that can explain budget problems but not act. Its blueprint has one permission. The session view shows Jordan's token (many permissions), the blueprint and the issued agent token (subject = agent ID, acting on behalf of Jordan).
- **Close** ([17:40](https://youtu.be/uTrY8slys0w?t=1060)–[18:20](https://youtu.be/uTrY8slys0w?t=1100)): QR codes for auth.md (open standard) and WorkOS agent auth, the product behind the agent tokens. She mentions standards announcements "just over the past week" ([11:40](https://youtu.be/uTrY8slys0w?t=700)).

## Numbers
| Claim | Value | Source |
|---|---|---|
| WorkOS customers | "over 3,000 customers" (vendor claim) | [0:01](https://youtu.be/uTrY8slys0w?t=1) |
| Demo budget figures | "$70" available, "$250 shortfall", budget changed "to 2,000" | [14:36](https://youtu.be/uTrY8slys0w?t=876), [16:08](https://youtu.be/uTrY8slys0w?t=968) |
These are demo values, not results.

## What failed / tried first
- Human-only sign-up flows (agents get blocked by browser sign-ups and API keys).
- Handing agents the user's token or an API key: no attribution, no separate revocation, no scope limit ([13:34](https://youtu.be/uTrY8slys0w?t=814)).

## Lessons
- Publish an agent-readable entry point (auth.md) as part of product-led growth for agents.
- Offer an anonymous trial with limited scope, then expand scopes once the agent is tied to a user.
- Prefer identity assertions from the agent provider over manual claim flows.
- Give every agent its own token with ceiling ∩ user scopes, attribution and revocation.
- Build on open standards for agents to sign up, act and pay.

## Quotes
- "your next user is an agent" ([0:01](https://youtu.be/uTrY8slys0w?t=1))
- "it's not meant for us. It's meant for your agent." ([2:34](https://youtu.be/uTrY8slys0w?t=154))
- "it's going to all need to be built on open standards" ([11:29](https://youtu.be/uTrY8slys0w?t=689))

## Tools, standards, companies
auth.md (open protocol), ID-JAG (IETF draft), OAuth, MCP enterprise-managed authorization (Anthropic), Okta cross-app access, WorkOS agent auth, Cursor (used to build the demo app "Waypoint"), Claude Code, "Muse" and "Instinct" (personal agents, as heard), TripIt, OpenAI.

## Q&A
None in the recording.

## Our analysis: layered context for Mahdi
- **Reliable AI:** agent token = user scopes ∩ blueprint ceiling is the least-privilege pattern every agent product needs; it matches Maersk's write gates and Orkes's deterministic hands in this batch.
- **Software factory:** factory bots should carry their own identity and scoped tokens, not a developer's personal access token.
- **Personal brand:** agent-led growth (auth.md as the new landing page) is a timely topic.
- **Founder (health/survival apps):** let personal agents sign up through ID-JAG, but keep health-record scopes behind explicit, revocable consent.

## Key concepts
[[auth.md]] · [[ID-JAG]] · [[Agent tokens]] · [[Scope ceiling]] · [[Agent-led growth]] · [[Claim flow]]

## Open questions
- How does abuse prevention work for anonymous agent trials? (not covered)
- How mature is the ID-JAG draft, and which providers issue it? (not covered)

## References
- Talk: https://www.youtube.com/watch?v=uTrY8slys0w
