---
title: "Multiplayer agentic engineering"
speaker: ["Arjun Singh"]
company: Superconductor
date: 2026-08-09
url: https://www.youtube.com/watch?v=OL7kfezynJM
batch: "Agentic Engineering Practice"
format: "talk with live browser walkthrough (~18 min, no Q&A)"
tags: [multiplayer, model-agnostic, cloud-sandbox, meeting-bot, codebase-benchmarks, vendor-talk]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Agentic Engineering Practice]]

# Multiplayer agentic engineering — Arjun Singh (Superconductor)

He introduces himself as "Arjun Singh" ([0:12](https://youtu.be/OL7kfezynJM?t=12)). His co-founder Sergey is from the Berkeley PhD program and co-founded "GradeScope" with him ([0:56](https://youtu.be/OL7kfezynJM?t=56)).
- **Product name:** the captions say "Superconductor" ([1:06](https://youtu.be/OL7kfezynJM?t=66)) once, but later "Superagent" ([17:36](https://youtu.be/OL7kfezynJM?t=1056)) and superagent.com. Metadata says Superconductor, so the product name is uncertain.
- **Model names** may be mis-captioned: "Fiable" ([15:06](https://youtu.be/OL7kfezynJM?t=906)), "GLM 5.2".
- **Coverage:** all 628 available caption segments read (0:01–18:26). One caption-free stretch at 0:01–0:12 after a music marker; cause unknown, not audio-checked. No Q&A.

## TL;DR
- The focus is the people, not just the agents. He adds a "sixth" lesson ([1:42](https://youtu.be/OL7kfezynJM?t=102)) to the five in the abstract.
- **Lessons:**
  0. **Model and harness agnostic:** the best options change weekly. Open weights such as "GLM 5.2" ([2:06](https://youtu.be/OL7kfezynJM?t=126)) are good and cheap. Vendors "want to sell you more tokens" ([2:29](https://youtu.be/OL7kfezynJM?t=149)).
  1. **Turn "every human" interface into an agent-and-human interface** ([2:57](https://youtu.be/OL7kfezynJM?t=177)). A "Slack bot" alone traps work in Slack ([3:16](https://youtu.be/OL7kfezynJM?t=196)). The "exact same agent session" ([4:00](https://youtu.be/OL7kfezynJM?t=240)) spans Slack, the desktop/mobile app and GitHub.
  2. **Make work "visible" and collaborative** ([4:14](https://youtu.be/OL7kfezynJM?t=254)): see who has viewed and been notified, which matters for work triggered by "non-technical" people ([4:37](https://youtu.be/OL7kfezynJM?t=277)). Ask the agent why something was done; "artifacts" ([5:11](https://youtu.be/OL7kfezynJM?t=311)) such as screenshots and video show up everywhere.
  3. **Turn every "external signal" into code** ([5:38](https://youtu.be/OL7kfezynJM?t=338)):
     - A "meeting bot" ([6:42](https://youtu.be/OL7kfezynJM?t=402)) ran through a "4-hour" booth meeting ([6:56](https://youtu.be/OL7kfezynJM?t=416)), linking to existing work and creating tickets.
     - Example: a visitor's idea became a ticket-form change adding "acceptance criteria" fields ([8:01](https://youtu.be/OL7kfezynJM?t=481)), with no manual steps. Not shippable as is, but a concrete prototype.
  4. **Isolated cloud environments:**
     - End "lid anxiety" ([9:15](https://youtu.be/OL7kfezynJM?t=555)); he had a "6-month-old" ([9:40](https://youtu.be/OL7kfezynJM?t=580)).
     - More important: least access. An agent finds a token it believes is staging but "it's production and now it just" deleted everything ([11:04](https://youtu.be/OL7kfezynJM?t=664)).
     - A "configurable network" sandbox ([11:38](https://youtu.be/OL7kfezynJM?t=698)) prompts on out-of-policy access, per ticket or per project. This lets non-technical staff trigger real work.
     - An "environment setup" assistant ([13:07](https://youtu.be/OL7kfezynJM?t=787)), or just use Claude Code or Codex.
  5. **"benchmark" agents on your codebase** ([13:25](https://youtu.be/OL7kfezynJM?t=805)):
     - Pick exemplary PRs and plot "quality versus cost" ([13:41](https://youtu.be/OL7kfezynJM?t=821)) and time. SWE-bench is Python; they are "Ruby on Rails" ([13:57](https://youtu.be/OL7kfezynJM?t=837)).
     - Their results: Anthropic improving but expensive; Codex and Cursor fast and good; open models improving but slow. They switched the default to Codex, briefly to "Fiable" ([15:06](https://youtu.be/OL7kfezynJM?t=906)).
     - It saves the "two hours" spent trying hyped models ([15:44](https://youtu.be/OL7kfezynJM?t=944)).
- **Their usage:**
  - "99.9%" of PRs heavily agent-generated ([16:02](https://youtu.be/OL7kfezynJM?t=962)), with every PR human-reviewed.
  - "1 and 1/2 billion" tokens in a month ([16:18](https://youtu.be/OL7kfezynJM?t=978)).
  - "3,300" Claude Code runs ([16:24](https://youtu.be/OL7kfezynJM?t=984)), described as $10,000 per day in token value (on plans, not paid). Codex had "four times" as many sessions ([16:34](https://youtu.be/OL7kfezynJM?t=994)) and was cheaper.
  - Plans for automatic per-codebase "routing" ([16:57](https://youtu.be/OL7kfezynJM?t=1017)).

## Architecture
```mermaid
flowchart LR
  SIG[Slack meetings Sentry email] --> ING[Signal ingestion prioritize]
  ING --> SES[Shared agent session]
  UI[Slack app mobile GitHub] --> SES
  SES --> SB[Cloud sandbox network policy]
  SB --> ART[Artifacts screenshots video]
  SB --> PR[PR human reviewed]
  BM[Codebase benchmark quality cost time] --> RT[Model choice routing]
  RT --> SES
```

## Evidence
- Benchmark charts were shown on screen (values not in the captions). Usage numbers are first-party. Vendor talk.

## Lessons
- Benchmark on your own PRs. Keep sessions shared across surfaces. Sandbox credentials and the network.

## Quotes
- "They want to sell you more tokens." ([2:29](https://youtu.be/OL7kfezynJM?t=149))

## Q&A
None.

## Our analysis: layered context for Mahdi
- **Software factories:** a codebase-specific benchmark from merged PRs is a cheap, high-value factory instrument. The production-token anecdote supports environment isolation as a reliability control.

## Key concepts (prospective pages)
[[Model-agnostic workflows]] · [[Shared agent sessions]] · [[Meeting bots]] · [[Network sandbox]] · [[Codebase-specific benchmarks]]

## Open questions
- How is benchmark quality scored against the exemplary PRs?

## References
- Talk: https://www.youtube.com/watch?v=OL7kfezynJM
