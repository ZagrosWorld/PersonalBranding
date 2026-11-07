---
title: "We're the bottleneck, but we don't have to be"
speaker: ["Ido Salomon"]
company: AgentCraft
date: 2026-09-27
url: https://www.youtube.com/watch?v=YIVkERhy8xo
batch: "Browser Agents & Agent-Ready Web"
format: talk with recorded product demo (~14 min, solo)
tags: [agent-orchestration, human-attention, game-ui, agentcraft, mcp-ui, review-kit, multiplayer-agents, accessibility]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Browser Agents & Agent-Ready Web]]

# We're the bottleneck, but we don't have to be — Ido Salomon (AgentCraft)

The captions render his intro as "I'm Solomon" and the product as "ATMCraft" and later "agent" ([0:21](https://youtu.be/YIVkERhy8xo?t=21)–[0:26](https://youtu.be/YIVkERhy8xo?t=26)). The name and product (AgentCraft) are from the metadata and the later caption "this is AgentCraft". He says he created MCP-UI ("MCPUI"), "which became MCP apps", and mentions the MCP steering committee ([0:26](https://youtu.be/YIVkERhy8xo?t=26)–[0:29](https://youtu.be/YIVkERhy8xo?t=29)). The captions don't make clear whether he sits on the committee, so this note doesn't claim he does.

Coverage: all 344 caption segments, 0:21–14:10, read end to end. The first 21 s have no captions. The demo is a screen recording with voice prompts, and some UI detail is visible only on screen. No content gaps.

## TL;DR
- **Problem:** in theory you "spin up 25" Claude Code ("cloud code") agents and you're done ([1:04](https://youtu.be/YIVkERhy8xo?t=64)–[1:06](https://youtu.be/YIVkERhy8xo?t=66)). In practice each agent needs steering, direction and review, and at scale "it's just exhausting" ([1:28](https://youtu.be/YIVkERhy8xo?t=88)). "we are the bottleneck" ([1:34](https://youtu.be/YIVkERhy8xo?t=94)).
- **Insight:** the skills already exist in games. Supervising units in Warcraft or Sims ([2:03](https://youtu.be/YIVkERhy8xo?t=123)) is like supervising agents. So he built AgentCraft, "a game inspired orchestrator" ([2:22](https://youtu.be/YIVkERhy8xo?t=142)).
- **Three steps to raise the ceiling:**
  1. **Visibility** ([4:00](https://youtu.be/YIVkERhy8xo?t=240)–[5:30](https://youtu.be/YIVkERhy8xo?t=330)):
     - A side panel shows each agent's task, last action and current action.
     - The file system is projected onto a map, with files as "runes" ([4:38](https://youtu.be/YIVkERhy8xo?t=278)) and heat maps of agent activity ([4:54](https://youtu.be/YIVkERhy8xo?t=294)).
     - Press spacebar to jump to the nearest item that needs attention, as in RTS games ([5:18](https://youtu.be/YIVkERhy8xo?t=318)).
  2. **Autonomy** ([6:02](https://youtu.be/YIVkERhy8xo?t=362)–[8:10](https://youtu.be/YIVkERhy8xo?t=490)):
     - You can't hold "20 things at the same time" ([6:02](https://youtu.be/YIVkERhy8xo?t=362)). Agents scan the codebase and propose tasks, and you "accept the quest" ([6:21](https://youtu.be/YIVkERhy8xo?t=381)).
     - Autonomous runs: an orchestrator breaks work down inside a local container ([7:03](https://youtu.be/YIVkERhy8xo?t=423)). "now it's called software factories" ([6:47](https://youtu.be/YIVkERhy8xo?t=407)).
     - Loops scan Twitter or GitHub for features to build ([7:10](https://youtu.be/YIVkERhy8xo?t=430)–[7:20](https://youtu.be/YIVkERhy8xo?t=440)).
     - A **review kit** ([7:47](https://youtu.be/YIVkERhy8xo?t=467)) shows file diffs plus visual evidence (videos and photos of the change, [7:58](https://youtu.be/YIVkERhy8xo?t=478)), and can run instances in parallel to pick the best ([8:04](https://youtu.be/YIVkERhy8xo?t=484)).
  3. **Collaboration** ([8:48](https://youtu.be/YIVkERhy8xo?t=528)–[10:40](https://youtu.be/YIVkERhy8xo?t=640)):
     - Local "war room" spaces that others join over tunnels. In the demo his wife, a product designer, designs while he forks and implements ([9:13](https://youtu.be/YIVkERhy8xo?t=553)).
     - A shared workspace that isn't bound to Git ([9:52](https://youtu.be/YIVkERhy8xo?t=592)).
     - A chat and notice board between people *and* agents ([10:08](https://youtu.be/YIVkERhy8xo?t=608)), with mobile and Telegram access ([10:28](https://youtu.be/YIVkERhy8xo?t=628)).
- **Lowering the floor** ([11:03](https://youtu.be/YIVkERhy8xo?t=663)–[13:20](https://youtu.be/YIVkERhy8xo?t=800)):
  - Feedback included kids orchestrating agents ([11:03](https://youtu.be/YIVkERhy8xo?t=663)) and someone who "flunked out of college because he played Starcraft" ([11:13](https://youtu.be/YIVkERhy8xo?t=673)).
  - The aim is to bring "around 90% of the people in the world" in ([11:37](https://youtu.be/YIVkERhy8xo?t=697)).
  - The experiment "potentially loopers" ([11:53](https://youtu.be/YIVkERhy8xo?t=713)) is a mobile-game-level UI: projects you return to, loops, prompt → result, and customizable per person.
- **Asks** ([13:50](https://youtu.be/YIVkERhy8xo?t=830)–[14:05](https://youtu.be/YIVkERhy8xo?t=845)): AgentCraft is out now ("npx install", [13:50](https://youtu.be/YIVkERhy8xo?t=830)). "Loopers" is still experimental, and he's gathering interest.

## Architecture
```mermaid
flowchart TD
  AG[Local agents: Claude Code, Codex, OpenCode, OpenClaw] --> OR[AgentCraft orchestrator]
  OR --> VIS[Visibility: status panel, file map runes, heat maps, jump to attention]
  OR --> AUTO[Autonomy: quests, container runs, loops]
  AUTO --> REV[Review kit: diffs, videos, photos, parallel variants]
  OR --> COL[Collaboration: hosted room, tunnels, shared notice board]
  COL --> PEOPLE[Teammates on desktop, mobile, Telegram]
  OR --> FLOOR[Loopers experiment: simplified game UI]
```

## Evidence
This is a product demo plus anecdotes. There are no user counts or productivity measurements, and the "90%" is an aspiration, not data.

## Lessons
- Human attention, not model capability, limits multi-agent throughput.
- Game UX patterns (minimaps, attention hotkeys, quests) transfer well to supervising agents.
- Review needs visual evidence, not just diffs.

## Quotes
- "we are the bottleneck" ([1:34](https://youtu.be/YIVkERhy8xo?t=94))
- "So we are the bottleneck, but we don't have to be." ([13:32](https://youtu.be/YIVkERhy8xo?t=812))

## Q&A
None.

## Our analysis: layered context for Mahdi
- **Beginner:** running many AI helpers is like managing a team in a strategy game. You need a map, alerts and a way to check their work.
- **Practitioner:** the attention-routing hotkey and the review kit with video evidence are directly copyable patterns.
- **Software factory:** this is the human-supervision layer of a factory: visibility → autonomy → collaboration.
- **Personal brand / librarian:** his "lower the floor" goal fits an access and inclusion message about AI literacy.

## Key concepts
[[Agent orchestration]] · [[Human attention bottleneck]] · [[MCP apps]] · [[Software factory]] · [[Visual review evidence]]

## Open questions
- Is there any measured gain from game-style supervision over a list UI? None was given.

## References
- Talk: https://www.youtube.com/watch?v=YIVkERhy8xo
- AgentCraft (npx install, named); MCP-UI / MCP Apps
