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

Coverage (audit 2026-11-07): all 424 caption segments, 0:07–14:12, read end to end from the saved JSON.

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

## Additional source detail (audit)
- **Speaker** ([1:40](https://youtu.be/XNtkiQJ49Ps?t=100)–[2:05](https://youtu.be/XNtkiQJ49Ps?t=125)): Jacob, CTO of Legora. It was the 5:00 p.m. Friday slot, and he was hiring engineers in London.
- **Self-review option** ([3:01](https://youtu.be/XNtkiQJ49Ps?t=181)–[3:10](https://youtu.be/XNtkiQJ49Ps?t=190)): "if you're super AI pilled, you just get your AI agents to review their own work... Maybe it works, maybe it doesn't."
- **Verifier's rule scope** ([3:20](https://youtu.be/XNtkiQJ49Ps?t=200)–[3:55](https://youtu.be/XNtkiQJ49Ps?t=235)): Jason was "primarily talking about foundational models" (RL environments and post-training). Jacob extends it to agents running in a fix-it loop. In coding, building a successful consumer app is hard to verify.
- **Slip in the talk** ([5:05](https://youtu.be/XNtkiQJ49Ps?t=305)–[5:30](https://youtu.be/XNtkiQJ49Ps?t=330)): he first defines control as "how much do I need to review", then corrects himself: that is trust.
- **Progressive discovery** ([10:25](https://youtu.be/XNtkiQJ49Ps?t=625)–[10:35](https://youtu.be/XNtkiQJ49Ps?t=635)): an added benefit of skills, with the limit that "you don't have skills for everything".
- **Scale argument against chat** ([11:05](https://youtu.be/XNtkiQJ49Ps?t=665)–[11:30](https://youtu.be/XNtkiQJ49Ps?t=690)): with a work tree 10 or 100 times bigger, you'd face "50 questions" in a chat without the context to answer them.
- **Document features** ([12:02](https://youtu.be/XNtkiQJ49Ps?t=722)–[12:20](https://youtu.be/XNtkiQJ49Ps?t=740)): comments, tagging agents and collaborators, and handing parts of a document to specialist agents.
- **Product timing** ([13:01](https://youtu.be/XNtkiQJ49Ps?t=781)–[13:10](https://youtu.be/XNtkiQJ49Ps?t=790)): the captions suggest a new UI shipped "within last 2 weeks". The wording is garbled.
- **Org-chart anecdote** ([13:20](https://youtu.be/XNtkiQJ49Ps?t=800)–[14:00](https://youtu.be/XNtkiQJ49Ps?t=840)): describing Legora's org chart to a candidate in words only, he wished he could just draw one they could interact with. Agents shouldn't share that limit.
- **Close**: no Q&A.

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
