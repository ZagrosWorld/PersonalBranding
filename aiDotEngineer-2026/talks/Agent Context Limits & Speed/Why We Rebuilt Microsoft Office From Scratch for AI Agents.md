---
title: "Why We Rebuilt Microsoft Office From Scratch for AI Agents"
speaker: [Yijia Liang]
company: Compound AI
date: 2026-11-01
url: https://www.youtube.com/watch?v=v0UkV5qS9E4
batch: "Agent Context Limits & Speed"
format: talk (~15 min)
tags: [headless-office, finance-agents, multiplayer-agents, email-agents, agent-swarms, write-render-check-fix, oracle-loop, rust, long-running-agents]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Agent Context Limits & Speed]]

# Why We Rebuilt Microsoft Office From Scratch for AI Agents — Yijia Liang (Compound AI)

Coverage (audit 2026-11-07): all 461 caption segments, 0:01–15:40, read end to end from the saved JSON.

## TL;DR
- Personal agents took off because of reliable background tasks, proactivity and integrations. None of these carry over directly to buy-side finance: turning a data room into IC models, slides and memos takes about 4 weeks, managing directors don't want rogue agents, and the context is 15,000-file data rooms and petabytes in SharePoint or Box.
- **Multiplayer:** each agent gets its own email inbox, so the whole deal team shares one agent thread in Outlook. This needs thread-level auth under NDA and deliberately human pacing (no spammed acknowledgements).
- **A headless Office rebuilt from scratch:** desktop plugins, VM computer use and engines like OpenPyXL weren't enough. They looped agents against **real Office as the oracle or judge**, spending 1.5T tokens and writing over 8M lines of code. Excel alone was 800K lines of Rust starting from IronCalc. Rust renderers keep output pixel-perfect.
- Owning the engine gives parallel headless execution (20 MB workbooks recalculate 4x faster), comment-driven async editing, and a **write → render → check → fix** loop.
- **Context:** for breadth, agent swarms grep files and a lead agent slices the directory, with every finding cited; no vector DB by default. For depth, the engine lays out big workbooks in a model-friendly form instead of dumping openpyxl code.

## The problem
"If we think about proactivity, your managing director doesn't really want agent rogue running around doing a bunch of things and burning tokens" ([2:05](https://youtu.be/v0UkV5qS9E4?t=125)). Single-player Claude or ChatGPT deployments force download → email → Teams loops for feedback ([3:40](https://youtu.be/v0UkV5qS9E4?t=220)). With OpenPyXL "there's no render you can use to check formatting. You're just guessing" ([9:19](https://youtu.be/v0UkV5qS9E4?t=559)).

## Solution architecture
```mermaid
flowchart LR
  TEAM[Deal team in Outlook thread] <-->|agent inbox,<br/>thread auth, human pacing| AG[Compound agent]
  DR[(Data room 15k files,<br/>SharePoint / Box)] --> LEAD[Lead agent slices directory]
  LEAD --> SW[Agent swarm<br/>grep / read files]
  SW -->|cited findings| AG
  AG --> ENG[Headless Office engine<br/>Rust: Excel, PowerPoint, Word]
  ENG --> LOOP[write → render → check → fix]
  LOOP --> ENG
  ENG --> OUT[Pixel-perfect files<br/>download to real Office]
  subgraph Build[How the engine was built]
    IC[IronCalc start] --> AL[Agents in loops<br/>objective: full-fidelity Office]
    AL -->|compare| OR[Real Office as oracle,<br/>real + internal file corpus]
    OR --> AL
  end
```

## Additional source detail (audit)
- **Opening poll** ([0:20](https://youtu.be/v0UkV5qS9E4?t=20)–[0:45](https://youtu.be/v0UkV5qS9E4?t=45)): asked who knows a finance analyst who fully delegates work to AI, "All right, one" hand went up.
- **Proactivity example** ([1:10](https://youtu.be/v0UkV5qS9E4?t=70)–[1:25](https://youtu.be/v0UkV5qS9E4?t=85)): the personal agent ("Instinct" as captioned) reminds you of an anniversary, or has "already bought the flowers".
- **Scale of firm context** ([2:10](https://youtu.be/v0UkV5qS9E4?t=130)–[2:20](https://youtu.be/v0UkV5qS9E4?t=140)): petabytes of unstructured data collected over "its 40-year history".
- **Dogfooding** ([8:20](https://youtu.be/v0UkV5qS9E4?t=500)–[8:50](https://youtu.be/v0UkV5qS9E4?t=530)): the talk's slide deck was built in Compound. The agent drafted it, and he steered formatting through comments that carried his "consulting days" and "Coatue days" slide taste.
- **Microsoft's own interface** ([9:35](https://youtu.be/v0UkV5qS9E4?t=575)–[9:45](https://youtu.be/v0UkV5qS9E4?t=585)): building on it means being limited to what Microsoft exposes, "admittedly very little".
- **Context stack** ([12:05](https://youtu.be/v0UkV5qS9E4?t=725)–[13:00](https://youtu.be/v0UkV5qS9E4?t=780)): off-the-shelf connectors (SharePoint, Outlook), then cited findings, then firm preferences. The aim is for humans to spend time on judgment ("is this actually good deal?"), not "Will my VP yell at me".
- **Autopilot vs copilot** ([13:02](https://youtu.be/v0UkV5qS9E4?t=782)–[13:50](https://youtu.be/v0UkV5qS9E4?t=830)): spreading comps already works with off-the-shelf tools (citing "the ChatGPT head of finance" talk earlier). A 50-page IC presentation, or a model built exactly the way a PE or hedge-fund professional wants it, are still copilot tasks with existing tools. The Opus 4.5 analogy is about delegating "if I have sufficient checks, if I have sufficient tests".
- **Close** ([15:00](https://youtu.be/v0UkV5qS9E4?t=900)–[15:30](https://youtu.be/v0UkV5qS9E4?t=930)): a recruiting and partnership call. No Q&A.

## Numbers (speaker claims)
- He was a VP at Coatue for about 3 years ([0:01](https://youtu.be/v0UkV5qS9E4?t=1)).
- Data room → IC materials: 4 weeks today, target "a few days" ([1:34](https://youtu.be/v0UkV5qS9E4?t=94)).
- Email chains of 20 or more messages; data rooms of 15,000 files; files of 20 MB or more; a 30 MB model with "2 million formulas" takes 5 minutes to recalculate ([9:49](https://youtu.be/v0UkV5qS9E4?t=589)).
- "1.5 trillion input-output tokens and over 8 million lines of code" ([6:15](https://youtu.be/v0UkV5qS9E4?t=375)); Excel: "800,000 lines of Rust" ([6:45](https://youtu.be/v0UkV5qS9E4?t=405)).
- 20 MB Excels recalculate "4x faster" ([7:47](https://youtu.be/v0UkV5qS9E4?t=467)).
- A team of five can get through a 100-page deck "in an afternoon" ([8:49](https://youtu.be/v0UkV5qS9E4?t=529)).

## What failed / tried first
They evaluated desktop Office plugins, computer use in VMs and off-the-shelf engines (open-source and commercial): "None of them really cut it" ([5:44](https://youtu.be/v0UkV5qS9E4?t=344)). Desktop Office is CPU-bound and doesn't parallelize.

## Lessons
- If the tool is the bottleneck, coding agents now make rebuilding it feasible, given an oracle and an objective function.
- Fidelity is about trust: firms "only trust what they can download and they what they can send".
- Agents need render-level feedback to check visual output.
- Swarm plus grep with citations can beat indexing everything in a vector DB for one-off data rooms.
- Multiplayer UX details matter, such as deliberate latency in email replies.

## Quotes
- "we actually rebuilt Office from scratch" ([2:36](https://youtu.be/v0UkV5qS9E4?t=156))
- "loop agents against office as a judge" ([7:16](https://youtu.be/v0UkV5qS9E4?t=436))
- "with an own engine, you actually own the write, render, check, and fix loop" ([9:19](https://youtu.be/v0UkV5qS9E4?t=559))

## Tools and companies
Compound (thecompound.ai, as heard), IronCalc ("Iron Calc"), OpenPyXL, Microsoft Office/Outlook/Teams, SharePoint, Box, Claude, ChatGPT, Opus 4.5 (cited as the coding inflection "last December"). "Muser Instinct" is as captioned; the personal agent product is unclear.

## Q&A
None.

## Our analysis: layered context for Mahdi
- **Reliable AI:** real Office as the oracle is a textbook differential-testing loop. Agents can build big systems when a ground-truth judge exists.
- **Software factory:** the strongest factory evidence in the batch: 8M+ lines by looping agents against an oracle. Compare [[Software Factories]] and [[AI Agents Cut 3-Day Portfolio Builds to Minutes]] (batch 3, also finance).
- **Personal brand:** a story about building tools "to replace my old job" that finance and tech audiences both follow.
- **Founder:** give agents a render-and-check step for any visual output (slides, PDFs, app screens).
- **Caveat:** no parity metrics were shown (what share of files render identically).

## Key concepts
[[Headless office engine]] · [[Oracle-driven agent loops]] · [[Multiplayer agents]] · [[Email-native agents]] · [[Write-render-check-fix loop]] · [[Agent swarms over files]]

## Open questions
- What is the measured fidelity versus real Office? (claimed one-for-one, not quantified)
- Cost of the 1.5T-token build? (not stated)

## References
- Talk: https://www.youtube.com/watch?v=v0UkV5qS9E4
