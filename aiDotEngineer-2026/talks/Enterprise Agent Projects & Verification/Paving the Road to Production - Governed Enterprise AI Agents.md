---
title: "Paving the Road to Production: Governed Enterprise AI Agents"
speaker: ["Harish Gaggar"]
company: Intuit Credit Karma
date: 2026-10-14
url: https://www.youtube.com/watch?v=tZycGA_Fbfo
batch: "Enterprise Agent Projects & Verification"
format: recorded talk + demos (~29 min)
tags: [paved-road, dev-portal, mcp-gateway, custom-mcp, langgraph, hitl, agent-memory, tracking-eval, pii-redaction, context-optimizer]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Enterprise Agent Projects & Verification]]

# Paving the Road to Production: Governed Enterprise AI Agents — Harish Gaggar (Credit Karma)

The captions render the self-introduction as "Sharish Gokar"; the name is from metadata. He is a senior staff software engineer at Intuit Credit Karma who owns the AI analytics infrastructure.

Coverage (audit 2026-11-07): all 805 caption segments, 0:03–29:24, read end to end from the saved JSON.

## TL;DR
- Agents fail in production because foundational controls are missing: an auth gateway, the right MCP tools, tracking and eval, memory, PII blocking and context optimization. The answer is an **enterprise framework, not just an agent**.
- **Paved road:** register the agent and get an ID → submit details on a **dev portal** (use case, LangGraph/LangChain, Python/TypeScript, skills and prompts) → the portal generates a repository *with* memory, tracking/eval, context-optimizer and PII frameworks pre-wired, *plus* production resources (workload identity, memory DB, eval tables, secrets).
- Local Docker testing → PR (two approvals) → central agent registry (with a Langfuse trace link) → CI/CD image scanning → Kubernetes namespace deployment with K8s-to-GSA workload identity binding.
- **Custom MCP servers** (FastMCP), recommended for air-gapped setups: every tool is reviewed by internal security, with filters, limits and field blocking.
- **MCP gateway:** a one-time auth stores the session in Redis and returns a JWT. Then `tools/call` on `/<namespace>/mcp` (e.g. Artifactory, GitHub) → the gateway unwraps and attaches the user token → the server calls the API with the user's scope. There's no direct endpoint access.
- **Gateway monitoring:** logs (ELK, Loki, CloudWatch), OpenTelemetry → Tempo traces and Prometheus metrics (P95 per tool, auth rejection spikes) → Grafana ("graph now" in captions).
- **LangGraph flow:** interpret → classify (read / modify / delete / sensitive) → plan subgraph (fetch evidence via gateway and MCP) → policy check. Reads execute; writes and sensitive operations go to **HITL** approval. Everything goes to the audit log.
- **Memory:** threads → run IDs → per-node checkpoints (SQLite locally, Cloud Spanner on GCP).
- **Tracking and eval:** six tables per agent (job tracking, quality checks with eight checks per run, eval scores 0–1, quality metrics, tool invocations, trajectory), which can be aggregated into ROI dashboards.
- **PII/secret blocking:** typed detectors with severity; above "90%" it blocks and redacts before the LLM, memory, eval or tracing.
- **Context optimizer:** select by token budget → re-rank → dedupe → compress. Demo: 24,000 → 2,400 tokens and 24,000 → about 1,500 on a Slack bot ("almost like 90% saving"). He says typical savings are "70 to 78%".

## The problem
"many agents, uh uh generally get failed in productions because their foundation controls are missing" ([1:04](https://youtu.be/tZycGA_Fbfo?t=64)).

## Solution architecture
```mermaid
flowchart LR
  DP[Dev portal] --> REPO[Repo with memory/eval/PII/optimizer frameworks]
  DP --> RES[Workload identity, memory DB, eval tables, secrets]
  REPO --> CI[PR + CI/CD scan + registry] --> K8S[K8s namespace]
  K8S --> AG[LangGraph agent: interpret → classify → plan → policy]
  AG -->|JWT| GW[MCP gateway: Redis session, routing]
  GW --> MS[Custom MCP servers, security-reviewed tools] --> API[Endpoints with user scope]
  AG -->|write/sensitive| HITL[Human approval]
  AG --> AUD[Audit log]
  GW --> OBS[OTel → Tempo + Prometheus → Grafana]
```

## Demo and detail walkthrough (source)
- **Why centralize** ([5:07](https://youtu.be/tZycGA_Fbfo?t=307)): developers otherwise stick to one or two frameworks, or whatever their AI assistant generates. Central frameworks keep controls consistent and make results visible in one place.
- **Gateway monitoring examples** ([12:15](https://youtu.be/tZycGA_Fbfo?t=735)–[13:20](https://youtu.be/tZycGA_Fbfo?t=800)): logs answer "show me ... all last 401s in my last 10 minutes" and "what did OAuth do when the token refresh failed". Tempo traces answer which tool was slow, whether a call came from an agent or an IDE, and the exact error. Prometheus holds P95 latency per tool and auth-rejection spikes.
- **Memory demo** ([18:22](https://youtu.be/tZycGA_Fbfo?t=1102)–[19:23](https://youtu.be/tZycGA_Fbfo?t=1163)): against the local SQLite store, an empty table gains one record per query (thread ID, question, time). Further queries show message count per thread, metadata (tools invoked, thread and run IDs), the MCP tool names executed, and the order of LangGraph nodes called. Production uses Cloud Spanner on GCP, or the equivalents on Azure and AWS.
- **Tracking and eval demo** ([19:23](https://youtu.be/tZycGA_Fbfo?t=1163)–[23:27](https://youtu.be/tZycGA_Fbfo?t=1407)): this is agent-level tracking, separate from gateway monitoring. It records query, response, model, token cost and quality "from the day one". With 100 agents you get 100 projects with their own tables, which can be aggregated months later into executive ROI dashboards. The six tables:
  - job tracking: request ID, session ID, agent name, question, output, completion, time, model
  - quality: "eight quality checks per run", one row each, e.g. success, latency, cost, tool accuracy, safety
  - eval scores: one 0–1 scoreboard row per run
  - quality metrics: nested fields for response quality, safety, latency, cost and tool stats
  - tool invocations: which MCP tool ran, how long it took, and whether it succeeded
  - agent trajectory: each LLM call and graph state in order (plan, summarize)
- **PII/secrets** ([23:27](https://youtu.be/tZycGA_Fbfo?t=1407)–[24:28](https://youtu.be/tZycGA_Fbfo?t=1468)): typical leaks are sensitive uploaded docs and API keys typed into prompts. Detection is per data type with a severity; above about 90% it blocks and redacts "the moment it get ingested", before the LLM, memory DB, tracking tables or tracing.
- **Context-optimizer demo** ([25:30](https://youtu.be/tZycGA_Fbfo?t=1530)–[27:34](https://youtu.be/tZycGA_Fbfo?t=1654)): "find me all the artifacts in my JFrog Artifactory" used 24,000 tokens, and 2,400 with the optimizer on. In the Slack bot, "tell me all my Docker images across all the repositories in Artifactory" went from about 24,000 to about 1,500.
- **Takeaways** ([27:34](https://youtu.be/tZycGA_Fbfo?t=1654)–[29:00](https://youtu.be/tZycGA_Fbfo?t=1740)): build the enterprise framework first; route every tool call, local or agent, through a central authenticated MCP gateway; let MCP servers control which tools run; monitor and audit tool executions; keep human-in-the-loop for high-risk actions; always run a context optimizer to justify cost.
- Close: his MCP book on Amazon ("free in Kindle") and an invitation to ask questions on LinkedIn or Twitter.

## Numbers (speaker claims)
- 24,000 → 2,400 tokens and 24,000 → about 1,500 ([25:54](https://youtu.be/tZycGA_Fbfo?t=1554)); typical 70–78% savings ([26:57](https://youtu.be/tZycGA_Fbfo?t=1617)); eight quality checks per run; six tables; PII severity threshold "above 90%".

## What failed / tried first
Developers individually picking one or two frameworks, which gave inconsistent controls; hence centralizing.

## Lessons
- Bake the governance frameworks into the template repository.
- Route every tool call through an authenticated gateway.
- Store eval data from day one to prove ROI later.

## Quotes
- "make sure that we build an enterprise framework, um not just an agent" ([27:28](https://youtu.be/tZycGA_Fbfo?t=1648))
- "There should not be direct access provided um on any endpoints." ([11:29](https://youtu.be/tZycGA_Fbfo?t=689))

## Tools and companies
Intuit Credit Karma, LangGraph/LangChain, FastMCP, Redis, JWT, Langfuse ("length fuse" in captions), Kubernetes, GCP (Cloud Spanner, workload identity, BigQuery), SQLite, ELK, Loki, CloudWatch, OpenTelemetry, Tempo, Prometheus, Grafana, JFrog Artifactory, GitHub, Slack. He also mentions his own MCP book on Amazon.

## Q&A
None (a recorded talk).

## Our analysis: layered context for Mahdi
- **Reliable AI:** the paved-road template is the enterprise form of governance as code from [[Most Enterprise Agentic Projects Are Doomed, Here's Why]].
- **Software factory:** a cookiecutter repo with eval tables and a PII filter is cheap to copy.
- **Personal brand:** the context-optimizer demo is persuasive, but it's one query each time.
- **Founder:** add a context-pruning stage before LLM calls for cost.

## Key concepts
[[Paved road for agents]] · [[MCP gateway]] · [[Agent memory checkpoints]] · [[PII redaction before LLM]] · [[Context optimizer]]

## Open questions
- Did the 90% pruning reduce answer quality? (not shown)

## References
- Talk: https://www.youtube.com/watch?v=tZycGA_Fbfo
