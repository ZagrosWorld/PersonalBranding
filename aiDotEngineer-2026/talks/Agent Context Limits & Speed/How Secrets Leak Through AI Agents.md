---
title: "How Secrets Leak Through AI Agents (and How to Stop It)"
speaker: [Joshua Mo]
company: Venice AI
date: 2026-10-11
url: https://www.youtube.com/watch?v=xn8EsW0wxyc
batch: "Agent Context Limits & Speed"
format: talk (~15 min)
tags: [privacy, secrets, exfiltration, split-key-custody, tee, confidential-compute, narrow-agent-scope, prompt-injection, observability]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Agent Context Limits & Speed]]

# How Secrets Leak Through AI Agents — Joshua Mo (Venice AI)

Coverage (audit 2026-11-07): all 302 caption segments, 0:12–15:07, read end to end from the saved JSON.

## TL;DR
- The model is only one part of an agentic system. The process built around it (logs, runtimes, tools) is where data leaks.
- In the common anti-pattern, the runtime fetches a secret from a vault (1Password, HashiCorp Vault) and **passes it to the LLM reasoning layer**. From there it can be exfiltrated through a tool call, or end up in training data.
- The fix is to bind the vault to the **agent runtime (execution layer)**, not the reasoning layer. The LLM produces non-deterministic intents, and a deterministic runtime injects the credentials.
- Other patterns: hashed IDs instead of personal data, split-key custody (separate read and write key halves), revocable handles, narrow agent scope (load only the MCP tool you need), and a prompt-injection classifier in front of the agent (LLM-based, vector search, or in-memory).
- Sandboxes (Firecracker, EC2 in a VPC) help, but sandboxing "doesn't act as a cure all": with internet access on, an agent can still exfiltrate data. TEEs with attestation make inference provably private. Confidential tool calls are still unsolved.

## The problem
With logging, "you can also accidentally store prompts and secrets by default if you're not careful" ([5:20](https://youtu.be/xn8EsW0wxyc?t=320)). In typical runtimes, "the secrets get fed directly to the LLM" ([6:24](https://youtu.be/xn8EsW0wxyc?t=384)). One breach can cost the enterprise customer behind "almost 90% of your annual revenue" (his hypothetical, [1:46](https://youtu.be/xn8EsW0wxyc?t=106)).

## Solution architecture
```mermaid
flowchart LR
  U[User request] --> CL[Classifier layer<br/>prompt-injection check]
  CL --> R[Reasoning layer: LLM<br/>no secrets, narrow tool set]
  R -->|non-deterministic intents| X[Agent runtime = execution layer<br/>deterministic, own observability]
  V[(Password vault)] -->|credentials injected here only| X
  X --> T[Tools / APIs / browser login]
  X --> SB[Sandbox: Firecracker / VPC<br/>egress monitored]
  TEE[TEE inference + attestation verifier] -.-> R
  subgraph Storage
    H[Hashed identifiers] 
    SK[Split-key encrypted payloads]
  end
  X --> Storage
```

## Additional source detail (audit)
- **Venice positioning** ([1:03](https://youtu.be/xn8EsW0wxyc?t=63)–[4:00](https://youtu.be/xn8EsW0wxyc?t=240)). This is vendor context. Venice describes itself as "private and unrestricted", "100% open AI compatible", storing no prompts or conversations, with a Studio for video, audio and image generation and transcription. It has privacy tiers: "private by default" anonymizes the user footprint when routing to providers like OpenAI and Claude, and some models are hosted in TEEs. Polled results from video generation are stored as encrypted payloads under split-key custody, so "neither can the team" read them if their accounts are compromised.
- **Observability primer** ([5:02](https://youtu.be/xn8EsW0wxyc?t=302)–[5:30](https://youtu.be/xn8EsW0wxyc?t=330)): traces are spans of work over time, metrics are counters and gauges, and logs are the messages. Logs are where prompts and secrets get stored by default.
- **Handles** ([7:50](https://youtu.be/xn8EsW0wxyc?t=470)–[8:20](https://youtu.be/xn8EsW0wxyc?t=500)): example of a database pool behind a revocable handle. He calls this important for JWT and session-key authorization.
- **Exfiltration path** ([9:00](https://youtu.be/xn8EsW0wxyc?t=540)–[9:20](https://youtu.be/xn8EsW0wxyc?t=560)): an API key pulled from the vault into the agent context can leave on a tool call to a bad actor's web server.
- **Confidential tool calls** ([14:00](https://youtu.be/xn8EsW0wxyc?t=840)–[14:50](https://youtu.be/xn8EsW0wxyc?t=890)): Venice also offers end-to-end encryption. The tension is keeping an ergonomic API while returning fully encrypted tool calls. A "very reliable solution" would let providers own the compute layer where tool calls run.

## Numbers
- The "almost 90% of your annual revenue" figure is a hypothetical example, not data.
- An MCP server may expose "15 20 different tools" when you need one ([8:27](https://youtu.be/xn8EsW0wxyc?t=507)).
- No measured results.

## What failed / tried first
- Default logging of prompts.
- Passing vault secrets through the LLM.
- Pulling every tool from an MCP server, which widens the exfiltration surface.
- Treating sandboxing as enough while internet access is on ([12:08](https://youtu.be/xn8EsW0wxyc?t=728)).

## Lessons
- Keep secrets out of the model: the reasoning layer plans, and the execution layer holds the credentials.
- Narrow scope helps twice: lower risk, and a near-empty context window performs better ([10:01](https://youtu.be/xn8EsW0wxyc?t=601)).
- Own your runtime (custom harness) so you control the steps, observability and tools.
- Store less data: hashes for rate limiting, encryption with split custody.
- He is open that confidential tool calls remain "an ongoing challenge".

## Quotes
- "storing less use uh user data directly reduces the blast radius" ([2:18](https://youtu.be/xn8EsW0wxyc?t=138)), as captioned
- "the agent runtime is essentially turned into an execution layer" ([11:04](https://youtu.be/xn8EsW0wxyc?t=664))
- "My personal suggestion is building your own agentic runtime." ([12:41](https://youtu.be/xn8EsW0wxyc?t=761))

## Tools and companies
Venice AI (private inference, TEE models, attestation verifier, Studio), Rig (Rust AI framework; he was its lead maintainer), OpenClaw, 1Password, HashiCorp Vault, Qdrant ("quadrant" in the caption), LanceDB, Firecracker, AWS EC2/VPC, Cursor, Claude Code, MCP. Model names as heard: GLM 5.2, "Kimmy 2.7".

## Q&A
None. After a pause near the end ("sorry, just give me a sec") he closed with "Yeah that's it. Thank you for listening."

## Our analysis: layered context for Mahdi
- **Reliable AI:** the same brain/hands split as [[Brains vs Hands - How to Run AI Agents Safely in Production]], here applied to secrets.
- **Software factory:** factory agents should never see tokens. Inject them in the runtime and scrub logs, which matches our own rule of never printing GITHUB_TOKEN.
- **Personal brand:** a clean diagram to redraw: vault → runtime, not vault → LLM.
- **Founder:** for a health or survival app holding sensitive data, hashed IDs and minimal logging are cheap defaults from day one.
- **Caveat:** this is a vendor talk; the privacy claims about Venice weren't independently verified.

## Key concepts
[[Secret exfiltration]] · [[Reasoning vs execution layer]] · [[Split-key custody]] · [[Trusted execution environment]] · [[Narrow agent scope]] · [[Prompt injection classifier]]

## Open questions
- How do you make tool calls confidential while keeping the API ergonomic? (open, by his own account)
- How should the classifier layer be evaluated? (not covered)

## References
- Talk: https://www.youtube.com/watch?v=xn8EsW0wxyc
