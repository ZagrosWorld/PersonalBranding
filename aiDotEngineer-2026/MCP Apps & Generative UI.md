---
tags: [mcp, mcp-apps, generative-ui, iframes, ai-engineer, aiDotEngineer-2026]
source: https://www.youtube.com/@aiDotEngineer/videos
batch: 72
parent: MCP & Tool Integration
videos: 11
notebook: ad955a81-1e98-4b3f-9595-c902e0674d9b
updated: 2026-11-04
---

# MCP Apps & Generative UI

## TL;DR
- **MCP Apps** (formerly MCP-UI) became an official MCP extension on 2026-01-26. Tools return `ui://` resources (`text/html;profile=mcp-app`) that render in sandboxed iframes in VS Code, Cursor, Claude and ChatGPT.
- **Give the model the data too.** Anything the UI shows must also go to the model as structured data, and selections sync back via model-context updates.
- **Security:** host sandboxing plus CSP scopes; JSON-RPC over postMessage.
- **Generative UI spectrum:** predefined widgets → declarative (JSON render) → fully generated layouts.
- **Distribution** through new app stores in ChatGPT, Claude and Cursor.
- 6 of 11 talks covered (3 inferred), 5 skipped.

## Key ideas

### 1. UI resources
Tools return UI populated with tool arguments. Related: [[Harness Engineering & Agent Surfaces]].

### 2. Model awareness
Avoid black-box UIs the LLM can't see.

### 3. Sandboxing
Iframes and CSP for third-party code. Related: [[Agent Sandboxes & Harnesses]].

### 4. Bidirectional control
Widgets notify the host, call tools and send prompts; work is under way to let models act inside UIs.

```mermaid
flowchart LR
  U[User prompt] --> H[Host: VS Code / Claude / ChatGPT]
  H --> S[MCP server tool]
  S -->|structured data + ui:// resource| H
  H --> IF[Sandboxed iframe + CSP]
  IF -->|postMessage JSON-RPC: tool call, context update| H
```

## Shared themes and disagreements
- **Shared:**
  - 2026 standardization unified mcp-ui and the OpenAI Apps SDK.
  - Text-only chat isn't enough for charts, checkout or diagrams.
  - Strict sandboxing.
- **Disagreement: predefined vs. generative UI.** Branded fixed widgets vs. model-generated layouts.
- **Disagreement: model awareness vs. isolation.** Sync everything to the model vs. bypass the context window for heavy payloads.

## Per-video notes
> Speakers and dates come from the metadata. Gemini spellings: "Petro/Maniffect" = Pietro Zullo/Manufact, "Lead" = Liad Yosef, "David" (Gemini's name for the Indeed speaker).

### [MCP UI: Extending the frontier](https://www.youtube.com/watch?v=o-zkvb0iFDQ)
- **Speakers:** Liad Yosef and Ido Salomon, MCP Apps · **Date:** 2026-05-06
- Match inferred (Gemini §4; low confidence).
- Gemini merges both Salomon/Yosef talks into one section.
- MCP-UI's origin and its evolution into the official extension.
- **Keywords:** MCP-UI

### Beyond Components: Designing Generative UI for MCP Apps ([video](https://www.youtube.com/watch?v=hCMrEfPG2Yg))
- **Speaker:** Ruben Casas, Postman · **Date:** 2026-06-03
- Not covered in Gemini's answer (title only).

### [Building Interactive UIs in VS Code with MCP Apps](https://www.youtube.com/watch?v=_xIwFcnHqp4)
- **Speakers:** Marlene Mhangami & Liam Hampton, GitHub · **Date:** 2026-06-06
- Microsoft, GitHub and VS Code bring MCP Apps to dev tools.
- Runtime: the tool result references a UI resource and the host renders it in an iframe.
- Use cases: data exploration, checkout, architecture diagrams.
- Demos: flame graph, markdown reader, color picker via Copilot CLI.
- **Keywords:** VS Code, iframe

### Why MCP and ChatGPT Apps Use Double Iframes ([video](https://www.youtube.com/watch?v=c-2eEv2ou7Y))
- **Speaker:** Frédéric Barthelet, Alpic · **Date:** 2026-06-15
- Not covered in Gemini's answer (title only).

### [MCP Apps: Primitives, discovery, and the Future of Software](https://www.youtube.com/watch?v=sAOBXCDiDOs)
- **Speaker:** Pietro Zullo, Manufact, Inc · **Date:** 2026-07-04
- Timeline: MCP 2024 → MCP-UI 2025 → MCP Apps 2026-01.
- UI populated from tool arguments instead of text walls.
- React video components and live SVGs.
- App stores; the `mcp-apps` SDK compiles React in `resources/` into HTML.
- **Keywords:** MCP Apps SDK, app stores

### [MCP Apps: Extending the Frontier](https://www.youtube.com/watch?v=-jY2T2PiJBE)
- **Speakers:** Ido Salomon & Liad Yosef · **Date:** 2026-08-02
- Supported in VS Code, Cursor, ChatGPT and Claude.
- Assistants with modular UI chunks could replace browser tabs.
- Widgets notify the host, trigger tools, invoke prompts; PRs would let models click and fill UIs.
- Spectrum from predefined to declarative to generative.
- **Keywords:** agentic web, generative UI

### [MCP Apps: Give the Model Data, Give the User a UI](https://www.youtube.com/watch?v=lbaXnx0KLA8)
- **Speaker:** Dustin Mihalik, Indeed · **Date:** 2026-09-09
- Match inferred (Gemini §2).
- Every visual must also be structured data for the model.
- Avoid black-box injected HTML.
- Tool descriptions stop the model repeating what the UI shows.
- Sync selections and cart via model-context updates; data and tools before UI.
- **Keywords:** model context, sync

### [Generative UI... in Python?](https://www.youtube.com/watch?v=Krzs8GeiWTc)
- **Speaker:** Jeremiah Lowin, Prefect · **Date:** 2026-09-10
- Match inferred (Gemini §5).
- Experimental software at the edge of agents and MCP.
- Bypass the context window for heavy payloads.
- Live Python edits update the widget.
- Drag-and-drop uploads; Claude-generated UIs (Prefab).
- **Keywords:** Prefab, Python UI

### Your Agents Are in Solitary Confinement: Why MCP & A2A Aren't Enough ([video](https://www.youtube.com/watch?v=UOcHfR3_tys))
- **Speaker:** Vlad Luzin, Band · **Date:** 2026-09-30
- Not covered in Gemini's answer (title only).

### The Model Swap Workshop: GPT-5.5 vs Kimi vs DeepSeek vs Mistral ([video](https://www.youtube.com/watch?v=UGjk3Uk0MxM))
- **Speaker:** Pamela Fox, Microsoft · **Date:** 2026-10-19
- Not covered in Gemini's answer (title only).

### How OpenAI Built ChatGPT for Bankers and Analysts ([video](https://www.youtube.com/watch?v=opHmX7qClzE))
- **Speaker:** Joseph Kim, OpenAI · **Date:** 2026-10-23
- Not covered in Gemini's answer (title only).

## Glossary
| Term | Definition |
|---|---|
| MCP Apps | MCP extension returning interactive HTML UIs |
| ui:// | URI scheme for UI resources |
| CSP | Content Security Policy for iframes |
| Host | Client that renders apps |
| Generative UI | UI declared or generated at runtime |

## Background and context
- MCP is an open-source standard for connecting AI applications to external systems (data sources, tools, workflows), likened to a USB-C port for AI applications ([source](https://modelcontextprotocol.io/introduction)).

## References
- Videos linked above (11).
- https://modelcontextprotocol.io/introduction
- Gemini notebook `ad955a81-1e98-4b3f-9595-c902e0674d9b` (Nabat account)
- Index: [[README]]
