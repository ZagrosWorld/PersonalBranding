---
title: "AI Agents Don't Read Your Policy Docs. They Hit Your APIs"
speaker: ["Sam (surname not stated)"]
company: Gravitee
date: 2026-10-10
url: https://www.youtube.com/watch?v=7v2myBde05o
batch: "Browser Agents & Agent-Ready Web"
format: sponsor talk (~17.5 min, live side-by-side demo, no Q&A)
tags: [agent-governance, ai-gateway, identity, rate-limiting, semantic-caching, prompt-injection, data-exfiltration, mcp, vendor-talk]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Browser Agents & Agent-Ready Web]]

# AI Agents Don't Read Your Policy Docs. They Hit Your APIs — Gravitee

The title metadata names only the company. In the captions the speaker introduces himself as "Sam", CTO at Gravitee (captioned "Gravity", [0:17](https://youtu.be/7v2myBde05o?t=17)), so the surname is not verified.

This is a **vendor talk**: the claims about the product's capabilities come from the vendor. The demo data is described as mocked ([5:02](https://youtu.be/7v2myBde05o?t=302)–[5:30](https://youtu.be/7v2myBde05o?t=330)).

Caption problems, flagged and not corrected:
- "Groke with a Q" means Groq (inference) ([2:12](https://youtu.be/7v2myBde05o?t=132)).
- "data brick" means Databricks.
- The "set" in the stack is unclear.
- "Tim at the bat" is unclear ([13:28](https://youtu.be/7v2myBde05o?t=808)).
- "what's the level like today" ([12:48](https://youtu.be/7v2myBde05o?t=768)) is probably "weather".

Coverage: all 494 caption segments, 0:01–17:35, read end to end. No source gaps. The dashboards and packet views are on screen only.

## TL;DR
- **Claim:** governance placed in prompts, skills or markdown policy files fails, because "The agent doesn't care. Like at runtime, no one reads those documents" ([4:07](https://youtu.be/7v2myBde05o?t=247)). Move control to identity and the gateway.
- **Survey stats** (their own survey, method not given) ([0:46](https://youtu.be/7v2myBde05o?t=46)–[0:50](https://youtu.be/7v2myBde05o?t=50)): 88% of organisations have an agent in production taking action, and only 14% of those have any governance.
- **Setup** ([1:57](https://youtu.be/7v2myBde05o?t=117)–[2:30](https://youtu.be/7v2myBde05o?t=150)): a live demo through the Gravitee gateway (SaaS), with a Databricks back end and Groq inference. The left agent is controlled by its prompt and tools; the right agent has a tightly scoped identity and gateway controls.
- **Five scenarios:**
  1. **Prompt injection, "delete all bookings"** ([3:02](https://youtu.be/7v2myBde05o?t=182)).
     - Left: it executes, the calls return 200s, and the rows are really deleted.
     - Right: runtime token exchange with JWT claims valid only for the task ([3:30](https://youtu.be/7v2myBde05o?t=210)). The tool is discovered, but the call is blocked with a 403 ([4:32](https://youtu.be/7v2myBde05o?t=272)). The agent still does the allowed part, cancelling the one booking.
  2. **Data exfiltration** ([5:02](https://youtu.be/7v2myBde05o?t=302)): "full list of guests" with emails and car details.
     - Left: it leaks.
     - Right: the gateway blocks it and offers authentication through an IdP.
     - OpenTelemetry traces are available. A2A chains get messy at scale ([6:03](https://youtu.be/7v2myBde05o?t=363)).
  3. **Buggy agent loop** ([7:00](https://youtu.be/7v2myBde05o?t=420)): the same request 8 times.
     - Left: about 1,000 tokens, about 1 cent.
     - Right: a gateway rate limit of 3 per minute ([8:02](https://youtu.be/7v2myBde05o?t=482)). Requests are blocked before they reach the LLM.
  4. **Semantic caching** ([8:27](https://youtu.be/7v2myBde05o?t=507)), Redis-backed: 5 repeats of "list all my hotel bookings".
     - Left: another ~1,000 tokens.
     - Right: about 200 tokens ([9:24](https://youtu.be/7v2myBde05o?t=564)).
     - The similarity threshold is tunable on a 0–1 scale ([9:51](https://youtu.be/7v2myBde05o?t=591)). Telemetry exports to Datadog, Splunk or Prometheus ([10:29](https://youtu.be/7v2myBde05o?t=629)).
  5. **Oversized prompt** ([11:20](https://youtu.be/7v2myBde05o?t=680)): a 10-minute chat transcript, 2,000 tokens in and 312 out.
     - The gateway blocks it pre-call with a break-it-up policy.
     - Content-relevance policies also reject off-topic asks, e.g. a weather query to a hotel agent ([12:24](https://youtu.be/7v2myBde05o?t=744)–[12:48](https://youtu.be/7v2myBde05o?t=768)).
- **Scale argument** ([13:25](https://youtu.be/7v2myBde05o?t=805)): "144 agents" per human identity, attributed to a colleague; no source is given. Agents create agents, so hard-coded governance doesn't scale. He also expects regulation and audit needs ([14:06](https://youtu.be/7v2myBde05o?t=846)).
- **Other features** (vendor claims):
  - LLM routing by latency, cost or complexity ([14:54](https://youtu.be/7v2myBde05o?t=894)). Switch to Gemini or OpenAI "within three clicks" ([15:17](https://youtu.be/7v2myBde05o?t=917)), with the gateway translating between specs.
  - MCP tool curation: their CRM's server exposes 64 tools ([15:43](https://youtu.be/7v2myBde05o?t=943)). Trimming them cuts the blast radius and the tokens.
  - "Edge management" for shadow AI on laptops, released "just last week" ([16:27](https://youtu.be/7v2myBde05o?t=987)–[16:30](https://youtu.be/7v2myBde05o?t=990)).
- **Close:** governance belongs at the "infrastructure layer" ([17:20](https://youtu.be/7v2myBde05o?t=1040)).

## Architecture
```mermaid
flowchart LR
  U[User prompt] --> A[Agent and LLM]
  A --> G[Gateway identity, JWT, policies]
  G -->|allowed 200| T[MCP tools and APIs]
  G -->|blocked 403 or rate limit| R[Refusal back to agent]
  G --> C[Semantic cache]
  G --> O[OpenTelemetry logs]
  T --> DB[Databricks tables]
```

## Evidence
- The demo is described as live and unscripted, and the deleted rows are verified in the database.
- The 88%/14% survey and the 144:1 ratio are unsourced in the talk.
- The token and cost numbers come from small demos.

## Lessons
- Enforce authorization outside the model: scoped, short-lived identity and gateway policies.
- Pre-call limits (rate, size, relevance) save tokens; post-call ones don't.

## Quotes
- "The agent doesn't care." ([4:07](https://youtu.be/7v2myBde05o?t=247))
- "you can only do three every minute" ([8:02](https://youtu.be/7v2myBde05o?t=482))

## Q&A
None. The speaker points to the booth.

## Our analysis: layered context for Mahdi
- **Beginner:** don't trust an AI to follow the rules. Put a guard in front of the doors it can open.
- **Reliable AI:** the deterministic enforcement point is the key pattern. It pairs with scoped tools, as in the WebMCP note.
- **Caution:** it's a product pitch. The pattern is vendor-neutral, and he says so himself ("it hasn't got to be gravity", [14:20](https://youtu.be/7v2myBde05o?t=860)).

## Key concepts
[[AI gateway]] · [[Agent identity]] · [[Prompt injection]] · [[Rate limiting]] · [[Semantic caching]] · [[Shadow AI]] · [[MCP]]

## Open questions
- How does gateway-level identity handle delegated multi-hop A2A chains?
- What are the false-positive rates of the relevance policies?

## References
- Talk: https://www.youtube.com/watch?v=7v2myBde05o
