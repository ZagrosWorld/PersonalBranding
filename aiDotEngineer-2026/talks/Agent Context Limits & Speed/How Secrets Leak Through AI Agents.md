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

## TL;DR
- The model is only one part of an agentic system. The process built around it (logs, runtimes, tools) is where data leaks.
- In the common anti-pattern, the runtime fetches a secret from a vault (1Password, HashiCorp Vault) and **passes it to the LLM reasoning layer**. From there it can be exfiltrated through a tool call, or end up in training data.
- The fix is to bind the vault to the **agent runtime (execution layer)**, not the reasoning layer. The LLM produces non-deterministic intents, and a deterministic runtime injects the credentials.
- Other patterns: hashed IDs instead of personal data, split-key custody (separate read and write key halves), revocable handles, narrow agent scope (load only the MCP tool you need), and a prompt-injection classifier in front of the agent (LLM-based, vector search, or in-memory).
- Sandboxes (Firecracker, EC2 in a VPC) help but are "a cure all" (he says sandboxing "doesn't act as" one) while internet access is on. TEEs with attestation make inference provably private. Confidential tool calls are still unsolved.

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
None. The talk ended abruptly.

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
