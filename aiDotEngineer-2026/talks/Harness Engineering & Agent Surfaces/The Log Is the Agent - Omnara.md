---
title: "The Log Is The Agent"
speaker: [Ishaan Sehgal]
company: Omnara
date: 2026-06-25
url: https://www.youtube.com/watch?v=UPwGaM2MKHY
batch: "Harness Engineering & Agent Surfaces"
format: talk (~15 min)
tags: [event-sourcing, append-only-log, durable-agents, compaction, forking, multiplayer, migration, log-lock-in, managed-agents]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Harness Engineering & Agent Surfaces]]

# The Log Is the Agent — Ishaan Sehgal (Omnara)

Captions render the company as "Amnara" or "Unara"; the metadata title says Omnara.

## TL;DR
- An agent's identity is not the model, runtime or sandbox. It's the **append-only event log**: every input, output, tool call and result, permission and failure. Skyrim analogy: the character is the save file, not the PlayStation ([0:32](https://youtu.be/UPwGaM2MKHY?t=32)).
- The loop is disposable: reconstruct state from the log → model proposes → append → run tool → append. Any worker can claim a session, advance it one step and disappear.
- Like databases, the log comes first and everything else is a projection: model context, UI, debugging, audit and compaction.
- Two objections answered. **Compaction** is a lossy projection, "a best effort lossy fork", so keep the raw log. **External side effects**: the log is the agent's *view* of the world, not the world ("forking back won't unsend" an email).
- What follows from this: reliability (a permission prompt survives a crash, unlike Claude Code resume), scalability (one process can advance thousands of agents), forking across models, multiplayer sharing, and migration between providers as an adapter problem.
- **Log lock-in is the deepest lock-in.** Whoever owns your log owns your agent. Omnara is building an open-source managed-agents platform around a session log the user owns.

## The problem
"Most agent harnesses today will treat the log as an afterthought." Claude Code and Codex write messy JSONL to local disk, fire-and-forget even in SDK mode; OpenCode's SQLite state has corruption and data-loss issues; Durable Objects shard the history ([9:52](https://youtu.be/UPwGaM2MKHY?t=592)). These are the speaker's characterizations, not verified here.

## Solution architecture
```mermaid
flowchart LR
  LOG[(Session log<br/>append-only events,<br/>user-owned)] --> W1[Worker A<br/>reconstruct state]
  W1 --> MP[Model provider<br/>Claude / GPT / Qwen]
  MP -->|append response| LOG
  W1 -->|tool request| TX[Execution environment<br/>sandbox / tools]
  TX -->|append result| LOG
  LOG --> W2[Worker B, any machine<br/>next step]
  LOG --> PJ[Projections<br/>context, UI, audit, compaction]
  LOG --> FK[Forks<br/>branch per model/strategy]
  LOG --> SH[Shared access<br/>teammate, manager, other agent]
```

## Numbers
None, apart from the example "thousands of agents" per process.

## What failed / tried first
In the Claude Code resume case, the permission prompt disappears and the agent pauses after a process death; he calls that "unacceptable in production" ([6:45](https://youtu.be/UPwGaM2MKHY?t=405)).

## Lessons
- Make log writes durable and primary, never fire-and-forget.
- Keep raw logs and treat summaries as resumable forks.
- Design workers to be stateless and fallible; there are no sticky sessions.
- Own your logs to stay portable across providers.

## Quotes
- "The character lives in the data and this is the framing that I want to bring to agents." ([1:03](https://youtu.be/UPwGaM2MKHY?t=63))
- "The important insight is that the loop is disposable." ([2:36](https://youtu.be/UPwGaM2MKHY?t=156))
- "The deepest form of lock-in is actually log lock-in." ([10:55](https://youtu.be/UPwGaM2MKHY?t=655))
- "If a provider owns your log, then the provider effectively owns your agent" ([11:28](https://youtu.be/UPwGaM2MKHY?t=688))

## Tools and companies
Omnara (open-source managed-agents platform; "amnar.com/managed" as heard), Claude Code, Codex, Claude SDK, OpenCode, Durable Objects, Anthropic Claude managed agents, Gemini managed agents, GPT, Qwen ("Gwen" in captions), GitHub, Slack.

## Q&A
None.

## Our analysis: layered context for Mahdi
- **Reliable AI:** the same event-sourcing idea as the batch 3 notes [[Let's integrate AI Agents in Event-Sourced Systems]] and [[Brains vs Hands - How to Run AI Agents Safely in Production]]. Durability belongs in the log.
- **Software factory:** our gathering runs should keep raw logs and resumable state; a crashed subagent should resume from the log, not start over.
- **Personal brand:** "log lock-in" is a sharp, contrarian line for posts about agent ownership.
- **Founder:** for personal or health agents, user-owned logs are a privacy and trust differentiator.
- **Caveat:** this was a vendor pitch for an unreleased platform (waitlist).

## Key concepts
[[Log is the agent]] · [[Event sourcing]] · [[Lossy compaction]] · [[Disposable agent loop]] · [[Log lock-in]] · [[Agent forking]]

## Open questions
- How are non-idempotent tool calls reconciled after a worker crash mid-call? (not covered)
- What is the log schema across providers? (an "adapter problem", not shown)

## References
- Talk: https://www.youtube.com/watch?v=UPwGaM2MKHY
