---
title: "Your Attention Is the Bottleneck, Not Your Agents"
speaker: [Zack Proser]
company: WorkOS
date: 2026-06-11
url: https://www.youtube.com/watch?v=so9l_MwS2yg
batch: "Enterprise Readiness & Agent Costs"
format: talk (~17 min) + Q&A (~8 min)
tags: [developer-attention, burnout, voice-coding, remote-control, verification-gates, self-improving-harness, claude-code, signal-layers]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Enterprise Readiness & Agent Costs]]

# Your Attention Is the Bottleneck, Not Your Agents — Zack Proser (WorkOS)

Coverage (audit 2026-11-07): all 797 caption segments, 0:14–25:03, read end to end from the saved JSON.

## TL;DR
- Agents scale; human attention "still degrades under load". "the agents are not the bottleneck now ... but we are" ([3:20](https://youtu.be/so9l_MwS2yg?t=200)). He cites Simon Willison as saying he runs four parallel agents and is "wiped out by 11:00 a.m."
- Motivating story: a Slack blog bot mangled acronyms (SCIM, SSO) in its sentence-case pass. Claude Code, given Slack and Linear MCP access and told to "verify your own work and don't stop", fixed the bug, posted to the channel, watched the bot run and confirmed the result. He came back to a closed loop.
- A four-layer balance stack: **signal layers** (an agent watches Slack and Linear for real asks and filters noise), **voice-first flows** (about 184 wpm vs his 90 typing), **remote control** (steer Claude Code sessions from a phone on a walk: the shower-principle "diffuse mode" without stopping work), and the **system improving itself** (weekly agent review of the JSONL session logs to find missing skills, MCPs and ambiguity).
- "Speed requires safety", with three gates: (1) lint, build and unit tests through hooks; (2) browser self-verification (e.g. `--chrome`); (3) constitution-style review by another agent.
- Fun extra: an Oura Ring over MCP, so Claude tells him he didn't sleep and should split the work.

## The problem
The tools are "nuclear now and our nervous system is still relatively ancient" ([2:49](https://youtu.be/so9l_MwS2yg?t=169)). Context switching got worse. If you scale linearly with the tools, the result is "burnout, but now burnout turbo" ([16:13](https://youtu.be/so9l_MwS2yg?t=973)).

## Solution architecture
```mermaid
flowchart LR
  subgraph Morning[Deep focus block]
    Q[Queue backlog/SDLC chores<br/>to Codex / Claude Code] --> F[Hands-on feature work]
  end
  SIG[Signal layer agent<br/>Slack + Linear MCP, dedupe asks] --> Q
  F --> GATES[Gates: 1 lint/build/tests hooks<br/>2 browser self-verify<br/>3 reviewer agent vs constitution]
  GATES --> PR[PRs]
  PR --> PH[Phone: remote control,<br/>GitHub mobile @agent comments]
  V[Voice-first prompting<br/>~184 wpm, parallel windows] --> F
  LOGS[Session JSONL / hook summaries] --> WK[Weekly agent pass:<br/>find struggle, missing skills/MCPs]
  WK --> SK[New/improved skills] --> F
```

## Additional source detail (audit)
- **Speaker and product** ([0:14](https://youtu.be/so9l_MwS2yg?t=14)–[0:30](https://youtu.be/so9l_MwS2yg?t=30), [1:01](https://youtu.be/so9l_MwS2yg?t=61)–[1:20](https://youtu.be/so9l_MwS2yg?t=80)): Zach is on the Applied AI team at WorkOS (drop-in APIs for selling upmarket to enterprises). The blog bot lets anyone post a simple request in a Slack channel and get a uniform blog post.
- **Scaling remark** ([3:20](https://youtu.be/so9l_MwS2yg?t=200)–[3:35](https://youtu.be/so9l_MwS2yg?t=215)): agents "can scale infinitely", especially since they became available "as of last night via cloud API" (as captioned; likely a same-week Claude API launch).
- **Remote-control mechanics** ([9:20](https://youtu.be/so9l_MwS2yg?t=560)–[10:00](https://youtu.be/so9l_MwS2yg?t=600)): start Claude Code with the remote-control flag or config on the dev machine. The phone app, on a different network "miles away in the trail", sees and steers the same session, which keeps local file-system access. He adds RSI reduction and oxygen to the benefits.
- **Mobile PR loop** ([12:30](https://youtu.be/so9l_MwS2yg?t=750)–[13:00](https://youtu.be/so9l_MwS2yg?t=780)): with Opus 4.6 he finds it reasonable to leave natural-language comments in GitHub mobile tagging @Claude, the Cursor agent or Vercel's bot, and "most of the time it's going to get it right".
- **JSONL credit** ([13:45](https://youtu.be/so9l_MwS2yg?t=825)–[13:55](https://youtu.be/so9l_MwS2yg?t=835)): colleague Nick pointed out that Claude Code saves conversations locally as JSONL. Claude Code also has a built-in skill for building, evaluating and improving skills.
- **Oura exchange** ([15:30](https://youtu.be/so9l_MwS2yg?t=930)–[16:00](https://youtu.be/so9l_MwS2yg?t=960)): when Claude says to split the work because he didn't sleep, he sometimes overrides it ("you're a machine, do what I want"), "but at least I thought about taking a break".
- **Voice Q&A detail** ([22:20](https://youtu.be/so9l_MwS2yg?t=1340)–[23:30](https://youtu.be/so9l_MwS2yg?t=1410)): 2-hour walks brain-dumping with ChatGPT advanced voice mode, then asking for a pasteable transcript or architecture. That's "one of the only reasons" he'd pick ChatGPT over Claude. He also runs OpenClaw on Twilio for nightly calls to set the next day's tasks.

## Numbers (speaker claims)
- Typing at best about 90 wpm vs voice "like 184 words per minute" ([6:58](https://youtu.be/so9l_MwS2yg?t=418)).
- Voice-first coding "for about a year and a half".
- A "32-minute film" showing PR review from his phone in the woods ([10:33](https://youtu.be/so9l_MwS2yg?t=633)).
- Q&A: an envisioned loop "every 15 minutes" over Linear tickets tagged agent-ready; for night-shift output he merges "a small percentage" ([21:26](https://youtu.be/so9l_MwS2yg?t=1286)).

## What failed / tried first
- Combing through Slack himself: "80% guaranteed that I'm going to get distracted" ([5:55](https://youtu.be/so9l_MwS2yg?t=355)).
- Weekly drift: Monday and Tuesday great, Friday "completely wasted" and he can't remember what shipped ([13:07](https://youtu.be/so9l_MwS2yg?t=787)).
- Raw JSONL logs are messy for analysis (raised in Q&A). His alternative is hook-based summaries into Obsidian or markdown.

## Lessons
- Give agents the tools to verify their own work end to end, so you return to finished loops.
- Put an agent between you and your highest-cost context switch.
- Treat session history as data for self-improvement.
- For juniors: "don't use AI to do something that you don't know how to do already"; use AI to go deeper and get tested, not to skip learning ([18:19](https://youtu.be/so9l_MwS2yg?t=1099)).
- For large cross-stack features: git worktrees, agent teams, clear prompts and stronger CI against a spec.

## Quotes
- "our attention is still, you know, in meatspace" ([3:50](https://youtu.be/so9l_MwS2yg?t=230))
- "speed requires safety" ([11:03](https://youtu.be/so9l_MwS2yg?t=663))
- "you're treating all of those sessions as gold, which they are" ([15:11](https://youtu.be/so9l_MwS2yg?t=911))

## Tools and companies
WorkOS, Claude Code (remote control, hooks, `--chrome`, skill-builder skill), Codex, Cursor, Zed, Linear MCP, Slack MCP, GitHub mobile, Opus 4.6, OpenClaw (cron night shift, Twilio calls), ChatGPT advanced voice mode, the local voice tool "ghost pepper" (as heard), Oura Ring MCP, Obsidian, Simon Willison (cited).

## Q&A
Covered above: skill development for juniors, preprocessing JSONL, night shifts, voice output vs reading, and chunky features.

## Our analysis: layered context for Mahdi
- **Reliable AI:** "verify your own work and don't stop" plus the three gates is the minimum viable harness for solo developers.
- **Software factory:** mining session logs weekly for missing skills is a cheap self-improvement loop we can run on our own subagent transcripts. Pairs with [[Harness Engineering & Agent Surfaces]].
- **Personal brand:** a burnout and attention angle that is rare in agent talks and resonates widely.
- **Founder:** a signal layer over Slack and email protects a solo founder's focus.

## Key concepts
[[Attention bottleneck]] · [[Signal layers]] · [[Voice-first coding]] · [[Remote control sessions]] · [[Verification gates]] · [[Self-improving harness]]

## Open questions
- How does quality hold up when PRs are reviewed from a phone? (anecdotal only)

## References
- Talk: https://www.youtube.com/watch?v=so9l_MwS2yg
