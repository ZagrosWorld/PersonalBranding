---
title: "The agent-ready web: Simplify user actions with WebMCP"
speaker: ["Tara Agyemang"]
company: Google
date: 2026-06-11
url: https://www.youtube.com/watch?v=ghJmWQCIHRM
batch: "Browser Agents & Agent-Ready Web"
format: talk with two live demos (~21 min, solo)
tags: [webmcp, agent-ready-web, chrome, declarative-api, imperative-api, accessibility, browser-agents, web-standards]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Browser Agents & Agent-Ready Web]]

# The agent-ready web: Simplify user actions with WebMCP — Tara Agyemang (Google)

She introduces herself as "Tara", a developer relations engineer on the Google Chrome team, attending alongside colleagues and the DeepMind team ([0:41](https://youtu.be/ghJmWQCIHRM?t=41)–[0:56](https://youtu.be/ghJmWQCIHRM?t=56)). Her surname is from the metadata.

Coverage: all 529 caption segments, 0:14–21:10, read end to end. No source gaps. The slide code and the URLs or QR codes for resources aren't in the captions.

The model names are as captioned: "Gemini 1.5" ([6:02](https://youtu.be/ghJmWQCIHRM?t=362)) and "Gemini 3.1" ([15:52](https://youtu.be/ghJmWQCIHRM?t=952)). They are unverified.

## TL;DR
- **Problem** ([1:00](https://youtu.be/ghJmWQCIHRM?t=60)–[3:00](https://youtu.be/ghJmWQCIHRM?t=180)): the web was built for human eyes, and agents now act for humans. To buy concert tickets, an agent parses "the entire DOM" ([2:17](https://youtu.be/ghJmWQCIHRM?t=137)) and the accessibility tree ([2:21](https://youtu.be/ghJmWQCIHRM?t=141)), takes screenshots and measures click coordinates. That is long, "brittle" ([2:45](https://youtu.be/ghJmWQCIHRM?t=165)) and token-hungry, and a late-loading ad can shift the target.
- **Foundations first** ([3:10](https://youtu.be/ghJmWQCIHRM?t=190)–[3:50](https://youtu.be/ghJmWQCIHRM?t=230)): "improving web" foundations means semantic HTML ([3:23](https://youtu.be/ghJmWQCIHRM?t=203)), accessibility, performance and Core Web Vitals, and good UX flows. That gets you "already halfway" to agent-ready ([3:42](https://youtu.be/ghJmWQCIHRM?t=222)). Only then is WebMCP worth adding.
- **WebMCP** is "a proposed web standard" ([3:57](https://youtu.be/ghJmWQCIHRM?t=237)) for exposing a site's capabilities as structured tools: a menu instead of guessing. It has been called "the USB-C" of agent interactions ([4:11](https://youtu.be/ghJmWQCIHRM?t=251)).
- **Demo 1: Maze Escape** ([4:50](https://youtu.be/ghJmWQCIHRM?t=290)–[9:00](https://youtu.be/ghJmWQCIHRM?t=540)), built by Chrome DevRel.
  - The Model Context Tool Inspector extension ([5:03](https://youtu.be/ghJmWQCIHRM?t=303)) lists the tools on the page and lets you prompt or call tools directly.
  - The maze "can't browse" by clicking at all ([5:45](https://youtu.be/ghJmWQCIHRM?t=345)); it works only through AI tools.
  - `start game` ([6:17](https://youtu.be/ghJmWQCIHRM?t=377)) reveals page-scoped tools: move north, south, east or west ([6:48](https://youtu.be/ghJmWQCIHRM?t=408)), look, and pick up, drop or use items.
  - Natural directions are mapped to tool arguments.
  - "complete the maze" ([8:11](https://youtu.be/ghJmWQCIHRM?t=491)) loops tool calls, sometimes inefficiently. A hint ("the bottom right corner", [8:45](https://youtu.be/ghJmWQCIHRM?t=525)) improves the path.
- **User journeys** ([9:35](https://youtu.be/ghJmWQCIHRM?t=575)–[10:00](https://youtu.be/ghJmWQCIHRM?t=600)): users can browse, then "hand over control" to an agent ([9:44](https://youtu.be/ghJmWQCIHRM?t=584)) and take it back at any time.
- **WebMCP vs MCP** ([10:00](https://youtu.be/ghJmWQCIHRM?t=600)–[11:20](https://youtu.be/ghJmWQCIHRM?t=680)):
  - They are complementary. MCP connects agents to server-side services, available anywhere.
  - WebMCP is inspired by MCP "as how JavaScript is inspired by" Java ([10:48](https://youtu.be/ghJmWQCIHRM?t=648)). It implements "the tools part" of MCP ([10:55](https://youtu.be/ghJmWQCIHRM?t=655)).
  - It is client-side only: "you have to have your browser window" open ([11:10](https://youtu.be/ghJmWQCIHRM?t=670)).
  - Use cases: flight booking, product filtering (her "black faux leather clutch bag", [12:00](https://youtu.be/ghJmWQCIHRM?t=720)), and medical or financial forms.
- **APIs** ([12:35](https://youtu.be/ghJmWQCIHRM?t=755)–[15:10](https://youtu.be/ghJmWQCIHRM?t=910)):
  - **Declarative** ([12:41](https://youtu.be/ghJmWQCIHRM?t=761)): add tool name and description attributes to an HTML form, and the browser auto-generates a JSON schema from the fields ([13:01](https://youtu.be/ghJmWQCIHRM?t=781)). There is an "agent invoked" Boolean ([13:19](https://youtu.be/ghJmWQCIHRM?t=799)) to tell agent submissions from human ones.
  - **Imperative**: `registerTool` ([13:58](https://youtu.be/ghJmWQCIHRM?t=838)) takes a manual schema and "really descriptive descriptions" ([14:19](https://youtu.be/ghJmWQCIHRM?t=859)). An execute block runs normal JS (e.g. add-todo: validate and trim, add DOM nodes) and returns a result to the agent.
  - The imperative API is "most used" ([15:08](https://youtu.be/ghJmWQCIHRM?t=908)).
- **Demo 2: a vibe-coded concert site** ([15:30](https://youtu.be/ghJmWQCIHRM?t=930)–[17:40](https://youtu.be/ghJmWQCIHRM?t=1060)): "two VIP tickets" to the Summer Vibes Festival.
  1. Tool `search` concerts ([16:24](https://youtu.be/ghJmWQCIHRM?t=984)) → the concert ID.
  2. `open concert page` ([16:45](https://youtu.be/ghJmWQCIHRM?t=1005)) → the new page's tools.
  3. `purchase ticket` ([16:55](https://youtu.be/ghJmWQCIHRM?t=1015)) with quantity 2 and a section → "You spent £356." ([17:08](https://youtu.be/ghJmWQCIHRM?t=1028))
  - Keep the UI "in sync with the tool calls" ([17:26](https://youtu.be/ghJmWQCIHRM?t=1046)), and let the user "manually do that step" of real checkout ([17:36](https://youtu.be/ghJmWQCIHRM?t=1056)).
- **Status** ([17:55](https://youtu.be/ghJmWQCIHRM?t=1075)–[20:00](https://youtu.be/ghJmWQCIHRM?t=1200)):
  - It is in early preview, very experimental, and changing weekly.
  - Chrome version 146+ ([18:22](https://youtu.be/ghJmWQCIHRM?t=1102)). Canary is recommended, with the WebMCP testing flag ([18:43](https://youtu.be/ghJmWQCIHRM?t=1123)) and the inspector extension.
  - Resources: an early-preview program blog post (sign-up for docs) and a GitHub repo with the inspector, "about six, seven" demos ([19:50](https://youtu.be/ghJmWQCIHRM?t=1190)) and an "eval CLI" tool ([19:52](https://youtu.be/ghJmWQCIHRM?t=1192)).
- **Close** ([20:30](https://youtu.be/ghJmWQCIHRM?t=1230)–[21:05](https://youtu.be/ghJmWQCIHRM?t=1265)): no more "token-heavy" ([20:38](https://youtu.be/ghJmWQCIHRM?t=1238)), brittle scraping. Turn every site into a "high-performance API for agents" ([20:52](https://youtu.be/ghJmWQCIHRM?t=1252)).

## Architecture
```mermaid
flowchart LR
  U[User prompt in browser agent panel] --> AG[In-browser agent e.g. Gemini in Chrome]
  SITE[Web page] -->|declarative form attributes| SCH[Auto JSON schema tools]
  SITE -->|registerTool imperative| CT[Custom tools with execute JS]
  SCH --> AG
  CT --> AG
  AG -->|tool call| CT
  CT --> UI[UI updated in sync]
  CT -->|result| AG
  UI --> HUM[User reviews or takes over checkout]
```

## Evidence
These are live demos, not benchmarks. The claim that WebMCP "significantly improves the performance and the reliability" is stated without numbers.

## Lessons
- Accessibility work makes a site agent-ready by default.
- Tools are page-scoped and change as you navigate.
- Leave irreversible steps such as payment to humans.

## Quotes
- "you're already halfway to getting an agent-ready website" ([3:42](https://youtu.be/ghJmWQCIHRM?t=222))
- Web MCP is the implementation of the tools part of MCP (paraphrase) ([10:52](https://youtu.be/ghJmWQCIHRM?t=652))

## Q&A
None in the recording. She invites conversation at the DeepMind booth.

## Our analysis: layered context for Mahdi
- **Beginner:** instead of the AI squinting at a web page, the page hands it a list of buttons with clear labels.
- **Practitioner:** use the declarative API for forms and the imperative API for flows. Tool descriptions are the new UX copy.
- **Reliable AI:** structured tools replace the coordinate-click fragility described by Kushan Raj and Derek Meegan in this batch.
- **Librarian lens:** tool descriptions are metadata. Good cataloguing helps agent discovery.

## Key concepts
[[WebMCP]] · [[Agent-ready web]] · [[Model Context Protocol]] · [[Web accessibility]] · [[Browser agents]]

## Open questions
- How will WebMCP handle authorization and consent? Only the agent-invoked attribute and manual checkout were mentioned.

## References
- Talk: https://www.youtube.com/watch?v=ghJmWQCIHRM
- Model Context Tool Inspector (Chrome Web Store), WebMCP early preview program, Chrome DevRel GitHub demos (named)
