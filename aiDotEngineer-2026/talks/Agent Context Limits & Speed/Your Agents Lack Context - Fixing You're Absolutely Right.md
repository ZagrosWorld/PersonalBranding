---
title: "Your agents lack context: Here's how to fix \"You're absolutely right!\""
speaker: [Brandon Waselnuk]
company: Unblocked
date: 2026-09-09
url: https://www.youtube.com/watch?v=KcVkq5L-0f0
batch: "Agent Context Limits & Speed"
format: talk (~14 min)
tags: [context-engineering, context-engine, satisfaction-of-search, curated-context-trap, mcp-plateau, relational-context, open-source-tools]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Agent Context Limits & Speed]]

# Your Agents Lack Context — Brandon Waselnuk (Unblocked)

Coverage (audit 2026-11-07): all 430 caption segments, 0:01–14:08, read end to end from the saved JSON.

## TL;DR
- This is a later, tighter version of [[Stop Babysitting Your Agents - Context Engines]], with measured numbers and three open-source tools.
- Bad context costs little to fix early and compounds as autonomy grows: tab-complete → agents → parallel agents (the "review tax") → background agents. "Shift left" applies to context the same way it applies to defects ([3:08](https://youtu.be/KcVkq5L-0f0?t=188)).
- Two local maxima: the **curated context trap** (markdown context repos rot, and someone has to be the curator for everyone) and the **MCP plateau** (tools never called, or satisfaction-of-search bias).
- The same six context-engine properties. The new emphasis is on fast targeted retrieval as well as deep research.
- On one sizable task, tokens dropped from about 21M to 10.8M with context.
- RAG alone cannot answer relational questions such as "What are the open PRs that I worked on in the last week with authentication?". You need schema discovery plus deterministic queries.

## The problem
Code that compiles can still take down prod "at 1:00 in the morning" because the agent missed a rollout procedure or feature-flag step that lives "below the waterline" ([5:42](https://youtu.be/KcVkq5L-0f0?t=342)). Corrections turn into doom loops, which are "wasted search tokens" and "wasted rework time" ([3:08](https://youtu.be/KcVkq5L-0f0?t=188)).

## Solution architecture
```mermaid
flowchart LR
  DS[Code, Git, Slack, docs,<br/>incident tooling real-time] --> ENG
  subgraph ENG[Context engine]
    U[Unified system context] --> TR[Targeted retrieval<br/>fast unfurl OR deep research]
    PR[Personalized relevance<br/>social graph] --> TR
    TR --> CF[Conflict resolution]
    CF --> PE[Permission enforcement<br/>OAuth, SSO, scopes]
    PE --> TO[Token-optimized output]
  end
  TO --> H[Humans in Slack]
  TO --> AG[Agents via MCP<br/>machine-to-machine, compact]
  REL[Relational layer:<br/>schema discovery + deterministic queries] --> TR
```
Open-source tools (QR codes in the talk):
- **Social network tool:** deterministic analysis of GitHub (who commits where, who reviews whom, expert graph); optional OpenAI or Anthropic key for team labeling ([9:49](https://youtu.be/KcVkq5L-0f0?t=589)).
- **Repo rules agent:** finds every rules file, reports severities and duplicates, and builds an index for retrieval ([10:50](https://youtu.be/KcVkq5L-0f0?t=650)).
- **"Beyond RAG" workshop:** six stacked PRs teaching how to build a relational context engine ([11:21](https://youtu.be/KcVkq5L-0f0?t=681)).

## Additional source detail (audit)
- **Setup** ([0:01](https://youtu.be/KcVkq5L-0f0?t=1)–[1:00](https://youtu.be/KcVkq5L-0f0?t=60)): he follows AJ from LinkedIn's talk, which described "the system that we actually design and sell". He frames developers as having always been "the context engine" themselves: rejected PRs, meetings, being on call when prod went down.
- **Satisfaction-of-search example** ([5:02](https://youtu.be/KcVkq5L-0f0?t=302)–[5:35](https://youtu.be/KcVkq5L-0f0?t=335)): a Slack thread from last night says you should be doing A instead of B, but the agent stops at the first architecture record it finds and never sees the thread.
- **Personalized relevance** ([6:02](https://youtu.be/KcVkq5L-0f0?t=362)–[6:30](https://youtu.be/KcVkq5L-0f0?t=390)): the engine should know where you work, your Git commits and who reviews them, and use that as the starting point for finding everything else.
- **Map and territory** ([8:02](https://youtu.be/KcVkq5L-0f0?t=482)–[8:30](https://youtu.be/KcVkq5L-0f0?t=510)): citing a keynote, you "provide a map and then let Fable discover the territory" (Fable is a model name as captioned). Full context surfaces your unknown unknowns.
- **Why tokens drop** ([9:20](https://youtu.be/KcVkq5L-0f0?t=560)–[9:50](https://youtu.be/KcVkq5L-0f0?t=590)): most of the wasted tokens are discovery searches at the start of each session, which disappear when the session is "hydrated" with context.
- **Beyond code** ([12:15](https://youtu.be/KcVkq5L-0f0?t=735)–[12:40](https://youtu.be/KcVkq5L-0f0?t=760)): customer success solving tickets as they arrive, and sales querying the engine "in the field" to close deals earlier in the quarter.
- **Close** ([13:15](https://youtu.be/KcVkq5L-0f0?t=795)–[14:00](https://youtu.be/KcVkq5L-0f0?t=840)): no Q&A. He directed questions to booth P16.

## Numbers (speaker claims)
- Same prompt, same model: "about 21 million tokens without" vs "10.8 million tokens with it" ([9:18](https://youtu.be/KcVkq5L-0f0?t=558)).
- A wall-clock saving was shown on a slide. The transcript only says "And then 2 hours", which is ambiguous.
- Typical outcomes claimed: "50% fewer tokens, faster triage", and better answer quality ([9:49](https://youtu.be/KcVkq5L-0f0?t=589)).
- He cites "hundreds of enterprise clients" ([4:10](https://youtu.be/KcVkq5L-0f0?t=250)).

## What failed / tried first
- Curated context repos: "that repo is going to rot just like all the other docs you wrote down" ([4:42](https://youtu.be/KcVkq5L-0f0?t=282)).
- MCP-only access: depending on the tool descriptions, "your agent may never call it even though it should have" ([4:42](https://youtu.be/KcVkq5L-0f0?t=282)).

## Lessons
- Fix context first, because its cost compounds with autonomy.
- Write MCP tool descriptions carefully; a tool that exists can still go uncalled.
- Combine RAG with relational queries for questions about who did what and when.
- Serve humans and agents differently: chat for people, compact answers machine to machine.

## Quotes
- "AI-generated code should feel like it was written by someone who's been on your team for years" ([1:03](https://youtu.be/KcVkq5L-0f0?t=63))
- "access to information is not understanding" ([5:42](https://youtu.be/KcVkq5L-0f0?t=342))
- "The gap is not intelligence any longer. It's context." ([12:54](https://youtu.be/KcVkq5L-0f0?t=774))

## Tools and companies
Unblocked, MCP, OAuth/SSO, OpenAI and Anthropic APIs, GitHub, Slack. LinkedIn, Workday and General Motors are named as examples of large-org scale ("companies like LinkedIn scale, Workday, General Motors, whatever"), not explicitly as customers. Model names in captions ("Mythos", "Fable") are as heard. readiness.unblocked.com is a self-assessment quiz.

## Q&A
None. Questions were moved to the booth.

## Our analysis: layered context for Mahdi
- **Reliable AI:** the 21M → 10.8M figure is the vendor's own A/B on one task; treat it as directional.
- **Software factory:** the repo-rules indexer is cheap to copy now; deduplicating rules files cuts agent confusion.
- **Personal brand:** the shift-left-for-context framing is a crisp hook.
- **Founder:** add relational queries (who, when, which PR) once the agent's questions go beyond semantic search.

## Key concepts
[[Context engine]] · [[Curated context trap]] · [[MCP plateau]] · [[Satisfaction of search]] · [[Relational context]] · [[Review tax]]

## Open questions
- Was the token comparison controlled across several runs? (one task shown)
- How is permission leakage tested? (not covered)

## References
- Talk: https://www.youtube.com/watch?v=KcVkq5L-0f0
- readiness.unblocked.com (mentioned)
