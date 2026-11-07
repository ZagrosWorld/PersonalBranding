---
title: "Collaborative AI Engineering: One Dev, Two Dozen Agents, Zero Alignment"
speaker: ["Maggie Appleton"]
company: GitHub
date: 2026-04-26
url: https://www.youtube.com/watch?v=ClWD8OEYgp8
batch: "Agentic Engineering Practice"
format: "talk with recorded product demo (~17 min, no Q&A)"
tags: [collaboration, alignment, multiplayer-agents, github-next, ace, microvm, planning]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Agentic Engineering Practice]]

# Collaborative AI Engineering — Maggie Appleton (GitHub Next)

She introduces herself as "Maggie" ([0:27](https://youtu.be/ClWD8OEYgp8?t=27)), a staff research engineer at GitHub Next (captioned "next"), "Department of Around and Find Out" (presumably Mess Around) ([0:41](https://youtu.be/ClWD8OEYgp8?t=41)). Colleagues named in the demo: Nate, Dawn/Edon (inconsistent in captions), David.
- **Coverage:** all 548 available caption segments read (0:07–17:40). No caption-free stretches of 10 s or more. No Q&A.

## TL;DR
- **Critique of the "two dozen" agents per developer vision** ([0:20](https://youtu.be/ClWD8OEYgp8?t=20)): single-player tools scale individuals, but software is a team sport. "nine women make a baby in one month" logic ([1:43](https://youtu.be/ClWD8OEYgp8?t=103)).
- **Implementation is near-solved.** The bottleneck is "should we build it?" ([2:05](https://youtu.be/ClWD8OEYgp8?t=125)). When production is cheap, "opportunity" cost ([2:20](https://youtu.be/ClWD8OEYgp8?t=140)) is the real cost.
- **Claim:** few people inside GitHub think the PR and issue are the future ("heretical", [3:04](https://youtu.be/ClWD8OEYgp8?t=184)).
- **Collapse of alignment touchpoints:**
  - The implementation window "collapsed" ([3:53](https://youtu.be/ClWD8OEYgp8?t=233)); issue to PR now takes "a couple" of minutes ([4:15](https://youtu.be/ClWD8OEYgp8?t=255)).
  - Agent "local plan mode" ([4:26](https://youtu.be/ClWD8OEYgp8?t=266)) is unshared.
  - All the alignment weight lands on the PR, after implementation.
  - Result: wasted work and "coordination debts" ([5:18](https://youtu.be/ClWD8OEYgp8?t=318)): merge conflicts, duplicated work, PR stacks with no context.
- **Most alignment context is in "people's heads"** ([6:06](https://youtu.be/ClWD8OEYgp8?t=366)): business, politics, vision, research, history. Agents can't discover it.
- **ACE (Agent Collaboration Environment) prototype:**
  - Going to technical preview with "a few thousand" people ([7:00](https://youtu.be/ClWD8OEYgp8?t=420)).
  - Each session is a multiplayer chat backed by a "micro VM" ([7:34](https://youtu.be/ClWD8OEYgp8?t=454)) on its own branch, with shared prompting history, a terminal and a live preview.
  - Demo: a calm "Hacker News" clone ([8:23](https://youtu.be/ClWD8OEYgp8?t=503)). Purple theme change with an auto-commit, on "Opus 4.6" ([8:57](https://youtu.be/ClWD8OEYgp8?t=537)).
  - A "summary block" ([9:02](https://youtu.be/ClWD8OEYgp8?t=542)) keeps you oriented across sessions. A shared VM means no works-on-"my machine" problems ([9:40](https://youtu.be/ClWD8OEYgp8?t=580)).
  - A teammate prompts the agent ("teal theme", [10:00](https://youtu.be/ClWD8OEYgp8?t=600)); the conversation feeds the prompt.
  - Why not Slack: "Slack is" never going to have dev primitives ([10:38](https://youtu.be/ClWD8OEYgp8?t=638)).
  - PRs are backwards "compatible" ([11:24](https://youtu.be/ClWD8OEYgp8?t=684)) and link back to the session.
  - Multiplayer "VS Code" ([11:42](https://youtu.be/ClWD8OEYgp8?t=702)). Always-on cloud, no "Mac Mini" needed ([12:12](https://youtu.be/ClWD8OEYgp8?t=732)).
  - Collaborative plan editing with live "cursors" ([12:39](https://youtu.be/ClWD8OEYgp8?t=759)), then "@Ace, do this".
  - Dashboard on "Monday morning" ([13:24](https://youtu.be/ClWD8OEYgp8?t=804)): pick-up-where-you-left-off plus a team summary, because coworkers ship "five features" a day ([14:19](https://youtu.be/ClWD8OEYgp8?t=859)). Agent access to a social information "fabric" ([14:34](https://youtu.be/ClWD8OEYgp8?t=874)).
- **Close:** reclaimed time should go to quality. Everyone has shipped software they're "not proud of" ([15:11](https://youtu.be/ClWD8OEYgp8?t=911)); craft is what sets you apart from "vibe-coded slop" ([16:13](https://youtu.be/ClWD8OEYgp8?t=973)). Build a few exceptional things "rather than a thousand crappy ones" ([16:51](https://youtu.be/ClWD8OEYgp8?t=1011)).

## Architecture
```mermaid
flowchart LR
  T[Team humans] --> S[Multiplayer session chat]
  S --> AG[Coding agent reads conversation]
  S --> VM[Cloud micro VM own branch]
  AG --> VM
  VM --> PV[Shared preview terminal editor]
  S --> PL[Collaborative plan doc]
  PL --> AG
  VM --> PR[GitHub PR linked to session]
  S --> DB[Dashboard summaries]
```

## Evidence
- A research-prototype demo with no usage metrics. The demo was recorded and partly narrated.

## Lessons
- Move alignment before implementation, and make plans shared artifacts, not local agent state.

## Quotes
- "should we build it?" ([2:05](https://youtu.be/ClWD8OEYgp8?t=125))

## Q&A
None.

## Our analysis: layered context for Mahdi
- **Software factories:** this is a counterweight to the solo-fleet narrative. Factories need team alignment surfaces, not just throughput. The shared plan acts as a pre-implementation gate.

## Key concepts (prospective pages)
[[Team alignment]] · [[Multiplayer agents]] · [[Coordination debt]] · [[Shared plans]] · [[Cloud dev environments]]

## Open questions
- How do permissions and auditing work when anyone can prompt?

## References
- Talk: https://www.youtube.com/watch?v=ClWD8OEYgp8
