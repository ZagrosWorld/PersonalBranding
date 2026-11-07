---
title: "Agents on the Canvas in tldraw"
speaker: [Steve Ruiz]
company: tldraw
date: 2026-05-01
url: https://www.youtube.com/watch?v=sPUjIBH5Cwg
batch: "Harness Engineering & Agent Surfaces"
format: talk + live demos (~19 min)
tags: [canvas, spatial-ui, multi-agent, leader-follower, make-real, structured-output, local-first, script-injection, agent-surfaces]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Harness Engineering & Agent Surfaces]]

# Agents on the Canvas in tldraw — Steve Ruiz (tldraw)

## TL;DR
- tldraw is three things: a whiteboard, a London startup, and a React canvas SDK (used inside Replit's agent canvas, Luma AI's canvas, and Google Stitch's annotate mode).
- How it evolved:
  1. **Make Real** (2023): draw a UI and a vision model returns working HTML; annotations on top become the next prompt.
  2. A one-shot canvas collaborator using structured outputs to place real shapes, not pixels.
  3. A sidebar agent loop, Cursor-style.
  4. **Fairies**: agents as on-canvas characters.
- Putting agents *on* the canvas makes their state and location visible. Several fairies can work at once; grouped fairies elect a **leader** that scouts, makes a to-do list, delegates and judges completion without doing the work itself.
- Next step, with "sharp tools": a desktop Electron wrapper that exposes a local HTTP endpoint executing any posted JavaScript against the editor. That's acceptable only for an offline, file-based app ("Like, don't don't don't do that on on your app"). Local-first and file-over-app become the way to give agents maximum agency.

## The problem
- Vision and spatial reasoning: there's "much less vision training data", and conventions conflict (the Y axis points up in maths but down on the web; your left vs stage left) ([6:33](https://youtu.be/sPUjIBH5Cwg?t=393)).
- The sidebar loop "felt like I was handing my keyboard to some some other AI rather than someone collaborating with me" ([8:37](https://youtu.be/sPUjIBH5Cwg?t=517)).
- Multiple agents are "essentially blind while they're working" and can overlap ([11:45](https://youtu.be/sPUjIBH5Cwg?t=705)).

## Solution architecture
```mermaid
flowchart LR
  U[User on canvas] -->|select fairies + prompt| LEAD[Leader fairy<br/>scouts canvas, to-do list, judges done]
  LEAD --> F1[Fairy A]
  LEAD --> F2[Fairy B]
  F1 -->|structured shape ops| CAN[Shared canvas state<br/>visible positions + actions]
  F2 --> CAN
  CAN --> LEAD
  subgraph Desktop[Desktop app: sharp tools]
    EP[Local HTTP endpoint<br/>POST JS → run against editor] --> ED[tldraw editor runtime + DOM]
  end
  AGENT[Claude / local agent] --> EP
```

## Numbers
None. The demos were live and partly failed ("Terrible demo", and the interactive-slider demo didn't finish).

## What failed / tried first
- The Make Real annotate demo ignored his color edits on stage ([4:25](https://youtu.be/sPUjIBH5Cwg?t=265)).
- One-shot generation "didn't go really far enough"; the sidebar agent felt like handing over the keyboard.
- Sandboxed code against the runtime API was ruled out because agents need the DOM and screenshots ([13:48](https://youtu.be/sPUjIBH5Cwg?t=828)).

## Lessons
- Spatial surfaces make multi-agent work observable: where each agent is acting and what it's doing.
- Leader/follower with shared state is a simple way to orchestrate.
- Structured outputs onto real primitives keep agent output editable.
- Maximum agency means local, file-based apps with user-accepted risk. Agents will readily "script inject" (one teammate had Claude strip podcasts from Spotify's minified bundle).

## Quotes
- "Hackable canvas runtime built with React." ([1:47](https://youtu.be/sPUjIBH5Cwg?t=107))
- "what I really wanted is like to bring the the agent out of the sidebar and into the the canvas itself" ([9:08](https://youtu.be/sPUjIBH5Cwg?t=548))
- "these are sharp tools. Have fun, you know?" ([18:58](https://youtu.be/sPUjIBH5Cwg?t=1138))

## Tools and companies
tldraw ("Teal Draw" in captions), Make Real, tldraw computer, Fairies (fairies.tldraw.com), Replit, Luma AI, Google Stitch, Lovelace and MagicPath (as heard), Cursor, Claude, Electron, OpenClaw, Spotify (anecdote).

## Q&A
None.

## Our analysis: layered context for Mahdi
- **Reliable AI:** the endpoint that runs any JavaScript is the opposite of [[How Secrets Leak Through AI Agents]]'s advice. It's acceptable only offline and file-based, and he says so.
- **Software factory:** a visible agent map (who is working where) is a strong UX idea for a factory dashboard.
- **Personal brand:** Make Real breaking containment in 2023 is good history for posts about agent UX.
- **Founder:** spatial and visual input (sketch a screen, annotate it) suits non-technical users of a founder's tools.

## Key concepts
[[Agents on the canvas]] · [[Leader-follower orchestration]] · [[Make Real]] · [[Local-first]] · [[File over app]] · [[Agent surfaces]]

## Open questions
- How do fairies resolve conflicting edits? (not described beyond leader delegation)

## References
- Talk: https://www.youtube.com/watch?v=sPUjIBH5Cwg
- fairies.tldraw.com
