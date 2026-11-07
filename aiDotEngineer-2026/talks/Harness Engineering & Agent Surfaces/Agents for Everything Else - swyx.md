---
title: "Agents for Everything Else"
speaker: [swyx]
company: AI Engineer (co-founder); Cognition (he mentions joining)
date: 2026-04-30
url: https://www.youtube.com/watch?v=zepu8Kk6FBQ
batch: "Harness Engineering & Agent Surfaces"
format: keynote (~14 min)
tags: [tiny-teams, devin, non-coding-agents, code-as-cms, agent-experience, saas-replacement, yak-shaving, figma-to-code]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Harness Engineering & Agent Surfaces]]

# Agents for Everything Else — swyx

Coverage (audit 2026-11-07): all 419 caption segments, 0:07–14:01, read end to end from the saved JSON.

## TL;DR
- He describes AI Engineer as a **tiny team**: "nine full-time people" running a business of "more than $9 million" ([2:08](https://youtu.be/zepu8Kk6FBQ?t=128)).
- Their old stack had no AI (Figma, React, Supabase, Tito, Google Sheets, Sessionize). After he joined Cognition, he added Devin to the company Slack.
- Figma → pixel-perfect website "in very short order". The designer in Indonesia started prompting Devin with red-line annotations, without being taught; one thread reached 207 replies.
- The real gain is **human productivity and fun**: staff take on polish, animations and Easter eggs, because the feedback loop no longer blocks on him or a contractor.
- **Code as CMS:** he threw away the CMS, committed the schedule data to code and let Devin handle speaker changes from forwarded emails. A team of nine runs a 1,000-person conference and plans to stay that size for 6,000.
- Agents for ETL, research and buying (a lobster for the venue); a speaker-research doc generated from Apple Notes; arguments about replacing SaaS tools. Shift toward **agent experience**: APIs, CLIs and MCPs matter more than dashboards.

## The problem
The usual productivity model "doesn't sufficiently appreciate parallelism and not just autonomy", and misses the "death of the yak shaving" ([4:12](https://youtu.be/zepu8Kk6FBQ?t=252)). A conference "is a giant data management problem": 130 speakers, sponsors and attendees ([7:50](https://youtu.be/zepu8Kk6FBQ?t=470)).

## Solution architecture
```mermaid
flowchart LR
  IN[Inputs: Figma, emails, screenshots,<br/>tweets, spreadsheets, Apple Notes] --> SL[Slack thread with coding agent<br/>Devin]
  SL --> REPO[Repo = source of truth<br/>website + schedule data, no CMS]
  SL --> ETL[ETL from vendor APIs]
  SL --> RES[Web research / purchasing leads]
  REPO --> SITE[ai.engineer site]
  TEAM[Non-technical team<br/>designer, ops] --> SL
  SAAS[SaaS tool] -.top-3 concerns reduced.-> REPLACE[Build in-house]
```

## Additional source detail (audit)
- **Slot** ([0:20](https://youtu.be/zepu8Kk6FBQ?t=20)–[0:40](https://youtu.be/zepu8Kk6FBQ?t=40)): swyx stood in for the UK's chief AI officer, who "had to leave for personal reason". It was AIE's first London event.
- **Keynote lineage** ([1:02](https://youtu.be/zepu8Kk6FBQ?t=62)–[2:10](https://youtu.be/zepu8Kk6FBQ?t=130)): year 1 was productivity gains, year 2 "use more AI" (cost curve), year 3 tiny teams, defined as "more millions in revenue than number of employees", with a World's Fair track on them. He pushes back on fixation with the one-person unicorn: "every company can have a tiny team". Leadership is "Ben" and him.
- **Props** ([2:45](https://youtu.be/zepu8Kk6FBQ?t=165)–[3:05](https://youtu.be/zepu8Kk6FBQ?t=185)): the conference "AGI pills" were his idea ("prescribe one" to an unconvinced coworker).
- **How Devin entered** ([3:20](https://youtu.be/zepu8Kk6FBQ?t=200)–[4:10](https://youtu.be/zepu8Kk6FBQ?t=250)): he started using coding agents seriously after joining Cognition, "mostly because they were free". He had an agent ("Coworker", as captioned) do the Devin–Figma hookup itself, which is an example of saving a yak shave.
- **Fun work** ([6:00](https://youtu.be/zepu8Kk6FBQ?t=360)–[6:40](https://youtu.be/zepu8Kk6FBQ?t=400)): a hidden Easter egg on ultra-wide screens, revealed by hovering over highlights. A viral design tweet was thrown at "the Clanker", and the designer joined in because it was fun.
- **Schedule ops** ([8:30](https://youtu.be/zepu8Kk6FBQ?t=510)–[8:50](https://youtu.be/zepu8Kk6FBQ?t=530)): for example, speaker Marta's change request was forwarded with "Devin, handle it for me".
- **Assistant substitution** ([10:20](https://youtu.be/zepu8Kk6FBQ?t=620)–[10:40](https://youtu.be/zepu8Kk6FBQ?t=640)): he says tasks he'd have given an executive assistant or junior employee now run "serverless on demand". He discloses he now advises Cognition ("Just advise with the company now", as captioned) and has also explored another tool ("town" as captioned; unclear).
- **Agent experience examples** ([13:00](https://youtu.be/zepu8Kk6FBQ?t=780)–[13:20](https://youtu.be/zepu8Kk6FBQ?t=800)): MCP apps speakers "Edo and Liad" argue that custom UI is going away and you should ship UI into someone else's app.
- **Close** ([13:20](https://youtu.be/zepu8Kk6FBQ?t=800)–[13:35](https://youtu.be/zepu8Kk6FBQ?t=815)): "agents for everything else are coming. Wake up." No Q&A.

## Numbers (speaker claims)
- AI cost curve down "roughly 100 times" every 12–18 months (from an earlier keynote) ([1:38](https://youtu.be/zepu8Kk6FBQ?t=98)).
- 9 full-time staff; more than $9M business ([2:08](https://youtu.be/zepu8Kk6FBQ?t=128)).
- One thread hit 207 replies, another 127 ([5:14](https://youtu.be/zepu8Kk6FBQ?t=314)).
- 130 speakers; a 1,000-person London event; 6,000 expected in San Francisco ([8:51](https://youtu.be/zepu8Kk6FBQ?t=531)).
- He cites Malte (Vercel keynote) as saying about 60% of Vercel's user base is now bots or agents ([12:31](https://youtu.be/zepu8Kk6FBQ?t=751)). That figure is secondhand.

## What failed / tried first
- A CMS (Sanity, "I'm not a the biggest fan") was replaced by code as the source of truth ([7:50](https://youtu.be/zepu8Kk6FBQ?t=470)).
- Management: don't talk down to employees who are wary of replacing SaaS; "we do get it wrong". Identify their top three concerns and reduce them systematically ([12:00](https://youtu.be/zepu8Kk6FBQ?t=720)).

## Lessons
- Put the agent where the team already talks (Slack) so non-engineers adopt it naturally.
- Turn operational data into code so a coding agent can maintain it.
- Count gains in human throughput and morale, not just in lines of code.
- Design products for agent users, since APIs, CLIs and MCPs come before UI.

## Quotes
- "they save you the yak shaves" ([4:12](https://youtu.be/zepu8Kk6FBQ?t=252))
- "I'm getting more productivity out of my humans." ([7:18](https://youtu.be/zepu8Kk6FBQ?t=438))
- "coding agents going to break in containments" ([10:24](https://youtu.be/zepu8Kk6FBQ?t=624)), as captioned (coding agents breaking containment)

## Tools and companies
Devin (Cognition), Figma, React, Supabase, Tito ("Tido" in captions), Google Sheets, Sessionize, Sanity, Slack, Notion, Apple Notes, OpenClaw/NanoClaw, Claude Cowork ("cloud co-work" in captions), MCP apps, and tldraw (Steve Ruiz's red-line annotations). Karpathy's wiki idea is mentioned.

## Q&A
None.

## Our analysis: layered context for Mahdi
- **Reliable AI:** low stakes; the theme is adoption, not reliability. Note the "we do get it wrong" caveat.
- **Software factory:** code-as-CMS is how our own Obsidian/GitHub notes already work, so coding agents can maintain the knowledge base.
- **Personal brand:** the tiny-team framing (revenue in millions greater than headcount) fits Mahdi's solo-founder brand.
- **Founder:** use a coding agent for ops (data syncs, content updates) before hiring.
- **Caveat:** he has a stated affiliation with Cognition (he joined it and is now an advisor), so the Devin praise is not neutral.

## Key concepts
[[Tiny teams]] · [[Agents for everything else]] · [[Code as CMS]] · [[Agent experience]] · [[Yak shaving]]

## Open questions
- What are the actual cost and error rate of agent-run ops? (not given)

## References
- Talk: https://www.youtube.com/watch?v=zepu8Kk6FBQ
- Related: [[Agents on the Canvas in tldraw]]
