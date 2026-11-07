---
title: "Agents need more than a chat"
speaker: [Jacob Lauritzen]
company: Legora (CTO)
date: 2026-04-22
url: https://www.youtube.com/watch?v=XNtkiQJ49Ps
batch: "Harness Engineering & Agent Surfaces"
format: talk (~14 min)
tags: [vertical-ai, legal-ai, verifiers-rule, trust-and-control, decision-log, elicitation, high-bandwidth-artifacts, tabular-review, agent-ux]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Harness Engineering & Agent Surfaces]]

# Agents Need More Than a Chat — Jacob Lauritzen (Legora)

## TL;DR
- New economics: doing the work is cheap, so **planning and reviewing are the new bottleneck** ([2:43](https://youtu.be/XNtkiQJ49Ps?t=163)).
- **Verifier's rule** (credited to "Jason"): tasks that are solvable and easy to verify get solved by AI. Legal tasks sit all over that spectrum. Checking definitions is easy to verify; drafting a contract is easy to do but hard to verify (only a court really verifies it); litigation strategy is almost impossible to verify.
- Two axes for working with agents: **trust** (how much you need to review) and **control** (how well you can instill judgment).
- To raise trust: move tasks toward verifiability (TDD, browser access, golden-contract similarity as a proxy), decompose them (the human picks risk profile, precedents and stance; the agent does formatting and definition linting), and add guardrails (limited files, directories, sites).
- To raise control over the work tree: plans don't go far enough; **skills** encode judgment into each node (for example, the special EU-law clause); **elicitation** with a **decision log** (decide, unblock, log it for later reversal).
- Chat is "one-dimensional" and low-bandwidth. Collaborate in persistent, high-bandwidth artifacts: a document (highlight clause 3 and only clause 3 changes) or a **tabular review** that flags items for human input.

## The problem
The 30-minute agent run: it drafts a contract, you question clause 3, you get "You're absolutely right", then compaction, and in the new draft "Was it only clause three that was changed? Probably not." ([1:10](https://youtu.be/XNtkiQJ49Ps?t=70)). With a root-only interaction, "I can only impose my judgment at the root level" ([8:23](https://youtu.be/XNtkiQJ49Ps?t=503)).

## Solution architecture
```mermaid
flowchart TB
  TASK[Complex legal task] --> DEC[Decompose]
  DEC --> HUM[Human-only nodes<br/>risk profile, precedents, negotiation stance]
  DEC --> AGT[Agent work tree / DAG]
  AGT --> SK[Skills at each node<br/>encoded judgment + contingencies]
  AGT --> VER[Verification / proxies<br/>definition lint, golden-contract similarity, formatting]
  AGT --> GR[Guardrails<br/>files, dirs, sites allowed]
  AGT -->|unsure| DL[Decide, unblock, write decision log]
  DL --> ART
  VER --> ART[High-bandwidth artifact<br/>document w/ comments + tags,<br/>tabular review w/ flagged cells]
  ART -->|targeted edits, review| HUM2[Lawyer]
  HUM2 -->|resume| AGT
```

## Numbers (speaker claims)
- Legora: "more than 1,000 customers, more than 50 markets"; he says he's been told it's maybe "the fastest in history" in growth ([1:41](https://youtu.be/XNtkiQJ49Ps?t=101)).
- No product metrics.

## What failed / tried first
- Chat with root-level feedback, followed by compaction and "context rot".
- Up-front planning: "you basically have to do all the work to just know what to do", like a co-worker you "never ever hear from them again until they deliver" ([9:35](https://youtu.be/XNtkiQJ49Ps?t=575)). "I don't think planning is going to stay around."
- Low-trust permission prompts (Claude Code asking every time) are "extremely useless"; YOLO mode risks the prod database ([7:19](https://youtu.be/XNtkiQJ49Ps?t=439)).

## Lessons
- Map every task on verifiability before choosing how far to automate it.
- Use proxies when there's no ground truth, such as similarity to golden documents.
- Agents shouldn't block on questions. Have them decide, log it, and let the human reverse it later.
- Pick the vertical's native artifact (document, table) as the collaboration surface; chat is fine as an input box.

## Quotes
- "planning work and reviewing work is the new bottleneck" ([2:43](https://youtu.be/XNtkiQJ49Ps?t=163))
- "Chat is one-dimensional. It's a very low bandwidth interface" ([11:28](https://youtu.be/XNtkiQJ49Ps?t=688))
- "humans and agents should collaborate in high bandwidth artifacts" ([11:28](https://youtu.be/XNtkiQJ49Ps?t=688))
- "agents are not humans, and so we should not constrain them to human language" ([13:37](https://youtu.be/XNtkiQJ49Ps?t=817))

## Tools and companies
Legora (collaborative AI workspace for law firms), Claude Code (as a trust example), and the "verifier's rule" from "Jason" (likely Jason Wei; only the first name is said).

## Q&A
None.

## Our analysis: layered context for Mahdi
- **Reliable AI:** the trust/control grid is a clean lens; the decision log is a cheap pattern we should adopt in our own pipelines.
- **Software factory:** golden-output similarity as a verification proxy suits our note pipeline, for example comparing new notes against validated ones.
- **Personal brand:** verifiability-decides-automation is a good framework post.
- **Founder:** in a survival app, decompose so that a human (or a verified protocol) owns the unverifiable judgment calls.

## Key concepts
[[Verifier's rule]] · [[Trust vs control]] · [[Decision log]] · [[Elicitation]] · [[High-bandwidth artifacts]] · [[Tabular review]]

## Open questions
- How are decision logs surfaced at scale without overwhelming reviewers? (not covered)
- How well does golden-contract similarity predict legal quality? (not measured)

## References
- Talk: https://www.youtube.com/watch?v=XNtkiQJ49Ps
