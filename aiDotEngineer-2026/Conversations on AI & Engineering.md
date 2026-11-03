---
tags: [ai-engineer, software-engineering, claude-code, code-quality, aiDotEngineer-2026]
source: https://www.youtube.com/@aiDotEngineer/videos
batch: 31
parent: Coding Agents & AI-Assisted Development
videos: 8
notebook: 7b8d60d0-fc9d-415c-b4b9-240539f0be4b
updated: 2026-11-03
---

# Conversations on AI & Engineering

## TL;DR
- Engineering roles are collapsing into smaller teams of "product engineers"; juniors are expected to think like seniors.
- Coding agents work because software already has verification infrastructure (git, tests, compilers, linters); knowledge work lacks an "undo".
- AI makes it easy to say yes to everything. Linear argues taste and saying no matter more than ever.
- Code quality exists for two reasons, understanding and safe change, and AI creates a new class of disposable software where that matters less.
- Claude Code can be the "brain" while a human is the "hands", even for hardware reverse engineering.

## Key ideas

### 1. The role shift
Non-coding collaborators can now ship code with agents; startups fold devops, testing and product into engineering; early-career engineers need planning and business sense. Related: [[Systems Thinking Over Code]].

### 2. Why coding agents lead
Repos, commit history and PRs make agent actions trackable and reversible; tests, type systems, compilers and linters catch errors before execution. Knowledge-work actions (e.g. mass email) can't be reverted, so infrastructure, not models, is the bottleneck there.

### 3. Taste vs. abundance
At Linear ~10% of incoming bugs are fixed by single-shot AI runs, but deciding root causes, UX and animation still needs human taste. Related: [[Code Quality & Autonomy]].

### 4. Durable vs. disposable software
Tests, debuggers and observability serve understanding and safe modification. When replacement cost, dependencies and failure consequences are near zero, the software is disposable and quality practices matter less.

### 5. Agent design patterns
The Claude Certified Architect exam covers agentic architecture, Claude Code workflows, prompting/JSON, MCP integration and context management. Key anti-pattern: one agent overloaded with too many tools. Related: [[Agent Design Pitfalls & Perception]].

```mermaid
flowchart LR
  subgraph SW[Software work]
    G[Git history: context + revert] --> V[Tests / types / linters]
  end
  subgraph KW[Knowledge work]
    E[Emails, CRM actions: no undo] --> X[Little automated verification]
  end
  V --> A[Agents run near-autonomously]
  X --> B[Infrastructure is the bottleneck]
  A --> Q{Software lifespan?}
  Q -->|durable| D[Quality, taste, review still matter]
  Q -->|disposable| P[Quality matters less]
```

## Shared themes and disagreements
- **Shared:** agents moved past autocomplete into multi-step loops; engineers move up to architecture, loops, prompts and harnesses; safe execution depends on verification.
- **Disagreement - code quality:** the disposable-software view says quality matters less when replacement is cheap; Linear insists on craft and saying no to avoid bloat. The Capital One talk reconciles them: "it depends" on durability.
- **Disagreement - who benefits:** software is uniquely advantaged by its infrastructure (Composio), yet non-technical people are already shipping code through agents (Orosz conversation).

## Per-video notes
> Speakers and dates come from YouTube metadata. Gemini's answer gave generic titles, so several matches below are inferred from content.

### [How AI is changing Software Engineering: A Conversation with Gergely Orosz](https://www.youtube.com/watch?v=CS5Cmz5FssI)
- **Speaker:** Gergely Orosz (The Pragmatic Engineer) · **Date:** 2026-04-21
- Match inferred (Gemini: "Organizational Coding & Team Evolution").
- Non-technical "co-collaborators" can write code without waiting on engineers.
- VC-funded startups run smaller teams and collapse devops, testing and product into engineering.
- Early-career engineers are expected to show seniority, strategic planning and business awareness.
- **Keywords:** team size, product engineers, career expectations

### [Taste & Craft: A Conversation with Tuomas Artman (Linear)](https://www.youtube.com/watch?v=wjk0ulMAkbc)
- **Speakers:** Tuomas Artman (CTO, Linear) & Gergely Orosz · **Date:** 2026-04-21
- Match inferred (Gemini: "Building Tasteful Software in the Era of AI").
- Great products say no to 999 things; AI makes saying yes dangerously easy.
- ~10% of incoming bugs at Linear are fixed by single-shot AI instances that open and land PRs.
- AI can group feature requests, but root-cause judgment, design and animation need human taste.
- **Keywords:** taste, feature sprawl, auto bug fixing, Linear

### [Reverse engineering a Viking VOIP phone protocol with Claude Code](https://www.youtube.com/watch?v=V-L0INGTEOg)
- **Speaker:** Boris Starkov (ElevenLabs) · **Date:** 2026-05-29
- A retro Viking phone booth talks to an AI agent in Michael Caine's voice via Twilio and ElevenLabs.
- Claude Code ran `nmap`, brute-forced command interfaces, analyzed binary payloads and cracked a single-byte checksum protocol.
- The human acted as Claude's "hands" (rebooting, pressing buttons) while Claude did the unblocking.
- Packaged as an open-source skill, removing the need for a Windows VM.
- **Keywords:** reverse engineering, VOIP, checksum, skills, ElevenLabs

### [Claude Fable, Claude Tag, and Anthropic's Culture](https://www.youtube.com/watch?v=uU5Gv2h8-9g)
- **Speakers:** Cat Wu & Thariq Shihipar, ft. Simon Willison · **Date:** 2026-07-15
- Not covered in Gemini's answer (title only).

### [Building Turbopuffer: Gergely Orosz × Simon Eskildsen](https://www.youtube.com/watch?v=jQDXzEVHMSE)
- **Speakers:** Gergely Orosz & Simon Eskildsen (CEO, Turbopuffer) · **Date:** 2026-08-03
- Not covered in Gemini's answer. See Background for what turbopuffer is.

### [Anthropic's CCA Exam as a Field-Guide for Agentic Engineering](https://www.youtube.com/watch?v=Z-c11pV_uvU)
- **Speaker:** Frank Coyle (UC Berkeley) · **Date:** 2026-08-08
- CS is no longer a guaranteed path to a job; educators prepare students for agentic AI.
- Claude Certified Architect exam: five domains (architecture, Claude Code workflows, prompting/JSON, MCP, context management/reliability).
- Anti-pattern: overloading one agent with many tools instead of specialized agents.
- Writing loops and orchestrating prompts are now core engineering skills.
- **Keywords:** certification, design patterns, anti-patterns, MCP

### [From coding to Knowledge work agents](https://www.youtube.com/watch?v=xxfMT-bPEmU)
- **Speaker:** Karan Vaidya (Composio) · **Date:** 2026-09-03
- Agent tool calls concentrate in software because its infrastructure was built for tracking and verification.
- Git gives past context and easy reverts; knowledge work lacks instant undo.
- Verification loops (tests, types, compilers, linters) catch errors before execution.
- Claims models are good enough for fully autonomous SWE; non-coding infrastructure is the bottleneck.
- **Keywords:** knowledge work, reversibility, verification, Composio

### [Does Code Quality Still Matter? It Depends on This](https://www.youtube.com/watch?v=bU5gDVyu_28)
- **Speaker:** Max Kanat-Alexander (Capital One) · **Date:** 2026-10-21
- Match inferred (Gemini: "Understanding System Behavior and Disposable Software").
- Quality practices, debuggers, observability and tests exist for understanding and safe modification.
- Disposable software: near-zero failure consequences, replacement cost, dependencies and maintenance.
- Durable business-critical software remains; disposable software will grow much faster.
- **Keywords:** code quality, disposable software, durability

## Glossary
| Term | Definition |
|---|---|
| Disposable software | Short-lived software with near-zero replacement, maintenance and failure cost |
| Durable software | Long-lived, business-critical software that must be understood and maintained |
| Serverless developer | Speaker's term for a non-engineer shipping code via agents |
| Anti-pattern | A common but counterproductive design choice, e.g. one agent with too many tools |
| CCA | Claude Certified Architect, Anthropic's agentic-engineering exam |
| MCP | Model Context Protocol, a standard for connecting AI apps to external systems |

## Background and context
- **MCP:** the official docs describe MCP as "an open-source standard for connecting AI applications to external systems", likening it to a USB-C port for AI apps ([modelcontextprotocol.io](https://modelcontextprotocol.io/docs/getting-started/intro)).
- **Turbopuffer:** describes itself as "a fast, object-storage native search engine" that keeps state only in object storage with NVMe/memory caching; it trades higher write latency and occasional cold queries for cost ([turbopuffer docs](https://turbopuffer.com/docs)).

## References
- Videos: [CS5Cmz5FssI](https://www.youtube.com/watch?v=CS5Cmz5FssI) · [wjk0ulMAkbc](https://www.youtube.com/watch?v=wjk0ulMAkbc) · [V-L0INGTEOg](https://www.youtube.com/watch?v=V-L0INGTEOg) · [uU5Gv2h8-9g](https://www.youtube.com/watch?v=uU5Gv2h8-9g) · [jQDXzEVHMSE](https://www.youtube.com/watch?v=jQDXzEVHMSE) · [Z-c11pV_uvU](https://www.youtube.com/watch?v=Z-c11pV_uvU) · [xxfMT-bPEmU](https://www.youtube.com/watch?v=xxfMT-bPEmU) · [bU5gDVyu_28](https://www.youtube.com/watch?v=bU5gDVyu_28)
- https://modelcontextprotocol.io/docs/getting-started/intro
- https://turbopuffer.com/docs
- Gemini notebook `7b8d60d0-fc9d-415c-b4b9-240539f0be4b` (Nabat account)
- Index: [[README]]
