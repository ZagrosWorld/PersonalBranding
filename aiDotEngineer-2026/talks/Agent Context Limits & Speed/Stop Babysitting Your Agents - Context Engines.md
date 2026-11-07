---
title: "Stop babysitting your agents"
speaker: [Brandon Waselnuk]
company: Unblocked
date: 2026-05-26
url: https://www.youtube.com/watch?v=BiG2ssibKGc
batch: "Agent Context Limits & Speed"
format: talk + demo (~18 min)
tags: [context-engine, social-graph, conflict-resolution, mcp, rag, token-optimization, background-agents]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Agent Context Limits & Speed]]

# Stop Babysitting Your Agents — Brandon Waselnuk (Unblocked)

Coverage (audit 2026-11-07): all 599 caption segments, 0:15–18:38, read end to end from the saved JSON.

## TL;DR
- A freshly spawned agent is "a brilliant software engineer" with zero org context, so today "you are actually the context engine for your agents" ([1:17](https://youtu.be/BiG2ssibKGc?t=77)).
- He debunks three myths: naive RAG over docs is not context, connecting more MCPs is not understanding, and a 1M-token window doesn't fix it either.
- A **context engine** reasons across all systems of record at runtime and returns a small, token-optimized answer. Its six properties: unified system context, targeted retrieval, conflict resolution, secure access, personalized relevance (social graph) and token optimization.
- Hard lessons: optimizing for access didn't work, unresolved conflicts make the agent "just pick", and caching good answers turns them into lies.
- Suggested pattern: use the engine for planning, run execution, then use it again for code review.

## The problem
"The gap is not intelligence at this point. It is context." ([4:24](https://youtu.be/BiG2ssibKGc?t=264), framed as Karpathy's problem). Access alone doesn't help: on a real task, the run with only MCP access "passed all the code checks" but the senior engineer said it "would have broken our entire system if we had shipped it" ([5:25](https://youtu.be/BiG2ssibKGc?t=325)).

## Solution architecture
```mermaid
flowchart LR
  SRC[Code, PRs, Slack/Teams,<br/>SaaS systems of record] --> ING[Ingest]
  ING --> CE
  subgraph CE[Context engine]
    SG[Social / expert graph<br/>who you are, who you work with]
    CR[Conflict resolution<br/>code vs CTO in Slack]
    AC[Permission-aware access<br/>OAuth carried over MCP]
    TR[Targeted, exhaustive retrieval]
    SG --> TR --> CR --> TO[Token-optimized answer]
    AC --> TR
  end
  Q[Agent or human query<br/>MCP, Slack] --> CE
  TO --> P[Agent plan] --> EX[Explore agents / execution] --> CRV[Code review via engine]
```
- Static curated context (CLAUDE.md, AGENTS.md, context repos) has to be maintained by hand and lacks "raw runtime data" ([2:50](https://youtu.be/BiG2ssibKGc?t=170)).
- Satisfaction of search, a radiology term: the agent finds the first plausible pattern and stops looking ([5:58](https://youtu.be/BiG2ssibKGc?t=358)).
- Conflict example: code on main against a Slack message where the CTO says it was implemented wrong. The social graph tips the decision: "the CTO is probably right" ([9:02](https://youtu.be/BiG2ssibKGc?t=542)).
- Governance: private chats are returned only to their owner ([9:32](https://youtu.be/BiG2ssibKGc?t=572)).
- Background agents "have to be able to ask questions of a machine, not a person" ([10:34](https://youtu.be/BiG2ssibKGc?t=634)).

## Additional source detail (audit)
- **Adoption ladder** ([2:00](https://youtu.be/BiG2ssibKGc?t=120)–[2:30](https://youtu.be/BiG2ssibKGc?t=150)): the slide is adapted from the work of "Basim Eldis" (as captioned). Most teams sit at the "you are the context engine" stage: autocomplete, or an agentic IDE where you trigger every job.
- **Research packet example** ([4:00](https://youtu.be/BiG2ssibKGc?t=240)–[4:22](https://youtu.be/BiG2ssibKGc?t=262)): telling the agent "we use factory pattern" and similar org patterns before planning makes its background grep jobs more accurate and token-efficient.
- **Day-one analogy** ([5:02](https://youtu.be/BiG2ssibKGc?t=302)–[5:20](https://youtu.be/BiG2ssibKGc?t=320)): the agent writes a service from scratch, and the senior engineer says "we have a service".
- **Window size** ([7:20](https://youtu.be/BiG2ssibKGc?t=440)–[7:50](https://youtu.be/BiG2ssibKGc?t=470)): even 100M tokens would help only with needle-in-a-haystack ("find Waldo") problems, because there are no entities or relationships.
- **Background agents** ([10:34](https://youtu.be/BiG2ssibKGc?t=634)–[10:45](https://youtu.be/BiG2ssibKGc?t=645)): without an engine you wake up not to a PR but to "am I allowed to use this tool?"
- **Naive run failures** ([12:01](https://youtu.be/BiG2ssibKGc?t=721)–[12:25](https://youtu.be/BiG2ssibKGc?t=745)): it missed the Bedrock fallback, shipped bugs, broke custom callers, and mocked things like a prototype. The engine-backed PR got one nitpick and "you can merge this". He links the shift to Anthropic's agent launch "last night" and Ryan's talk.
- **Ask-engineering bot** ([13:40](https://youtu.be/BiG2ssibKGc?t=820)–[14:05](https://youtu.be/BiG2ssibKGc?t=845)): it detects questions, scores its confidence and answers automatically. Customers fork a cookbook repo of skills and add their own SOPs and agents.
- **Social-graph demo** ([15:05](https://youtu.be/BiG2ssibKGc?t=905)–[17:00](https://youtu.be/BiG2ssibKGc?t=1020)): the open-source tool (closed at the time; due "Monday") builds a procedural graph of the org. Node size is ship volume, and it shows reviewer and author heat maps, peer tables and expert areas, with labeling via an Anthropic key.
- **Ghostty demo** ([17:02](https://youtu.be/BiG2ssibKGc?t=1022)–[18:10](https://youtu.be/BiG2ssibKGc?t=1090)): Claude Code was asked how to build a first-class Zendesk integration. It called the research tool with a self-written query at high effort, then spawned explore agents, and produced a plan covering provider registration, the factory pattern and library modules ("pretty correct"; "I would probably prompt this a couple more times").
- **Close** ([18:10](https://youtu.be/BiG2ssibKGc?t=1090)–[18:20](https://youtu.be/BiG2ssibKGc?t=1100)): questions were directed to booth G16.

## Numbers
- Governance becomes important at "20 plus" people; some customers have "20,000 members" ([8:31](https://youtu.be/BiG2ssibKGc?t=511)).
- The naive-vs-engine comparison charts were made by Claude ("we asked Claude to do the comparison"), so they aren't independent numbers ([11:36](https://youtu.be/BiG2ssibKGc?t=696)).
- No other quantitative results.

## What failed / tried first
- **Optimizing for access**, expecting the model to work it out: "It hasn't. It's been years" ([12:38](https://youtu.be/BiG2ssibKGc?t=758)).
- **Ignoring conflicts:** "The agent would actually just pick."
- **Caching good answers for latency:** tomorrow "you probably lied to them now because things probably changed" ([13:09](https://youtu.be/BiG2ssibKGc?t=789)).
- **Filling a 1M window:** "it basically just can't reason over that much data" ([6:59](https://youtu.be/BiG2ssibKGc?t=419)).

## Lessons
- Put context into the harness up front. A good research packet makes every later agent step more accurate and cheaper.
- Retrieval has to be exhaustive, or agents settle on the first pattern they find.
- Treat source-of-truth conflicts as a first-class problem, and use who said something as a signal.
- Don't cache answers about systems that change.
- Expose one engine on many surfaces: an ask-engineering channel, ticket triage, incidents, coding agents.

## Quotes
- "you are actually the context engine for your agents" ([1:17](https://youtu.be/BiG2ssibKGc?t=77))
- "people think that access is the answer, but it is not understanding" ([4:54](https://youtu.be/BiG2ssibKGc?t=294))
- "So, bigger context window does not solve it." ([7:30](https://youtu.be/BiG2ssibKGc?t=450))
- "An agent should write code that feels like it was written by someone who's been on your team for years." ([14:42](https://youtu.be/BiG2ssibKGc?t=882))

## Tools and companies
Unblocked (context engine, MCP server), Claude Code, Codex, Anthropic API (graph labeling), Bedrock (mentioned as a fallback the naive run missed), Slack, Microsoft Teams, Zendesk (demo task), Ghostty ("Ghosty" in the caption). An open-source expert/social-graph tool was promised.

## Q&A
None. He chose a demo over Q&A.

## Our analysis: layered context for Mahdi
- **Reliable AI:** compiles-and-passes-checks-but-wrong is the main failure mode. Planning-time context matters more than adding tool pipes.
- **Software factory:** have a research step before the plan, with the same engine used at review. See [[Agent Context Management & Simulation]].
- **Personal brand:** the three myths make a ready-made explainer.
- **Founder:** for a small team, a curated static context repo plus no-cache rules is a cheap start. Add a social graph only once the team is 20+.

## Key concepts
[[Context engine]] · [[Satisfaction of search]] · [[Social graph for context]] · [[Source-of-truth conflict resolution]] · [[Token optimization]]

## Open questions
- How is conflict resolution evaluated? He says it "is not fully solved".
- What are the latency and cost of the exhaustive retrieval? (not covered)

## References
- Talk: https://www.youtube.com/watch?v=BiG2ssibKGc
- Companion talk: [[Your Agents Lack Context - Fixing You're Absolutely Right]]
