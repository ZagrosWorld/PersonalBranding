---
title: "Build with Perception Agents"
speaker: ["Emile Baizel", "Shruti Arora"]
company: Amazon AGI Lab
date: 2026-10-11
url: https://www.youtube.com/watch?v=ZGzthw4BZiA
batch: "Enterprise Agent Projects & Verification"
format: workshop (~55 min; intro ~9 min, then hands-on, guest demo and attendee demos)
tags: [perception-agents, nova-act, computer-use, visual-annotation, visual-verification, gherkin, human-agent-collaboration, bee-wearable]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Enterprise Agent Projects & Verification]]

# Build with Perception Agents — Emile Baizel & Shruti Arora (Amazon AGI Lab)

The captions render the first speaker as "Emil Basel"; the name is from metadata. A guest segment is by Giovanni (Bee, an Amazon wearable), first name only.

Coverage (audit 2026-11-07): all 1,358 caption segments, 0:12–55:42 (intro, hands-on, guest demo, attendee demos, idea poll, close), read end to end from the saved JSON.

## TL;DR
- Amazon AGI Lab (SF and Boston) builds knowledge-work agents that "perceive, reason, and act", with three pillars: **collaboration** (agents as teammates that share their reasoning), **perception** (any screen: browser, mobile, computer) and **reliability**. A customer quote: "If my agent works 50% of the time, it doesn't work at all." Models are trained with RL in simulated environments based on real use cases.
- **Nova Act** is a first-class AWS service for reliable browser workflows in natural language, backed by a custom computer-use model. Use cases are form filling across many sites, search-and-extract, shopping and QA. It offers a console trajectory view with bounding boxes, human-in-the-loop, tool use, a playground, and (this year) an MCP server and a skill.
- **Perception vs computer use:** computer use clicks the blue button; perception *understands* the screen as a human does (e.g. figuring out an unfamiliar 90s email client). It needs no API, and pointing beats paragraphs for collaboration.
- Two open-sourced primitives:
  - **Visual annotation**, a Chrome extension: draw, pick an element or drop a pin, then export JSON plus a prompt for a coding agent. It's purely deterministic, with no inference.
  - **Visual verification**, a skill for Claude or Kiro (captioned "Keynote"): checks the site against design specs and **Gherkin** user flows. On the first run, a one-level crawl auto-generates the flows.
- Workshop scenario: apply peer feedback to a podcast landing page. A workshop-only "agent bridge" connects the extension's Apply changes button to Claude Code or Kiro, which edits the code, runs verification through the Nova Act SDK and produces a report. Wi-Fi limited the live demos.
- Bee guest demo: a design conversation captured by the wearable → Bee CLI → perception agent applies the changes → verification.
- Attendee demos: "duck podcast" retro restyle with a verification report; Bee conversation → backlog → Jira via the Atlassian MCP; GTD "Sidekick" capture inbox; Jam MCP recordings piped to Nova for UI changes.

## The problem
Review cycles for UI feedback (Slack messages, shared docs, one-by-one fixes) take days. Agents that click blindly don't understand screens ([5:55](https://youtu.be/ZGzthw4BZiA?t=355)).

## Solution architecture
```mermaid
flowchart LR
  H[Human or Bee conversation] --> VA[Visual annotator: draw / pick / pin]
  VA --> J[JSON + AI-friendly prompt]
  J --> BR[Agent bridge, workshop-only]
  BR --> CA[Coding agent: Claude Code / Kiro]
  CA --> SITE[Updated site]
  SITE --> VV[Visual verification: design specs + Gherkin flows via Nova Act]
  VV --> REP[Report] --> H
```

## Workshop timeline (audit, source)
- **Intro, Emile Baizel** ([0:12](https://youtu.be/ZGzthw4BZiA?t=12)–[9:23](https://youtu.be/ZGzthw4BZiA?t=563)): he leads a team of solutions architects who take early-adopter customers to production and feed evals and product feedback back to research. Nova Act is in the AWS console with trajectories and bounding boxes, backed by a custom computer-use model. The MCP server and skill launched "this year". The late-1990s email-client example illustrates perception vs blind clicking.
- **Scenario and primitives, Shruti Arora** ([9:23](https://youtu.be/ZGzthw4BZiA?t=563)–[18:32](https://youtu.be/ZGzthw4BZiA?t=1112)): a front-end engineer builds against Figma over 4–5 weeks, and peer feedback arrives by Slack or shared docs. Visual annotator (draw, pick an element, drop a pin) exports JSON plus an AI-friendly prompt. The visual-verification skill runs against design specs and Gherkin flows, which a one-level crawl generates on the first run. Prizes were Bee devices for demos and an idea poll.
- **Setup** ([18:32](https://youtu.be/ZGzthw4BZiA?t=1112)–[23:38](https://youtu.be/ZGzthw4BZiA?t=1418)): find the repo by searching "perception agents workshop" on GitHub. A shared workshop Nova Act key was provided, with its prefix shown on screen; this note doesn't reproduce it. Requirements: macOS or Linux (the Nova Act MCP server runs only there), Node.js, npm, Python, Chrome, a coding agent (Claude or Kiro), and uv/uvx (or pip with help).
- **Wiring the loop** ([24:41](https://youtu.be/ZGzthw4BZiA?t=1481)–[28:40](https://youtu.be/ZGzthw4BZiA?t=1720)): the extension has no bridge to the coding agent, so the workshop adds an **agent bridge**. Edit the extension's `manifest.json` to allow host permissions for localhost, and paste a code block into `content.js` (around line 261, at an "add code here" comment). That adds an Apply changes button which runs verification through the Nova Act SDK rather than the skill, then shows a report. Demo: change a published date. Logs show the CLI and Nova Act's reasoning and which part of the screen it looked at. Tested only on Claude Code and Kiro; Cursor or Codex need bridge edits. The report was slowed by Wi-Fi.
- **Bee guest, Giovanni** ([31:35](https://youtu.be/ZGzthw4BZiA?t=1895)–[36:35](https://youtu.be/ZGzthw4BZiA?t=2195)): Bee is an Amazon wearable sold at b.computer. Per the speaker, an LED shows when it's listening and conversations stay in your private cloud. Steps: have a Bee or a test account with a preloaded design conversation, install the Bee CLI via npm, start the workshop server and bridge, then speak changes ("change the title color to red", "a robot emoji"). The transcript and key points appear, you click apply, and verification runs. Applying takes "like two or three minutes".
- **Attendee demos** ([36:41](https://youtu.be/ZGzthw4BZiA?t=2201)–[49:15](https://youtu.be/ZGzthw4BZiA?t=2955)):
  1. Jeff: "duck podcast" retro NES restyle with jokes, and a verification report confirming the change.
  2. Jeff Lee: a Bee conversation summary → backlog grounded in the repo → Jira via the Atlassian MCP (test harness still being built).
  3. Ryan (Wharton, AI upskilling startup): "Sidekick", a GTD (David Allen) capture inbox with an MCP to Claude. He would use annotation to close the product-design loop.
  4. Jonathan (finance company): Jam MCP recordings (console logs, network requests) piped through the proxy to Nova to change the UI of a local AI harness. Mocked only.
- **Idea poll winners** ([50:15](https://youtu.be/ZGzthw4BZiA?t=3015)–[54:00](https://youtu.be/ZGzthw4BZiA?t=3240)): agentic end-to-end testing; a "reframe" life-thinking canvas for brainstorming; a canvas app where a human and a perception agent design a UI together in real time. "Pixel judge" went unclaimed.
- **Takeaway** ([54:25](https://youtu.be/ZGzthw4BZiA?t=3265)–[55:40](https://youtu.be/ZGzthw4BZiA?t=3340)): human–agent collaboration is changing and needs visual tools. Start with the Nova Act SDK repo and the team's blog post on perception agents.

## Numbers (speaker claims)
- Hypothetical: 4–5 weeks to build against designs; the feedback loop goes from about a week to days, then hours ([10:34](https://youtu.be/ZGzthw4BZiA?t=634)). Setup takes 5–7 min; easy path 15 min, medium 30–35 min.

## What failed / tried first
- Live demos struggled on slow Wi-Fi.
- The released extension lacks an apply-changes bridge; it was custom-built for the workshop.
- The agent bridge is only tested on Claude Code and Kiro (Cursor and Codex need edits).

## Lessons
- Keep annotation deterministic and model-agnostic.
- Generate verification specs automatically from a crawl.
- Close the loop: annotate → apply → verify → report.

## Quotes
- "If my agent works 50% of the time, it doesn't work at all." (customer quote, [2:49](https://youtu.be/ZGzthw4BZiA?t=169))
- "this has nothing to do with inference. This is purely deterministic." ([7:59](https://youtu.be/ZGzthw4BZiA?t=479))

## Tools and companies
Amazon AGI Lab, Nova Act (AWS service, SDK, MCP, skill, playground), Chrome extension, Gherkin, Claude Code, Kiro, Bee wearable (b.computer) and Bee CLI, Atlassian MCP, Jam MCP, Linear (mentioned), Figma, uv/uvx, Node.js.

## Q&A
An attendee asked why two Claude Code skills appear: they are the Nova Act skill and the Nova Act UI verification skill.

## Our analysis: layered context for Mahdi
- **Reliable AI:** annotate → apply → verify is a full closed loop, like WorkOS's prove it's done theme in this batch.
- **Software factory:** Gherkin flows auto-generated from a crawl give cheap regression specs.
- **Personal brand:** pointing beats paragraphs is a nice framing.
- **Founder:** wearable conversation → backlog is an interesting product direction.

## Key concepts
[[Perception agents]] · [[Visual annotation]] · [[Visual verification]] · [[Gherkin user flows]] · [[Computer use]]

## Open questions
- No reliability numbers were given for Nova Act itself.

## References
- Talk: https://www.youtube.com/watch?v=ZGzthw4BZiA
- GitHub "perception agents workshop" (named in the talk)
