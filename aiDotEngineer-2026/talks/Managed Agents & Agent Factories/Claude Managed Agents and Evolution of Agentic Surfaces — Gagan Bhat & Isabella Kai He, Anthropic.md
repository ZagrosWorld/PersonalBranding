---
title: "Claude Managed Agents and Evolution of Agentic Surfaces"
speaker: ["Gagan Bhat", "Isabella Kai He"]
company: Anthropic
date: 2026-08-11
url: https://www.youtube.com/watch?v=K0X9QDRkIdg
batch: "Managed Agents & Agent Factories"
format: two-speaker talk plus semi-live demo (~31 min, no Q&A in captions)
tags: [managed-agents, brain-hands-decoupling, session-log, harness-staleness, vaults, dreaming, outcomes]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Managed Agents & Agent Factories]]

# Claude Managed Agents and Evolution of Agentic Surfaces — Gagan Bhat & Isabella Kai He (Anthropic)

Both are "members of technical staff" on Anthropic's applied AI team ([0:19](https://youtu.be/K0X9QDRkIdg?t=19)); names per metadata (captioned Gagen/Gogan/Goagan). This is a vendor product talk. Caption issues: cloud/claw is Claude, Enthropic/entropic is Anthropic, "opus 48" ([18:30](https://youtu.be/K0X9QDRkIdg?t=1110)) is probably Opus 4.8 (unverified), GP/gp is grep, "S sur" is SRE, "greater agent" is a grader agent, and "allow us hosts" is allowed hosts. The latency figures are Anthropic's own. **Coverage:** all 868 available caption segments (0:01–31:05) read. One caption-free stretch at 0:01–0:13 (music); cause unknown, audio not checked. Demo screens were not seen.

## TL;DR
- **Surfaces evolved over "the last three years" ([0:39](https://youtu.be/K0X9QDRkIdg?t=39)):**
  - the "messages API" ([2:28](https://youtu.be/K0X9QDRkIdg?t=148)): tokens in, tokens out;
  - hand-built "agentic loop" ([2:50](https://youtu.be/K0X9QDRkIdg?t=170)) plus production infra;
  - the Claude "agent SDK" ([3:47](https://youtu.be/K0X9QDRkIdg?t=227)): the Claude Code harness with loop, file tools and sandboxing, but you still hand-roll "credentials" ([4:11](https://youtu.be/K0X9QDRkIdg?t=251)) and hosting;
  - Claude Managed Agents: you own task, context and domain; Anthropic runs the "brain which is the agentic loop" ([5:50](https://youtu.be/K0X9QDRkIdg?t=350)) and the hands (a just-in-time sandbox), plus credentials, sessions, observability and hosting.
- **Harness principle:** "harnesses encode assumptions about what" Claude can't do ([7:37](https://youtu.be/K0X9QDRkIdg?t=457)), and those assumptions go stale. Example: Sonnet 4.5's "context anxiety" ([8:01](https://youtu.be/K0X9QDRkIdg?t=481)) led to harness context resets. Opus 4.5 no longer had "context anxiety" ([8:34](https://youtu.be/K0X9QDRkIdg?t=514)), so the resets became overhead (latency, cache discards). "when the model moves and the harness" doesn't, the agent degrades ([8:57](https://youtu.be/K0X9QDRkIdg?t=537)). Hence a "small set of primitives" ([10:00](https://youtu.be/K0X9QDRkIdg?t=600)) that can each be swapped.
- **Built for long-running async agents** (Claude Code, "claude tag", [10:21](https://youtu.be/K0X9QDRkIdg?t=621)).
- **Brain/hands split:** the "decouple the brain" decision ([11:22](https://youtu.be/K0X9QDRkIdg?t=682)). The first version co-located the loop and tools, which blocked reasoning on container setup and made failures take the whole box down. After the split, a dead sandbox gets replaced and retried. A dead brain resumes from the durable "session log" ([12:43](https://youtu.be/K0X9QDRkIdg?t=763)).
- **"three core primitives" ([12:56](https://youtu.be/K0X9QDRkIdg?t=776)):**
  - agent (model, prompts, tools, skills);
  - environment (container definition; many isolated sessions);
  - session (durable, persisted interaction record).
- **"four distinct session states" ([14:23](https://youtu.be/K0X9QDRkIdg?t=863)):** idle, running, "rescheduling" on error ([14:29](https://youtu.be/K0X9QDRkIdg?t=869)), terminated.
- **Context engineering against "context rot" ([15:01](https://youtu.be/K0X9QDRkIdg?t=901)):** the context window is no longer the session, so the harness can re-read slices from the log after discards ([15:44](https://youtu.be/K0X9QDRkIdg?t=944)). Developers customize context management and domain tools.
- **Demo (semi-live):** "Atlas" dashboard ([17:33](https://youtu.be/K0X9QDRkIdg?t=1053)), P99 at "10x over baseline" ([17:41](https://youtu.be/K0X9QDRkIdg?t=1061)).
  - The SRE investigator agent runs on "opus 48" ([18:30](https://youtu.be/K0X9QDRkIdg?t=1110)) with bash/grep tools and an MCP toolset for deploys and metrics.
  - The environment has limited networking, with "allow us hosts" (allowed hosts) set to the MCP server only ([19:10](https://youtu.be/K0X9QDRkIdg?t=1150)).
  - Log files are uploaded, a session starts, and the agent greps logs, checks deploys and the code diff, and gives the root cause.
  - An observability console shows "session logs" ([21:17](https://youtu.be/K0X9QDRkIdg?t=1277)).
- **Four lessons:**
  1. Keep credentials away from the agent: "vaults" ([22:32](https://youtu.be/K0X9QDRkIdg?t=1352)) decrypt only at tool execution.
  2. Latency: model reasoning and container setup run in parallel (or setup is skipped), giving "60% faster" time to first token at P50 ([24:01](https://youtu.be/K0X9QDRkIdg?t=1441)) and "over 90%" at P95 ([24:06](https://youtu.be/K0X9QDRkIdg?t=1446)).
  3. Session logs serve observability, memory and self-improvement via "dreaming" ([25:13](https://youtu.be/K0X9QDRkIdg?t=1513)).
  4. Tool-execution security: "self-hosted sandboxes" ([25:57](https://youtu.be/K0X9QDRkIdg?t=1557)) in your VPC, plus MCP tunnels for private MCP servers with outbound-only calls.
- **Frontier features:**
  - Dreaming: batch transcripts plus memory state are used to edit memory for the next day. They see organization-scale memory (runbooks) emerging.
  - Outcomes: a rubric plus a separate "greater" (grader) agent ([29:14](https://youtu.be/K0X9QDRkIdg?t=1754)); the agent retries until the success criteria are met.
- **Thesis:** harnesses "have become the limiting factor" ([30:28](https://youtu.be/K0X9QDRkIdg?t=1828)).

## Architecture
```mermaid
flowchart LR
  P[Your product task context] --> AG[Agent def model prompt tools skills]
  AG --> SE[Session durable log]
  EN[Environment container def] --> SE
  SE --> BR[Brain agent loop Anthropic hosted]
  BR --> HA[Hands sandbox managed or self hosted]
  HA --> V[Vault creds at tool exec]
  HA --> MT[MCP tunnel private servers]
  SE --> OB[Observability console]
  SE --> DRM[Dreaming updates memory]
  GR[Outcome grader rubric] --> BR
```

## Evidence
- TTFT improvements of 60% at P50 and over 90% at P95 are vendor-measured. The context-anxiety anecdote is first-party.

## Lessons
- Make harness assumptions explicit and re-test them on each model release. Keep the session log separate from the context window.

## Quotes
- "harnesses encode assumptions about what" Claude cannot do on its own ([7:37](https://youtu.be/K0X9QDRkIdg?t=457)). Partial quote.

## Q&A
None in captions. A dedicated Q&A appears in Part 3 (qJtcEDc_WJU).

## Our analysis: layered context for Mahdi
- **Software factories:** the agent/environment/session primitives are a clean vocabulary for a factory runtime and match Inngest's execution-layer thesis from batch 14.
- **Reliable AI:** outcome graders and credential isolation are concrete reliability and security mechanisms. All claims here are first-party.

## Key concepts (prospective pages)
[[Claude Managed Agents]] · [[Brain hands decoupling]] · [[Session log]] · [[Harness staleness]] · [[Credential vaults]] · [[Dreaming]] · [[Outcome graders]]

## Open questions
- How does the grader avoid rewarding rubric gaming?

## References
- Talk: https://www.youtube.com/watch?v=K0X9QDRkIdg
