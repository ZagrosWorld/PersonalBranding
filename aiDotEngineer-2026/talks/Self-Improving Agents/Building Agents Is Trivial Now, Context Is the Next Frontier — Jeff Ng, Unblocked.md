---
title: "Building Agents Is Trivial Now, Context Is the Next Frontier"
speaker: ["Jeff Ng"]
company: Unblocked
date: 2026-08-21
url: https://www.youtube.com/watch?v=HvMyYLTfvhg
batch: "Self-Improving Agents"
format: talk with live demo (~13 min, no Q&A)
tags: [context-engine, background-agents, agent-infrastructure, mcp, institutional-knowledge, unblocked, vendor-talk]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Self-Improving Agents]]

# Building Agents Is Trivial Now, Context Is the Next Frontier — Jeff Ng (Unblocked)

**Identity:** self-stated: "my name is Jeff", a founding engineer at "Unblock" ([0:14](https://youtu.be/HvMyYLTfvhg?t=14)). The surname is from the metadata.

**Caption problems:**
- "Flu" ([3:13](https://youtu.be/HvMyYLTfvhg?t=193)) is an agent framework name; the spelling is unverified.
- "Astra" may be Mastra, which is unverified.
- "cloud code or code X" means Claude Code or Codex.

**Fit with the theme:** this is a vendor talk about context rather than self-improvement. The weak fit is flagged.

**Coverage:** all 371 available caption segments (0:01–13:02) were read. The only caption-free stretch of 10 s or more is at the start. The demo screens are on slides only.

## TL;DR
- **Then:** "6 months ago" ([0:26](https://youtu.be/HvMyYLTfvhg?t=26)), building an agent took a team about a quarter. The infrastructure was "taxes" ([2:48](https://youtu.be/HvMyYLTfvhg?t=168)) that added no capability:
  - "checkpoint and state" persistence ([0:59](https://youtu.be/HvMyYLTfvhg?t=59)): crashes lose history and restarting wastes tokens
  - duplicated "side effects" ([1:50](https://youtu.be/HvMyYLTfvhg?t=110))
  - "isolated sandboxes" ([2:14](https://youtu.be/HvMyYLTfvhg?t=134)) for secrets and network access
  - observability across systems
- **Now:** "Cloudflare", Vercel and AWS primitives ([3:05](https://youtu.be/HvMyYLTfvhg?t=185)), plus frameworks such as "Flu", Vercel Eve and (M)astra ([3:13](https://youtu.be/HvMyYLTfvhg?t=193)), reduce an agent to choosing a model ([4:01](https://youtu.be/HvMyYLTfvhg?t=241)), instructions, tools, skills and a sandbox location.
- **Demo:** a Linear issue "enrichment" agent ([4:28](https://youtu.be/HvMyYLTfvhg?t=268)).
  - The ticket: time "to first character" was 3–4 s ([5:06](https://youtu.be/HvMyYLTfvhg?t=306)).
  - The agent recommended re-enabling "async dispatch" ([5:44](https://youtu.be/HvMyYLTfvhg?t=344)). That was wrong: it had "caused an outage" days before ([5:57](https://youtu.be/HvMyYLTfvhg?t=357)) and an engineer had disabled it on purpose.
  - The agent missed the Slack discussion and "the postmortem" ticket ([6:31](https://youtu.be/HvMyYLTfvhg?t=391)). As a background agent, it would make "that mistake silently" ([6:53](https://youtu.be/HvMyYLTfvhg?t=413)).
- **Why this doesn't happen locally:** humans "act as that context layer" ([7:11](https://youtu.be/HvMyYLTfvhg?t=431)); we "babysit" ([7:47](https://youtu.be/HvMyYLTfvhg?t=467)).
- **Context engine** ([8:17](https://youtu.be/HvMyYLTfvhg?t=497)): it provides task-relevant, permission-scoped information, resolves conflicts and delivers synthesized understanding, "not just a list of documents" ([8:42](https://youtu.be/HvMyYLTfvhg?t=522)).
  - It connects docs, code, tickets and conversations into an organizational model. "Scattered context comes in, grounded" context comes out ([9:40](https://youtu.be/HvMyYLTfvhg?t=580)).
- **Why not MCP?** "MCP is great at access, but access isn't" understanding ([9:57](https://youtu.be/HvMyYLTfvhg?t=597)). Raw results end up "flooding" the context ([10:09](https://youtu.be/HvMyYLTfvhg?t=609)) and leave conflicts unresolved.
- **Demo rerun with the Unblocked engine:** it found the "Linear postmortem" ([11:11](https://youtu.be/HvMyYLTfvhg?t=671)) and the Slack thread. The recommendation flipped to "preventing a" second outage ([11:45](https://youtu.be/HvMyYLTfvhg?t=705)).
- **Other uses:** coding plans, code review and customer success need "institutional and tribal knowledge" ([12:31](https://youtu.be/HvMyYLTfvhg?t=751)). "The gap isn't intelligence, it's context" ([12:42](https://youtu.be/HvMyYLTfvhg?t=762)). He points to booth "P16" ([12:48](https://youtu.be/HvMyYLTfvhg?t=768)).

## Architecture
```mermaid
flowchart LR
  SRC[Docs, code, tickets, Slack] --> CE[Context engine, org model]
  CE -->|reconciled, ranked, permission scoped summary| AG[Background agent]
  TK[Linear ticket] --> AG
  AG --> OUT[Updated ticket plan]
```

## Evidence
- One live before/after demo on an internal ticket. There are no quantitative evaluations.

## Lessons
- Background agents lose the human context layer. Supply synthesized organizational context, not raw MCP dumps.

## Quotes
- "The gap isn't intelligence, it's context" ([12:42](https://youtu.be/HvMyYLTfvhg?t=762))

## Q&A
None.

## Our analysis: layered context for Mahdi
- **Librarian lens:** a context engine is reference-desk synthesis plus access control. Resolving conflicts between sources is authority control.
- **Relevance to self-improvement:** context quality bounds what any improvement loop can learn.

## Key concepts
[[Context engineering]] · [[Context engine]] · [[Background agents]] · [[MCP]] · [[Agent infrastructure]] · [[Institutional knowledge]]

## Open questions
- How does the engine handle stale or conflicting decisions over time?

## References
- Talk: https://www.youtube.com/watch?v=HvMyYLTfvhg
